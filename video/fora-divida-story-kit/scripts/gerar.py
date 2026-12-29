"""Monta video.html a partir de scripts/modelo.html (bonequinho, setas, tempos de palavra). python3 scripts/gerar.py   |   v2: python3 scripts/gerar.py v2-palavras.json → video-v2.html"""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys
V2 = len(sys.argv) > 1
W = json.load(open(f'{R}/voz/' + (sys.argv[1] if V2 else 'palavras.json')))
svg = open(f'{R}/assets/mascote.svg').read().replace('<path d="M104 128 Q120 142 136 128" stroke-width="6"/>',
      '<path id="smile" d="M104 128 Q120 142 136 128" stroke-width="6"/><ellipse id="mouth" cx="120" cy="134" rx="12" ry="8" fill="#C8372D" stroke-width="5" style="display:none"/>')
assert 'id="mouth"' in svg
pl = ''.join('<i></i>' for _ in range(24))
# setas apontando para o espaço do link (centro 540,1370): (x, y, rotação, direção do balanço)
CH = '<svg width="120" height="90" viewBox="0 0 120 90"><path d="M15 18 L60 70 L105 18" fill="none" stroke="#C8372D" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SET = [(300, 1300, -30, [-.5, .8]), (480, 1300, 0, [0, 1]), (660, 1300, 0, [0, 1]), (840, 1300, 30, [.5, .8]),
       (950, 1410, 90, [-1, 0]),
       (300, 1530, -150, [-.5, -.8]), (480, 1540, 180, [0, -1]), (660, 1540, 180, [0, -1]), (840, 1530, 150, [.5, -.8])]
ar = ''.join(f'<div class="ar" data-d="{d}" data-v=\'{json.dumps(v)}\' style="left:{x - 60}px;top:{y - 45}px">{CH}</div>' for x, y, d, v in SET)
html = open(f'{R}/scripts/' + ('modelo-v2.html' if V2 else 'modelo.html')).read().replace('%%SVG%%', svg).replace('%%PL%%', pl).replace('%%ARROWS%%', ar).replace('%%W%%', json.dumps(W))
open(f'{R}/' + ('video-v2.html' if V2 else 'video.html'), 'w').write(html); print('ok')
