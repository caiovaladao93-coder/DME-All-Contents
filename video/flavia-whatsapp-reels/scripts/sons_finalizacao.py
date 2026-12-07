"""Sons ORIGINAIS (numpy) da finalização: traço de lápis enquanto a casa é desenhada, "tic" da chaminé, um acorde suave
de piano quando a marca se completa e um "pop" leve quando o botão aparece. Saída: out/sons-finalizacao.wav."""
import os, subprocess
import numpy as np
SR, DUR = 48000, 8.5; N = int(SR * DUR); mix = np.zeros(N); R = np.random.default_rng(3)
def filt(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
def por(s, t, g): i = int(t * SR); mix[i:i + len(s)] += s[:N - i] * g
n = int(1.45 * SR); t = np.arange(n) / SR                         # lápis: ruído granulado que acompanha o traço
lapis = filt(R.standard_normal(n), 1800, 6500) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 3.1 * t))) * np.minimum(1, t / .08) * np.minimum(1, (1.45 - t) / .15)
por(lapis, 0.8, .10)
n = int(.6 * SR); t = np.arange(n) / SR; por(filt(R.standard_normal(n), 1500, 5000) * np.minimum(1, t / .05) * np.exp(-t / .3), 1.75, .05)   # croqui
n = int(.08 * SR); t = np.arange(n) / SR; por(np.sin(2 * np.pi * 1600 * t) * np.exp(-t / .012), 2.12, .25)                                   # chaminé
def nota(m, d=3.2):
    n = int(d * SR); t = np.arange(n) / SR; f = 440 * 2 ** ((m - 69) / 12)
    return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.1 + k * .9)) for k, a in [(1, 1), (2, .35), (3, .12)]) * np.minimum(1, t / .005)
for k, m in enumerate([62, 66, 69, 74]): por(nota(m), 5.25 + k * .09, .22)                                                                  # marca completa: Ré maior
n = int(.2 * SR); t = np.arange(n) / SR; por(np.sin(2 * np.pi * np.cumsum(500 * np.exp(-t / .04) + 420) / SR) * np.exp(-t / .05), 6.2, .3)  # botão
mix[-int(.8 * SR):] *= np.linspace(1, 0, int(.8 * SR))
mix = mix / np.abs(mix).max() * .7
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', f'{raiz}/out/sons-finalizacao.wav'],
               input=np.stack([mix, mix], 1).tobytes(), check=True)
print('ok')
