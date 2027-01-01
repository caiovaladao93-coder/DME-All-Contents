// Gera a tabela A4 (PDF + PNG), a miniatura do vídeo, os eventos de som e a capa.  Uso: node scripts/exportar.js
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const D = path.join(__dirname, '..');
(async () => { const b = await chromium.launch(); let p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1240 / 794 });
  await p.goto('file://' + D + '/tabela.html'); await p.waitForTimeout(600);
  await p.pdf({ path: D + '/out/tabela-10mil-comecando-com-1.pdf', format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await p.screenshot({ path: D + '/out/tabela-10mil-comecando-com-1.png' });
  const q = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 300 / 794 }); await q.goto('file://' + D + '/tabela.html'); await q.waitForTimeout(600);
  await q.screenshot({ path: D + '/assets/t10r1.png' });
  p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + D + '/video.html'); await p.waitForFunction(() => window.__ready === true, null, { timeout: 20000 });
  fs.writeFileSync(D + '/data/eventos.json', JSON.stringify(await p.evaluate(() => window.__events)));
  await p.goto('file://' + D + '/capa.html'); await p.waitForTimeout(1200); await p.screenshot({ path: D + '/out/capa.png' }); await b.close(); console.log('ok'); })();
