// Deterministic frame renderer: seeks the page's timeline and screenshots each frame.
// usage: node render.js <index.html> <outDir> [--times 1.2,5,...] [--fps 30] [--workers 4] [--from s] [--to s]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [html, out, ...rest] = process.argv.slice(2);
  const arg = (k, d) => { const i = rest.indexOf('--' + k); return i >= 0 ? rest[i + 1] : d; };
  const fps = +arg('fps', 30), workers = +arg('workers', 4);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files', '--force-color-profile=srgb'] });
  const url = 'file://' + path.resolve(html);
  const open = async () => {
    const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    page.on('pageerror', e => console.error('PAGEERR', e.message));
    page.on('console', m => { if (m.type() === 'error') console.error('CONSOLE', m.text()); });
    await page.goto(url); await page.evaluate(() => window.ready);
    return page;
  };
  const times = arg('times');
  if (times) {
    const page = await open();
    for (const t of times.split(',').map(Number)) {
      await page.evaluate(t => window.seek(t), t);
      await page.screenshot({ path: path.join(out, 't' + t.toFixed(2).padStart(7, '0') + '.jpg'), type: 'jpeg', quality: 88 });
    }
    await browser.close(); return;
  }
  const first = await open();
  const END = await first.evaluate(() => window.END);
  const f0 = Math.round(+arg('from', 0) * fps), f1 = Math.round(+arg('to', END) * fps);
  const pages = [first]; for (let i = 1; i < workers; i++) pages.push(await open());
  let done = 0; const t0 = Date.now();
  await Promise.all(pages.map(async (page, wi) => {
    for (let f = f0 + wi; f < f1; f += workers) {
      await page.evaluate(t => window.seek(t), f / fps);
      await page.screenshot({ path: path.join(out, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 96 });
      if (++done % 300 === 0) console.log(done, '/', f1 - f0, ((Date.now() - t0) / 1000).toFixed(0) + 's');
    }
  }));
  console.log('frames', done, ((Date.now() - t0) / 1000).toFixed(0) + 's');
  await browser.close();
})();
