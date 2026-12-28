"""Gera video.html, data/eventos.json e a boca do bonequinho a partir da voz.
python3 scripts/gerar.py"""
import json, os, random, subprocess
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = 0.3            # a voz começa em 0,3 s
DUR = 28.0
W = json.load(open(f'{R}/voz/take1-palavras.json'))
T = lambda i: round(W[i][1] + O, 3)          # início da palavra i, no tempo do vídeo
FR = [(0, 5), (6, 11), (12, 18), (19, 26), (27, 29), (30, 35), (36, 41), (42, 50), (51, 59), (60, 67), (68, 70), (71, 80)]
CAP = [{'t0': T(a), 't1': (T(FR[k + 1][0]) if k + 1 < len(FR) else DUR), 'w': [[W[i][0], T(i)] for i in range(a, b + 1)]} for k, (a, b) in enumerate(FR)]

# tempos-chave
K = dict(nao=T(7), precisa=T(10), mes=T(18), sao=T(19), dois=T(23), duzentos=T(25), guardou=T(27), pinta1=T(28), dia=T(30),
         dois2=T(35), sobrou=T(36), duz2=T(41), jan=T(42), pintou=T(51), dez=T(53), segue=T(60), salva=T(68), tabela=T(72), link=T(78), fim=W[-1][2] + O)
# pintura das células: 48 (R$ 96), 1 (R$ 2), 100 (R$ 200), depois o resto em ordem aleatória
PT = {48: K['pinta1'] + 0.05, 1: K['dois2'] + 0.05, 100: K['duz2'] + 0.15}
rest = [n for n in range(1, 101) if n not in PT]
random.seed(2027); random.shuffle(rest)
a, b = K['jan'] + 0.1, K['pintou'] + 0.45
for i, n in enumerate(rest):
    x = i / (len(rest) - 1)
    PT[n] = round(a + (b - a) * (x ** 0.85), 3)
EV = [(0.0, 'carimbo'), (K['nao'], 'whoosh'), (K['precisa'] + 0.25, 'risco'), (K['sao'], 'whoosh'), (K['dois'], 'ding'), (K['duzentos'], 'ding'),
      (PT[48], 'pinta'), (K['dia'], 'pop'), (PT[1], 'pinta'), (K['sobrou'], 'pop'), (PT[100], 'pinta'), (K['jan'], 'whoosh'),
      (K['pintou'] + 0.5, 'festa'), (K['segue'], 'pop'), (K['salva'], 'pop'), (K['tabela'], 'pop'), (K['link'], 'ding')]
EV += [(PT[n], 'tic') for n in rest[::3]]
EV.sort()
os.makedirs(f'{R}/data', exist_ok=True)
json.dump({'eventos': EV, 'K': K, 'O': O, 'DUR': DUR}, open(f'{R}/data/eventos.json', 'w'), indent=1)
# boca: volume da voz por quadro
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{R}/voz/take1.mp3', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
s = np.frombuffer(raw, np.int16) / 32768; s = np.concatenate([np.zeros(int(O * 16000)), s])
r = np.array([np.sqrt(np.mean(s[int(i / 30 * 16000):int((i + 1) / 30 * 16000)] ** 2)) if int(i / 30 * 16000) < len(s) else 0 for i in range(int(DUR * 30))])
r = np.clip(r / np.percentile(r[r > .005], 90), 0, 1)
svg = open(f'{R}/assets/mascote.svg').read().replace('<path d="M104 128 Q120 142 136 128" stroke-width="6"/>',
      '<path id="smile" d="M104 128 Q120 142 136 128" stroke-width="6"/><ellipse id="mouth" cx="120" cy="134" rx="12" ry="8" fill="#C8372D" stroke-width="5" style="display:none"/>')
cells = ''.join(f'<div class="cell" id="c{n}"><span>{2 * n}</span></div>' for n in range(1, 101))
DATA = json.dumps({'CAP': CAP, 'K': K, 'PT': PT, 'BOCA': [round(float(x), 2) for x in r], 'REST': rest})
html = open(f'{R}/scripts/modelo.html').read().replace('%%SVG%%', svg).replace('%%CELLS%%', cells).replace('%%DATA%%', DATA)
open(f'{R}/video.html', 'w').write(html)
print('ok', K['fim'])
