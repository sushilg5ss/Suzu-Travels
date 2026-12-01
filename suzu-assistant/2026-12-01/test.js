// node test.js <js file | live> <tag>
const { chromium, devices } = require('playwright');
const fs = require('fs');
const [, , jsArg, tag] = process.argv;
const PHRASES = [
  'दिसंबर में मनाली 5 दिन फैमिली 25 हज़ार',
  'Kashmir honeymoon May',
  'char dham yatra 10 din',
  'Goa trip under 30k',
  'taxi delhi to shimla',
  'payment kaise karein',
  'is suzu registered',
  'talk to human',
  'asdf qwerty zzz',
  'kheerganga trek',
  'vaishno devi yatra',
  'dalhousie taxi',
  'refund milega kya',
  'Spiti trip 7 days',
  'taxi delhi to manali',
  '@car:SUV',
  '@date:tomorrow',
  'innova',
  'Kashmir honeymoon May',
  'tempo traveller 12 seater',
  'kal',
  'chandigarh to kasol taxi',
  'haridwar se rishikesh cab',
  'kalka taxi',
  'kalka to shimla taxi',
  'delhi to manali taxi',
  'Innova',
  '@date:weekend',
];
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const browser = await chromium.launch();
  const out = { tag, devices: {} };
  for (const [dname, opts] of [['desktop', { viewport: { width: 1440, height: 900 } }], ['pixel7', devices['Pixel 7']]]) {
    const ctx = await browser.newContext({ ...opts, serviceWorkers: 'block' });
    await ctx.addInitScript(() => {
      window.__beacons = [];
      navigator.sendBeacon = (u, d) => { const o = {}; try { for (const [k, v] of d.entries()) o[k] = String(v); } catch (e) {} window.__beacons.push({ u, o }); return true; };
    });
    const page = await ctx.newPage();
    const errors = []; page.on('pageerror', e => errors.push(String(e)));
    let ajax = 0;
    await page.route(/googletagmanager|google-analytics|googleadservices|doubleclick|facebook\.net|connect\.facebook|clarity\.ms|hotjar/, r => r.abort());
    await page.route(/admin-ajax\.php/, r => { ajax++; r.fulfill({ status: 200, contentType: 'application/json', body: '{"success":true}' }); });
    if (jsArg !== 'live') await page.route(/suzu-assistant\.js/, r => r.fulfill({ status: 200, contentType: 'application/javascript', body: fs.readFileSync(jsArg, 'utf8') }));
    await page.goto('https://suzutravels.com/?nc=' + Date.now(), { waitUntil: 'load', timeout: 90000 });
    await page.waitForFunction(() => window.SuzuAssistant, null, { timeout: 30000 });
    const ver = await page.evaluate(() => window.SuzuAssistant.version);
    await page.evaluate(() => window.SuzuAssistant.open());
    await sleep(1500);
    const res = [];
    for (const ph of PHRASES) {
      const before = await page.$$eval('#sz-sa .sa-log > *', n => n.length);
      if (ph.startsWith('@car:')) { const bs = await page.$$('#sz-sa [data-car="' + ph.slice(5) + '"]'); if (bs.length) await bs[bs.length - 1].click(); else { res.push({ ph, text: '(no car chip)' }); continue; } }
      else if (ph.startsWith('@date:')) { const bs = await page.$$('#sz-sa [data-cdate="' + ph.slice(6) + '"]'); if (bs.length) await bs[bs.length - 1].click(); else { res.push({ ph, text: '(no date chip)' }); continue; } }
      else { await page.fill('#sz-sa .sa-in input', ph); await page.press('#sz-sa .sa-in input', 'Enter'); }
      await sleep(2600);
      const r = await page.evaluate(b => {
        const nodes = [...document.querySelectorAll('#sz-sa .sa-log > *')].slice(b);
        return {
          text: nodes.filter(n => n.classList.contains('b')).map(n => n.innerText.replace(/\s+/g, ' ')).join(' | ').slice(0, 220),
          cards: nodes.flatMap(n => [...n.querySelectorAll('.sa-card b')].map(x => x.innerText)).slice(0, 3),
          links: nodes.flatMap(n => [...n.querySelectorAll('a')].map(a => a.getAttribute('href'))).filter(h => /\/cabs\/|\/payment|wa\.me|tel:|adventure|pilgrim|mountain|trek/.test(h || '')).slice(0, 4),
          chips: nodes.flatMap(n => [...n.querySelectorAll('.sa-chips button')].map(x => x.innerText)).slice(0, 6),
        };
      }, before);
      res.push({ ph, ...r });
    }
    const pick = await page.$$('#sz-sa [data-pick]');
    let lead = {};
    if (pick.length) {
      await pick[pick.length - 1].click(); await sleep(2500);
      const lf = await page.$('#sz-sa .sa-form');
      if (!lf) { const la = await page.$$('#sz-sa [data-act="lead"]'); if (la.length) { await la[la.length - 1].click(); await sleep(2000); } }
      await page.fill('#sz-sa #sa-nm', 'Test Agent');
      await page.fill('#sz-sa #sa-ph', '12345');
      await page.click('#sz-sa .sa-form button[type=submit]'); await sleep(600);
      lead.badMsg = await page.$eval('#sz-sa .sa-form .er', e => e.hidden ? '' : e.textContent).catch(() => 'n/a');
      lead.beaconsAfterBad = await page.evaluate(() => window.__beacons.length);
      await page.fill('#sz-sa #sa-ph', '+91 98765 43210');
      await page.click('#sz-sa .sa-form button[type=submit]'); await sleep(2500);
      lead.beacons = await page.evaluate(() => window.__beacons.map(b => ({ u: b.u, action: b.o.action, dest: (b.o.destination || '').slice(0, 110), td: b.o.travel_date, cabline: ((b.o.message||'').split('\n').find(l=>l.startsWith('Cab route'))||''), contact: b.o.contact || b.o.phone || b.o.whatsapp, ver: /v\d+\.\d+/.exec(b.o.message || '') && /v\d+\.\d+/.exec(b.o.message)[0] })));
    }
    lead.ajaxFetches = ajax;
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    const small = await page.evaluate(() => [...document.querySelectorAll('#sz-sa button, #sz-sa input, #sz-sa .sa-chips a')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height && getComputedStyle(e).visibility !== 'hidden' && r.height < 43.5 && !e.closest('.sa-bub'); }).map(e => e.tagName + '.' + e.className + ' ' + Math.round(e.getBoundingClientRect().height)));
    await page.screenshot({ path: `shot-${tag}-${dname}.png` });
    out.devices[dname] = { ver, errors, overflow, small: small.slice(0, 8), lead, res };
    await ctx.close();
  }
  await browser.close();
  fs.writeFileSync(`res-${tag}.json`, JSON.stringify(out, null, 1));
})().catch(e => { console.error(e); process.exit(1); });
