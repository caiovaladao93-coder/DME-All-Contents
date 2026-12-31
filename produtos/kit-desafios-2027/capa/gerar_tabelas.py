"""Capas quadradas das tabelas avulsas. python3 capa/gerar_tabelas.py → capa/capa-tabela-*.html"""
import os
D = os.path.dirname(os.path.abspath(__file__))
svg = open(os.path.join(D, 'mascote.svg')).read()
CSS = r'''@font-face{font-family:'Bricolage';font-weight:800;src:url(../fonte/fonts/bricolage-grotesque-latin-800-normal.woff2)}
@font-face{font-family:'Source';font-weight:700;src:url(../fonte/fonts/source-sans-3-latin-700-normal.woff2)}
html,body{margin:0}
#s{position:relative;width:1080px;height:1080px;overflow:hidden;background:#FBFAF6;color:#0E3B2C;font-family:Source;
 background-image:linear-gradient(rgba(14,59,44,.06) 2px,transparent 2px),linear-gradient(90deg,rgba(14,59,44,.06) 2px,transparent 2px);background-size:54px 54px}
.a{position:absolute}
.badge{left:70px;top:60px;border:4px solid #0E3B2C;border-radius:40px;padding:6px 22px;font:800 26px Bricolage;letter-spacing:.06em}
.k{left:72px;top:135px;font:800 38px Bricolage;color:#1F7A4D;letter-spacing:.03em}
h1{position:absolute;left:62px;top:178px;margin:0;font:800 190px/.88 Bricolage;letter-spacing:-.04em;white-space:nowrap}
h1 span{display:block;color:#C8372D;font-size:118px;letter-spacing:-.03em;margin-top:14px}
.hl{left:70px;top:446px;height:14px;background:#F4C95D;border-radius:8px;transform:rotate(-1deg)}
.sheet{position:absolute;background:#fff;border-radius:12px;box-shadow:16px 24px 44px rgba(14,59,44,.3)}
.sheet img{width:100%;display:block;border-radius:12px}
.chip{background:#0E3B2C;color:#FBFAF6;border-radius:30px;padding:10px 24px;font:800 32px Bricolage;white-space:nowrap}
.tag{background:#F4C95D;border-radius:40px;padding:14px 30px;font:800 34px Bricolage;white-space:nowrap;box-shadow:0 8px 0 #C79A2E}
.selo{width:200px;height:200px;border-radius:50%;background:#C8372D;color:#FBFAF6;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:800 30px/1.05 Bricolage;transform:rotate(-12deg);box-shadow:0 8px 0 #8E2219;border:5px solid #FBFAF6;z-index:5}
.selo b{font-size:52px;display:block;letter-spacing:-.02em}
.masc{z-index:4;filter:drop-shadow(8px 12px 0 rgba(14,59,44,.15))}'''
COIN = lambda x, y, s, r=0: f'<svg class="a" style="left:{x}px;top:{y}px;z-index:6;transform:rotate({r}deg)" width="{s}" height="{s}" viewBox="0 0 60 60"><circle cx="30" cy="30" r="26" fill="#F4C95D" stroke="#0E3B2C" stroke-width="5"/><circle cx="30" cy="30" r="17" fill="none" stroke="#C79A2E" stroke-width="3"/><text x="30" y="41" text-anchor="middle" font-family="Bricolage" font-weight="800" font-size="30" fill="#0E3B2C">$</text></svg>'
STAR = lambda x, y, s, c='#F4C95D': f'<svg class="a" style="left:{x}px;top:{y}px;z-index:6" width="{s}" height="{s}" viewBox="0 0 40 40"><path d="M20 0 Q23 17 40 20 Q23 23 20 40 Q17 23 0 20 Q17 17 20 0Z" fill="{c}" stroke="#0E3B2C" stroke-width="2.5"/></svg>'
def capa(n, em, quad, periodo, total, hlw):
    body = (f'<div class="a badge">FORA DÍVIDA</div><div class="a k">TABELA DESAFIO 2027</div>'
            f'<div class="a hl" style="width:{hlw}px"></div><h1>R$ {n} MIL<span>{em}</span></h1>'
            f'<div class="sheet" style="left:560px;top:520px;width:440px;transform:rotate(5deg);z-index:2"><img src="t{n}.png"></div>'
            f'<div class="a" style="left:72px;top:540px;font:700 40px/1.3 Source">{quad}<br>{periodo}</div>'
            f'<div class="a selo" style="left:150px;top:760px;transform:rotate(-8deg)"><b>{total}</b>reais</div>')
    open(os.path.join(D, f'capa-tabela-{n}mil.html'), 'w').write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="s">{body}</div></body></html>')
capa(2, 'EM 2 MESES', '63 quadradinhos', 'jan e fev 2027', '2.016', 590)
capa(5, 'EM 3 MESES', '100 quadradinhos', 'jan a mar 2027', '5.050', 590)
capa(10, 'EM 6 MESES', '100 quadradinhos', 'jan a jun 2027', '10.100', 590)

# R$ 15 mil a dois (sem período): tabela para duas pessoas, cada uma com a sua cor
LEG = ('<div class="a" style="left:72px;top:690px;font:700 34px/1.5 Source">'
       '<div><i style="display:inline-block;width:34px;height:34px;border-radius:9px;background:#5FD39A;border:4px solid #0E3B2C;vertical-align:-8px;margin-right:14px"></i>você</div>'
       '<div><i style="display:inline-block;width:34px;height:34px;border-radius:9px;background:#F4C95D;border:4px solid #0E3B2C;vertical-align:-8px;margin-right:14px"></i>quem guarda com você</div></div>')
capa(15, 'A DOIS', '176 quadradinhos', 'do R$ 1 ao R$ 176', '15.576', 390)
p = os.path.join(D, 'capa-tabela-15mil.html'); h = open(p).read()
h = h.replace('TABELA DESAFIO 2027', 'TABELA DESAFIO A DOIS').replace('top:760px;transform:rotate(-8deg)', 'top:830px;transform:rotate(-8deg)').replace('</div></body>', LEG + '</div></body>')
open(p, 'w').write(h)
