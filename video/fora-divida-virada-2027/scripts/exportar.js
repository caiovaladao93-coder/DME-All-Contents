const { chromium } = require('playwright'); const fs = require('fs'); const D = process.argv[2];
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + D + '/video.html'); await p.waitForFunction(() => window.__ready === true || window.__events, null, { timeout: 20000 }).catch(() => {});
  await p.waitForTimeout(800); const ev = await p.evaluate(() => window.__events || null);
  fs.writeFileSync(D + '/data/eventos.json', JSON.stringify(ev)); console.log('eventos', ev && ev.length);
  await p.goto('file://' + D + '/capa.html'); await p.waitForTimeout(1200); await p.screenshot({ path: D + '/out/capa.png' }); await b.close(); })();
