// Screen capture helper for the test app. Used by a small flow script written for each video.
//
//   const app = require(process.env.REPO + '/scripts/video/app.js');
//   (async () => {
//     const s = await app.start(process.argv[2]);          // work folder; logs in if needed
//     await s.go('/bank');                                  // path only; the address comes from the environment
//     await s.shot('bank_list');                            // -> <work>/shots/bank_list.png (3200x1800)
//     await s.box('list.upload', s.page.getByText('Upload Statement', { exact: true }));   // -> <work>/boxes.json
//     await s.done();
//   })();
//
// The address and login come from AIA_TEST_URL, AIA_TEST_EMAIL and AIA_TEST_PASSWORD if they are set, otherwise from the
// private bucket `agent-private` (service role only; the network proxy adds the key). They are never printed
// and must never be written into a file in the repository, a screenshot name or the video.
// Clicks on anything labelled "Sync" are blocked in the page, so nothing can be posted to Tally by accident.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');

exports.start = async (work) => {
  const names = ['AIA_TEST_URL', 'AIA_TEST_EMAIL', 'AIA_TEST_PASSWORD'];
  if (!names.every((n) => process.env[n])) {
    try {
      const out = require('child_process').execFileSync('curl', ['-s', '-m', '30', 'https://qmaphtslnvvifkzmbrvh.supabase.co/storage/v1/object/agent-private/video-agent.json',
        '-H', 'apikey: dummy', '-H', 'Authorization: Bearer dummy'], { encoding: 'utf8' });
      const got = JSON.parse(out);
      for (const n of names) if (!process.env[n] && got[n]) process.env[n] = got[n];
    } catch (e) { /* reported just below */ }
  }
  const base = (process.env.AIA_TEST_URL || '').replace(/\/+$/, '');
  if (!names.every((n) => process.env[n])) { console.log('STOP: test app login was not found in the environment or the private store'); process.exit(2); }
  fs.mkdirSync(path.join(work, 'shots'), { recursive: true });
  const stateFile = path.join(work, '.state.json'), boxFile = path.join(work, 'boxes.json');
  const browser = await chromium.launch();
  const guard = () => document.addEventListener('click', (e) => {
    const b = e.target.closest && e.target.closest('button,a,[role=button],[role=menuitem]');
    if (b && /\bsync\b/i.test(b.innerText || '')) { e.stopImmediatePropagation(); e.preventDefault(); console.warn('blocked a click on a Sync control'); }
  }, true);
  const open = async () => {
    const ctx = await browser.newContext({ storageState: fs.existsSync(stateFile) ? stateFile : undefined, viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
    await ctx.addInitScript(guard);
    return ctx;
  };
  let ctx = await open(), page = await ctx.newPage();
  const loginForm = async () => (await page.locator('input[type=password]').count()) > 0;
  await page.goto(base + '/', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(6000);
  if (await loginForm()) {
    await page.locator('input[type=email], input[name=email], input[placeholder*="mail" i]').first().fill(process.env.AIA_TEST_EMAIL);
    await page.locator('input[type=password]').first().fill(process.env.AIA_TEST_PASSWORD);
    await Promise.all([page.waitForLoadState('networkidle', { timeout: 30000 }).catch(() => {}), page.locator('input[type=password]').first().press('Enter')]);
    await page.waitForTimeout(6000);
    if (await loginForm()) { console.log('STOP: the test app did not accept the login'); await browser.close(); process.exit(2); }
    await ctx.storageState({ path: stateFile });
  }
  const boxes = fs.existsSync(boxFile) ? JSON.parse(fs.readFileSync(boxFile, 'utf8')) : {};
  const s = {
    page, browser,
    go: async (p, wait = 7000) => { await page.goto(base + p, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(wait); },
    wait: (ms) => page.waitForTimeout(ms),
    // where we are, without the address
    where: () => { try { return new URL(page.url()).pathname; } catch (e) { return ''; } },
    // what is on the page, for finding your way: visible text, buttons and test ids
    look: async (max = 2500) => {
      const text = (await page.evaluate(() => (document.querySelector('main') || document.body).innerText)).replace(/\n+/g, ' | ').slice(0, max);
      const buttons = await page.locator('button:visible, a:visible').evaluateAll((els) => els.map((e) => (e.innerText || '').trim().replace(/\s+/g, ' ')).filter((t) => t && t.length < 40).slice(0, 80));
      const ids = await page.locator('[data-testid]:visible').evaluateAll((els) => [...new Set(els.map((e) => e.getAttribute('data-testid')))].slice(0, 80));
      return { path: s.where(), text, buttons: [...new Set(buttons)], testids: ids };
    },
    shot: async (name) => {
      if (!/^[a-z0-9_]+$/.test(name)) throw new Error('shot names: lowercase letters, digits and underscore');
      await page.screenshot({ path: path.join(work, 'shots', name + '.png') });
      console.log('shot', name);
    },
    // a small copy to look at while finding your way (not used in the video)
    peek: async (name) => { await page.screenshot({ path: path.join(work, 'peek_' + name + '.jpg'), type: 'jpeg', quality: 60, scale: 'css' }); console.log('peek', name); },
    // record where an element is, as [x, y, w, h] in page pixels, under a dotted name such as "review.rows.3.ledger"
    box: async (name, locator) => {
      let r = null; try { r = await locator.first().boundingBox({ timeout: 4000 }); } catch (e) {}
      if (!r) { console.log('box', name, 'NOT FOUND'); return null; }
      const v = [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)];
      const parts = name.split('.'); let o = boxes;
      for (const k of parts.slice(0, -1)) o = o[k] = (o[k] && typeof o[k] === 'object' && !Array.isArray(o[k])) ? o[k] : {};
      o[parts[parts.length - 1]] = v;
      fs.writeFileSync(boxFile, JSON.stringify(boxes, null, 1));
      console.log('box', name, JSON.stringify(v));
      return v;
    },
    done: async () => { await ctx.storageState({ path: stateFile }); await browser.close(); },
  };
  return s;
};
