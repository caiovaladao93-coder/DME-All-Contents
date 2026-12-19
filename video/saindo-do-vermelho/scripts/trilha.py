"""Trilha ORIGINAL (numpy, sem amostras de terceiros): piano leve, pad e pulso suave a 84 BPM, baixa, para ficar
por baixo da narração. Parte 1 em Lá menor (tensão da bola de neve), parte 2 em Dó maior, abrindo no resultado.
Saídas: out/trilha_parteN.wav (-24 LUFS, nível de fundo para a voz) e out/marcas-som_parteN.txt."""
import json, subprocess, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from sons import SR, ar, conv, make_ir, pad, piano, kick, shaker

ROOT = __file__.rsplit('/scripts/', 1)[0]
BEAT = 60 / 84

def trilha(parte):
    tl = json.load(open(f'{ROOT}/data/parte{parte}.json')); DUR = tl['dur'] + .3; N = int(DUR * SR)
    SC = {s['key']: s for s in tl['scenes']}
    L = np.zeros((N, 2)); send = np.zeros((N, 2)); EV = []
    def put(sig, t0, g=1.0, pan=0.0, rev=.35):
        i = int(round(t0 * SR))
        if i >= N: return
        j = min(N, i + len(sig)); s = sig[:j - i] * g
        l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
        L[i:j, 0] += s * l * .707; L[i:j, 1] += s * r * .707
        send[i:j, 0] += s * rev * l * .707; send[i:j, 1] += s * rev * r * .707
    if parte == 1:
        PROG = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]   # Am F C G
        tenso = (SC['perigo']['t0'], SC['lei']['t1'])
        EV.append((0.0, 'piano e pad em Lá menor (gancho)'))
        EV.append((round(tenso[0], 2), 'pulso grave e chimbal suave: a dívida crescendo'))
        EV.append((round(SC['parte2']['t0'], 2), 'textura fica só no piano: gancho para a parte 2'))
    else:
        PROG = [(48, 52, 55), (55, 59, 62), (57, 60, 64), (53, 57, 60)]   # C G Am F
        tenso = (SC['raiox']['t0'], SC['estrategia']['t1'])
        EV.append((0.0, 'nota única de piano (no escuro)'))
        EV.append((round(SC['raiox']['t0'], 2), 'piano e pad em Dó maior, pulso leve'))
        EV.append((round(SC['resultado']['t0'], 2), 'abertura: melodia no agudo (a dívida parou de crescer)'))
    t, k = 0.0, 0
    while t < DUR - 1:
        ch = PROG[k % 4]
        intro = parte == 2 and t < SC['raiox']['t0'] - .1
        if intro:
            put(piano(72, 3.0), t + .2, .25, .1); t += 4 * BEAT; k += 1; continue
        for b in range(4):   # acordes arpejados de leve
            put(piano(ch[b % 3] + 12, 1.8), t + b * BEAT, .16 if b else .2, (-.2, .1, -.05, .2)[b])
        put(pad(ch, 4 * BEAT + .6, bright=.15), t, .1)
        if tenso[0] <= t < tenso[1]:
            for b in range(4):
                put(kick(), t + b * BEAT, .1, 0, 0); put(shaker(), t + b * BEAT + BEAT / 2, .05, .3, .1)
        if parte == 2 and t >= SC['resultado']['t0'] - .1:
            for b, m in ((0, ch[2] + 24), (1.5, ch[1] + 24), (2, ch[0] + 24)): put(piano(m, 2.2), t + b * BEAT, .12, .25, .6)
        if parte == 1 and t >= SC['parte2']['t0'] - .1:
            pass
        t += 4 * BEAT; k += 1
    ir = [make_ir(2.4, 41 + c) for c in (0, 1)]
    mus = L + .55 * np.stack([conv(send[:, c], ir[c]) for c in (0, 1)], 1)
    tt = ar(N); mus *= (np.clip(tt / .3, 0, 1) * np.clip((DUR - .2 - tt) / 1.5, 0, 1))[:, None]
    mus /= np.max(np.abs(mus)) / .5
    raw = f'{ROOT}/out/seg/trilha{parte}-bruta.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', raw],
                   input=np.ascontiguousarray(mus).tobytes(), check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', 'loudnorm=I=-24:TP=-3:LRA=11,aresample=48000',
                    '-c:a', 'pcm_s24le', f'{ROOT}/out/trilha_parte{parte}.wav'], check=True)
    with open(f'{ROOT}/out/marcas-som_parte{parte}.txt', 'w') as f:
        f.write(f'MARCAS · Saindo do Vermelho · Parte {parte} · {tl["dur"]:.2f} s · 30 fps\n')
        f.write('Trilha original a 84 BPM, já em nível de fundo (-24 LUFS) para a voz entrar por cima sem precisar de ducking.\n\n')
        f.write('CENAS E FALAS (tempos de entrada de cada trecho da narração)\n')
        for i, s in enumerate(tl['scenes'], 1):
            f.write(f'\nCena {i} · {s["key"]} · {s["t0"]:.2f}–{s["t1"]:.2f} s\n')
            for p in s['phrases']: f.write(f'  {p["t0"]:6.2f}–{p["t1"]:6.2f}  {p["text"]}\n')
        f.write('\nTRILHA\n' + ''.join(f'{a:6.2f}  {n}\n' for a, n in EV))
    print('trilha', parte)

if __name__ == '__main__':
    for p in (sys.argv[1:] or ['1', '2']): trilha(int(p))
