"""Alinha a narração real (voz do bonequinho, ElevenLabs) às cenas, sem modelo de transcrição local:
1. acha as pausas da tomada (silencedetect);
2. casa as fronteiras entre trechos do roteiro com as pausas por programação dinâmica (ordem fixa, tempo esperado
   proporcional ao tamanho falado de cada trecho);
3. recorta cada cena nas pausas e a posiciona no começo da cena (LEAD), alongando a cena se a fala pedir;
4. palavras dentro do trecho por proporção de letras; boca do boneco pelo volume real (RMS por quadro).
Saídas: data/tl.json|js (tempos reais), data/boca.js, voz/narracao.wav, voz/escolha.txt.
Uso: python3 scripts/alinhar_voz.py [take1|take2|take3]  (sem argumento, escolhe a tomada de menor custo)."""
import json, re, subprocess, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from tempos import PARTES, peso, LEAD, TAIL

ROOT = __file__.rsplit('/scripts/', 1)[0]
SR, FPS = 48000, 30
FALADO = {'2027.': 'dois mil e vinte e sete.', 'DOIS': 'dois', 'MIL': 'mil,'}

def wav(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def pausas(path):
    out = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=n=-40dB:d=0.07', '-f', 'null', '-'], capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    return list(zip(s, e))

def pw(txt): return sum(peso(FALADO.get(w, w)) + (len(FALADO[w].split()) - 1) * 1.2 if w in FALADO else peso(w) for w in txt.split())

def alinhar_palavras(take, PW):
    """Fronteiras exatas a partir dos tempos de palavra devolvidos pela ElevenLabs (voz/<take>-palavras.json)."""
    # cada palavra pode trazer, em 4º campo, a gravação de onde vem (padrão: a própria tomada)
    srcs = sorted({w[3] if len(w) > 3 else take for w in PW})
    Y = {s: wav(f'{ROOT}/voz/{s}.mp3') for s in srcs}
    y = Y[take] if take in Y else Y[srcs[0]]; dur = len(y) / SR
    trechos = [(si, k, tr.strip()) for si, (_, _, tx) in enumerate(PARTES[1]) for k, tr in enumerate(tx.split('|'))]
    i = 0; seg = []; wt = []; src = []
    for tr in trechos:
        n = len(tr[2].split()); ws = PW[i:i + n]
        assert [w[0] for w in ws] == tr[2].split(), (ws, tr)
        seg.append((ws[0][1], ws[-1][2])); wt.append([(w[1], w[2]) for w in ws]); i += n
        ss = {w[3] if len(w) > 3 else take for w in ws}; assert len(ss) == 1, tr; src.append(ss.pop())
    assert i == len(PW)
    # entre trechos de gravações diferentes não há pausa comum: corta 0,08 s antes / 0,25 s depois da fala
    bnd = [(seg[k][1], seg[k + 1][0]) if src[k] == src[k + 1] else (seg[k][1], seg[k][1]) for k in range(len(seg) - 1)]
    return dict(take=take, y=y, Y=Y, src=src, dur=dur, custo=0.0, casa=bnd, seg=seg, trechos=trechos, bnd=bnd, wt=wt)

def alinhar(take):
    import os
    pj = f'{ROOT}/voz/{take}-palavras.json'
    if take == 'montagem': return alinhar_palavras('take3', json.load(open(f'{ROOT}/voz/montagem-palavras.json')))
    if os.path.exists(pj): return alinhar_palavras(take, json.load(open(pj)))
    y = wav(f'{ROOT}/voz/{take}.mp3'); dur = len(y) / SR
    ps = pausas(f'{ROOT}/voz/{take}.mp3')
    ini = ps[0][1] if ps and ps[0][0] < .02 else 0.0
    fim = ps[-1][0] if ps and ps[-1][1] > dur - .05 else dur
    inner = [p for p in ps if p[0] > ini + .05 and p[1] < fim - .05]
    trechos = [(si, k, tr.strip()) for si, (_, _, tx) in enumerate(PARTES[1]) for k, tr in enumerate(tx.split('|'))]
    W = np.array([pw(t[2]) for t in trechos]); pausa_esp = np.array([.45 if t[2][-1] in '.?!' else .2 for t in trechos[:-1]])
    tot_fala = (fim - ini) - pausa_esp.sum()
    esp = ini + np.cumsum(W[:-1]) / W.sum() * tot_fala + np.cumsum(pausa_esp) - pausa_esp / 2
    B, P = len(esp), len(inner); mids = [(a + b) / 2 for a, b in inner]
    INF = 1e9; D = np.full((B + 1, P + 1), INF); D[0, :] = 0; arg = {}
    for i in range(1, B + 1):                      # D[i][j]: i fronteiras resolvidas usando pausas < j
        cena = trechos[i - 1][0] != trechos[i][0]
        for j in range(P + 1):
            best = D[i - 1][j] + (2.0 if cena else .7); how = ('nada', j)
            if j > 0:
                for jj in range(j):
                    c = D[i - 1][jj] + abs(esp[i - 1] - mids[j - 1]) + .03 * (j - 1 - jj)
                    if c < best: best, how = c, ('pausa', jj)
            D[i][j] = best; arg[i, j] = how
    j = int(np.argmin(D[B])); custo = D[B][j]; casa = [None] * B
    for i in range(B, 0, -1):
        how, jj = arg[i, j]
        if how == 'pausa': casa[i - 1] = inner[j - 1]
        j = jj
    # fronteiras sem pausa: interpola entre âncoras pelo peso
    anc = [(-1, ini)] + [(i, (c[0] + c[1]) / 2) for i, c in enumerate(casa) if c] + [(B, fim)]
    cw = np.concatenate([[0], np.cumsum(W)])
    bnd = []
    for i in range(B):
        if casa[i]: bnd.append(casa[i]); continue
        a = max(x for x in anc if x[0] < i); b = min(x for x in anc if x[0] > i)
        fa, fb = cw[a[0] + 1], cw[b[0] + 1]; tm = a[1] + (b[1] - a[1]) * (cw[i + 1] - fa) / max(1e-6, fb - fa)
        bnd.append((tm, tm))
    seg = [(ini if i == 0 else bnd[i - 1][1], fim if i == B else bnd[i][0]) for i in range(B + 1)]
    return dict(take=take, y=y, dur=dur, custo=custo, casa=casa, seg=seg, trechos=trechos, bnd=bnd)

def montar(A):
    y, trechos, seg, bnd = A['y'], A['trechos'], A['seg'], A['bnd']
    n_sc = len(PARTES[1]); t = 0.0; scenes = []; partes = []
    for si, (key, dmin, _) in enumerate(PARTES[1]):
        idx = [i for i, tr in enumerate(trechos) if tr[0] == si]
        a = seg[idx[0]][0]; b = seg[idx[-1]][1]
        sc = A.get('src', [None] * len(trechos)); ysc = A['Y'][sc[idx[0]]] if 'Y' in A else y
        novo0 = idx[0] == 0 or sc[idx[0] - 1] != sc[idx[0]]; novo1 = idx[-1] == len(trechos) - 1 or sc[idx[-1] + 1] != sc[idx[-1]]
        c0 = max(0, a - .08) if novo0 else (bnd[idx[0] - 1][0] + bnd[idx[0] - 1][1]) / 2   # corte no meio da pausa
        fimtr = idx[-1] == len(trechos) - 1   # na troca de gravação, a tomada original segue falando: corta logo depois da fala
        c1 = min(len(ysc) / SR, b + (.25 if fimtr else .08)) if novo1 else (bnd[idx[-1]][0] + bnd[idx[-1]][1]) / 2
        s0 = t; off = s0 + LEAD - (a - c0)          # o áudio da cena começa em off; a fala, em s0 + LEAD
        phrases, words = [], []
        for k, i in enumerate(idx):
            p0, p1 = seg[i][0] - c0 + off, seg[i][1] - c0 + off; txt = trechos[i][2]
            phrases.append({'text': txt, 't0': round(p0, 3), 't1': round(p1, 3)})
            ws = txt.split()
            if 'wt' in A:
                for w, (w0, w1) in zip(ws, A['wt'][i]):
                    words.append({'w': w, 't0': round(w0 - c0 + off, 3), 't1': round(w1 - c0 + off, 3), 'p': k})
                continue
            ww = np.array([pw(w) for w in ws]); cum = np.concatenate([[0], np.cumsum(ww)]) / ww.sum()
            for w, f0, f1 in zip(ws, cum[:-1], cum[1:]):
                words.append({'w': w, 't0': round(p0 + (p1 - p0) * f0, 3), 't1': round(p0 + (p1 - p0) * f1, 3), 'p': k})
        end = max(s0 + dmin, phrases[-1]['t1'] + TAIL)
        scenes.append({'key': key, 't0': round(s0, 3), 't1': round(end, 3), 'phrases': phrases, 'words': words})
        partes.append((off, ysc[int(c0 * SR):int(c1 * SR)]))
        t = end
    dur = round(t + .3, 3)
    out = np.zeros(int(dur * SR) + SR)
    for off, clip in partes:
        clip = clip.astype(np.float64).copy(); f = min(len(clip) // 4, int(.015 * SR))
        if f: clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
        i = int(round(off * SR)); out[i:i + len(clip)] += clip
    out = out[:int(dur * SR)]
    # boca: RMS por quadro, normalizado
    hop = SR // FPS; n = len(out) // hop
    rms = np.sqrt(np.array([np.mean(out[k * hop:(k + 1) * hop] ** 2) for k in range(n)]) + 1e-12)
    db = 20 * np.log10(rms); boca = np.clip((db + 42) / 26, 0, 1)
    boca = np.round(np.convolve(boca, [.25, .5, .25], 'same'), 3)
    return {'parte': 1, 'dur': dur, 'scenes': scenes}, out, boca

if __name__ == '__main__':
    takes = sys.argv[1:] or ['take1', 'take2', 'take3']
    res = [alinhar(tk) for tk in takes]
    for r in res: print(r['take'], 'custo %.2f' % r['custo'], 'fronteiras casadas %d/%d' % (sum(1 for c in r['casa'] if c), len(r['casa'])))
    A = min(res, key=lambda r: r['custo'])
    tl, audio, boca = montar(A)
    json.dump(tl, open(f'{ROOT}/data/tl.json', 'w'), ensure_ascii=False, indent=1)
    open(f'{ROOT}/data/tl.js', 'w').write('window.TL = ' + json.dumps(tl, ensure_ascii=False) + ';\n')
    open(f'{ROOT}/data/boca.js', 'w').write('window.BOCA = ' + json.dumps(boca.tolist()) + ';\n')
    raw = f'{ROOT}/voz/narracao-bruta.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', raw], input=audio.tobytes(), check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', 'loudnorm=I=-16:TP=-2:LRA=11,aresample=48000', '-ac', '1', '-c:a', 'pcm_s24le', f'{ROOT}/voz/narracao.wav'], check=True)
    subprocess.run(['rm', '-f', raw])
    with open(f'{ROOT}/voz/escolha.txt', 'w') as f:
        f.write(f'Tomada escolhida: {A["take"]} (menor custo de alinhamento)\n')
        for r in res: f.write(f'  {r["take"]}: custo {r["custo"]:.2f}, fronteiras casadas com pausa {sum(1 for c in r["casa"] if c)}/{len(r["casa"])}\n')
    print('escolhida', A['take'], 'duração', tl['dur'], [(s['key'], round(s['t1'] - s['t0'], 2)) for s in tl['scenes']])
