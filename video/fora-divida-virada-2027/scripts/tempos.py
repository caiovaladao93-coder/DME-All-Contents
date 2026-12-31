"""Linha do tempo do desafio, derivada do texto da narração.

Sem a voz gravada, o tempo de cada palavra é estimado para um ritmo médio de conversa
(~17 caracteres por segundo, pausas curtas entre frases). As legendas palavra por palavra e as
animações seguem esses tempos. Quando a voz for gravada, basta trocar os tempos por
os da gravação (data/parteN.json) e renderizar de novo.

Saídas: data/parte1.js, data/parte2.js (window.TL), data/parteN.json e out/narracao_parteN.txt.
"""
import json, re

ROOT = __file__.rsplit('/scripts/', 1)[0]
CPS = 17.5      # caracteres por segundo (ritmo médio de conversa, ~165 palavras por minuto)
P_CURTA, P_FRASE = .22, .38   # pausa após vírgula/dois-pontos e após ponto
LEAD, TAIL = .25, .45         # respiro no começo e no fim de cada cena

# cada cena: (chave, duração mínima pedida no roteiro, frases). '|' separa trechos com pausa.
PARTES = {
 1: [
  ('gancho', 4.2, "Hoje é dia 31. | Amanhã já é 2027. | A tabela pra começar tá no link da bio. | Olha como funciona."),
  ('tabela', 4.8, "O segredo é uma tabela | com cem quadradinhos, | do dois ao duzentos, de dois em dois."),
  ('deposito', 6, "Cada número é um depósito. | O dois vale dois reais. | O cem, cem reais. | E o maior, duzentos."),
  ('soma', 5, "Marcou todos? | Você juntou dez mil e cem reais."),
  ('ordem', 6, "E a ordem é você que escolhe. | Dia apertado, marca um pequeno. | Dia de salário, marca os grandes."),
  ('outras', 5, "E tem tabela de dois, cinco, dez e vinte mil. | Escolhe a sua hoje, | e amanhã você marca o primeiro quadradinho."),
  ('cta', 11, "Gostou? Comenta eu vou, | se você começa comigo amanhã. | Agora vem aqui no meu perfil. | Clica em seguir pra não perder nada. | E no link da bio, você escolhe a sua tabela, pronta pra imprimir."),
 ],
}

def peso(w):
    return len(re.sub(r'[^\wÀ-ÿ%]', '', w)) + 1.2   # letras + transição entre palavras

def build(parte):
    t, scenes = 0.0, []
    for key, dmin, texto in PARTES[parte]:
        trechos = [s.strip() for s in texto.split('|')]
        s0 = t; tt = t + LEAD; words, phrases = [], []
        for k, tr in enumerate(trechos):
            p0 = tt; ws = tr.split()
            for w in ws:
                d = peso(w) / CPS
                words.append({'w': w, 't0': round(tt, 3), 't1': round(tt + d, 3), 'p': k}); tt += d
            phrases.append({'text': tr, 't0': round(p0, 3), 't1': round(tt, 3)})
            if k < len(trechos) - 1: tt += P_FRASE if tr[-1] in '.?!' else P_CURTA
        end = max(s0 + dmin, tt + TAIL)
        scenes.append({'key': key, 't0': round(s0, 3), 't1': round(end, 3), 'phrases': phrases, 'words': words})
        t = end
    return {'parte': parte, 'dur': round(t, 3), 'scenes': scenes}

if __name__ == '__main__':
    tl = build(1)
    json.dump(tl, open(f'{ROOT}/data/tl.json', 'w'), ensure_ascii=False, indent=1)
    open(f'{ROOT}/data/tl.js', 'w').write('window.TL = ' + json.dumps(tl, ensure_ascii=False) + ';\n')
    with open(f'{ROOT}/out/narracao.txt', 'w') as f:
        f.write('VIRADA 2027 · COMEÇA AMANHÃ · narração\n')
        f.write(f'Voz calma, tom de conversa, ritmo médio. Duração do vídeo: {tl["dur"]:.1f} s.\n')
        f.write('Marcas: [pausa curta] ≈ 0,2 s · [pausa] ≈ 0,4 s. O tempo no começo de cada cena é quando a fala começa.\n\n')
        for i, sc in enumerate(tl['scenes'], 1):
            f.write(f'[cena {i} · {sc["phrases"][0]["t0"]:.1f} s]\n')
            f.write(' '.join(p['text'] + (' [pausa]' if p['text'][-1] in '.?!' else ' [pausa curta]') for p in sc['phrases']).rsplit(' [', 1)[0] + '\n\n')
    print(tl['dur'], [(s['key'], round(s['t1'] - s['t0'], 2)) for s in tl['scenes']])
