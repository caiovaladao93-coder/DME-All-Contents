"""Trilha original a 110 BPM + efeitos nos eventos de data/eventos.json. python3 scripts/trilha.py → out/trilha.wav"""
import json, os, wave
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(f'{R}/data/eventos.json')); K = E['K']; D = E['DUR']
SR = 44100; n = int(SR * D); y = np.zeros(n); fx = np.zeros(n)
rng = np.random.default_rng(10)
def add(buf, sig, at):
    i = int(at * SR)
    if i >= n: return
    j = min(n, i + len(sig)); buf[i:j] += sig[:j - i]
def dec(d, tau, a=.003):
    tt = np.arange(int(d * SR)) / SR; return np.minimum(1, tt / a) * np.exp(-tt / tau), tt
beat = 60 / 110
pausa = (K['pintou'] - 0.45, K['pintou'] + 0.45)    # respiro antes do "Pintou todos?"
prog = [[220, 277, 330], [196, 247, 294], [175, 220, 262], [196, 247, 311]]
b = 0
while b * beat < D - 1.0:
    at = b * beat
    if pausa[0] <= at < pausa[1]: b += 1; continue
    e, tt = dec(.2, .05, .002); add(y, np.sin(2 * np.pi * np.cumsum(np.linspace(130, 48, len(tt))) / SR) * e * .6, at)
    if b % 2: e, tt = dec(.15, .04, .001); add(y, rng.normal(0, 1, len(tt)) * e * .13, at)
    e, tt = dec(.05, .012, .001); add(y, rng.normal(0, 1, len(tt)) * e * .05, at + beat / 2)
    ch = prog[(b // 4) % 4]
    for k in range(2):
        f = ch[(b * 2 + k) % 3] * 2; e, tt = dec(.25, .07); add(y, np.sin(2 * np.pi * f * tt) * (1 + .25 * np.sin(2 * np.pi * 2 * f * tt)) * e * .09, at + k * beat / 2)
    if b % 4 == 0:
        e, tt = dec(beat * 4, 1.4, .05); add(y, sum(np.sin(2 * np.pi * f / 2 * tt) for f in ch) * e * .045, at)
        e, tt = dec(beat * 3.5, .5, .01); add(y, np.sin(2 * np.pi * ch[0] / 4 * tt) * e * .22, at)
    b += 1
for at, k in E['eventos']:
    if k == 'carimbo':
        e, tt = dec(.4, .08, .001); add(fx, (np.sin(2 * np.pi * 70 * tt) + rng.normal(0, .4, len(tt))) * e * .6, max(at, 0))
    elif k == 'whoosh':
        m = int(.4 * SR); z = np.convolve(rng.normal(0, 1, m), np.ones(14) / 14, 'same'); add(fx, z * np.sin(np.linspace(0, np.pi, m)) ** 2 * .5, at - .2)
    elif k == 'risco':
        m = int(.35 * SR); z = rng.normal(0, 1, m); z = z - np.convolve(z, np.ones(6) / 6, 'same'); add(fx, z * np.linspace(1, .2, m) * .22, at)
    elif k == 'ding':
        for f, g in [(1320, .22), (1980, .12)]:
            e, tt = dec(1.0, .3); add(fx, np.sin(2 * np.pi * f * tt) * e * g, at)
    elif k == 'pop':
        e, tt = dec(.1, .03, .002); add(fx, np.sin(2 * np.pi * np.cumsum(np.linspace(450, 1000, len(tt))) / SR) * e * .35, at)
    elif k == 'pinta':
        m = int(.35 * SR); z = np.convolve(rng.normal(0, 1, m), np.ones(4) / 4, 'same'); env = np.sin(np.linspace(0, np.pi, m)) * (1 + .5 * np.sin(np.linspace(0, 40, m)))
        add(fx, z * env * .2, at)
    elif k == 'tic':
        f = 900 + rng.integers(0, 6) * 120; e, tt = dec(.06, .015, .001); add(fx, np.sin(2 * np.pi * f * tt) * e * .12, at)
    elif k == 'festa':
        for i, f in enumerate([523, 659, 784, 1047]):
            e, tt = dec(1.2, .4); add(fx, np.sin(2 * np.pi * f * tt) * e * .16, at + i * .07)
        m = int(.6 * SR); add(fx, rng.normal(0, 1, m) * np.exp(-np.arange(m) / SR / .15) * .15, at)
fade = np.ones(n); fo = int(1.2 * SR); fade[-fo:] = np.linspace(1, 0, fo)
y = y * fade / np.max(np.abs(y)) * .7; fx = fx / np.max(np.abs(fx)) * .8
for nome, s in [('trilha', y), ('efeitos', fx)]:
    w = wave.open(f'{R}/out/{nome}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((s * 32767).astype(np.int16).tobytes()); w.close()
print('ok')
