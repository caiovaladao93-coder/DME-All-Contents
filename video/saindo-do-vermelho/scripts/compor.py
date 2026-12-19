"""Composição final: vídeos de fundo (Pexels) cortados por cena, cobertos pela camada verde #0E3B2C e com zoom lento
100% → 108%, a camada de texto e gráficos (out/camada_parteN.mov, transparente) por cima, e a trilha.

Uso: python3 scripts/compor.py 1|2 [teste t1,t2,...]
Saídas: out/video1_parte1.mp4 / out/video2_parte2.mp4 e a versão sem vídeo de fundo (*_fundo-liso.mp4).
"""
import json, os, subprocess, sys
ROOT = __file__.rsplit('/scripts/', 1)[0]
PX = f'{ROOT}/assets/pexels'
VERDE = '0x0E3B2C'
W, H, FPS = 1080, 1920, 30

# por cena: lista de trechos (id do vídeo, início no vídeo, duração relativa ou None = até o fim da cena, velocidade)
FUNDOS = {
    1: {'gancho': [('7918627', 0.6)], 'problema': [('7669652', 0.8)], 'perigo': [('6964001', 0.3)],
        'bola': [('7918624', 0.5)], 'lei': [], 'parte2': [('7279738', 3.0)]},
    2: {'gancho': [('7279738', 12.0, 'ate_no'), ('6634585', 3.15)], 'raiox': [('3832194', 1.0)],
        'descoberta': [('6956640', 0.0, None, 0.78)], 'estrategia': [('8970369', 0.5)],
        'resultado': [('8795160', 4.0)], 'cta': []},
}
OPAC = {'gancho': .58, 'parte2': .6, 'cta': 1}   # demais cenas: 0.64 (faixa pedida: 55–70%)

def run(args): subprocess.run(args, check=True)

def segmento(src, ss, dur, speed, out, opac):
    if src is None:
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'color=c={VERDE}:s={W}x{H}:r={FPS}:d={dur:.3f}',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out]); return
    D = dur
    vf = (f"setpts=(PTS-STARTPTS)/{speed},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
          f"scale=w='2*trunc({W}*(1+0.08*t/{D:.3f})/2)':h='2*trunc({H}*(1+0.08*t/{D:.3f})/2)':eval=frame:flags=bicubic,"
          f"crop={W}:{H}:(iw-{W})/2:(ih-{H})/2,setsar=1,"
          f"drawbox=x=0:y=0:w=iw:h=ih:color={VERDE}@{opac}:t=fill,trim=duration={dur:.3f}")
    run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{ss:.3f}', '-i', f'{PX}/{src}.mp4', '-an', '-vf', vf, '-r', str(FPS),
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out])

def fundo(parte, liso=False):
    tl = json.load(open(f'{ROOT}/data/parte{parte}.json'))
    os.makedirs(f'{ROOT}/out/seg', exist_ok=True); lista = []
    for sc in tl['scenes']:
        k = sc['key']; dur = sc['t1'] - sc['t0']; tr = [] if liso else FUNDOS[parte][k]
        op = OPAC.get(k, .64)
        if not tr:
            tr = [(None, 0)]
        # cortes dentro da cena (parte 2, gancho: celular no escuro até "no", depois o abajur acendendo)
        cuts = [0.0]
        for item in tr[:-1]:
            if len(item) > 2 and item[2] == 'ate_no':
                w = next(x for x in sc['words'] if x['w'] == 'no'); cuts.append(w['t0'] - sc['t0'])
        cuts.append(dur)
        for i, item in enumerate(tr):
            src, ss = item[0], item[1]; speed = item[3] if len(item) > 3 else 1.0
            out = f'{ROOT}/out/seg/p{parte}{"L" if liso else ""}_{k}_{i}.mp4'
            segmento(src, ss, cuts[i + 1] - cuts[i], speed, out, op)
            lista.append(out)
    txt = f'{ROOT}/out/seg/lista{parte}{"L" if liso else ""}.txt'
    open(txt, 'w').write(''.join(f"file '{p}'\n" for p in lista))
    bg = f'{ROOT}/out/seg/fundo{parte}{"L" if liso else ""}.mp4'
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', txt, '-c', 'copy', bg])
    return bg, tl['dur']

def final(parte, liso=False):
    bg, dur = fundo(parte, liso)
    nome = {1: 'video1_parte1', 2: 'video2_parte2'}[parte] + ('_fundo-liso' if liso else '')
    run(['ffmpeg', '-y', '-v', 'error', '-i', bg, '-i', f'{ROOT}/out/camada_parte{parte}.mov', '-i', f'{ROOT}/out/trilha_parte{parte}.wav',
         '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a',
         '-t', f'{dur:.3f}', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
         '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{ROOT}/out/{nome}.mp4'])
    print('ok', nome)

def teste(parte, tempos):
    bg = f'{ROOT}/out/seg/fundo{parte}.mp4'
    if not os.path.exists(bg): bg, _ = fundo(parte)
    from PIL import Image
    for t in tempos:
        f = f'{ROOT}/out/testes/bg.png'
        run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t}', '-i', bg, '-frames:v', '1', f])
        a = Image.open(f).convert('RGBA'); b = Image.open(f'{ROOT}/out/testes/p{parte}/t{t}.png').convert('RGBA')
        Image.alpha_composite(a, b).convert('RGB').save(f'{ROOT}/out/testes/p{parte}_c{t}.jpg', quality=88)

if __name__ == '__main__':
    p = int(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2] == 'teste': teste(p, sys.argv[3].split(','))
    else: final(p); final(p, liso=True)
