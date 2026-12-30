"""Trilha ORIGINAL (numpy, sem amostras de terceiros) do desafio R$ 50 mil: piano alegre em Dó maior a 96 BPM,
pad e pulso leve, mais efeitos nos eventos da animação (data/eventos.json: números, marcações, onda, total, CTA).
Saídas: out/trilha.wav (-22 LUFS, fundo para a voz) e out/marcas-som.txt."""
import json, subprocess, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from sons import SR, ar, conv, make_ir, pad, piano, kick, shaker, blip, click, bell, whoosh

ROOT = __file__.rsplit('/scripts/', 1)[0]
BEAT = 60 / 96

def main():
    tl = json.load(open(f'{ROOT}/data/tl.json')); DUR = tl['dur'] + .3; N = int(DUR * SR)
    SC = {s['key']: s for s in tl['scenes']}
    eventos = json.load(open(f'{ROOT}/data/eventos.json'))
    L = np.zeros((N, 2)); send = np.zeros((N, 2)); EV = []
    def put(sig, t0, g=1.0, pan=0.0, rev=.3):
        i = int(round(t0 * SR))
        if i >= N or i < 0: return
        j = min(N, i + len(sig)); s = sig[:j - i] * g
        l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
        L[i:j, 0] += s * l * .707; L[i:j, 1] += s * r * .707
        send[i:j, 0] += s * rev * l * .707; send[i:j, 1] += s * rev * r * .707
    PROG = [(48, 52, 55), (55, 59, 62), (57, 60, 64), (53, 57, 60)]   # C G Am F
    pulso = (SC['tabela']['t0'], SC['outras']['t1'])
    EV += [(0.0, 'piano e pad em Dó maior, 96 BPM'), (round(pulso[0], 2), 'entra o pulso leve (kick e shaker)'),
           (round(SC['soma']['t0'], 2), 'melodia no agudo: a tabela se enche'), (round(SC['cta']['t0'], 2), 'textura só de piano e pad no CTA')]
    t, k = 0.0, 0
    while t < DUR - 1:
        ch = PROG[k % 4]
        for b in range(4):
            put(piano(ch[b % 3] + 12, 1.6), t + b * BEAT, .17 if b else .21, (-.2, .1, -.05, .2)[b])
            put(piano(ch[0] - 12, 1.2), t + b * BEAT, .07 if b % 2 else .1, 0, .1)
        put(pad(ch, 4 * BEAT + .5, bright=.25), t, .09)
        if pulso[0] <= t < pulso[1]:
            for b in range(4):
                put(kick(), t + b * BEAT, .11, 0, 0); put(shaker(), t + b * BEAT + BEAT / 2, .06, .3, .1)
        if SC['soma']['t0'] - .1 <= t < SC['cta']['t0']:
            for b, m in ((0, ch[2] + 24), (1, ch[1] + 24), (2.5, ch[0] + 24)): put(piano(m, 2.0), t + b * BEAT, .11, .25, .5)
        t += 4 * BEAT; k += 1
    # efeitos
    nomes = {'tic': 'clique dos números', 'marca': 'marca-texto marcando', 'onda': 'notas subindo (onda verde)',
             'total': 'sino: R$ 10.100', 'folha': 'folha entra (whoosh)', 'pop': 'pop', 'carimbo': 'carimbo SALVA ESSE VÍDEO'}
    onda = 0; vistos = set()
    for te, kk in eventos:
        if kk == 'tic': put(click(), te, .18, .2, .05)
        elif kk == 'marca': put(blip(88), te, .22, -.1, .3)
        elif kk == 'onda': put(blip(72 + [0, 2, 4, 5, 7, 9, 11, 12, 14, 16][onda % 10]), te, .14, (onda % 3 - 1) * .3, .3); onda += 1
        elif kk == 'total': put(bell(84, 2.5), te, .3, 0, .6); put(bell(91, 2.5), te + .08, .18, .2, .6)
        elif kk == 'folha': put(whoosh(.5, True), te - .15, .2, 0, .2)
        elif kk == 'pop': put(blip(79), te, .2, 0, .2)
        elif kk == 'carimbo': put(kick(), te, .3, 0, .1); put(click(), te, .3, 0, .1)
        if kk not in vistos or kk in ('marca', 'total', 'carimbo', 'folha'): EV.append((round(te, 2), nomes[kk])); vistos.add(kk)
    ir = [make_ir(2.0, 51 + c) for c in (0, 1)]
    mus = L + .5 * np.stack([conv(send[:, c], ir[c]) for c in (0, 1)], 1)
    tt = ar(N); mus *= (np.clip(tt / .2, 0, 1) * np.clip((DUR - .2 - tt) / 1.5, 0, 1))[:, None]
    mus /= np.max(np.abs(mus)) / .5
    raw = f'{ROOT}/out/trilha-bruta.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', raw],
                   input=np.ascontiguousarray(mus).tobytes(), check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', 'loudnorm=I=-22:TP=-3:LRA=11,aresample=48000',
                    '-c:a', 'pcm_s24le', f'{ROOT}/out/trilha.wav'], check=True)
    with open(f'{ROOT}/out/marcas-som.txt', 'w') as f:
        f.write(f'MARCAS · Desafio R$ 10 mil em 6 meses · {tl["dur"]:.2f} s · 30 fps\n')
        f.write('Trilha original a 96 BPM, em nível de fundo (-22 LUFS) para a voz entrar por cima.\n\n')
        f.write('CENAS E FALAS (entrada de cada trecho da narração)\n')
        for i, s in enumerate(tl['scenes'], 1):
            f.write(f'\nCena {i} · {s["key"]} · {s["t0"]:.2f}–{s["t1"]:.2f} s\n')
            for p in s['phrases']: f.write(f'  {p["t0"]:6.2f}–{p["t1"]:6.2f}  {p["text"]}\n')
        f.write('\nTRILHA E EFEITOS\n' + ''.join(f'{a:6.2f}  {n}\n' for a, n in sorted(EV)))

if __name__ == '__main__':
    main()
