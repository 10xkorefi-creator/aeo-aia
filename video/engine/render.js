// Deterministic frame renderer for comp.html: seeks the page's timeline and screenshots each frame.
//
//   node render.js <comp.html> <outDir> [--query "mode=tall&short=0"] [--from s] [--to s] [--workers 4] [--w px --h px]
//        frames: <outDir>/00000.jpg ... numbered by absolute frame index round(t*30)
//   node render.js <comp.html> <outDir> --times 1.2,5,33.4 [--query ...]     stills, t0001.20.jpg ...
//   node render.js <comp.html> --info [--query ...]                           one JSON line: window.TIMING
//   node render.js <comp.html> --check [--query ...]                          layout gate, exit 1 on any problem
//   node render.js <thumb.html> <outDir> --thumb                              <outDir>/thumbnail.png, 1280x720
//
// Playwright is the machine's pre-installed copy (require('playwright')); nothing to install.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const argv = process.argv.slice(2), html = argv[0];
  const FLAGS = ['info', 'check', 'thumb'];
  const out = argv[1] && !argv[1].startsWith('--') ? argv[1] : null;
  const rest = argv.slice(out ? 2 : 1);
  const has = k => rest.includes('--' + k);
  const arg = (k, d) => { const i = rest.indexOf('--' + k); return i >= 0 && !FLAGS.includes(k) ? rest[i + 1] : d; };
  if (!html) { console.error('usage: node render.js <html> <outDir> [options]  (see the top of this file)'); process.exit(2); }
  const query = (arg('query', '') || '').replace(/^\?/, '');
  const tall = /(^|&)mode=tall(&|$)/.test(query);
  const thumb = has('thumb');
  const W = +arg('w', thumb ? 1280 : tall ? 1080 : 1920), H = +arg('h', thumb ? 720 : tall ? 1920 : 1080);
  const fps = +arg('fps', 30), workers = +arg('workers', 4);
  if (out) fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files', '--force-color-profile=srgb'] });
  const url = 'file://' + path.resolve(html) + (query ? '?' + query : '');
  const fail = async msg => { console.error(msg); await browser.close(); process.exit(1); };
  const open = async () => {
    const ctx = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    page.on('pageerror', e => { if (!/SPEC ERRORS/.test(e.message)) console.error('PAGEERR', e.message); });
    page.on('console', m => { if (m.type() === 'error') console.error('CONSOLE', m.text()); });
    await page.goto(url);
    try { await page.evaluate(() => window.ready); } catch (e) { await fail(String(e.message || e).replace(/^.*?SPEC ERRORS/s, 'SPEC ERRORS').split('\n').filter(l => !/^\s+at /.test(l)).join('\n')); }
    return page;
  };

  if (thumb) {
    if (!out) await fail('--thumb needs an output folder');
    const page = await open();
    await page.screenshot({ path: path.join(out, 'thumbnail.png'), type: 'png' });
    console.log(path.join(out, 'thumbnail.png'));
    await browser.close(); return;
  }
  const first = await open();
  const TIMING = await first.evaluate(() => window.TIMING);

  if (has('info')) { console.log(JSON.stringify(TIMING)); await browser.close(); return; }

  if (has('check')) {
    const cues = await first.evaluate(() => window.CUE_T);
    const set = new Set();
    for (let t = TIMING.T0 + 0.25; t < TIMING.T1; t += 0.5) set.add(Math.round(t * 100) / 100);
    for (const c of cues) for (const d of [0.45, 0.9]) { const t = Math.round((c + d) * 100) / 100; if (t > TIMING.T0 && t < TIMING.T1) set.add(t); }
    TIMING.ST.forEach((s, i) => { const t = Math.round((s + TIMING.DUR[i] - 0.1) * 100) / 100; if (t > TIMING.T0 && t < TIMING.T1) set.add(t); });
    if (TIMING.TE > TIMING.T1) set.add(Math.round((TIMING.T1 + 1.5) * 100) / 100);
    // the half second around a scene change is a cross-fade: skip it
    const mid = t => TIMING.ST.some((s, i) => i > 0 && t > s - 0.58 && t < s + 0.15);
    const seen = new Set(); let n = 0;
    for (const t of [...set].sort((a, b) => a - b)) {
      if (mid(t)) continue;
      const r = await first.evaluate(async t => { await window.seek(t); return { k: window.sceneAt(t, 0.25) + 1, p: window.CHECK() }; }, t);
      for (const p of r.p) { const key = r.k + '|' + p; if (seen.has(key)) continue; seen.add(key); n++; console.log(`CHECK scene=${r.k} t=${t.toFixed(2)} ${p}`); }
    }
    if (!n) console.log('CHECK ok');
    await browser.close(); process.exit(n ? 1 : 0);
  }

  if (!out) await fail('an output folder is needed');
  const times = arg('times');
  if (times) {
    for (const t of times.split(',').map(Number)) {
      await first.evaluate(t => window.seek(t), t);
      await first.screenshot({ path: path.join(out, 't' + t.toFixed(2).padStart(7, '0') + '.jpg'), type: 'jpeg', quality: 88 });
    }
    await browser.close(); return;
  }
  const END = await first.evaluate(() => window.END);
  const f0 = Math.round(+arg('from', TIMING.T0) * fps), f1 = Math.round(+arg('to', END) * fps);
  const pages = [first]; for (let i = 1; i < workers; i++) pages.push(await open());
  let done = 0; const t0 = Date.now();
  await Promise.all(pages.map(async (page, wi) => {
    for (let f = f0 + wi; f < f1; f += workers) {
      await page.evaluate(t => window.seek(t), f / fps);
      await page.screenshot({ path: path.join(out, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 96 });
      if (++done % 300 === 0) console.log(done, '/', f1 - f0, ((Date.now() - t0) / 1000).toFixed(0) + 's');
    }
  }));
  console.log('frames', done, 'first', f0, 'last', f1 - 1, ((Date.now() - t0) / 1000).toFixed(0) + 's');
  await browser.close();
})();
