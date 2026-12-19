/* Saindo do Vermelho · motor das duas partes. Camada de texto, ícones e gráficos (fundo transparente).
   Determinístico: renderAt(t) desenha o quadro no tempo t, a partir de window.TL (data/parteN.js).
   Os vídeos de fundo (Pexels + camada verde #0E3B2C) entram na composição feita pelo ffmpeg (scripts/compor.py). */
(() => {
const C = { verde: '#0E3B2C', creme: '#FBFAF6', verm: '#C8372D', verm2: '#E0533F', sol: '#5FD39A', amar: '#F4C95D' };
const TL = window.TL, PARTE = TL.parte;
const stage = document.getElementById('stage');
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lin = (t, a, b) => clamp((t - a) / (b - a));
const eo = x => 1 - Math.pow(1 - clamp(x), 3);
const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const back = x => { x = clamp(x); const c = 1.6; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const fmt = n => Math.round(n).toLocaleString('pt-BR');
const SC = Object.fromEntries(TL.scenes.map(s => [s.key, s]));
const ph = (k, i) => SC[k].phrases[i];
const wd = (k, i) => SC[k].words[i];
function el(tag, css = '', html = '', parent = stage) {
  const e = document.createElement(tag); e.style.cssText = 'position:absolute;' + css; e.innerHTML = html; parent.appendChild(e); return e;
}
// visibilidade de um bloco: entra em a (0,35 s), sai em b (0,3 s)
const vis = (t, a, b, ain = .35, aout = .3) => Math.min(eo(lin(t, a, a + ain)), 1 - lin(t, b - aout, b));
function put(e, o, x = 0, y = 0, s = 1, r = 0) {
  e.style.opacity = o.toFixed(3); e.style.visibility = o <= .001 ? 'hidden' : 'visible';
  e.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(4)}) rotate(${r.toFixed(2)}deg)`;
}
const sceneEnd = k => SC[k].t1;

// ---------- elementos fixos ----------
const selo = el('div', `left:90px;top:190px;padding:10px 22px 9px;border:2.5px solid ${C.creme};border-radius:40px;
  font:800 32px 'Bricolage';letter-spacing:.06em;color:${C.creme};background:rgba(14,59,44,.55)`, `PARTE ${PARTE}`);
const aviso = el('div', `left:90px;top:1612px;font:600 34px 'Source';color:${C.creme};opacity:.85;letter-spacing:.02em`, 'História ilustrativa');

// ---------- legenda palavra por palavra ----------
const capBox = el('div', `left:90px;width:840px;top:1430px;height:110px;display:flex;justify-content:center;align-items:center`);
const chunks = [];
TL.scenes.forEach(sc => {
  let cur = [];
  const flush = () => { if (cur.length) chunks.push(cur); cur = []; };
  sc.words.forEach((w, i) => {
    const len = cur.map(x => x.w).join(' ').length + w.w.length;
    if (cur.length && (cur[0].p !== w.p || cur.length >= 4 || len > 24)) flush();
    cur.push(w);
  });
  flush();
});
chunks.forEach((ch, i) => {
  const d = el('div', `left:0;right:0;top:0;bottom:0;display:flex;justify-content:center;align-items:center`, '', capBox);
  const pill = el('div', `position:relative;padding:12px 26px 14px;border-radius:18px;background:rgba(6,28,20,.78);white-space:nowrap;
    font:700 56px 'Source';line-height:1;color:${C.creme}`, '', d);
  ch.spans = ch.map((w, j) => { const s = document.createElement('span'); s.textContent = w.w; s.style.display = 'inline-block'; s.style.marginRight = j < ch.length - 1 ? '0.26em' : '0'; pill.appendChild(s); return s; });
  ch.div = d; ch.t0 = ch[0].t0; ch.t1 = (i + 1 < chunks.length && chunks[i + 1][0].p === ch[0].p && chunks[i + 1].t0 - ch[ch.length - 1].t1 < .6)
    ? chunks[i + 1][0].t0 : ch[ch.length - 1].t1 + .35;
  if (i + 1 < chunks.length) ch.t1 = Math.min(ch.t1, chunks[i + 1][0].t0 - .02);
});
function captions(t) {
  chunks.forEach(ch => {
    const on = t >= ch.t0 - .02 && t < ch.t1;
    ch.div.style.visibility = on ? 'visible' : 'hidden';
    if (!on) return;
    ch.forEach((w, j) => {
      const s = ch.spans[j], a = lin(t, w.t0 - .04, w.t0 + .08);
      s.style.opacity = a < .01 ? 0.0 : (.25 + .75 * a).toFixed(3);
      s.style.color = (t >= w.t0 - .04 && t < w.t1 + .04) ? C.amar : C.creme;
      s.style.transform = `translateY(${(6 * (1 - a)).toFixed(1)}px)`;
    });
  });
}

// ---------- texto com palavras que entram junto com a fala ----------
// spec: [[texto, estilo], ...] por linha; times: tempo de entrada de cada palavra (na ordem)
function title(lines, top, opts = {}) {
  const box = el('div', `left:90px;width:840px;top:${top}px;transform-origin:0 0`);
  const words = [];
  lines.forEach(line => {
    const ld = document.createElement('div');
    ld.style.cssText = `font:800 ${opts.size || 84}px/1.08 'Bricolage';color:${C.creme};white-space:nowrap;letter-spacing:-.01em;margin-bottom:${opts.gap || 6}px;` + (opts.css || '');
    line.forEach(([txt, style]) => {
      txt.split(' ').forEach(wt => {
        const s = document.createElement('span'); s.textContent = wt; s.style.cssText = `display:inline-block;margin-right:.24em;${style || ''}`;
        ld.appendChild(s); words.push(s);
      });
    });
    box.appendChild(ld);
  });
  box.words = words; return box;
}
function revealWords(box, t, times) {
  box.words.forEach((s, i) => {
    const a = eo(lin(t, times[Math.min(i, times.length - 1)] - .05, times[Math.min(i, times.length - 1)] + .22));
    s.style.opacity = a.toFixed(3); s.style.transform = `translateY(${(26 * (1 - a)).toFixed(1)}px) scale(${(.92 + .08 * back(a)).toFixed(3)})`;
  });
}
const wt = (k, from, n) => Array.from({ length: n }, (_, i) => wd(k, Math.min(from + i, SC[k].words.length - 1)).t0);
const chip = (txt, bg, fg, top, extra = '') => el('div', `left:90px;top:${top}px;padding:12px 24px 11px;border-radius:12px;background:${bg};color:${fg};
  font:800 44px 'Bricolage';letter-spacing:.04em;transform-origin:0 50%;${extra}`, txt);

// ícones em traço simples (SVG)
const svg = (w, h, body, css = '') => el('div', `width:${w}px;height:${h}px;${css}`, `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" fill="none" stroke-linecap="round" stroke-linejoin="round">${body}</svg>`);

const scenes = [];

if (PARTE === 1) {
  // ===== CENA 1 · gancho =====
  { const k = 'gancho', S = SC[k];
    const card = svg(220, 150, `<rect x="6" y="6" width="208" height="138" rx="18" stroke="${C.creme}" stroke-width="7"/>
      <line x1="6" y1="48" x2="214" y2="48" stroke="${C.creme}" stroke-width="12"/><rect x="28" y="84" width="46" height="34" rx="6" stroke="${C.amar}" stroke-width="6"/>
      <line x1="120" y1="104" x2="186" y2="104" stroke="${C.creme}" stroke-width="7"/>`, 'left:90px;top:560px');
    const t1 = title([[['Ele pagava o cartão']], [['TODO MÊS.', `color:${C.amar}`]]], 780, { size: 96 });
    const t2 = title([[['E a dívida', `color:${C.verm2}`]], [['só aumentava.', `color:${C.verm2}`]]], 780, { size: 96 });
    const q = el('div', `left:90px;top:1060px;font:800 150px 'Bricolage';color:${C.amar}`, '?');
    scenes.push(t => {
      const a = vis(t, S.t0, S.t1);
      const shake = t > ph(k, 1).t0 ? Math.sin(t * 40) * 5 * (1 - lin(t, ph(k, 1).t0, ph(k, 1).t0 + .5)) : 0;
      put(card, a, shake, 20 * (1 - eo(lin(t, S.t0, S.t0 + .5))));
      put(t1, vis(t, S.t0, ph(k, 1).t0 + .05, .2, .3), 0, -40 * lin(t, ph(k, 1).t0 - .25, ph(k, 1).t0 + .05)); revealWords(t1, t, wt(k, 0, 6));
      put(t2, vis(t, ph(k, 1).t0 - .05, S.t1), 0, 0); revealWords(t2, t, wt(k, 7, 5));
      put(q, vis(t, ph(k, 2).t0, S.t1, .25), 0, 0, back(lin(t, ph(k, 2).t0, ph(k, 2).t0 + .35)));
      put(aviso, vis(t, S.t0 + .2, S.t1));
    });
  }
  // ===== CENA 2 · fatura de R$ 2.000, pagou só o mínimo, o resto vai para o rotativo =====
  { const k = 'problema', S = SC[k];
    const fat = el('div', `left:90px;top:430px;width:840px;height:560px;border-radius:28px;background:${C.creme};box-shadow:0 30px 60px rgba(0,0,0,.35)`);
    el('div', `left:48px;top:44px;font:800 40px 'Bricolage';color:${C.verde};letter-spacing:.08em`, 'FATURA DO CARTÃO', fat);
    el('div', `left:48px;top:104px;width:744px;height:0;border-top:4px dashed rgba(14,59,44,.25)`, '', fat);
    const num = el('div', `left:44px;top:140px;font:800 150px 'Bricolage';color:${C.verde};letter-spacing:-.02em`, 'R$ 2.000', fat);
    const barBg = el('div', `left:48px;top:380px;width:744px;height:84px;border-radius:16px;background:rgba(14,59,44,.12);overflow:hidden`, '', fat);
    const minB = el('div', `left:0;top:0;height:84px;width:0;background:${C.sol}`, '', barBg);
    const restB = el('div', `left:112px;top:0;height:84px;width:0;background:${C.verm}`, '', barBg);
    const rot = el('div', `left:300px;top:16px;font:800 50px 'Bricolage';color:${C.creme};letter-spacing:.08em`, 'ROTATIVO', barBg);
    const seta = svg(300, 170, `<path d="M40 150 C 40 70, 90 40, 150 30" stroke="${C.amar}" stroke-width="8"/><path d="M128 12 L154 30 L128 50" stroke="${C.amar}" stroke-width="8"/>`, 'left:110px;top:1000px');
    const minTxt = el('div', `left:90px;top:1170px;font:700 58px 'Source';color:${C.amar}`, 'pagou só o mínimo');
    scenes.push(t => {
      const a = vis(t, S.t0, S.t1);
      put(fat, a, 0, 60 * (1 - eo(lin(t, S.t0, S.t0 + .5))));
      num.textContent = 'R$ ' + fmt(2000 * eo(lin(t, S.t0 + .2, ph(k, 0).t1)));
      const m = eo(lin(t, ph(k, 1).t0, ph(k, 1).t0 + .5)); minB.style.width = (112 * m) + 'px';
      const r = eio(lin(t, ph(k, 2).t0, ph(k, 2).t0 + .9)); restB.style.width = (632 * r) + 'px';
      put(rot, lin(t, ph(k, 2).t0 + .6, ph(k, 2).t0 + .9), 0, 0, 1 + .25 * (1 - eo(lin(t, ph(k, 2).t0 + .6, ph(k, 2).t0 + 1))));
      const sa = vis(t, ph(k, 1).t0, S.t1);
      put(seta, sa); seta.querySelector('svg').style.clipPath = `inset(0 ${(100 - 100 * eo(lin(t, ph(k, 1).t0, ph(k, 1).t0 + .45)))}% 0 0)`;
      put(minTxt, sa, 0, 20 * (1 - eo(lin(t, ph(k, 1).t0 + .1, ph(k, 1).t0 + .5))));
    });
  }
  // ===== CENA 3 · rotativo: um dos juros mais caros; mais de 10% ao mês; juros sobre juros =====
  { const k = 'perigo', S = SC[k];
    const c1 = chip('ROTATIVO =', C.amar, C.verde, 470);
    const t1 = title([[['um dos juros mais']], [['caros do país.']]], 580, { size: 90 });
    const sup = el('div', `left:90px;top:520px;font:600 54px 'Source';color:${C.creme}`, 'Os juros podem passar de');
    const big = el('div', `left:86px;top:600px;font:800 210px/1 'Bricolage';color:${C.verm2};letter-spacing:-.03em`, '10%');
    const am = el('div', `left:90px;top:820px;font:800 90px 'Bricolage';color:${C.verm2}`, 'AO MÊS');
    const t3 = title([[['juros em cima']], [['de juros.', `color:${C.verm2}`]]], 470, { size: 90 });
    const blocks = [0, 1, 2, 3].map(i => el('div', `left:${90 + i * 18}px;top:0;width:${300 + i * 90}px;height:96px;border-radius:14px;background:${[C.verm, C.verm2, C.verm, C.verm2][i]};
      font:800 46px/96px 'Bricolage';color:${C.creme};padding-left:28px;box-sizing:border-box`, i ? '+ juros' : 'dívida'));
    blocks[0].style.background = 'rgba(251,250,246,.9)'; blocks[0].style.color = C.verde;
    scenes.push(t => {
      const p0 = ph(k, 0), p1 = ph(k, 1), p2 = ph(k, 2);
      put(c1, vis(t, p0.t0 - .1, p1.t0 + .05), 0, 0, back(lin(t, p0.t0 - .1, p0.t0 + .25)));
      put(t1, vis(t, p0.t0 - .1, p1.t0 + .05, .2)); revealWords(t1, t, wt(k, 3, 6).map((x, i) => p0.t0 + .25 + i * .2));
      put(sup, vis(t, p1.t0, p2.t0 + .05), 0, 20 * (1 - eo(lin(t, p1.t0, p1.t0 + .4))));
      const n = eo(lin(t, p1.t0 + .3, p1.t0 + 1.4)); big.textContent = Math.round(10 * n) + '%';
      put(big, vis(t, p1.t0 + .2, p2.t0 + .05), 0, 0, .8 + .2 * back(lin(t, p1.t0 + .2, p1.t0 + .6)));
      put(am, vis(t, p1.t0 + 1.1, p2.t0 + .05), 0, 20 * (1 - eo(lin(t, p1.t0 + 1.1, p1.t0 + 1.4))));
      put(t3, vis(t, p2.t0, S.t1, .25)); revealWords(t3, t, wt(k, 20, 6).map((x, i) => p2.t0 + .1 + i * .18));
      blocks.forEach((b, i) => { const bt = p2.t0 + .5 + i * .55; const v = vis(t, bt, S.t1, .3);
        put(b, v, 0, 1240 - i * 110 - 60 * (1 - eo(lin(t, bt, bt + .35)))); });
    });
  }
  // ===== CENA 4 · bola de neve: barras e contador (12% ao mês, sem pagamentos) =====
  { const k = 'bola', S = SC[k];
    const head = el('div', `left:90px;top:400px;font:700 60px 'Source';color:${C.creme}`, 'Sem pagar nada:');
    const fim = title([[['Em ~6 meses,']], [['quase o', ''], ['DOBRO.', `color:${C.verm2}`]]], 390, { size: 88 });
    const base = 1250, H = 560, maxV = 4000, X0 = 90, BW = 140, GAP = 42;
    const dados = [['Mês 1', 2240], ['Mês 3', 2810], ['Mês 6', 3948]];
    const ref = el('div', `left:${X0}px;top:${base - H * 2000 / maxV}px;width:${3 * BW + 2 * GAP + 20}px;border-top:4px dashed rgba(251,250,246,.6)`);
    const refL = el('div', `left:${X0 + 3 * BW + 2 * GAP + 30}px;top:${base - H * 2000 / maxV - 22}px;font:600 32px 'Source';color:rgba(251,250,246,.8)`, 'início: R$ 2.000');
    const chao = el('div', `left:${X0}px;top:${base}px;width:840px;height:5px;background:${C.creme};border-radius:3px`);
    const bars = dados.map(([lab, v], i) => {
      const x = X0 + i * (BW + GAP);
      const b = el('div', `left:${x}px;top:${base}px;width:${BW}px;height:0;background:${i == 2 ? C.verm2 : C.verm};border-radius:12px 12px 0 0`);
      const val = el('div', `left:${x - 30}px;width:${BW + 60}px;text-align:center;top:0;font:800 42px 'Bricolage';color:${C.creme};white-space:nowrap`, '');
      const l = el('div', `left:${x}px;width:${BW}px;text-align:center;top:${base + 14}px;font:700 36px 'Source';color:${C.creme}`, lab);
      return { b, val, l, v, x };
    });
    const ball = svg(260, 260, `<circle cx="130" cy="130" r="120" fill="${C.creme}" stroke="${C.creme}" stroke-width="6"/>
      <path d="M40 90 C 90 70, 150 110, 220 80 M30 160 C 90 140, 160 190, 225 150 M100 20 C 80 90, 120 170, 90 245" stroke="rgba(14,59,44,.35)" stroke-width="7"/>`, `left:0;top:0;transform-origin:50% 50%`);
    const nota = el('div', `left:90px;top:1322px;width:840px;font:600 32px 'Source';color:rgba(251,250,246,.85)`, 'Simulação a 12% ao mês, sem pagamentos. Valores arredondados.');
    scenes.push(t => {
      const a = vis(t, S.t0, S.t1), p0 = ph(k, 0), p1 = ph(k, 1);
      put(head, vis(t, S.t0, p1.t0 + .05), 0, 20 * (1 - eo(lin(t, S.t0, S.t0 + .4))));
      put(fim, vis(t, p1.t0 - .05, S.t1, .2)); revealWords(fim, t, [p1.t0, p1.t0 + .25, p1.t0 + .45, ph(k, 2).t0, ph(k, 2).t0 + .25, ph(k, 2).t0 + .55]);
      [ref, refL, chao, nota].forEach(e => put(e, a));
      let grow = 0;
      bars.forEach((B, i) => {
        const g0 = S.t0 + .5 + i * 1.5, g = eio(lin(t, g0, g0 + 1.3)); grow = Math.max(grow, i / 3 + g / 3);
        const val = g < .3 ? 2000 * eo(g / .3) : 2000 + (B.v - 2000) * eio((g - .3) / .7); const h = H * val / maxV;
        B.b.style.height = h + 'px'; B.b.style.top = (base - h) + 'px';
        B.val.textContent = 'R$ ' + fmt(val); B.val.style.top = (base - h - 58) + 'px';
        put(B.b, a); put(B.val, a * lin(t, g0, g0 + .2)); put(B.l, a);
        if (i == 2) B.b.style.background = t > g0 + 1.3 ? (Math.sin((t - g0) * 8) > 0 ? C.verm2 : C.verm) : C.verm2;
      });
      const r = 34 + 92 * grow, cx = 640 + 175 * grow, rot = (t - S.t0) * 160;
      put(ball, a, cx - 130, base - r - 130 + 0, r / 120, rot);
    });
  }
  // ===== CENA 5 · você sabia? limite por lei (100% da dívida original) =====
  { const k = 'lei', S = SC[k];
    const c = chip('VOCÊ SABIA?', C.amar, C.verde, 420, 'font-size:46px');
    const balanca = svg(120, 110, `<line x1="60" y1="10" x2="60" y2="100" stroke="${C.amar}" stroke-width="6"/><line x1="15" y1="28" x2="105" y2="28" stroke="${C.amar}" stroke-width="6"/>
      <path d="M15 28 L2 64 L28 64 Z M105 28 L92 64 L118 64 Z" stroke="${C.amar}" stroke-width="5"/><line x1="35" y1="100" x2="85" y2="100" stroke="${C.amar}" stroke-width="6"/>`, 'left:810px;top:410px');
    const t1 = title([[['Por lei, juros', ''], ['+', `color:${C.amar}`]], [['encargos do rotativo']]], 540, { size: 80 });
    const t1b = title([[['até', ''], ['100%', `color:${C.amar}`]], [['da dívida original.']]], 540, { size: 80 });
    const bx = 90, by = 860;
    const orig = el('div', `left:${bx}px;top:${by}px;width:400px;height:150px;border-radius:16px;background:${C.creme};color:${C.verde};
      font:800 40px 'Bricolage';display:flex;flex-direction:column;justify-content:center;padding-left:26px;box-sizing:border-box`, '<div>dívida</div><div style="font:700 34px Source">R$ 2.000</div>');
    const jur = el('div', `left:${bx + 410}px;top:${by}px;width:400px;height:150px;border-radius:16px;background:${C.verm};color:${C.creme};
      font:800 40px 'Bricolage';display:flex;flex-direction:column;justify-content:center;padding-left:26px;box-sizing:border-box;transform-origin:0 50%`, '<div>juros + encargos</div><div style="font:700 34px Source">até R$ 2.000</div>');
    const lim = el('div', `left:${bx + 818}px;top:${by - 30}px;width:8px;height:210px;background:${C.amar};border-radius:4px`);
    const limL = el('div', `left:${bx + 560}px;top:${by + 176}px;font:800 38px 'Bricolage';color:${C.amar};letter-spacing:.06em`, 'LIMITE');
    const t3 = title([[['Mas o dobro', `color:${C.verm2}`]], [['já é', `color:${C.verm2}`], ['MUITO.', `color:${C.verm2}`]]], 1090, { size: 96 });
    scenes.push(t => {
      const p = i => ph(k, i);
      put(c, vis(t, S.t0, S.t1), 0, 0, back(lin(t, S.t0 + .05, S.t0 + .4)), -3 * (1 - eo(lin(t, S.t0, S.t0 + .5))));
      put(balanca, vis(t, S.t0 + .1, S.t1), 0, 0, 1, 6 * Math.sin((t - S.t0) * 3) * (1 - lin(t, S.t0, S.t0 + 3)));
      const mid = p(1).t0 + (p(1).t1 - p(1).t0) * .48;
      put(t1, vis(t, p(1).t0 - .05, mid, .2, .25)); revealWords(t1, t, wt(k, 3, 7).map((x, i) => p(1).t0 + i * .2));
      put(t1b, vis(t, mid, S.t1, .25)); revealWords(t1b, t, [mid, mid + .2, mid + .45, mid + .65, mid + .85]);
      put(orig, vis(t, p(1).t0 + .3, S.t1), 0, 30 * (1 - eo(lin(t, p(1).t0 + .3, p(1).t0 + .7))));
      const g = eio(lin(t, mid + .1, mid + 1.1)); jur.style.transform = `scaleX(${g.toFixed(3)})`; jur.style.opacity = g > 0 ? vis(t, mid, S.t1).toFixed(3) : 0;
      put(lim, vis(t, mid + 1.0, S.t1, .2), 0, 0, 1); put(limL, vis(t, mid + 1.1, S.t1, .25));
      put(t3, vis(t, p(3).t0 - .1, S.t1, .25)); revealWords(t3, t, [p(3).t0, p(3).t0 + .15, p(3).t0 + .5, p(3).t0 + .65, p(3).t0 + .8]);
    });
  }
  // ===== CENA 6 · gancho para a parte 2 + SEGUE =====
  { const k = 'parte2', S = SC[k];
    const c = chip('NA PARTE 2', C.amar, C.verde, 470);
    const t1 = title([[['como ele parou']], [['a bola de neve.', `color:${C.sol}`]]], 590, { size: 96 });
    const btn = el('div', `left:90px;top:1060px;height:120px;padding:0 44px 0 30px;border-radius:70px;background:${C.amar};display:flex;align-items:center;gap:22px;
      font:800 54px 'Bricolage';color:${C.verde};white-space:nowrap;transform-origin:30% 50%`,
      `<svg width="66" height="66" viewBox="0 0 66 66" fill="none"><circle cx="33" cy="33" r="29" stroke="${C.verde}" stroke-width="6"/><path d="M33 19 V47 M19 33 H47" stroke="${C.verde}" stroke-width="6" stroke-linecap="round"/></svg><span>SEGUE <span style="font:700 50px Source">para não perder</span></span>`);
    scenes.push(t => {
      const p = i => ph(k, i);
      put(c, vis(t, S.t0, S.t1), 0, 0, back(lin(t, S.t0, S.t0 + .35)));
      put(t1, vis(t, S.t0, S.t1, .2)); revealWords(t1, t, [p(0).t0 + .9, p(0).t0 + 1.2, p(0).t0 + 1.5, p(1).t0 + .3, p(1).t0 + .5, p(1).t0 + .7, p(1).t0 + .9]);
      const b0 = p(2).t0 - .1, ba = vis(t, b0, S.t1 + 1, .3);
      const pulse = t > b0 + .5 ? 1 + .045 * Math.max(0, Math.sin((t - b0 - .5) * 6.3)) : 1;
      put(btn, ba, 0, 40 * (1 - eo(lin(t, b0, b0 + .4))), (.85 + .15 * back(lin(t, b0, b0 + .4))) * pulse);
    });
  }
}

if (PARTE === 2) {
  // ===== CENA 1 · "Primeira coisa: ele parou de pagar dívida no escuro." =====
  { const k = 'gancho', S = SC[k];
    const c = chip('PRIMEIRA COISA:', C.amar, C.verde, 560);
    const t1 = title([[['ele parou de pagar']], [['dívida', ''], ['NO ESCURO.', `color:${C.amar}`]]], 680, { size: 92 });
    scenes.push(t => {
      put(c, vis(t, S.t0, S.t1), 0, 0, back(lin(t, ph(k, 0).t0 - .1, ph(k, 0).t0 + .3)));
      put(t1, vis(t, S.t0, S.t1, .1)); revealWords(t1, t, wt(k, 2, 7));
      put(aviso, vis(t, S.t0 + .2, S.t1));
    });
  }
  // ===== CENAS 2–4 · a folha com as dívidas (tabela), destaques e nova ordem =====
  const rows = [
    { n: 'Cartão', s: '(rotativo)', v: 'R$ 4.800', j: '~12%', p: 'R$ 480', jur: 12, val: 4800 },
    { n: 'Empréstimo', s: 'pessoal', v: 'R$ 6.000', j: '~5%', p: 'R$ 420', jur: 5, val: 6000 },
    { n: 'Cheque', s: 'especial', v: 'R$ 1.500', j: 'até 8%', p: '—', jur: 8, val: 1500 },
    { n: 'Carnê', s: 'de loja', v: 'R$ 900', j: '—', p: 'R$ 150', jur: 0, val: 900 },
  ];
  const sheet = el('div', `left:90px;top:640px;width:840px;height:700px;border-radius:24px;background:${C.creme};box-shadow:0 30px 70px rgba(0,0,0,.4);overflow:hidden`);
  const COLS = [[34, 'DÍVIDA'], [300, 'VALOR'], [495, 'JUROS/MÊS'], [660, 'PARCELA']];
  COLS.forEach(([x, h]) => el('div', `left:${x}px;top:34px;font:800 25px 'Bricolage';color:rgba(14,59,44,.6);letter-spacing:.05em`, h, sheet));
  el('div', `left:30px;top:84px;width:780px;border-top:4px solid ${C.verde}`, '', sheet);
  const RH = 146, RY = 104;
  rows.forEach((r, i) => {
    r.box = el('div', `left:0;top:${RY + i * RH}px;width:840px;height:${RH}px`, '', sheet);
    r.hl = el('div', `left:14px;top:8px;width:812px;height:${RH - 16}px;border-radius:16px;border:6px solid ${C.amar};box-sizing:border-box`, '', r.box);
    el('div', `left:30px;top:${RH - 2}px;width:780px;border-top:2px solid rgba(14,59,44,.15)`, '', r.box);
    r.rank = el('div', `left:22px;top:${RH / 2 - 24}px;width:50px;height:50px;border-radius:25px;background:${C.verde};color:${C.creme};font:800 25px/50px 'Bricolage';text-align:center`, `${i + 1}º`, r.box);
    r.name = el('div', `left:34px;top:30px;font:700 42px/1 'Source';color:${C.verde}`, `${r.n}<div style="font:600 30px Source;color:rgba(14,59,44,.7);margin-top:6px">${r.s}</div>`, r.box);
    r.cv = el('div', `left:300px;top:30px;font:800 40px 'Bricolage';color:${C.verde};white-space:nowrap`, r.v, r.box);
    r.cj = el('div', `left:495px;top:30px;font:800 40px 'Bricolage';color:${i == 0 ? C.verm : C.verde};white-space:nowrap`, r.j, r.box);
    r.cp = el('div', `left:660px;top:30px;font:800 40px 'Bricolage';color:${C.verde};white-space:nowrap`, r.p, r.box);
    r.neg = el('div', `left:300px;top:84px;padding:6px 16px;border-radius:10px;background:${C.sol};font:800 32px 'Bricolage';color:${C.verde};letter-spacing:.04em`, 'NEGOCIAR', r.box);
  });
  const lab = chip('O RAIO-X DAS DÍVIDAS', C.amar, C.verde, 500);
  const tagMaior = el('div', `left:390px;top:0;padding:6px 18px;border-radius:10px;background:${C.amar};font:800 38px 'Bricolage';color:${C.verde};white-space:nowrap;transform-origin:50% 100%`, 'a MAIOR');
  const tagCara = el('div', `left:390px;top:0;padding:6px 18px;border-radius:10px;background:${C.verm};font:800 38px 'Bricolage';color:${C.creme};white-space:nowrap;transform-origin:50% 100%`, 'a MAIS CARA');
  const tS1 = title([[['Atacou primeiro a de']], [['JUROS MAIS ALTOS.', `color:${C.verm2}`]]], 380, { size: 80 });
  const tS2 = title([[['Só então', ''], ['negociou', `color:${C.sol}`]], [['o resto.']]], 380, { size: 80 });
  const ordemV = [1, 0, 2, 3];   // por valor: empréstimo, cartão, cheque, carnê
  const ordemJ = [0, 2, 1, 3];   // por juros: cartão, cheque, empréstimo, carnê
  scenes.push(t => {
    const A = SC.raiox, B = SC.descoberta, D = SC.estrategia, k = 'raiox';
    const on = vis(t, A.t0, D.t1);
    put(sheet, on, 0, 80 * (1 - eo(lin(t, A.t0, A.t0 + .5))));
    put(lab, vis(t, A.t0, D.t0 + .05), 0, 0, back(lin(t, A.t0, A.t0 + .35)));
    // preenchimento linha por linha (nome e valor), depois a coluna de juros e a de parcela, no tempo da fala
    const pl = ph(k, 1), pj = ph(k, 3), pp = ph(k, 4);
    rows.forEach((r, i) => {
      const tr = pl.t0 + .15 + i * .38, tj = pj.t0 + i * .25, tp = pp.t0 + i * .25;
      const write = (e, t0) => { const a = lin(t, t0, t0 + .35); e.style.clipPath = `inset(0 ${(100 - 100 * a).toFixed(1)}% 0 0)`; };
      write(r.name, tr); write(r.cv, tr + .15); write(r.cj, tj); write(r.cp, tp);
      // destaques da cena 3
      let hl = 0, col = C.amar;
      if (i == 1) hl = vis(t, ph('descoberta', 1).t0, ph('descoberta', 2).t0, .25, .25);
      if (i == 0) { hl = vis(t, ph('descoberta', 2).t0, D.t0 + .05, .25, .25); col = C.verm; }
      r.hl.style.borderColor = col; r.hl.style.opacity = hl * (i == 0 ? .75 + .25 * Math.sin(t * 9) : 1);
      // nova ordem na cena 4: primeiro por valor, depois por juros (cartão sobe ao topo)
      const sV = eio(lin(t, D.t0 - .1, D.t0 + .6)), sJ = eio(lin(t, ph('estrategia', 1).t0 - .1, ph('estrategia', 1).t0 + .9));
      const yV = (ordemV.indexOf(i) - i) * RH, yJ = (ordemJ.indexOf(i) - i) * RH;
      const y = yV * sV + (yJ - yV) * sJ;
      r.box.style.transform = `translateY(${y.toFixed(1)}px)`; r.box.style.zIndex = i == 0 ? 2 : 1;
      r.box.style.background = i == 0 && sJ > 0 && sJ < 1 ? C.creme : 'transparent';
      const rk = lin(t, ph('estrategia', 1).t0 + .8, ph('estrategia', 1).t0 + 1.1);
      r.rank.style.opacity = rk; r.rank.textContent = (ordemJ.indexOf(i) + 1) + 'º';
      r.name.style.left = (34 + 50 * eo(rk)) + 'px'; r.name.style.fontSize = (42 - 4 * eo(rk)) + 'px';
      put(r.neg, i == 0 ? 0 : vis(t, ph('estrategia', 2).t0 + .1 + ordemJ.indexOf(i) * .15, D.t1 + 1, .25), 0, 0, back(lin(t, ph('estrategia', 2).t0 + .1 + ordemJ.indexOf(i) * .15, ph('estrategia', 2).t0 + .45 + ordemJ.indexOf(i) * .15)));
      r.box.style.opacity = i > 0 && t > ph('estrategia', 2).t0 ? (1 - .35 * lin(t, ph('estrategia', 2).t0, ph('estrategia', 2).t0 + .4)).toFixed(3) : 1;
    });
    const rowY = i => 640 + RY + i * RH + 82;
    put(tagMaior, vis(t, ph('descoberta', 1).t0 + .1, ph('descoberta', 2).t0, .25, .25), 0, rowY(1), back(lin(t, ph('descoberta', 1).t0 + .1, ph('descoberta', 1).t0 + .4)));
    put(tagCara, vis(t, ph('descoberta', 2).t0 + .1, D.t0 + .05, .25, .25), 0, rowY(0), back(lin(t, ph('descoberta', 2).t0 + .1, ph('descoberta', 2).t0 + .4)) * (1 + .04 * Math.sin(t * 9)));
    const e1 = ph('estrategia', 1), e2 = ph('estrategia', 2);
    put(tS1, vis(t, e1.t0 - .05, e2.t0, .2, .25)); revealWords(tS1, t, [e1.t0, e1.t0 + .2, e1.t0 + .4, e1.t0 + .55, e1.t0 + .9, e1.t0 + 1.1, e1.t0 + 1.3]);
    put(tS2, vis(t, e2.t0, D.t1, .25)); revealWords(tS2, t, [e2.t0, e2.t0 + .15, e2.t0 + .5, e2.t0 + .9, e2.t0 + 1.05]);
  });
  // ===== CENA 5 · resultado: seta vermelha desce e vira verde subindo =====
  { const k = 'resultado', S = SC[k];
    const g = svg(840, 520, `<polyline id="pv" points="20,60 170,170 280,140 420,330" stroke="${C.verm2}" stroke-width="18" fill="none"/>
      <polyline id="pg" points="420,330 560,250 650,280 800,70" stroke="${C.sol}" stroke-width="18" fill="none"/>
      <path id="ah" d="M752 58 L812 50 L806 110" stroke="${C.sol}" stroke-width="18" fill="none"/>
      <line x1="10" y1="470" x2="830" y2="470" stroke="rgba(251,250,246,.5)" stroke-width="5"/>`, 'left:90px;top:900px');
    const pv = g.querySelector('#pv'), pg = g.querySelector('#pg'), ah = g.querySelector('#ah');
    const LV = pv.getTotalLength ? 0 : 0;
    const t1 = title([[['A dívida parou']], [['de', ''], ['crescer.', `color:${C.sol}`]]], 500, { size: 96 });
    scenes.push(t => {
      const a = vis(t, S.t0, S.t1);
      put(g, a);
      const lv = pv.getTotalLength(), lg = pg.getTotalLength();
      const dv = eio(lin(t, S.t0 + .1, S.t0 + 1.2)), dg = eio(lin(t, S.t0 + 1.2, S.t0 + 2.3));
      pv.style.strokeDasharray = lv; pv.style.strokeDashoffset = lv * (1 - dv);
      pg.style.strokeDasharray = lg; pg.style.strokeDashoffset = lg * (1 - dg);
      ah.style.opacity = lin(t, S.t0 + 2.1, S.t0 + 2.3);
      pv.style.opacity = 1 - .45 * lin(t, S.t0 + 1.3, S.t0 + 2);
      put(t1, vis(t, S.t0, S.t1, .1)); revealWords(t1, t, [ph(k, 1).t0, ph(k, 1).t0 + .15, ph(k, 1).t0 + .3, ph(k, 1).t0 + .5, ph(k, 1).t0 + .65]);
    });
  }
  // ===== CENA 6 · CTA: e-book + planilha, LINK NO PERFIL =====
  { const k = 'cta', S = SC[k];
    const sup = el('div', `left:90px;top:400px;width:840px;font:700 58px/1.12 'Source';color:${C.creme}`,
      `Passo a passo completo<br><span style="color:${C.amar}">+ planilha que organiza tudo</span>`);
    const book = el('div', `left:110px;top:640px;width:380px;height:520px;border-radius:10px 22px 22px 10px;background:${C.verde};
      border:3px solid rgba(251,250,246,.25);box-shadow:24px 30px 60px rgba(0,0,0,.5);overflow:hidden;transform-origin:50% 100%`,
      `<div style="position:absolute;left:0;top:0;bottom:0;width:22px;background:rgba(0,0,0,.25)"></div>
       <div style="position:absolute;left:52px;top:56px;font:800 62px/1 Bricolage;color:${C.creme}">Saindo<br>do<br><span style="color:${C.verm2}">vermelho</span></div>
       <svg style="position:absolute;left:46px;top:330px" width="290" height="150" viewBox="0 0 290 150" fill="none" stroke-linecap="round" stroke-linejoin="round">
       <polyline points="10,20 70,70 110,60 150,120" stroke="${C.verm2}" stroke-width="12"/><polyline points="150,120 200,90 230,100 275,22" stroke="${C.sol}" stroke-width="12"/>
       <path d="M248 20 L278 16 L276 46" stroke="${C.sol}" stroke-width="12"/></svg>`);
    let cells = '';
    for (let r = 0; r < 7; r++) for (let c = 0; c < 4; c++) {
      const fill = r == 0 ? C.verde : (c == 3 && r > 0 ? [null, C.verm2, C.amar, C.amar, C.sol, C.sol, C.sol][r] : null);
      cells += `<rect x="${12 + c * 92}" y="${14 + r * 58}" width="86" height="50" rx="6" fill="${fill || 'rgba(14,59,44,.08)'}"/>`;
    }
    const plan = el('div', `left:520px;top:700px;width:400px;height:440px;border-radius:18px;background:${C.creme};box-shadow:20px 30px 60px rgba(0,0,0,.45);transform-origin:50% 100%`,
      `<svg width="400" height="440" viewBox="0 0 400 440">${cells}</svg>`);
    const btn = el('div', `left:90px;top:1230px;height:124px;padding:0 48px 0 34px;border-radius:70px;background:${C.amar};display:flex;align-items:center;gap:22px;
      font:800 58px 'Bricolage';color:${C.verde};white-space:nowrap;transform-origin:30% 50%`,
      `<svg width="60" height="60" viewBox="0 0 60 60" fill="none" stroke="${C.verde}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M30 52 V10 M12 27 L30 9 L48 27"/></svg>LINK NO PERFIL`);
    scenes.push(t => {
      const p = i => ph(k, i);
      put(sup, vis(t, S.t0, S.t1 + 1), 0, 20 * (1 - eo(lin(t, S.t0, S.t0 + .4))));
      put(book, vis(t, S.t0 + .15, S.t1 + 1), 0, 120 * (1 - eo(lin(t, S.t0 + .15, S.t0 + .7))), 1, -4 * eo(lin(t, S.t0 + .15, S.t0 + .8)));
      put(plan, vis(t, p(1).t0, S.t1 + 1), 0, 120 * (1 - eo(lin(t, p(1).t0, p(1).t0 + .5))), 1, 3 * eo(lin(t, p(1).t0, p(1).t0 + .6)));
      const b0 = p(2).t0 - .1, pulse = t > b0 + .5 ? 1 + .045 * Math.max(0, Math.sin((t - b0 - .5) * 6.3)) : 1;
      put(btn, vis(t, b0, S.t1 + 1, .3), 0, 40 * (1 - eo(lin(t, b0, b0 + .4))), (.85 + .15 * back(lin(t, b0, b0 + .4))) * pulse);
    });
  }
}

window.renderAt = t => {
  put(selo, 1 - lin(t, TL.dur - .05, TL.dur));
  aviso.style.visibility = 'hidden';
  scenes.forEach(f => f(t));
  captions(t);
};
document.fonts.ready.then(() => { window.renderAt(0); window.__ready = true; });
})();
