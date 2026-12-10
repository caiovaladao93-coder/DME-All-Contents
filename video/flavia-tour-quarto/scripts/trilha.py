"""Trilha ORIGINAL (numpy, sem amostras de terceiros) do tour pelo quarto: piano calmo a 80 BPM em Ré maior,
pad suave e textura de ambiente. Dois sopros discretos nos giros de câmera e um acento ao chegar no quarto.
Depois junta com a finalização (logo + CTA) e normaliza.
Saídas: out/trilha-tour.wav, out/Flavia-Tour-Quarto.mp4 (32 s), out/Flavia-Tour-Quarto-completo.mp4 (40,6 s),
out/marcas-som.txt."""
import json, subprocess, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from sons import SR, ar, bell, conv, fftfilt, band, make_ir, pad, piano, rng, whoosh

ROOT = __file__.rsplit('/scripts/', 1)[0]
M = json.load(open(f'{ROOT}/out/marcas-cenas.json'))
DUR = M['dur']; N = int(DUR * SR); BEAT = 60 / 80
FIN = f'{ROOT}/../flavia-whatsapp-reels/out/Flavia-Finalizacao.mp4'
L = np.zeros((N, 2)); send = np.zeros((N, 2)); EV = []
def put(sig, t0, g=1.0, pan=0.0, rev=.4):
    i = int(round(t0 * SR))
    if i >= N: return
    j = min(N, i + len(sig)); s = sig[:j - i] * g
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    L[i:j, 0] += s * l * .707; L[i:j, 1] += s * r * .707
    send[i:j, 0] += s * rev * l * .707; send[i:j, 1] += s * rev * r * .707
def ev(nome, t0): EV.append((round(t0, 2), nome))

tt = ar(N)
tex = fftfilt(rng.standard_normal(N), band(250, 3000)); tex /= np.max(np.abs(tex))
L += (tex * .012)[:, None]; ev('textura de ambiente (o tempo todo)', 0.0)

# abertura: uma nota e o pad, como quem abre a porta
put(piano(74, 4.5), 0.25, .45, .1); put(piano(62, 4.5), 0.25, .2, -.1); ev('nota de piano: entrada no closet', 0.25)
put(pad((50, 57, 62), 6.5, bright=.1), 0.4, .15)

PROG = [(50, 57, 62, 66), (47, 54, 59, 62), (43, 50, 55, 59), (45, 52, 57, 64)]   # Ré · Si m · Sol · Lá
def chord(ch, t0, g, spread=.08, dur=3.4):
    for k, m in enumerate(ch): put(piano(m + 12, dur), t0 + k * spread, g * (1 if k else .8), (-.25, -.08, .08, .25)[k])
MEL = [(0, 78), (1.5, 76), (2, 74), (3, 73)]   # motivo simples que volta a cada dois compassos
t, k = 3.0, 0
while t < DUR - 2.5:
    ch = PROG[k % 4]; big = t >= 12.0
    chord(ch, t, .2 + .05 * big)
    put(pad(ch, 4 * BEAT + .7, bright=.15 + .2 * big), t, .11 + .05 * big)
    if big:   # dentro do quarto: pulsação grave leve e o motivo no agudo
        for b in range(0, 4, 2): put(piano(ch[0] - 12, 1.6), t + b * BEAT, .09, 0, .25)
        if k % 2 == 0:
            for b, m in MEL: put(piano(m + (ch[0] - 50 if ch[0] != 50 else 0) * 0, 2.4), t + b * BEAT, .11, .2, .6)
    t += 4 * BEAT; k += 1
ev('acordes de piano (Ré · Si m · Sol · Lá)', 3.0); ev('pulsação e motivo no agudo (dentro do quarto)', 12.0)

for tw in M['whips']:
    put(whoosh(.9, True), tw - .6, .05, .3, .3); ev('sopro suave: giro de câmera para a direita', tw - .6)
x0, x1 = M['dissolves'][0]
put(bell(86, 2.6), (x0 + x1) / 2, .06, .15, .7); ev('acento delicado: chegada ao quarto', (x0 + x1) / 2)

ir = [make_ir(2.8, 31 + c) for c in (0, 1)]
music = L + .65 * np.stack([conv(send[:, c], ir[c]) for c in (0, 1)], 1)
music *= (np.clip(tt / .05, 0, 1) * np.clip((DUR - .15 - tt) / 1.6, 0, 1))[:, None]
music /= np.max(np.abs(music)) / .5

def wav(x, path, ch):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-ar', '48000',
                    '-c:a', 'pcm_s24le', path], input=np.ascontiguousarray(x).tobytes(), check=True)
wav(music, f'{ROOT}/out/trilha-tour.wav', 2)

O = f'{ROOT}/out'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{O}/tour-mudo.mp4', '-i', f'{O}/trilha-tour.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '-movflags', '+faststart', f'{O}/Flavia-Tour-Quarto.mp4'], check=True)
# versão completa: tour + finalização (logo e "Clique no link da bio!")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{O}/Flavia-Tour-Quarto.mp4', '-i', FIN, '-filter_complex',
                '[0:v]setsar=1,fps=30[v0];[1:v]setsar=1,fps=30[v1];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];'
                '[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a0c];'
                '[a0c]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]',
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{O}/Flavia-Tour-Quarto-completo.mp4'], check=True)

with open(f'{O}/marcas-som.txt', 'w') as f:
    f.write(f'MARCAS · Flávia Valadão Interiores · tour pelo quarto · {DUR:.1f} s (+ 8,5 s de finalização) · 30 fps · trilha original 80 BPM\n\n')
    f.write('CENAS\n 0,0–6,3   closet de frente, caminhando até o espelho\n 6,3       giro rápido para a direita\n'
            ' 6,3–12,9  corredor entre os armários, andando até o quarto\n11,9–12,9  dissolução andando para frente\n'
            '12,4–19,9  o quarto de frente; aproxima da cama e olha para o estudo\n18,9–19,9  dissolução para o outro ângulo\n'
            '19,4–25,6  do estudo ao muxarabi, à cama e à arandela\n25,6       giro rápido para a direita\n'
            '25,6–32,0  do lado do muxarabi: cama, armários; recua e some no marfim\n32,0–40,5  finalização (logo + "Quer adaptar seu espaço? Clique no link da bio!")\n')
    f.write('\nLEGENDAS\n' + ''.join(f'{a:5.1f}–{b:5.1f}  {k}\n' for a, b, k in M['labels']))
    f.write('\nTRILHA E EFEITOS\n' + ''.join(f'{t0:6.2f}  {n}\n' for t0, n in sorted(EV)))
print('trilha ok')
