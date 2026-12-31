// Gera capas de destaque, stories e a tabela grátis do Fora Dívida.
// Uso: node gerar.js   (saídas em ../capas, ../stories e ../gratis)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const H = __dirname, OUT = path.join(H, '..');
const C = { verde: '#0E3B2C', creme: '#FBFAF6', verm: '#C8372D', claro: '#5FD39A', amar: '#F4C95D' };
const capa = fs.readFileSync('/home/user/DME-All-Contents/video/fora-divida-virada-2027/capa.html', 'utf8');
const SVG = capa.slice(capa.indexOf('<svg width="240"'), capa.indexOf('</svg>', capa.indexOf('<svg width="240"')) + 6);
const boneco = (x, y, s, aL = 8, aR = -8, boca = 'feliz') => {
  let v = SVG.replace('rotate(8 82 186)', `rotate(${aL} 82 186)`).replace('rotate(-150 158 186)', `rotate(${aR} 158 186)`);
  if (boca === 'feliz') v = v.replace(/<ellipse id="mouth"[^>]*\/>/, '<path d="M104 128 Q120 144 136 128" stroke-width="6"/>');
  return `<div class="a" style="left:${x}px;top:${y}px;transform:scale(${s});transform-origin:0 0">${v}</div>`; };
const CSS = `@font-face{font-family:'Bricolage';font-weight:800;src:url(fonts/bricolage-grotesque-latin-800-normal.woff2)}
@font-face{font-family:'Source';font-weight:400;src:url(fonts/source-sans-3-latin-400-normal.woff2)}
@font-face{font-family:'Source';font-weight:700;src:url(fonts/source-sans-3-latin-700-normal.woff2)}
body{margin:0}#c{position:relative;width:1080px;height:1920px;overflow:hidden;background:${C.creme};color:${C.verde};font-family:Source;
background-image:linear-gradient(rgba(14,59,44,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(14,59,44,.07) 2px,transparent 2px);background-size:40px 40px}
.a{position:absolute}.t{font:800 96px/1 Bricolage;letter-spacing:-.02em}.t span{color:${C.verm}}
.tag{display:inline-block;padding:10px 26px;border-radius:40px;border:4px solid ${C.verde};font:800 34px Bricolage;letter-spacing:.06em}
.p{font:700 50px/1.25 Source}.p b{color:${C.verm}}.hl{background:linear-gradient(transparent 55%,${C.amar} 55%)}
.card{background:#fff;border:5px solid ${C.verde};border-radius:30px;box-shadow:0 14px 0 ${C.verde}}
.chk{display:flex;gap:22px;align-items:flex-start;font:700 46px/1.2 Source;margin-bottom:26px}.chk i{flex:none;width:52px;height:52px;border-radius:14px;background:${C.claro};border:4px solid ${C.verde};font:800 38px/48px Bricolage;font-style:normal;text-align:center}`;
const page = (body, bg) => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>${CSS}</style></head><body><div id="c"${bg ? ` style="background:${bg}"` : ''}>${body}</div></body></html>`;
const topo = (tag, n) => `<div class="a" style="left:90px;top:250px;display:flex;gap:18px;align-items:center"><div class="tag">FORA DÍVIDA</div><div class="tag" style="background:${C.amar}">${tag}</div>${n ? `<div style="font:800 34px Bricolage;opacity:.6">${n}</div>` : ''}</div>`;
// espaço do adesivo de link: centro x 540, y 1430 (fora das áreas do Instagram)
const link = (txt) => `<div class="a" style="left:0;top:1215px;width:1080px;text-align:center;font:800 58px Bricolage;color:${C.verm}">${txt}</div>
<svg class="a" style="left:0;top:1290px" width="1080" height="290" fill="none" stroke="${C.verde}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
<rect x="230" y="60" width="620" height="170" rx="34" stroke-dasharray="22 18" stroke-width="5" opacity=".55"/>
<text x="540" y="158" text-anchor="middle" font-family="Source" font-weight="700" font-size="34" fill="${C.verde}" stroke="none" opacity=".45">adesivo de link aqui</text>
${[[150, 145, 205, 145], [930, 145, 875, 145], [540, 8, 540, 48]].map(([x1, y1, x2, y2]) => { const a = Math.atan2(y2 - y1, x2 - x1), h = 20;
  return `<path d="M${x1} ${y1} L${x2} ${y2} M${x2 - h * Math.cos(a - .6)} ${y2 - h * Math.sin(a - .6)} L${x2} ${y2} L${x2 - h * Math.cos(a + .6)} ${y2 - h * Math.sin(a + .6)}"/>`; }).join('')}</svg>`;
const mini = (f, x, y, w, rot, lab) => `<div class="a" style="left:${x}px;top:${y}px;width:${w}px;transform:rotate(${rot}deg)"><img src="assets/${f}" style="width:100%;display:block;border-radius:8px;box-shadow:10px 14px 30px rgba(14,59,44,.28)">${lab ? `<div style="position:absolute;left:50%;bottom:-14px;transform:translateX(-50%);padding:8px 18px;border-radius:12px;background:${C.verde};font:800 ${Math.round(w / 6)}px Bricolage;color:${C.amar};white-space:nowrap">${lab}</div>` : ''}</div>`;
const grade = (x, y, cel, cols, rows, val, fill = [], lab = {}) => { let s = `<svg class="a" style="left:${x}px;top:${y}px;overflow:visible" width="${cols * cel}" height="${rows * cel}">`;
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const n = r * cols + c + 1, f = fill.includes(n), L = lab[n];
    s += `<rect x="${c * cel + 4}" y="${r * cel + 4}" width="${cel - 8}" height="${cel - 8}" rx="${cel / 7}" fill="${L ? C.amar : f ? C.claro : '#fff'}" stroke="${C.verde}" stroke-width="${L ? 6 : 3}"/><text x="${c * cel + cel / 2}" y="${r * cel + cel * .64}" text-anchor="middle" font-family="Bricolage" font-weight="800" font-size="${val(n) >= 100 ? cel * .34 : cel * .42}" fill="${C.verde}">${val(n)}</text>`; }
  return s + '</svg>'; };

// ---------- ícones das capas de destaque ----------
const ICON = {
  kit: `<rect x="-150" y="-170" width="230" height="300" rx="22" transform="rotate(-10)" fill="${C.creme}"/><rect x="-80" y="-150" width="230" height="300" rx="22" transform="rotate(6)" fill="#fff"/>
    <g transform="rotate(6)">${[0, 1, 2, 3].map(r => [0, 1, 2].map(c => `<rect x="${-50 + c * 62}" y="${-105 + r * 62}" width="48" height="48" rx="9" fill="${(r + c) % 3 === 0 ? C.claro : '#fff'}" stroke-width="7"/>`).join('')).join('')}</g>`,
  como: `${[0, 1, 2].map(r => [0, 1, 2].map(c => `<rect x="${-165 + c * 115}" y="${-165 + r * 115}" width="95" height="95" rx="18" fill="${r * 3 + c < 5 ? C.claro : '#fff'}" stroke-width="10"/>`).join('')).join('')}
    <path d="M88 82 L118 112 L170 52" stroke="${C.verm}" stroke-width="18"/>`,
  gratis: `<rect x="-160" y="-40" width="320" height="200" rx="16" fill="${C.verm}"/><rect x="-185" y="-110" width="370" height="85" rx="16" fill="${C.verm}"/>
    <rect x="-30" y="-110" width="60" height="270" fill="${C.amar}"/><path d="M0 -110 Q-110 -230 -120 -150 Q-120 -110 0 -110 Q110 -110 120 -150 Q110 -230 0 -110Z" fill="${C.amar}"/>`,
  duvidas: `<path d="M-190 -150 Q-190 -200 -140 -200 L140 -200 Q190 -200 190 -150 L190 60 Q190 110 140 110 L-20 110 L-110 190 L-90 110 L-140 110 Q-190 110 -190 60Z" fill="#fff"/>
    <text x="0" y="60" text-anchor="middle" font-family="Bricolage" font-weight="800" font-size="250" fill="${C.verm}" stroke="none">?</text>`,
};
const capaHL = k => page(`<svg class="a" style="left:0;top:0" width="1080" height="1920"><circle cx="540" cy="960" r="430" fill="${C.amar}"/>
  <g transform="translate(540 960)" stroke="${C.verde}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" fill="none">${ICON[k]}</g></svg>`, C.verde);

// ---------- stories ----------
const S = {};
S['kit-1'] = page(`${topo('KIT 2027', '1/2')}
<div class="a t" style="left:90px;top:370px">Kit <span>Desafios</span><br>2027</div>
<div class="a p" style="left:90px;top:600px;width:900px">tudo pra você juntar dinheiro <span class="hl">no seu ritmo</span></div>
${mini('t2.png', 90, 760, 230, -6, 'R$ 2 MIL')}${mini('t5.png', 310, 740, 230, 3, 'R$ 5 MIL')}${mini('t10.png', 530, 760, 230, -3, 'R$ 10 MIL')}${mini('t20.png', 750, 740, 230, 5, 'R$ 20 MIL')}
<div class="a" style="left:90px;top:1110px;width:900px"><div class="chk"><i>✓</i>4 tabelas prontas pra imprimir</div></div>
${link('Toca no link e escolhe a sua')}`);
S['kit-2'] = page(`${topo('KIT 2027', '2/2')}
<div class="a t" style="left:90px;top:370px">E ainda vem a<br><span>planilha</span></div>
<div class="a card" style="left:90px;top:620px;width:890px;padding:16px;box-sizing:border-box"><img src="assets/planilha-recorte.png" style="width:100%;display:block;border-radius:14px"></div>
<div class="a" style="left:90px;top:1380px;width:900px"><div class="chk"><i>✓</i>Anotou o depósito, o quadradinho fica verde sozinho</div><div class="chk"><i>✓</i>Mostra quanto falta e se você está no ritmo</div></div>
<div class="a" style="left:0;top:1640px;width:1080px;text-align:center;font:800 54px Bricolage;color:${C.verm}">Kit completo no link da bio ↑</div>`);

S['como-funciona-1'] = page(`${topo('COMO FUNCIONA', '1/4')}
<div class="a" style="left:90px;top:380px;font:800 150px/1 Bricolage;color:${C.verm}">1</div>
<div class="a t" style="left:200px;top:400px">Escolha a<br>sua meta</div>
${mini('t2.png', 110, 690, 300, -5, 'R$ 2 MIL')}${mini('t5.png', 460, 670, 300, 4, 'R$ 5 MIL')}${mini('t10.png', 110, 1150, 300, 3, 'R$ 10 MIL')}${mini('t20.png', 460, 1130, 300, -4, 'R$ 20 MIL')}
${boneco(800, 1120, .95, 8, -150)}`);
S['como-funciona-2'] = page(`${topo('COMO FUNCIONA', '2/4')}
<div class="a" style="left:90px;top:380px;font:800 150px/1 Bricolage;color:${C.verm}">2</div>
<div class="a t" style="left:200px;top:400px">Cada número<br>é um <span>depósito</span></div>
${grade(90, 680, 90, 6, 5, n => n * 2, [], { 1: 1, 25: 1 })}
<div class="a p" style="left:90px;top:1170px;width:620px">Pintou o <b>2</b>? Guardou R$&nbsp;2.<br>Pintou o <b>50</b>? Guardou R$&nbsp;50.</div>
${boneco(760, 1060, .95, 60, -8)}`);
S['como-funciona-3'] = page(`${topo('COMO FUNCIONA', '3/4')}
<div class="a" style="left:90px;top:380px;font:800 150px/1 Bricolage;color:${C.verm}">3</div>
<div class="a t" style="left:200px;top:400px">A ordem é<br><span>você</span> que escolhe</div>
<div class="a card" style="left:90px;top:690px;width:640px;padding:36px 40px;box-sizing:border-box"><div style="font:800 54px Bricolage">Dia apertado</div><div class="p" style="margin-top:10px">marca um <b>pequeno</b></div></div>
<div class="a card" style="left:90px;top:990px;width:640px;padding:36px 40px;box-sizing:border-box"><div style="font:800 54px Bricolage">Dia de salário</div><div class="p" style="margin-top:10px">marca os <b>grandes</b></div></div>
<div class="a p" style="left:90px;top:1310px;width:640px">Sem pressa e sem ordem certa.</div>
${boneco(770, 1060, .95, 8, -150)}`);
S['como-funciona-4'] = page(`${topo('COMO FUNCIONA', '4/4')}
<div class="a" style="left:90px;top:380px;font:800 150px/1 Bricolage;color:${C.verm}">4</div>
<div class="a t" style="left:200px;top:400px">Guardou?<br><span>Pinta!</span></div>
${grade(90, 680, 70, 8, 4, n => n * 2, [1, 3, 4, 8, 11, 14, 17, 20, 22, 27, 29, 31])}
<div class="a p" style="left:90px;top:990px;width:620px">Dica: guarda numa <span class="hl">conta separada</span>, que você não usa no dia a dia.</div>
${boneco(780, 640, .8, 150, -150)}
${link('Pega a sua tabela no link')}`);

S['gratis-1'] = page(`${topo('GRÁTIS')}
<div class="a t" style="left:90px;top:370px">Um <span>presente</span><br>pra começar</div>
<div class="a p" style="left:90px;top:600px;width:900px">Tabela do desafio <b>R$ 1 mil</b>, de graça, pra baixar e imprimir.</div>
${mini('tabela-1mil.png', 110, 750, 320, -4)}
<div class="a" style="left:500px;top:790px;width:500px"><div class="chk"><i>✓</i>45 quadradinhos</div><div class="chk"><i>✓</i>do R$ 1 ao R$ 45</div><div class="chk"><i>✓</i>comece quando quiser</div></div>
${link('Toca no link e baixa a sua')}`);

const Q = [
  ['Preciso começar em janeiro?', 'Não! Você começa no dia que quiser. O prazo conta a partir do seu <b>primeiro quadradinho</b>.'],
  ['E se eu não conseguir depositar todo dia?', 'Tudo bem. Não precisa ser todo dia. Semana apertada, marca um pequeno ou pula. O importante é <b>não parar</b>.'],
  ['Onde eu guardo o dinheiro?', 'Numa <b>conta separada</b>, que você não usa no dia a dia. Assim ele não some no meio do mês.'],
  ['Como eu recebo a tabela?', 'Pelo <b>link da bio</b>. Você escolhe a sua meta e baixa o arquivo em PDF, pronto pra imprimir.'],
  ['Tenho dívida. Começo pelo desafio?', 'Se a dívida tem juros altos, como o rotativo do cartão, ela cresce mais rápido do que você guarda. Primeiro ataque a <b>dívida mais cara</b>. Depois, desafio.'],
];
Q.forEach(([q, r], i) => { S[`duvidas-${i + 1}`] = page(`${topo('DÚVIDAS', `${i + 1}/${Q.length}`)}
<div class="a card" style="left:90px;top:380px;width:900px;padding:44px 48px;box-sizing:border-box;background:${C.amar}"><div style="font:800 84px/1.05 Bricolage;letter-spacing:-.02em">${q}</div></div>
<div class="a p" style="left:90px;top:${q.length > 30 ? 860 : 760}px;width:650px;font-size:56px">${r}</div>
${boneco(770, 1130, .95, i % 2 ? 8 : 40, i % 2 ? -150 : -8)}
${i === Q.length - 1 ? '' : `<div class="a" style="left:90px;top:1640px;font:800 40px Bricolage;opacity:.55">toca pra próxima →</div>`}`); });

(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const go = async (html, file) => { const f = path.join(H, '_tmp.html'); fs.writeFileSync(f, html); await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250); await p.screenshot({ path: file }); };
  // tabela grátis (A4 em PDF + PNG para o story)
  await p.goto('file://' + path.join(H, 'tabela-1mil.html')); await p.waitForTimeout(500);
  await p.pdf({ path: path.join(OUT, 'gratis/tabela-gratis-1mil.pdf'), format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  { const q = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1240 / 794 }); await q.goto('file://' + path.join(H, 'tabela-1mil.html')); await q.waitForTimeout(500);
    await q.screenshot({ path: path.join(OUT, 'gratis/tabela-gratis-1mil.png') }); await q.close(); }
  fs.copyFileSync(path.join(OUT, 'gratis/tabela-gratis-1mil.png'), path.join(H, 'assets/tabela-1mil.png'));
  for (const k of Object.keys(ICON)) await go(capaHL(k), path.join(OUT, `capas/capa-${{ kit: 'kit', como: 'como-funciona', gratis: 'gratis', duvidas: 'duvidas' }[k]}.png`));
  for (const [k, h] of Object.entries(S)) await go(h, path.join(OUT, `stories/${k}.png`));
  fs.unlinkSync(path.join(H, '_tmp.html')); await b.close(); console.log('ok', Object.keys(S).length, 'stories');
})();
