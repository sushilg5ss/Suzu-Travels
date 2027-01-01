const { chromium } = require('playwright');
const slug = process.argv[2];
(async () => {
  const b = await chromium.launch();
  const res = {};
  for (const [w, h, bust] of [[1366, 900, true], [390, 844, false]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, isMobile: w < 500, hasTouch: w < 500 });
    const p = await ctx.newPage();
    const errs = [];
    p.on('pageerror', e => errs.push(e.message.slice(0, 120)));
    const url = `https://suzutravels.com/adventure/${slug}/` + (bust ? `?v=${Date.now()}` : '');
    await p.goto(url, { waitUntil: 'load', timeout: 90000 });
    await p.waitForTimeout(3000);
    const r = await p.evaluate(async () => {
      const hero = document.querySelector('.sza-hero video');
      const t0 = hero ? hero.currentTime : null;
      await new Promise(r => setTimeout(r, 1500));
      const nav = document.querySelector('.sza-nav');
      const out = {
        hero: hero ? { rs: hero.readyState, t0, t1: hero.currentTime, paused: hero.paused, poster: !!hero.poster } : null,
        sw: document.documentElement.scrollWidth, vw: window.innerWidth,
        h1: document.querySelectorAll('h1').length,
        broken: [...document.querySelectorAll('.sza img')].filter(i => i.complete && i.naturalWidth === 0 && i.loading !== 'lazy').map(i => i.src.slice(-60)),
        height: document.documentElement.scrollHeight,
        navPos: nav ? getComputedStyle(nav).position : null,
      };
      // anchors
      const links = nav ? [...nav.querySelectorAll('a[href^="#"]')] : [];
      out.anchors = [];
      for (const a of links) {
        const id = a.getAttribute('href').slice(1);
        const el = document.getElementById(id);
        if (!el) { out.anchors.push([id, 'MISSING']); continue; }
        el.scrollIntoView();
        window.scrollBy(0, -140);
        await new Promise(r => setTimeout(r, 250));
        out.anchors.push([id, Math.round(el.getBoundingClientRect().top), Math.round(nav.getBoundingClientRect().top)]);
      }
      window.scrollTo(0, 0);
      // videos anywhere
      out.videos = [...document.querySelectorAll('.sza video')].map(v => [v.currentSrc.split('/').slice(-2).join('/'), v.readyState]);
      return out;
    });
    // scroll through to trigger lazy videos then re-check
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } window.scrollTo(0, 0); });
    await p.waitForTimeout(2500);
    r.videosAfter = await p.evaluate(() => [...document.querySelectorAll('.sza video')].map(v => [v.currentSrc.split('/').slice(-1)[0], v.readyState]));
    r.brokenAfter = await p.evaluate(() => [...document.querySelectorAll('.sza img')].filter(i => i.complete && i.naturalWidth === 0).map(i => i.src.slice(-60)));
    r.errs = errs;
    await p.screenshot({ path: `shot_${slug}_${w}.png`, fullPage: true });
    await p.screenshot({ path: `hero_${slug}_${w}.png` });
    res[w] = r;
    await ctx.close();
  }
  console.log(JSON.stringify(res));
  await b.close();
})();
