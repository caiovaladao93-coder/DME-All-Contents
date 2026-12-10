"""Tour pelo quarto · câmera virtual sobre os renders originais da Flávia Valadão (sem alterar o conteúdo das imagens).

Cada plano é uma câmera de verdade girando sobre a imagem: o giro (yaw/pitch) de uma câmera pinhole é exatamente uma
homografia H = K_src · R · K_out⁻¹, então os "olhares" para os lados têm a perspectiva correta. O "andar para frente"
é uma aproximação (aproximação da distância focal em direção ao ponto de fuga). Os giros rápidos têm desfoque de
movimento real (subquadros) e as passagens entre pontos de vista são dissoluções em movimento.

Saída: out/tour-mudo.mp4 (1080×1920, 30 fps) e out/marcas-cenas.json (tempos para a trilha).
Uso: python3 scripts/camera.py [t1,t2,...]   (com tempos, grava só quadros de teste em out/testes/)
"""
import json, math, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = __file__.rsplit('/scripts/', 1)[0]
W, H, FPS = 1080, 1920, 30
DUR = 32.0
MARFIM = np.array([238, 245, 249], np.float32)  # BGR de #F9F5EE

def load(name, dfov):
    im = cv2.imread(f'{ROOT}/assets/original/{name}', cv2.IMREAD_COLOR).astype(np.float32)
    h, w = im.shape[:2]
    f = 0.5 * math.hypot(w, h) / math.tan(math.radians(dfov) / 2)   # distância focal estimada do render
    return dict(im=im, w=w, h=h, f=f)

IMG = {
    'A': load('01-closet.jpg', 78),           # entrada: vista de frente do closet
    'B': load('02-virando-direita.jpg', 80),  # virando à direita: corredor até a cama
    'C': load('03-frente-cama.jpg', 84),      # andando para frente: o quarto de frente
    'D': load('04-cama-muxarabi.jpg', 86),    # outro ângulo: cama, muxarabi e estudo
    'E': load('05-lado-muxarabi.jpg', 86),    # do lado do muxarabi: cama, armários e TV
}

def rot(yaw, pitch):
    a, b = math.radians(yaw), math.radians(pitch)
    Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    return Ry @ Rx

def homog(S, yaw, pitch, fo):
    Ks = np.array([[S['f'], 0, S['w'] / 2], [0, S['f'], S['h'] / 2], [0, 0, 1]])
    Ko_inv = np.linalg.inv(np.array([[fo, 0, W / 2], [0, fo, H / 2], [0, 0, 1]]))
    return Ks @ rot(yaw, pitch) @ Ko_inv

CORN = np.array([[0, 0, 1], [W, 0, 1], [0, H, 1], [W, H, 1], [W / 2, 0, 1], [W / 2, H, 1], [0, H / 2, 1], [W, H / 2, 1]], float).T
def covers(S, yaw, pitch, fo, m=1.5):
    p = homog(S, yaw, pitch, fo) @ CORN
    if np.any(p[2] <= 0): return False
    x, y = p[0] / p[2], p[1] / p[2]
    return x.min() >= m and y.min() >= m and x.max() <= S['w'] - m and y.max() <= S['h'] - m

_cache = {}
def f_cover(S, yaw, pitch):
    """menor distância focal de saída que mantém o quadro inteiro dentro do render (sem bordas vazias)"""
    k = (id(S), round(yaw, 3), round(pitch, 3))
    if k in _cache: return _cache[k]
    lo, hi = 100.0, 40000.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if covers(S, yaw, pitch, mid): hi = mid
        else: lo = mid
    _cache[k] = hi; return hi

def view(key, yaw, pitch, zoom):
    S = IMG[key]
    fo = max(f_cover(S, 0, 0) * zoom, f_cover(S, yaw, pitch))
    return cv2.warpPerspective(S['im'], homog(S, yaw, pitch, fo), (W, H), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP,
                               borderMode=cv2.BORDER_REFLECT)

# ---------- curvas ----------
def cl(x): return min(1.0, max(0.0, x))
def ease(x): x = cl(x); return x * x * (3 - 2 * x)
def ease5(x): x = cl(x); return x * x * x * (x * (6 * x - 15) + 10)
def ein(x): x = cl(x); return x ** 3
def eout(x): x = cl(x); return 1 - (1 - x) ** 3
def seg(t, t0, t1): return (t - t0) / (t1 - t0)
def lerp(a, b, u): return a + (b - a) * u

# ---------- roteiro de câmera ----------
# cada plano: função t -> (yaw, pitch, zoom) e a faixa de tempo em que aparece
T_WHIP1 = 6.30      # corte no meio do giro para a direita (closet → corredor)
T_X1 = (11.9, 12.9) # dissolução andando para frente (corredor → quarto de frente)
T_X2 = (18.9, 19.9) # dissolução (quarto de frente → outro ângulo)
T_WHIP2 = 25.55     # giro para a direita (outro ângulo → lado do muxarabi)
T_END = (30.9, 32.0)

def camA(t):   # entra no closet e caminha até o espelho; no fim gira para a direita
    walk = ease5(seg(t, 0.0, 5.7))
    yaw = lerp(-1.5, 0.0, walk) + 9.0 * ein(seg(t, 5.55, T_WHIP1))
    return yaw, lerp(1.2, 0.4, walk), lerp(1.0, 1.32, walk)

def camB(t):   # termina o giro, encara o corredor e anda até a porta do quarto
    settle = eout(seg(t, T_WHIP1, 7.15))
    yaw = lerp(-11.0, 0.0, settle) + 4.2 * ease(seg(t, 7.3, 12.9))
    pitch = 1.0 * ease(seg(t, 7.3, 12.9))
    return yaw, pitch, lerp(1.0, 1.62, ease(seg(t, 7.2, 12.9)) * 0.92 + 0.08 * seg(t, 7.2, 12.9))

def camC(t):   # chega no quarto de frente, se aproxima da cama e olha para a esquerda (estudo e prateleiras)
    push = ease(seg(t, 11.9, 15.6))
    look = ease5(seg(t, 15.4, 19.9))
    yaw = lerp(3.0, 4.5, push) + lerp(0, -18.5, look)
    pitch = lerp(-1.0, 1.5, push) + lerp(0, -1.0, look)
    return yaw, pitch, lerp(1.0, 1.12, push) + 0.06 * look

def camD(t):   # do estudo, atravessa o muxarabi, a cama, até a arandela e o criado-mudo
    pan = ease5(seg(t, 18.9, 25.2))
    yaw = lerp(-17.5, 17.0, pan) + 6.0 * ein(seg(t, 24.95, T_WHIP2))
    return yaw, lerp(-1.0, 1.0, pan), 1.0 + 0.04 * math.sin(math.pi * pan)

def camE(t):   # do lado do muxarabi: cama, corredor dos armários e TV; recua no fim
    settle = eout(seg(t, T_WHIP2, 26.35))
    pan = ease5(seg(t, 26.1, 31.2))
    yaw = lerp(-26.0, -17.5, settle) + lerp(0, 35.0, pan)
    return yaw, lerp(0.5, 1.2, pan), lerp(1.08, 1.0, ease(seg(t, 28.5, 32.0)))

SHOTS = [('A', camA, -1, T_WHIP1), ('B', camB, T_WHIP1, T_X1[1]), ('C', camC, T_X1[0], T_X2[1]),
         ('D', camD, T_X2[0], T_WHIP2), ('E', camE, T_WHIP2, 99)]

def whip_amount(t):  # 0..1, máximo no corte dos giros rápidos
    out = 0.0
    for tc, a, b in ((T_WHIP1, .55, .75), (T_WHIP2, .55, .75)):
        if tc - a <= t <= tc: out = max(out, ein(seg(t, tc - a, tc)))
        elif tc < t <= tc + b: out = max(out, 1 - eout(seg(t, tc, tc + b)))
    return out

def shot_frame(key, cam, t):
    """quadro de um plano com desfoque de movimento (subquadros ao longo do obturador de 180°)"""
    sh = 0.5 / FPS
    y0, p0, z0 = cam(t - sh / 2); y1, p1, z1 = cam(t + sh / 2)
    S = IMG[key]; fo = f_cover(S, 0, 0)
    speed = math.hypot(math.radians(y1 - y0) * fo, math.radians(p1 - p0) * fo) + abs(z1 - z0) * 600
    n = int(min(24, max(1, speed / 2.5)))
    if n == 1: return view(key, *cam(t))
    acc = np.zeros((H, W, 3), np.float32)
    for i in range(n):
        acc += view(key, *cam(t - sh / 2 + sh * (i + .5) / n))
    return acc / n

def directional_blur(img, amount):
    if amount < .02: return img
    L = int(2 + 90 * amount)
    k = np.zeros((1, L), np.float32); k[0, :] = 1 / L
    return cv2.filter2D(img, -1, k, borderType=cv2.BORDER_REFLECT)

# ---------- legendas ----------
def font(name, size): return ImageFont.truetype(f'{ROOT}/fonts/{name}', size)
F_TIT = font('cormorant-latin-500-normal.woff2', 76)
F_KICK = font('manrope-latin-500-normal.woff2', 25)

def label_img(kicker, title):
    img = Image.new('RGBA', (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    x, y = 90, 40
    d.line([(x, y + 14), (x + 46, y + 14)], fill=(196, 160, 122, 255), width=2)
    kx = x + 64
    for ch in kicker:   # espaçamento entre letras
        d.text((kx, y), ch, font=F_KICK, fill=(240, 228, 210, 255)); kx += d.textlength(ch, font=F_KICK) + 5
    yy = y + 52
    for line in title.split('\n'):
        d.text((x - 3, yy), line, font=F_TIT, fill=(249, 245, 238, 255)); yy += 84
    a = np.asarray(img).astype(np.float32) / 255
    return a[..., [2, 1, 0]], a[..., 3:4]

LABELS = [   # (início, fim, chamada, título) — só o que se vê no render
    (0.9, 4.9, 'PROJETO FLÁVIA VALADÃO', 'Entre e sinta\no espaço'),
    (7.9, 11.3, 'CLOSET', 'Marcenaria\nsob medida'),
    (13.2, 17.6, 'SUÍTE', 'Painel em madeira\ne luz indireta'),
    (20.6, 24.6, 'DETALHE', 'Muxarabi que\ndivide sem fechar'),
    (27.4, 30.6, 'ESTUDO E DESCANSO', 'Cada canto\ncom uma função'),
]
LIMG = [(a, b, *label_img(k, tt)) for a, b, k, tt in LABELS]
GRAD = np.clip((np.arange(H) - 1120) / 560, 0, 1).astype(np.float32)[:, None, None] ** 1.3 * .5

def overlay(frame, t):
    for a, b, rgb, al in LIMG:
        u = min(ease(seg(t, a, a + .7)), 1 - ease(seg(t, b - .6, b)))
        if u <= 0: continue
        frame = frame * (1 - GRAD * u) + np.array([22, 30, 42], np.float32) * GRAD * u
        dy = int(26 * (1 - u)); y0 = 1270 + dy
        reg = frame[y0:y0 + rgb.shape[0]]
        A = al[:reg.shape[0]] * u
        frame[y0:y0 + rgb.shape[0]] = reg * (1 - A) + rgb[:reg.shape[0]] * 255 * A
    return frame

def render(t):
    layers = []
    for key, cam, t0, t1 in SHOTS:
        if t0 <= t < t1: layers.append((key, cam, t0, t1))
    frame = None
    if len(layers) == 1:
        key, cam, _, _ = layers[0]; frame = shot_frame(key, cam, t)
    else:   # dissolução em movimento entre dois pontos de vista
        (k1, c1, _, e1), (k2, c2, s2, _) = layers[0], layers[1]
        u = ease(seg(t, s2, e1))
        frame = shot_frame(k1, c1, t) * (1 - u) + shot_frame(k2, c2, t) * u
    frame = directional_blur(frame, whip_amount(t))
    frame = overlay(frame, t)
    fin = max(1 - ease(seg(t, 0, .9)), ease(seg(t, *T_END)))   # entra e sai pelo marfim (casa com a finalização)
    if fin > 0: frame = frame * (1 - fin) + MARFIM * fin
    return np.clip(frame, 0, 255).astype(np.uint8)

def main():
    if len(sys.argv) > 1:
        import os; os.makedirs(f'{ROOT}/out/testes', exist_ok=True)
        for s in sys.argv[1].split(','):
            cv2.imwrite(f'{ROOT}/out/testes/t{float(s):05.2f}.jpg', render(float(s)), [cv2.IMWRITE_JPEG_QUALITY, 88])
        return
    n = int(round(DUR * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                          f'{ROOT}/out/tour-mudo.mp4'], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(render(i / FPS).tobytes())
        if i % 60 == 0: print(f'{i}/{n}', flush=True)
    p.stdin.close(); p.wait()
    json.dump({'dur': DUR, 'whips': [T_WHIP1, T_WHIP2], 'dissolves': [T_X1, T_X2], 'end': T_END,
               'labels': [(a, b, k) for a, b, k, _ in LABELS]}, open(f'{ROOT}/out/marcas-cenas.json', 'w'), indent=1)
    print('ok')

if __name__ == '__main__': main()
