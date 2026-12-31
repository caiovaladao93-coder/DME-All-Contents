"""Banners do checkout (1600 × 900). python3 checkout/gerar.py  → checkout/banner-*.html"""
import os, random
D = os.path.dirname(os.path.abspath(__file__))
svg = open(os.path.join(D, '..', 'capa', 'mascote.svg')).read().replace('id="bb"', '').replace('id="aL"', '').replace('id="aR"', '')
CSS = r'''@font-face{font-family:'Bricolage';font-weight:800;src:url(../fonte/fonts/bricolage-grotesque-latin-800-normal.woff2)}
@font-face{font-family:'Source';font-weight:400;src:url(../fonte/fonts/source-sans-3-latin-400-normal.woff2)}
@font-face{font-family:'Source';font-weight:700;src:url(../fonte/fonts/source-sans-3-latin-700-normal.woff2)}
html,body{margin:0}
#s{position:relative;width:1600px;height:900px;overflow:hidden;background:#0E3B2C;color:#FBFAF6;font-family:Source;
 background-image:linear-gradient(rgba(251,250,246,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(251,250,246,.05) 2px,transparent 2px);background-size:60px 60px}
.a{position:absolute}
.badge{left:90px;top:70px;border:4px solid #FBFAF6;border-radius:40px;padding:6px 24px;font:800 28px Bricolage;letter-spacing:.06em}
.k{left:92px;top:150px;font:800 40px Bricolage;color:#5FD39A;letter-spacing:.03em}
h1{position:absolute;left:86px;top:198px;margin:0;font:800 124px/.95 Bricolage;letter-spacing:-.03em;white-space:nowrap}
h1 span{color:#F4C95D}
.hl{position:absolute;height:16px;background:#C8372D;border-radius:8px;transform:rotate(-1.2deg);z-index:0}
ul{position:absolute;left:92px;margin:0;padding:0;list-style:none;font:700 40px/1.2 Source}
li{display:flex;align-items:center;gap:20px;margin-bottom:16px}
li i{flex:none;width:44px;height:44px;border-radius:11px;background:#5FD39A;position:relative}
li i:after{content:'';position:absolute;left:14px;top:5px;width:11px;height:21px;border:solid #0E3B2C;border-width:0 6px 6px 0;transform:rotate(45deg)}
.tag{left:90px;bottom:64px;background:#F4C95D;color:#0E3B2C;border-radius:44px;padding:16px 36px;font:800 36px Bricolage;box-shadow:0 10px 0 #C79A2E}
.spot{left:900px;top:40px;width:820px;height:820px;border-radius:50%;background:#FBFAF6}
.ring{left:880px;top:20px;width:860px;height:860px;border-radius:50%;border:4px dashed rgba(244,201,93,.7);box-sizing:border-box}
.sheet{position:absolute;background:#fff;border-radius:12px;box-shadow:16px 24px 44px rgba(14,59,44,.35)}
.sheet img{width:100%;display:block;border-radius:12px}
.win{position:absolute;border-radius:16px;background:#fff;box-shadow:16px 24px 50px rgba(14,59,44,.4);overflow:hidden;border:4px solid #0E3B2C}
.win .bar{height:34px;background:#0E3B2C;display:flex;align-items:center;gap:9px;padding-left:16px;color:#FBFAF6;font:700 19px Source}
.win .bar i{width:12px;height:12px;border-radius:50%;background:#5FD39A;display:inline-block}
.win img{display:block;width:100%}
.selo{width:190px;height:190px;border-radius:50%;background:#C8372D;color:#FBFAF6;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:800 28px/1.05 Bricolage;transform:rotate(-12deg);box-shadow:0 10px 0 #8E2219;z-index:5;border:5px solid #FBFAF6}
.selo b{font-size:48px;display:block;letter-spacing:-.02em}
.bal{z-index:6;background:#fff;color:#0E3B2C;border:5px solid #0E3B2C;border-radius:30px;padding:16px 26px;font:800 32px/1.1 Bricolage;box-shadow:8px 8px 0 #F4C95D;white-space:nowrap}
.bal:after{content:'';position:absolute;bottom:-26px;width:34px;height:34px;background:#fff;border-right:5px solid #0E3B2C;border-bottom:5px solid #0E3B2C;transform:rotate(45deg) skew(10deg,10deg)}
.bal.r:after{right:60px}.bal.l:after{left:50px}
.masc{z-index:4;filter:drop-shadow(10px 14px 0 rgba(14,59,44,.18))}
.q{position:absolute;border-radius:9px;box-sizing:border-box}
.nota{right:40px;bottom:16px;font:400 19px Source;color:#0E3B2C;opacity:.6;z-index:7}'''
COIN = lambda x, y, s, r=0, z=3: f'<svg class="a" style="left:{x}px;top:{y}px;z-index:{z};transform:rotate({r}deg)" width="{s}" height="{s}" viewBox="0 0 60 60"><circle cx="30" cy="30" r="26" fill="#F4C95D" stroke="#0E3B2C" stroke-width="5"/><circle cx="30" cy="30" r="17" fill="none" stroke="#C79A2E" stroke-width="3"/><text x="30" y="41" text-anchor="middle" font-family="Bricolage" font-weight="800" font-size="30" fill="#0E3B2C">$</text></svg>'
STAR = lambda x, y, s, c='#F4C95D', z=3: f'<svg class="a" style="left:{x}px;top:{y}px;z-index:{z}" width="{s}" height="{s}" viewBox="0 0 40 40"><path d="M20 0 Q23 17 40 20 Q23 23 20 40 Q17 23 0 20 Q17 17 20 0Z" fill="{c}"/></svg>'
def Q(x, y, s, on, r, z=1, n=''):
    if on: return f'<div class="q" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:#5FD39A;border:4px solid #0E3B2C;transform:rotate({r}deg);z-index:{z};display:flex;align-items:center;justify-content:center;font:800 {s*.42:.0f}px Bricolage;color:#0E3B2C">{n}</div>'
    return f'<div class="q" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;border:4px solid rgba(251,250,246,.35);transform:rotate({r}deg);z-index:{z}"></div>'
SETA = '<svg class="a" style="left:640px;top:690px;z-index:6" width="300" height="150" viewBox="0 0 300 150" fill="none" stroke="#F4C95D" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 16"><path d="M10 120 Q120 150 200 80 T290 20"/></svg><svg class="a" style="left:900px;top:684px;z-index:6" width="60" height="60" viewBox="0 0 60 60" fill="none" stroke="#F4C95D" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"><path d="M10 30 L32 14 L34 42"/></svg>'
MASC = lambda x, y, h, flip=False: f'<div class="a masc" style="left:{x}px;top:{y}px;width:{h * .48:.0f}px;height:{h}px;{"transform:scaleX(-1)" if flip else ""}">{svg}</div>'
def deco(seed):
    random.seed(seed); out = ''
    for x, y, s, on, r in [(700, 60, 46, 0, 8), (780, 120, 34, 1, -10), (40, 520, 30, 0, 12), (560, 660, 38, 0, -6), (480, 730, 30, 1, 14), (1530, 760, 40, 0, -12), (840, 820, 34, 0, 6)]:
        out += Q(x, y, s, on, r)
    out += STAR(760, 30, 44) + STAR(1500, 90, 40, '#5FD39A') + STAR(830, 400, 30) + STAR(1540, 560, 34) + STAR(40, 450, 26, '#5FD39A')
    return out
def page(body): return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="s"><div class="a ring"></div><div class="a spot"></div><div class="a badge">FORA DÍVIDA</div>{body}<div class="a nota">Produto digital · imagem ilustrativa</div></div></body></html>'
ul = lambda items, top: f'<ul style="top:{top}px">' + ''.join(f'<li><i></i>{x}</li>' for x in items) + '</ul>'

def tabela(n, em, itens, total, fala, hlw):
    b = (deco(n) + f'<div class="a k">TABELA DESAFIO</div><div class="hl" style="left:84px;top:432px;width:{hlw}px"></div><h1 style="z-index:1">R$ {n} MIL<br><span>{em}</span></h1>' + ul(itens, 470)
         + '<div class="a tag">PDF A4 pronto pra imprimir</div>' + SETA
         + f'<div class="sheet" style="left:1150px;top:130px;width:390px;transform:rotate(7deg);z-index:2"><img src="../capa/t{n}.png"></div>'
         + Q(1180, 640, 64, 1, -8, 3, '✓') + COIN(1440, 650, 96, 12, 4) + COIN(1510, 600, 64, -18, 3)
         + MASC(985, 300, 560) + f'<div class="a bal r" style="left:900px;top:150px">{fala}</div>'
         + f'<div class="a selo" style="left:1360px;top:40px"><b>{total}</b>reais</div>')
    open(os.path.join(D, f'banner-tabela-{n}mil.html'), 'w').write(page(b))

tabela(2, 'EM 2 MESES', ['63 quadradinhos, de R$ 1 a R$ 63', 'Janeiro e fevereiro de 2027', 'Cerca de R$ 34 por dia'], '2.016', 'Bora começar<br>em janeiro?', 560)
tabela(5, 'EM 3 MESES', ['100 quadradinhos, de R$ 1 a R$ 100', 'Janeiro a março de 2027', 'Cerca de R$ 56 por dia'], '5.050', 'Marcou, juntou!', 560)
tabela(10, 'EM 6 MESES', ['100 quadradinhos, de R$ 2 a R$ 200', 'Janeiro a junho de 2027', 'Cerca de R$ 56 por dia'], '10.100', 'Dia apertado?<br>Marca um pequeno!', 560)

SH = lambda img, x, y, r, w, z=2: f'<div class="sheet" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z}"><img src="../capa/{img}"></div>'
kit = (deco(99) + '<div class="a k">O PACOTE COMPLETO</div><div class="hl" style="left:84px;top:432px;width:330px"></div><h1 style="z-index:1">KIT DESAFIO<br><span>2027</span></h1>'
       + ul(['4 tabelas: R$ 2, 5, 10 e 20 mil', 'Planilha que calcula tudo sozinha', 'Excel, Google Planilhas e PDF A4'], 470)
       + '<div class="a tag">Imprima, marque e acompanhe</div>' + SETA
       + SH('t2.png', 1080, 90, -14, 200) + SH('t5.png', 1170, 70, -5, 205) + SH('t10.png', 1260, 80, 5, 205) + SH('t20.png', 1345, 120, 14, 195)
       + '<div class="win" style="left:1130px;top:430px;width:420px;z-index:3"><div class="bar"><i></i><i></i><i></i>&nbsp;Planilha Inteligente</div><img src="../capa/planilha-recorte.png" style="height:260px;object-fit:cover;object-position:left top"></div>'
       + COIN(1470, 720, 90, 12, 5) + COIN(1090, 760, 60, -15, 5)
       + MASC(940, 320, 540) + '<div class="a bal r" style="left:880px;top:170px">Tudo num<br>lugar só!</div>'
       + '<div class="a selo" style="left:1395px;top:250px;width:170px;height:170px"><b style="font-size:60px">4</b>tabelas</div>')
open(os.path.join(D, 'banner-kit-desafio-2027.html'), 'w').write(page(kit))


# R$ 15 mil a dois: dois bonequinhos (o segundo com moletom verde), sem período nem valor por dia
svg2 = svg.replace('#F4C95D', '#TMP').replace('#5FD39A', '#F4C95D').replace('#TMP', '#5FD39A')
MASC2 = lambda x, y, h: f'<div class="a masc" style="left:{x}px;top:{y}px;width:{h * .48:.0f}px;height:{h}px;transform:scaleX(-1)">{svg2}</div>'
b = (deco(15) + '<div class="a k">TABELA DESAFIO</div><div class="hl" style="left:84px;top:432px;width:470px"></div><h1 style="z-index:1">R$ 15 MIL<br><span>A DOIS</span></h1>'
     + ul(['176 quadradinhos, do R$ 1 ao R$ 176', 'Uma tabela só, pra duas pessoas', 'Cada um pinta com a sua cor'], 470)
     + '<div class="a tag">PDF A4 pronto pra imprimir</div>' + SETA
     + '<div class="sheet" style="left:1160px;top:120px;width:380px;transform:rotate(7deg);z-index:2"><img src="../capa/t15.png"></div>'
     + COIN(1440, 680, 96, 12, 6) + COIN(1505, 630, 64, -18, 5)
     + MASC(930, 330, 520) + MASC2(1185, 360, 490)
     + '<div class="a bal r" style="left:880px;top:180px">A dois<br>fica leve!</div>'
     + '<div class="a selo" style="left:1360px;top:40px"><b>15.576</b>reais</div>')
open(os.path.join(D, 'banner-tabela-15mil.html'), 'w').write(page(b))
