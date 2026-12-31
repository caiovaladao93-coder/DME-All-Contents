// Gera capa/t15.png: a tabela de 15 mil a dois com alguns quadradinhos pintados nas duas cores (ilustração).
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(__dirname, '../../../video/desafio-15mil-dupla/tabela.html')); await p.waitForTimeout(400);
  await p.evaluate(() => { let s = 7; const r = () => (s = (s * 9301 + 49297) % 233280) / 233280;
    document.querySelectorAll('.c').forEach((c, i) => { if (i < 110 && r() < .62) c.style.background = r() < .5 ? '#5FD39A' : '#F4C95D'; }); });
  await p.screenshot({ path: path.join(__dirname, 't15.png') }); await b.close();
})();
