"""Gera video.html, data/eventos.json, a boca do bonequinho e voz/narracao.wav.
Corpo: take1 do vídeo "alcance" até "guardados."; fecho novo (voz/cta.mp3 + voz/cta-palavras.json) sobre o print do perfil.
python3 scripts/gerar.py            (usa o fecho real)
python3 scripts/gerar.py estimado   (tempos estimados, sem voz no fecho, só para testar a cena)"""
import json, os, random, subprocess, sys
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EST = len(sys.argv) > 1 and sys.argv[1] == 'estimado'
O = 0.3                       # a voz começa em 0,3 s
CORTE = 19.70                 # fim do corpo na take1 (depois de "guardados.")
GAP = 0.25                    # respiro antes do fecho
SR = 44100
WB = json.load(open(f'{R}/voz/take1-palavras.json'))[:60]
WC = json.load(open(f'{R}/voz/cta-estimado.json' if EST else f'{R}/voz/cta-palavras.json'))
C0 = CORTE + GAP              # início do fecho, no tempo da voz
W = WB + [[w, round(a + C0, 3), round(b + C0, 3)] for w, a, b in WC]
FIM = W[-1][2] + O
DUR = round(FIM + 1.8, 2)
T = lambda i: round(W[i][1] + O, 3)

def idx(word, start=60):      # índice da 1ª palavra (sem pontuação) a partir de start
    for i in range(start, len(W)):
        if W[i][0].strip('.,?:!').lower() == word: return i
    raise SystemExit('palavra não achada: ' + word)
iG = 60; iCom = idx('comenta'); iSal = idx('salva'); iAgo = idx('agora'); iFora = idx('fora'); iDes = idx('desafio')
iRen = idx('render'); iCli = idx('clica'); iSeg = idx('seguir'); iE2 = idx('e', iSeg); iLink = idx('link'); iTab = idx('tabela', iLink); iPro = idx('pronta', iTab)
FR0 = [(0, 5), (6, 11), (12, 18), (19, 26), (27, 29), (30, 35), (36, 41), (42, 50), (51, 59)]
FR1 = [(iG, iCom - 1), (iCom, iSal - 2), (iSal - 1, iAgo - 1), (iAgo, iFora - 3), (iFora - 2, iDes - 1), (iDes, iRen), (iCli, iE2 - 1), (iE2, iLink + 2), (iLink + 3, iTab + 4), (iTab + 5, len(W) - 1)]
FR = [f for f in FR0 + FR1 if f[0] <= f[1]]
CAP = [{'t0': T(a), 't1': (T(FR[k + 1][0]) if k + 1 < len(FR) else DUR), 'w': [[W[i][0], T(i)] for i in range(a, b + 1)]} for k, (a, b) in enumerate(FR)]

K = dict(nao=T(7), precisa=T(10), mes=T(18), sao=T(19), dois=T(23), duzentos=T(25), guardou=T(27), pinta1=T(28), dia=T(30),
         dois2=T(35), sobrou=T(36), duz2=T(41), jan=T(42), pintou=T(51), dez=T(53),
         segue=T(iG), com=T(iCom), sal=T(iSal), ago=T(iAgo), fora=T(iFora), des=T(iDes), ren=W[iRen][2] + O, cli=T(iCli), seg=T(iSeg),
         e2=T(iE2), link=T(iLink), tab=T(iTab), pro=T(iPro), fim=FIM, dur=DUR)
PT = {48: K['pinta1'] + 0.05, 1: K['dois2'] + 0.05, 100: K['duz2'] + 0.15}
rest = [n for n in range(1, 101) if n not in PT]
random.seed(2027); random.shuffle(rest)
a, b = K['jan'] + 0.1, K['pintou'] + 0.45
for i, n in enumerate(rest):
    PT[n] = round(a + (b - a) * ((i / (len(rest) - 1)) ** 0.85), 3)
EV = [(0.0, 'carimbo'), (K['nao'], 'whoosh'), (K['precisa'] + 0.25, 'risco'), (K['sao'], 'whoosh'), (K['dois'], 'ding'), (K['duzentos'], 'ding'),
      (PT[48], 'pinta'), (K['dia'], 'pop'), (PT[1], 'pinta'), (K['sobrou'], 'pop'), (PT[100], 'pinta'), (K['jan'], 'whoosh'),
      (K['pintou'] + 0.5, 'festa'), (K['segue'] - 0.1, 'whoosh'), (K['com'], 'pop'), (K['sal'], 'pop'), (K['ago'] - 0.1, 'whoosh'),
      (K['fora'], 'risco'), (K['des'], 'risco'), (K['cli'], 'whoosh'), (K['seg'] + 0.2, 'ding'), (K['link'], 'pop'), (K['link'] + 0.35, 'ding'), (K['tab'], 'pop')]
EV += [(PT[n], 'tic') for n in rest[::3]]
EV.sort()
os.makedirs(f'{R}/data', exist_ok=True)
json.dump({'eventos': EV, 'K': K, 'O': O, 'DUR': DUR}, open(f'{R}/data/eventos.json', 'w'), indent=1)

def pcm(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
body = pcm(f'{R}/voz/take1.mp3')[:int(CORTE * SR)]
fade = int(0.03 * SR); body[-fade:] *= np.linspace(1, 0, fade)
cta = np.zeros(int((WC[-1][2] + .3) * SR), np.float32) if EST else pcm(f'{R}/voz/cta.mp3')
voz = np.concatenate([body, np.zeros(int(GAP * SR), np.float32), cta])
import wave
with wave.open(f'{R}/voz/narracao.wav', 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(voz, -1, 1) * 32767).astype(np.int16).tobytes())
s = np.concatenate([np.zeros(int(O * SR)), voz]); hop = SR / 30
r = np.array([np.sqrt(np.mean(s[int(i * hop):int((i + 1) * hop)] ** 2)) if int(i * hop) < len(s) else 0 for i in range(int(DUR * 30) + 1)])
r = np.clip(r / max(1e-6, np.percentile(r[r > .005], 90) if (r > .005).any() else 1), 0, 1)
if EST:   # boca de teste: abre e fecha nas palavras do fecho
    for w, a0, b0 in W[60:]:
        for q in range(int((a0 + O) * 30), int((b0 + O) * 30)): r[q] = 0.5 + 0.4 * (q % 2)
svg = open(f'{R}/assets/mascote.svg').read().replace('<path d="M104 128 Q120 142 136 128" stroke-width="6"/>',
      '<path id="smile" d="M104 128 Q120 142 136 128" stroke-width="6"/><ellipse id="mouth" cx="120" cy="134" rx="12" ry="8" fill="#C8372D" stroke-width="5" style="display:none"/>')
cells = ''.join(f'<div class="cell" id="c{n}"><span>{2 * n}</span></div>' for n in range(1, 101))
DATA = json.dumps({'CAP': CAP, 'K': K, 'PT': PT, 'BOCA': [round(float(x), 2) for x in r], 'REST': rest})
html = open(f'{R}/scripts/modelo.html').read().replace('%%SVG%%', svg).replace('%%CELLS%%', cells).replace('%%DATA%%', DATA)
open(f'{R}/video.html', 'w').write(html)
print('ok', 'fecho em', round(C0 + O, 2), 'fim', round(FIM, 2), 'dur', DUR)
