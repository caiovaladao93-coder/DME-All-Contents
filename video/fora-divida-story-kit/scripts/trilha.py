"""Trilha ORIGINAL (numpy) do story do kit: dedilhado alegre a 105 BPM (Sol maior), baixo e palmas leves,
com 'caixa registradora' nos preços, pops, whoosh e brilho no R$ 14,90. Lê os tempos de voz/palavras.json.
python3 scripts/trilha.py → out/trilha.wav e out/marcas-som.txt"""
import numpy as np, wave, os, json, sys
V2 = len(sys.argv) > 1 and sys.argv[1] == 'v2'
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100; D = 14.5 if V2 else 15.0; n = int(SR * D); y = np.zeros(n); O = 0.25
W = json.load(open(f'{R}/voz/' + ('v2-palavras.json' if V2 else 'palavras.json'))); T = lambda i: W[i][1] + O
K = dict(psiu=T(0), conta=T(3), cada=T(4), nove=T(8), mas=T(11), kit=T(13), plan=T(22), por=T(24), cat=T(25), toca=T(28), fim=W[-1][2] + O)
if V2:
    K = dict(psiu=T(0), conta=T(1), cada=T(4), dois=T(4), cinco=T(5), dez=T(6), nove=T(13), mas=T(15), kit=T(20), plan=T(25), cat=T(29), rap=T(35), tra=T(37), toca=T(38), fim=W[-1][2] + O)
def add(sig, at, g=1.0):
    i = int(at * SR)
    if i < 0 or i >= n: return
    j = min(n, i + len(sig)); y[i:j] += sig[:j - i] * g
def pluck(f, d=.5):   # Karplus-Strong simples
    m = int(SR / f); buf = np.random.default_rng(int(f)).uniform(-1, 1, m); out = np.zeros(int(d * SR))
    for k in range(len(out)):
        out[k] = buf[k % m]; buf[k % m] = .5 * (buf[k % m] + buf[(k + 1) % m]) * .996
    return out
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
B = 60 / 105
PROG = [(55, 59, 62, 67), (52, 55, 59, 64), (48, 52, 55, 60), (50, 54, 57, 62)]   # G Em C D
cache = {}
b = 0
while b * B < D - .5:
    ch = PROG[(b // 4) % 4]; at = b * B
    for k, st in enumerate([0, .5, .75]):
        m = ch[[1, 2, 3][k]] + 12; cache.setdefault(m, pluck(hz(m), .6)); add(cache[m], at + st * B, .22)
    if b % 4 == 0:
        mb = ch[0] - 12; cache.setdefault(mb, pluck(hz(mb), 1.4)); add(cache[mb], at, .45)
    if b % 2 == 1 and at > K['cada']:
        add(np.random.default_rng(b).normal(0, 1, int(.06 * SR)) * np.exp(-np.arange(int(.06 * SR)) / SR / .015), at, .12)
    b += 1
# silêncio curto antes do "Mas"
g = np.ones(n); a0, a1 = int((K['mas'] - .35) * SR), int((K['mas'] + .05) * SR); g[a0:a1] = .25; y *= np.convolve(g, np.ones(800) / 800, 'same')
def pop(at):
    tt = np.arange(int(.09 * SR)) / SR; add(np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1100, len(tt))) / SR) * np.exp(-tt / .03), at, .32)
def whoosh(at):
    m = int(.35 * SR); nz = np.convolve(np.random.default_rng(int(at * 10)).normal(0, 1, m), np.ones(14) / 14, 'same'); add(nz * np.sin(np.linspace(0, np.pi, m)), at - .12, .3)
def caixa(at):   # "ka-ching" sintético: clique + duas campainhas
    add(np.random.default_rng(3).normal(0, 1, int(.03 * SR)) * np.exp(-np.arange(int(.03 * SR)) / SR / .006), at, .35)
    for f, gg, dd in [(2093, .22, .5), (2637, .2, .7), (3136, .12, .6)]:
        tt = np.arange(int(dd * 2 * SR)) / SR; add(np.sin(2 * np.pi * f * tt) * np.exp(-tt / dd * 3), at + .06, gg)
def brilho(at):
    for i, m in enumerate([79, 83, 86, 91]):
        tt = np.arange(int(.6 * SR)) / SR; add(np.sin(2 * np.pi * hz(m) * tt) * np.exp(-tt / .18), at + i * .06, .14)
EV = [(K['psiu'], 'pop', pop), (K['conta'], 'whoosh (cupom desce)', whoosh), (K['cada'], 'pop', pop), (K['cada'] + .3, 'pop', pop), (K['cada'] + .6, 'pop', pop),
      (K['nove'], 'caixa registradora (R$ 9,90)', caixa), (K['mas'], 'whoosh (risco no total)', whoosh), (K['kit'], 'pop (card do kit)', pop),
      (K['plan'], 'pop (planilha)', pop), (K['cat'], 'caixa registradora + brilho (R$ 14,90)', caixa), (K['cat'] + .1, '', brilho),
      (K['toca'], 'whoosh (setas)', whoosh)]
if V2:
    EV = [(K['psiu'], 'pop', pop), (K['dois'], 'pop (R$ 2 mil)', pop), (K['cinco'], 'pop (R$ 5 mil)', pop), (K['dez'], 'pop (R$ 10 mil)', pop),
          (K['nove'], 'caixa registradora (avulsas R$ 9,90)', caixa), (K['mas'], 'whoosh (avulsas saem)', whoosh), (K['kit'], 'pop (card do kit)', pop),
          (K['plan'], 'pop (planilha)', pop), (K['cat'], 'caixa registradora + brilho (R$ 14,90)', caixa), (K['cat'] + .1, '', brilho),
          (K['rap'], 'pop (rápido)', pop), (K['tra'], 'pop (tranquilo)', pop), (K['toca'], 'whoosh (setas)', whoosh)]
for at, nome, f in EV: f(at)
fo = int(.5 * SR); y[-fo:] *= np.linspace(1, 0, fo)
y = y / np.max(np.abs(y)) * .8
with wave.open(f'{R}/out/' + ('trilha-v2.wav' if V2 else 'trilha.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([y, y], 1) * 32767).astype(np.int16).tobytes())
L = [f'MARCAS · Story Kit Desafios 2027' + (' v2' if V2 else '') + f' · {D:.1f} s · 30 fps', 'Trilha original: dedilhado a 105 BPM (G Em C D), voz em 0,25 s.', '', 'FALA']
L += [f'{T(i):6.2f} s  {W[i][0]}' for i in range(len(W))]
L += ['', 'EFEITOS'] + [f'{at:6.2f} s  {nome}' for at, nome, f in EV if nome]
L += ['', f'{K["toca"]:6.2f} s  setas e espaço livre para o adesivo de link (centro x 540, y 1420; entre y 1300 e 1540)']
open(f'{R}/out/' + ('marcas-som-v2.txt' if V2 else 'marcas-som.txt'), 'w').write('\n'.join(L) + '\n'); print('ok')
