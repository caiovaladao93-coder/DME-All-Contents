#!/usr/bin/env python3
"""Narração de "As duas vidas do Lucas".

Uso:
  python scripts/narrar.py ep01                 # motor automático: edge-tts; se não conectar, ElevenLabs
  python scripts/narrar.py ep01 --motor edge    # só edge-tts
  python scripts/narrar.py ep01 --motor eleven  # só ElevenLabs (chave injetada pelo proxy do ambiente)
  python scripts/narrar.py ep01 --motor rascunho  # sem voz: tempos estimados, só para testar a animação

Lê roteiros/epXX.md (uma fala por linha, "Voz: texto"), troca {dado:id} pelo campo `narracao`
de src/dados.ts, gera um MP3 por fala, junta tudo com 0,3 s de pausa em public/audio/epXX.mp3
e salva os tempos de cada palavra em public/audio/epXX.json.

Se um dado usado estiver com `confirmar: true`, para com erro antes de gerar qualquer áudio.
Para trocar a voz por ElevenLabs ou gravação, basta substituir o MP3 e o JSON (mesmo formato).
"""
import argparse
import asyncio
import base64
import json
import os
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
SR = 44100
PAUSA = 0.3  # segundos entre as falas

# edge-tts (padrão do projeto)
EDGE = {
    "narrador": {"voice": "pt-BR-AntonioNeural", "rate": "+8%"},
    "bia": {"voice": "pt-BR-FranciscaNeural", "rate": "+0%"},
}
# ElevenLabs (alternativa quando o edge-tts não está acessível)
ELEVEN_MODELO = "eleven_multilingual_v2"
ELEVEN = {
    "narrador": {"voice_id": "CS07DI8x8kLXeSktyWLG",  # Guilherme
                 "settings": {"stability": 0.6, "similarity_boost": 0.8, "style": 0.12, "use_speaker_boost": True, "speed": 1.08}},
    "bia": {"voice_id": "8EY2gK6oUxZCDZAlvUpZ",  # Pri
            "settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 1.0}},
}

DADO_RE = re.compile(r"\{dado:([a-z0-9\-]+)\}")


def erro(msg: str) -> None:
    print(f"ERRO: {msg}", file=sys.stderr)
    sys.exit(1)


def carregar_dados() -> dict:
    js = "import('./src/dados.ts').then(m => console.log(JSON.stringify(m.dados)))"
    r = subprocess.run(["node", "--no-warnings", "-e", js], cwd=RAIZ, capture_output=True, text=True)
    if r.returncode != 0:
        erro(f"não consegui ler src/dados.ts:\n{r.stderr}")
    return {d["id"]: d for d in json.loads(r.stdout)}


def ler_roteiro(ep: str, dados: dict) -> list:
    arq = RAIZ / "roteiros" / f"{ep}.md"
    if not arq.exists():
        erro(f"roteiro {arq} não existe")
    falas = []
    for n, linha in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
        linha = linha.strip()
        if not linha or linha.startswith("#"):
            continue
        linha = linha.lstrip(">").strip().replace("**", "")
        m = re.match(r"^([A-Za-zÀ-ú]+)\s*:\s*(.+)$", linha)
        if not m or m.group(1).lower() not in EDGE:
            erro(f"{arq.name}, linha {n}: use 'Narrador: texto' ou 'Bia: texto' → {linha!r}")
        voz, bruto = m.group(1).lower(), m.group(2).strip()
        # separa o texto em trechos comuns e trechos de dado
        trechos, pos = [], 0
        for d in DADO_RE.finditer(bruto):
            if d.start() > pos:
                trechos.append((bruto[pos:d.start()], None))
            did = d.group(1)
            if did not in dados:
                erro(f"{arq.name}, linha {n}: dado '{did}' não existe em src/dados.ts")
            if dados[did]["confirmar"]:
                erro(f"o dado '{did}' está com confirmar: true em src/dados.ts. "
                     f"Confirme o dado antes de narrar {ep} (o episódio não pode ser renderizado).")
            trechos.append((dados[did]["narracao"], did))
            pos = d.end()
        if pos < len(bruto):
            trechos.append((bruto[pos:], None))
        tokens = []  # (palavra, id_do_dado | None)
        for txt, did in trechos:
            tokens += [(t, did) for t in txt.split()]
        falas.append({"voz": voz, "tokens": tokens, "texto": " ".join(t for t, _ in tokens)})
    if not falas:
        erro(f"{arq.name} não tem falas")
    return falas


def norm(s: str) -> str:
    return re.sub(r"[^\wÀ-ú]", "", s.lower())


# ---------- motores ----------

async def _edge(texto: str, voz: str, saida: Path) -> list:
    import edge_tts
    cfg = EDGE[voz]
    com = edge_tts.Communicate(texto, cfg["voice"], rate=cfg["rate"], boundary="WordBoundary",
                               proxy=os.environ.get("HTTPS_PROXY") or None)
    palavras = []
    with open(saida, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                ini = ch["offset"] / 1e7
                palavras.append({"texto": ch["text"], "inicio": ini, "fim": ini + ch["duration"] / 1e7})
    return palavras


def gerar_edge(texto, voz, saida, ctx):
    return asyncio.run(_edge(texto, voz, saida))


def gerar_eleven(texto, voz, saida, ctx):
    import urllib.request
    cfg = ELEVEN[voz]
    corpo = {"text": texto, "model_id": ELEVEN_MODELO, "voice_settings": cfg["settings"], "language_code": "pt"}
    if ctx.get("anterior"):
        corpo["previous_text"] = ctx["anterior"]
    if ctx.get("proximo"):
        corpo["next_text"] = ctx["proximo"]
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{cfg['voice_id']}/with-timestamps?output_format=mp3_44100_192",
        data=json.dumps(corpo).encode(), method="POST",
        headers={"xi-api-key": "injetada-pelo-proxy", "content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        d = json.loads(r.read())
    saida.write_bytes(base64.b64decode(d["audio_base64"]))
    al = d["alignment"]
    palavras, atual = [], None
    for c, s, e in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c.isspace():
            if atual:
                palavras.append(atual)
            atual = None
            continue
        if atual is None:
            atual = {"texto": "", "inicio": s, "fim": e}
        atual["texto"] += c
        atual["fim"] = e
    if atual:
        palavras.append(atual)
    return palavras


def gerar_rascunho(texto, voz, saida, ctx):
    """Sem voz: silêncio com tempos estimados, só para montar e testar a animação. Nunca publicar."""
    palavras, t = [], 0.05
    for tok in texto.split():
        letras = len(norm(tok)) or 1
        d = 0.10 + 0.058 * letras
        palavras.append({"texto": tok, "inicio": t, "fim": t + d})
        t += d + (0.28 if tok[-1] in ".?!:" else 0.14 if tok[-1] in ",;" else 0.03)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono",
                    "-t", f"{t + 0.05:.3f}", str(saida)], check=True)
    return palavras


MOTORES = {"edge": gerar_edge, "eleven": gerar_eleven, "rascunho": gerar_rascunho}


# ---------- áudio ----------

def decodificar(mp3: Path) -> np.ndarray:
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768


def aparar(x: np.ndarray) -> tuple:
    """Remove silêncio do começo e do fim (limiar -45 dBFS, folga de 40 ms). Devolve (áudio, deslocamento em s)."""
    jan = int(0.01 * SR)
    n = len(x) // jan
    rms = np.sqrt((x[: n * jan].reshape(n, jan) ** 2).mean(1) + 1e-12)
    ativo = np.where(20 * np.log10(rms) > -45)[0]
    if not len(ativo):
        return x, 0.0
    folga = int(0.04 * SR)
    a = max(0, ativo[0] * jan - folga)
    b = min(len(x), (ativo[-1] + 1) * jan + folga)
    return x[a:b], a / SR


def alinhar(tokens: list, palavras: list, dur: float) -> list:
    """Casa as palavras do motor com os tokens do roteiro (mantém a pontuação do texto para a legenda)."""
    saida, j = [], 0
    for i, (tok, did) in enumerate(tokens):
        alvo = norm(tok)
        k = j
        while k < len(palavras) and norm(palavras[k]["texto"]) != alvo and k < j + 3:
            k += 1
        if k < len(palavras) and norm(palavras[k]["texto"]) == alvo:
            j = k
        if j < len(palavras):
            ini, fim = palavras[j]["inicio"], palavras[j]["fim"]
            j += 1
        else:  # o motor juntou ou omitiu palavras: encaixa no fim
            ini = saida[-1]["fim"] if saida else 0.0
            fim = min(dur, ini + 0.2)
        saida.append({"texto": tok, "inicio": ini, "fim": fim, "dado": did})
    for a, b in zip(saida, saida[1:]):  # garante ordem crescente
        if b["inicio"] < a["inicio"]:
            b["inicio"] = a["fim"]
            b["fim"] = max(b["fim"], b["inicio"] + 0.05)
    return saida


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep", help="ep01, ep02…")
    ap.add_argument("--motor", choices=["auto", "edge", "eleven", "rascunho"], default="auto")
    a = ap.parse_args()
    ep = a.ep.lower()

    dados = carregar_dados()
    falas = ler_roteiro(ep, dados)  # valida os dados antes de gastar qualquer chamada

    pasta = RAIZ / "public" / "audio" / "falas" / ep
    pasta.mkdir(parents=True, exist_ok=True)
    motor = "edge" if a.motor == "auto" else a.motor

    blocos, saida_falas, t = [], [], 0.0
    for i, f in enumerate(falas):
        mp3 = pasta / f"{i:02d}-{f['voz']}.mp3"
        ctx = {"anterior": falas[i - 1]["texto"] if i else None,
               "proximo": falas[i + 1]["texto"] if i + 1 < len(falas) else None}
        try:
            palavras = MOTORES[motor](f["texto"], f["voz"], mp3, ctx)
        except Exception as e:  # noqa: BLE001
            if a.motor == "auto" and motor == "edge" and i == 0:
                print(f"edge-tts indisponível ({type(e).__name__}); usando ElevenLabs.")
                motor = "eleven"
                palavras = MOTORES[motor](f["texto"], f["voz"], mp3, ctx)
            else:
                raise
        x, desloc = (decodificar(mp3), 0.0) if motor == "rascunho" else aparar(decodificar(mp3))
        dur = len(x) / SR
        ws = alinhar(f["tokens"], [{**p, "inicio": p["inicio"] - desloc, "fim": p["fim"] - desloc} for p in palavras], dur)
        for w in ws:
            w["inicio"] = round(t + max(0.0, w["inicio"]), 3)
            w["fim"] = round(t + min(dur, max(w["fim"], 0.0)), 3)
        spans = {}
        for w in ws:
            if w["dado"]:
                s = spans.setdefault(w["dado"], [w["inicio"], w["fim"]])
                s[1] = w["fim"]
        saida_falas.append({
            "i": i, "voz": f["voz"], "texto": f["texto"],
            "inicio": round(t, 3), "fim": round(t + dur, 3),
            "dados": [{"id": k, "inicio": v[0], "fim": v[1]} for k, v in spans.items()],
            "palavras": ws,
        })
        blocos.append(x)
        t += dur
        if i + 1 < len(falas):
            blocos.append(np.zeros(int(PAUSA * SR), dtype=np.float32))
            t += PAUSA
        print(f"  {i:02d} {f['voz']:<8} {dur:5.2f}s  {f['texto'][:60]}")

    audio = np.concatenate(blocos)
    wav = pasta / "completo.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
    out_mp3 = RAIZ / "public" / "audio" / f"{ep}.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-c:a", "libmp3lame", "-b:a", "192k", str(out_mp3)], check=True)

    doc = {"episodio": ep, "motor": motor, "duracao": round(len(audio) / SR, 3), "pausa": PAUSA, "falas": saida_falas}
    (RAIZ / "public" / "audio" / f"{ep}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ok: public/audio/{ep}.mp3 + {ep}.json ({doc['duracao']:.2f}s, motor {motor})")


if __name__ == "__main__":
    main()
