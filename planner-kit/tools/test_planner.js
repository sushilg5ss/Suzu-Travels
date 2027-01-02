// Headless test: node tools/test_planner.js <url> <outdir>
const { chromium, devices } = require('playwright');
(async () => {
  const url = process.argv[2], out = process.argv[3] || '/tmp/tp';
  require('fs').mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const res = {};
  for (const [name, opts] of [['desktop', { viewport: { width: 1440, height: 900 } }], ['phone', devices['Pixel 7']]]) {
    const ctx = await browser.newContext(opts); const page = await ctx.newPage();
    const errs = []; page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await page.route('**/admin-ajax.php', r => r.fulfill({ status: 200, body: '{}' }));
    await page.addInitScript(() => { navigator.sendBeacon = () => true; window.print = () => { window.__printed = (window.__printed || 0) + 1; }; });
    await page.goto(url, { waitUntil: 'load' });
    await page.screenshot({ path: `${out}/${name}-1-hero.png` });
    const r = {};
    // template via chip
    await page.click('#q-quick [data-tpl="shimla-manali"]');
    await page.waitForTimeout(1800);
    r.days = await page.$$eval('.tl-day', x => x.length);
    r.price = await page.textContent('#price .big');
    r.title = await page.textContent('#m-title');
    r.geoLoaded = await page.evaluate(() => SuzuTripPlanner.geo());
    r.routePts = await page.evaluate(() => { const p = document.querySelector('#rm .route'); return p ? (p.getAttribute('d') || '').split('L').length : 0; });
    await page.screenshot({ path: `${out}/${name}-2-plan.png`, fullPage: false });
    await page.screenshot({ path: `${out}/${name}-2b-full.png`, fullPage: true });
    // add stop via suggestion
    await page.click('#b-sugg [data-add]');
    await page.waitForTimeout(400);
    r.stopsAfterAdd = await page.$$eval('#b-stops li[data-i]', x => x.length);
    // optimise + tier
    await page.click('#b-opt'); await page.click('#b-tiers [data-t="luxury"]'); await page.waitForTimeout(300);
    r.luxPrice = await page.textContent('#price .big');
    // play
    await page.click('#m-play'); await page.waitForTimeout(2500);
    await page.screenshot({ path: `${out}/${name}-3-play.png` });
    await page.click('#m-play');
    // mata template
    await page.evaluate(() => SuzuTripPlanner.load('nau-devi')); await page.waitForTimeout(1200);
    r.mata = { days: await page.$$eval('.tl-day', x => x.length), price: await page.textContent('#price .big'), warns: await page.$$eval('.warn', x => x.map(y => y.textContent)) };
    await page.screenshot({ path: `${out}/${name}-4-mata.png` });
    // spiti in Dec -> season warning
    await page.evaluate(() => { SuzuTripPlanner.load('spiti-circuit'); }); await page.waitForTimeout(800);
    r.spiti = { sub: await page.textContent('#m-sub'), warns: await page.$$eval('.warn', x => x.map(y => y.textContent)) };
    // v0.5 templates: new regions price sanity
    r.v05 = {};
    for (const id of ['golden-triangle', 'rajasthan-royal', 'kumaon-kainchi', 'auli-chopta', 'ladakh-grand', 'agra-mathura']) {
      await page.evaluate((x) => SuzuTripPlanner.load(x), id); await page.waitForTimeout(700);
      r.v05[id] = { days: await page.$$eval('.tl-day', x => x.length), price: await page.textContent('#price .big'), km: await page.textContent('#m-sub'), warns: (await page.$$eval('.warn', x => x.map(y => y.textContent))).length };
    }
    await page.screenshot({ path: `${out}/${name}-4b-rajasthan.png`, fullPage: true });
    await page.evaluate(() => SuzuTripPlanner.load('shimla-manali')); await page.waitForTimeout(800);
    // v1.1 budget fit
    r.budget = {};
    for (const b of [16000, 30000, 200000, 2000]) {
      await page.fill('#b-bud', String(b)); await page.click('#b-fit'); await page.waitForTimeout(400);
      r.budget[b] = { tier: await page.$eval('#b-tiers [aria-pressed="true"]', x => x.dataset.t), meal: await page.inputValue('#b-meal'), price: await page.textContent('#price .big'), msg: await page.textContent('#b-bud-msg') };
    }
    await page.screenshot({ path: `${out}/${name}-4c-budget.png` });
    // v1.2 budget fit with an oversized car -> switches to 'Best for group'
    await page.selectOption('#b-veh', 'tempo'); await page.waitForTimeout(300);
    const tempoPrice = await page.textContent('#price .big');
    await page.fill('#b-bud', '25000'); await page.click('#b-fit'); await page.waitForTimeout(400);
    r.budgetCar = { tempoPrice, veh: await page.inputValue('#b-veh'), tier: await page.$eval('#b-tiers [aria-pressed="true"]', x => x.dataset.t), meal: await page.inputValue('#b-meal'), price: await page.textContent('#price .big'), msg: await page.textContent('#b-bud-msg') };
    await page.screenshot({ path: `${out}/${name}-4d-budget-car.png` });
    await page.selectOption('#b-veh', 'auto'); await page.waitForTimeout(200);
    await page.click('#b-tiers [data-t="deluxe"]'); await page.selectOption('#b-meal', 'MAP'); await page.waitForTimeout(300);
    // v1.3 compare 2 plans
    await page.click('#price [data-cmp="keep"]'); await page.waitForTimeout(300);
    const aPrice = await page.textContent('#price .big');
    await page.click('#b-tiers [data-t="luxury"]'); await page.waitForTimeout(400);
    r.compare = { aPrice, bPrice: await page.textContent('#price .big'), rows: await page.$$eval('#price .cmp tr', x => x.length), diffRows: await page.$$eval('#price .cmp tr.df td:first-child', x => x.map(y => y.textContent)), msg: await page.textContent('#price .cmp-d') };
    await page.screenshot({ path: `${out}/${name}-4e-compare.png` });
    await page.$eval('#price .cmp', el => el.scrollIntoView()); await page.screenshot({ path: `${out}/${name}-4f-compare-card.png` });
    await page.click('#price [data-cmp="swap"]'); await page.waitForTimeout(400);
    r.compare.afterSwap = { tier: await page.$eval('#b-tiers [aria-pressed="true"]', x => x.dataset.t), price: await page.textContent('#price .big'), msg: await page.textContent('#price .cmp-d') };
    // lead + pdf
    await page.click('#price [data-act="pdf"]'); await page.waitForTimeout(300);
    await page.fill('#ld-name', 'TEST Claude'); await page.fill('#ld-ph', '9876543210'); await page.click('#ld-go'); await page.waitForTimeout(600);
    await page.waitForTimeout(2200);
    r.printed = await page.evaluate(() => window.__printed || 0);
    r.doc = await page.evaluate(() => { const d = document.querySelector('#doc'); return { len: d.innerHTML.length, tips: /Good to know/.test(d.innerHTML), route: /Route at a glance/.test(d.innerHTML), qr: !!d.querySelector('#doc-qr img, #doc-qr canvas'), nums: /112/.test(d.innerHTML) }; });
    await page.emulateMedia({ media: 'print' }); await page.screenshot({ path: `${out}/${name}-6-pdf.png`, fullPage: true }); await page.emulateMedia({ media: 'screen' });
    r.lead = await page.evaluate(() => window.__tpLastLead && window.__tpLastLead.destination);
    r.compareInLead = await page.evaluate(() => /Also compared \(Plan A\): .*Luxury/.test((window.__tpLastLead || {}).message || ''));
    r.budgetInLead = await page.evaluate(() => /Guest budget: ₹25,000 per adult/.test((window.__tpLastLead || {}).message || ''));
    // share link round-trip
    await page.click('#price [data-act="share"]'); await page.waitForTimeout(400);
    const link = await page.inputValue('#sh-url'); r.linkLen = link.length;
    await page.screenshot({ path: `${out}/${name}-5-share.png` });
    const p2 = await ctx.newPage(); await p2.route('**/admin-ajax.php', r => r.fulfill({ status: 200, body: '{}' })); await p2.addInitScript(() => { navigator.sendBeacon = () => true; window.print = () => { window.__printed = (window.__printed || 0) + 1; }; }); await p2.goto(link, { waitUntil: 'load' }); await p2.waitForTimeout(1200);
    r.roundTrip = await p2.textContent('#m-title');
    // v:1 link (old format) — winter Manali (Rohtang left out) + Kedarnath with 1 night (2-night warning)
    const v1 = (o) => Buffer.from(JSON.stringify(o)).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
    const base = url.split('#')[0];
    const p3 = await ctx.newPage();
    await p3.goto(base + '#t=' + v1({ v: 1, s: 'chandigarh', e: 'chandigarh', d: '2027-01-12', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['manali', 3]], x: [], tp: '' }), { waitUntil: 'load' }); await p3.waitForTimeout(1200);
    r.winter = { title: await p3.textContent('#m-title'), rohtangInPlan: (await p3.$$eval('.tl-day', x => x.map(y => y.textContent).join(' '))).includes('Rohtang'), warns: await p3.$$eval('.warn', x => x.map(y => y.textContent)) };
    // v1.9: winter passes — Kunzum re-route via Kinnaur, Manali–Leh / Zojila fly-in warnings, no false alarm on the Kinnaur winter-Spiti road
    r.passes = {};
    for (const [key, st, l] of [
      ['kunzumDec', { s: 'chandigarh', e: 'chandigarh', d: '2026-12-10', p: [['manali', 2], ['kaza', 2]] }],
      ['kunzumJul', { s: 'chandigarh', e: 'chandigarh', d: '2027-07-10', p: [['manali', 2], ['kaza', 2]] }],
      ['kinnaurDec', { s: 'chandigarh', e: 'chandigarh', d: '2026-12-10', p: [['shimla', 1], ['kalpa', 1], ['tabo', 1], ['kaza', 2], ['nako', 1]] }],
      ['lehDec', { s: 'chandigarh', e: 'chandigarh', d: '2026-12-10', p: [['manali', 2], ['leh', 2]] }],
      ['zojilaFeb', { s: 'jammu', e: 'jammu', d: '2027-02-10', p: [['srinagar', 2], ['kargil', 1], ['leh', 2]] }],
      ['zojilaJun', { s: 'jammu', e: 'jammu', d: '2027-06-10', p: [['srinagar', 2], ['kargil', 1], ['leh', 2]] }],
      ['kunzumDecHi', { s: 'chandigarh', e: 'chandigarh', d: '2026-12-10', p: [['manali', 2], ['kaza', 2]] }, 'hi'],
    ]) {
      const o = Object.assign({ v: 1, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', x: [], tp: '' }, st); if (l) o.l = l;
      await p3.goto('about:blank'); await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
      await p3.goto(base + '#t=' + v1(o), { waitUntil: 'load' }); await p3.waitForTimeout(1200);
      const warns = await p3.$$eval('.warn', x => x.map(y => y.textContent));
      r.passes[key] = { km: await p3.textContent('#m-stat'), pass: warns.filter(t => /Kunzum|Zojila|Manali – Leh|कुंज़ुम|ज़ोजिला|मनाली – लेह/.test(t)) };
    }
    await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    await p3.goto(base + '?k=1#t=' + v1({ v: 1, s: 'dehradun', e: 'dehradun', d: '2027-05-20', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['guptkashi', 1], ['badrinath', 1]], x: [], tp: '' }), { waitUntil: 'load' }); await p3.waitForTimeout(1200);
    r.kedar = (await p3.$$eval('.warn', x => x.map(y => y.textContent))).filter(t => t.includes('Kedarnath'));
    // v0.6: Navratri crowd note (Katra in Chaitra Navratri 2027) and none outside Navratri
    await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1({ v: 1, s: 'jammu', e: 'jammu', d: '2027-04-08', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['katra', 2]], x: [], tp: '' }), { waitUntil: 'load' }); await p3.waitForTimeout(1200);
    r.navratri = (await p3.$$eval('.warn', x => x.map(y => y.textContent))).filter(t => t.includes('Navratri'));
    await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1({ v: 1, s: 'chandigarh', e: 'chandigarh', d: '2027-02-10', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['chintpurni', 1]], x: [], tp: '' }), { waitUntil: 'load' }); await p3.waitForTimeout(1200);
    r.noNavratri = { title: await p3.textContent('#m-title'), n: (await p3.$$eval('.warn', x => x.map(y => y.textContent))).filter(t => t.includes('Navratri')).length };
    // v1.5: weekly closed days — Viceregal Lodge / Bhuri Singh Museum never on a Monday
    r.closedDays = {};
    for (const [nm, d, place, n, l] of [['shimlaMon', '2027-01-10', 'shimla', 3], ['shimlaTue', '2027-01-11', 'shimla', 3], ['chambaMon', '2027-01-10', 'chamba', 3], ['delhiMon', '2027-01-11', 'delhi', 3], ['shimla2Mon', '2027-01-10', 'shimla', 2], ['shimla2MonHi', '2027-01-10', 'shimla', 2, 'hi']]) {
      const st = { v: 1, s: 'chandigarh', e: 'chandigarh', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [[place, n]], x: [], tp: '' }; if (l) st.l = l;
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent));
      r.closedDays[nm] = { days: days.map(t => t.replace(/\s+/g, ' ').slice(0, 260)), warns: (await p3.$$eval('.warn', x => x.map(y => y.textContent))).filter(t => /closed on Mondays|सोमवार को बंद/.test(t)) };
    }
    // v1.6: Amarnath Yatra (Baltal) — template moves date into Jul–Aug, darshan on a full local day, permit warning; 1-night + Oct + Hindi warnings
    r.amarnath = {};
    await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
    await p3.evaluate(() => SuzuTripPlanner.load('amarnath-baltal')); await p3.waitForTimeout(1200);
    r.amarnath.tpl = { title: await p3.textContent('#m-title'), sub: await p3.textContent('#m-sub'), price: await p3.textContent('#price .big'), days: (await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 200)))), warns: await p3.$$eval('.warn', x => x.map(y => y.textContent)) };
    await p3.screenshot({ path: `${out}/${name}-4e-amarnath.png`, fullPage: true });
    for (const [nm, d, n, l] of [['oneNight', '2027-07-12', 1], ['october', '2026-10-20', 2], ['hindi', '2027-07-12', 1, 'hi']]) {
      const st = { v: 1, s: 'jammu', e: 'jammu', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['srinagar', 1], ['baltal', n], ['srinagar', 1]], x: [], tp: '' }; if (l) st.l = l;
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      r.amarnath[nm] = { warns: (await p3.$$eval('.warn', x => x.map(y => y.textContent))).filter(t => /Amarnath|Baltal|अमरनाथ|बालटाल/.test(t)), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
    }
    // v1.7: Amarnath Pahalgam route (Chandanwari → Sheshnag → Panchtarni → cave → Baltal)
    await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
    await p3.evaluate(() => SuzuTripPlanner.load('amarnath-pahalgam')); await p3.waitForTimeout(1200);
    r.amarnath.pahalgam = { title: await p3.textContent('#m-title'), sub: await p3.textContent('#m-sub'), price: await p3.textContent('#price .big'), days: (await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 260)))), warns: await p3.$$eval('.warn', x => x.map(y => y.textContent)) };
    r.amarnath.pahalgam.ok = r.amarnath.pahalgam.days.some(t => /Panchtarni → Amarnath cave → Baltal/.test(t) && /car/.test(t)) && !r.amarnath.pahalgam.warns.some(t => /Keep 2 nights at Baltal|long drive/.test(t)) && r.amarnath.pahalgam.days.some(t => /Night in Sheshnag camp/.test(t));
    await p3.screenshot({ path: `${out}/${name}-4f-amarnath-pahalgam.png`, fullPage: true });
    for (const [nm, n, nb, l] of [['pOneNight', 1, 1], ['pNoBaltal', 2, 0], ['pHindi', 2, 1, 'hi']]) {
      const pp = [['pahalgam', 1], ['chandanwari', n]]; if (nb) pp.push(['baltal', nb]); pp.push(['srinagar', 1]);
      const st = { v: 1, s: 'jammu', e: 'jammu', d: '2027-07-12', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: pp, x: [], tp: '' }; if (l) st.l = l;
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      r.amarnath[nm] = { warns: (await p3.$$eval('.warn', x => x.map(y => y.textContent))).filter(t => /Amarnath|Baltal|Pahalgam|अमरनाथ|बालटाल|पहलगाम/.test(t)), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      if (l) { r.amarnath[nm].days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 220))); r.amarnath[nm].englishLeft = r.amarnath[nm].days.join(' ').match(/Trek|Panchtarni camp|Sheshnag camp|car goes|Start before dawn|yatra tents/g) || []; await p3.screenshot({ path: `${out}/${name}-4g-amarnath-pahalgam-hi.png`, fullPage: true }); }
    }
    // v1.8: Kashi – Prayagraj – Ayodhya (UP pilgrim circuit)
    await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
    await p3.evaluate(() => SuzuTripPlanner.load('kashi-ayodhya')); await p3.waitForTimeout(1200);
    r.kashi = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days: (await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 240)))), warns: await p3.$$eval('.warn', x => x.map(y => y.textContent)), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
    r.kashi.ok = r.kashi.days.length === 6 && /Kashi Vishwanath/.test(r.kashi.days.join(' ')) && /Ram Janmabhoomi/.test(r.kashi.days.join(' ')) && /Sangam/.test(r.kashi.days.join(' ')) && !r.kashi.overflow;
    await p3.screenshot({ path: `${out}/${name}-4h-kashi.png`, fullPage: true });
    { // Anand Bhawan never on a Monday; Hindi leaves no English sight name
      const st = { v: 1, s: 'varanasi', e: 'varanasi', d: '2026-11-15', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['varanasi', 1], ['prayagraj', 1], ['ayodhya', 1]], x: [], tp: '', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      r.kashi.hi = { days: await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 240))), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.kashi.hi.englishLeft = r.kashi.hi.days.join(' ').match(/Kashi Vishwanath|Ganga Aarti|Sangam|Hanuman|Anand Bhawan|Ram Janmabhoomi|Saryu|Sarnath/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4i-kashi-hi.png`, fullPage: true });
    }
    { // v3.5: Lucknow fly-in → Ayodhya → Prayagraj → Kashi (one-way), EN + HI
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('lucknow-ayodhya-kashi')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 240)));
      r.lucknow = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.lucknow.ok = days.length === 6 && /Lucknow/.test(days[0]) && /Ayodhya/.test(days[0]) && /Varanasi/.test(days[days.length - 1]) && /Ram Janmabhoomi/.test(days.join(' ')) && !r.lucknow.overflow;
      await p3.screenshot({ path: `${out}/${name}-4j-lucknow.png`, fullPage: true });
      const st = { v: 1, s: 'lucknow', e: 'lucknow', d: '2026-12-12', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['lucknow', 1], ['ayodhya', 1]], x: [], tp: '', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 300)));
      r.lucknow.hi = { days: hd, englishLeft: hd.join(' ').match(/Imambara|Rumi Darwaza|Hazratganj|Ambedkar|Lucknow/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v3.6: Kashi → Bodh Gaya & Gaya (one-way, fly out Gaya), EN + HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('kashi-bodhgaya')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 300)));
      r.bodhgaya = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.bodhgaya.ok = days.length === 5 && /Varanasi/.test(days[0]) && /Bodh Gaya/.test(days[days.length - 1]) && /Mahabodhi/.test(days.join(' ')) && /Sarnath/.test(days.join(' ')) && !r.bodhgaya.overflow;
      await p3.screenshot({ path: `${out}/${name}-4k-bodhgaya.png`, fullPage: true });
      const st = { v: 1, s: 'varanasi', e: 'bodhgaya', d: '2026-12-12', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['varanasi', 1], ['bodhgaya', 2]], x: [], tp: '', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 300)));
      r.bodhgaya.hi = { days: hd, englishLeft: hd.join(' ').match(/Mahabodhi|Bodhi Tree|Vishnupad|Sujata|Great Buddha|Bodh Gaya/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v3.7: Buddhist circuit Varanasi → Bodh Gaya → Rajgir & Nalanda → Patna (one-way), EN + HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('buddhist-circuit')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 400)));
      r.buddhist = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.buddhist.ok = days.length === 7 && /Varanasi/.test(days[0]) && /Patna/.test(days[days.length - 1]) && /Nalanda Mahavihara/.test(days.join(' ')) && /Mahabodhi/.test(days.join(' ')) && !r.buddhist.overflow;
      await p3.screenshot({ path: `${out}/${name}-4l-buddhist.png`, fullPage: true });
      const st = { v: 1, s: 'bodhgaya', e: 'patna', d: '2026-12-15', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['bodhgaya', 1], ['rajgir', 2]], x: [], tp: '', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 400)));
      r.buddhist.hi = { days: hd, englishLeft: hd.join(' ').match(/Nalanda|Rajgir|Vishwa Shanti|Brahmakund|Xuanzang|Pawapuri|Patna Sahib|Bihar Museum|Golghar/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v3.8: Adi Kailash & Om Parvat (Kathgodam → Jageshwar → Dharchula → Gunji 2N → Dharchula → Almora → Kathgodam), EN + HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('adi-kailash')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 400)));
      const warns = await p3.evaluate(() => document.body.innerText);
      r.adik = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.adik.ok = days.length === 7 && /Kathgodam/.test(days[0]) && /Adi Kailash darshan/.test(days.join(' ')) && /Om Parvat/.test(days.join(' ')) && /Inner Line Permit/.test(warns) && !/Keep 2 nights at Gunji/.test(warns) && !r.adik.overflow;
      await p3.screenshot({ path: `${out}/${name}-4m-adikailash.png`, fullPage: true });
      const st = { v: 1, s: 'kathgodam', e: 'kathgodam', d: '2027-05-20', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['dharchula', 1], ['gunji', 1]], x: [], tp: '', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 400)));
      const hw = await p3.evaluate(() => document.body.innerText);
      r.adik.hi = { days: hd, warn2: /गुंजी \(लगभग 3,200 मीटर\) में 2 रातें/.test(hw), englishLeft: (hd.join(' ') + hw).match(/Inner Line Permit|Adi Kailash darshan|Om Parvat view|Jolingkong|Kuti village|Keep 2 nights/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v3.9: Sikkim & Darjeeling (Siliguri → Gangtok 3N → Pelling 2N → Darjeeling 2N → Siliguri), EN + HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('sikkim-darjeeling')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 400)));
      r.sikkim = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.sikkim.ok = days.length === 8 && /Siliguri/.test(days[0]) && /Gangtok/.test(days[0]) && /Tsomgo Lake/.test(days.join(' ')) && /Tiger Hill/.test(days.join(' ')) && /Pemayangtse/.test(days.join(' ')) && !r.sikkim.overflow;
      await p3.screenshot({ path: `${out}/${name}-4n-sikkim.png`, fullPage: true });
      const st = { v: 1, s: 'siliguri', e: 'siliguri', d: '2027-04-12', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['gangtok', 2], ['darjeeling', 2]], x: [], tp: '', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 400)));
      r.sikkim.hi = { days: hd, englishLeft: hd.join(' ').match(/Tsomgo|Nathu La|Tiger Hill|Batasia|Rumtek|Enchey|Happy Valley|Padmaja|Siliguri|Gangtok|Darjeeling|Protected area|Bagdogra airport|Sikkim-registered/g) || [], zooThu: /गुरु[^]*पद्मजा/.test(hd[3] || ''), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
      // v4.0: Nathu La paired with Tsomgo on open days; never on Mon/Tue (not even in 'also possible')
      const nl = async (d) => { const q = { v: 1, s: 'siliguri', e: 'siliguri', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['gangtok', 2]], x: [], tp: '' }; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(q), { waitUntil: 'load' }); await p3.waitForTimeout(900); return p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' '))); };
      const sun = await nl('2027-04-10'), tue = await nl('2027-04-12');
      r.sikkim.nathula = { sunPaired: /Tsomgo Lake[^]*Nathu La/.test(sun[1] || ''), tueNone: !/Nathu La Pass/.test(tue.join(' ')) };
      r.sikkim.nathula.ok = r.sikkim.nathula.sunPaired && r.sikkim.nathula.tueNone;
    }
    { // v4.1: North Sikkim (Siliguri → Gangtok 2N → Lachung 2N → Gangtok 1N → Darjeeling 2N → Siliguri), EN + HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('sikkim-north')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 500)));
      const warns = await p3.evaluate(() => document.body.innerText);
      r.nsk = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.nsk.ok = /Yumthang Valley[^]*Zero Point/.test(days[3] || '') && days.length === 8 && /Siliguri/.test(days[0]) && /Lachung/.test(days.join(' ')) && /Yumthang Valley/.test(days.join(' ')) && /Zero Point/.test(days.join(' ')) && /North Sikkim \(Lachung, Yumthang, Zero Point\) is a protected area/.test(warns) && !/Stay at least one night in Gangtok before Lachung/.test(warns) && !r.nsk.overflow;
      await p3.screenshot({ path: `${out}/${name}-4o-northsikkim.png`, fullPage: true });
      const st = { v: 1, s: 'siliguri', e: 'siliguri', d: '2027-04-14', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['lachung', 2], ['gangtok', 2]], x: [], tp: '', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 500)));
      const hw = await p3.evaluate(() => document.body.innerText);
      r.nsk.hi = { days: hd, warn2: /लाचुंग से पहले कम से कम एक रात गंगटोक/.test(hw), englishLeft: (hd.join(' ') + hw).match(/Yumthang Valley &|Zero Point \(|Lachung Monastery|protected area|Stay at least one night|Rhododendrons/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.nsk.hi.ok = r.nsk.hi.warn2 && !r.nsk.hi.englishLeft.length && !r.nsk.hi.overflow;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v4.2: Kerala (Kochi 1N → Munnar 2N → Thekkady 1N → Alleppey houseboat 1N → Kochi), EN + HI, Mattancherry closed Fridays
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('kerala-classic')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 600)));
      r.kerala = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.kerala.ok = days.length === 6 && /Kochi/.test(days[0]) && /Eravikulam National Park/.test(days.join(' ')) && /Periyar Lake boat ride/.test(days.join(' ')) && /Backwater houseboat cruise/.test(days[4] || '') && /Kochi/.test(days[5] || '') && !r.kerala.overflow;
      await p3.screenshot({ path: `${out}/${name}-4p-kerala.png`, fullPage: true });
      const st = { v: 1, s: 'kochi', e: 'kochi', d: '2027-01-15', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['kochi', 1], ['munnar', 2], ['thekkady', 1], ['alleppey', 1]], x: [], tp: 'kerala-classic', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 600)));
      r.kerala.hi = { days: hd, friNoPalace: !/मट्टनचेरी/.test(hd[0] || ''), englishLeft: hd.join(' ').match(/Fort Kochi|Mattancherry|Eravikulam|Mattupetty|Tea Museum|Periyar Lake|houseboat cruise|Cochin International|Kumily|Check-in about/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.kerala.hi.ok = r.kerala.hi.friNoPalace && !r.kerala.hi.englishLeft.length && !r.kerala.hi.overflow;
      r.kerala.ok = r.kerala.ok && r.kerala.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v4.4: South Kerala (Kochi 1N → Munnar 2N → Thekkady 1N → Alleppey 1N → Varkala 1N → Kovalam 2N → Trivandrum), EN + HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('kerala-south')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      r.keralaSouth = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.keralaSouth.ok = days.length === 9 && /Kochi/.test(days[0]) && /Varkala/.test(days.join(' ')) && /Kovalam/.test(days.join(' ')) && /Trivandrum/.test(days[8] || '') && !r.keralaSouth.overflow;
      await p3.screenshot({ path: `${out}/${name}-4p-kerala-south.png`, fullPage: true });
      const st = { v: 1, s: 'kochi', e: 'trivandrum', d: '2027-01-18', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['kochi', 1], ['munnar', 2], ['thekkady', 1], ['alleppey', 1], ['varkala', 1], ['kovalam', 2]], x: [], tp: 'kerala-south', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      r.keralaSouth.hi = { days: hd, englishLeft: hd.join(' ').match(/Varkala|Kovalam|Trivandrum|Padmanabhaswamy|Napier|Vizhinjam|Poovar|Kanyakumari|Papanasam|Sivagiri|Kappil|Janardhana|Hawa beach/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.keralaSouth.hi.ok = hd.length === 9 && !r.keralaSouth.hi.englishLeft.length && !r.keralaSouth.hi.overflow;
      r.keralaSouth.ok = r.keralaSouth.ok && r.keralaSouth.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v4.5: Kerala backwaters to Kanyakumari (Kochi → Kumarakom → Alleppey → Varkala → Kovalam → Kanyakumari → Trivandrum), sunrise slot, palace never on Monday, HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('kerala-kanyakumari')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      r.kanyakumari = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.kanyakumari.ok = days.length === 7 && /Kochi/.test(days[0]) && /Kumarakom/.test(days[1] || '') && /Sunset about .*Vembanad/.test(days[1] || '') && /Kanyakumari/.test(days.join(' ')) && /Vivekananda Rock Memorial/.test((days[5] || '').split('Also possible')[0]) && /sunrise/i.test(days[5] || '') && /Afternoon: Vivekananda/.test(days[5] || '') && /Trivandrum/.test(days[6] || '') && !r.kanyakumari.overflow;
      await p3.screenshot({ path: `${out}/${name}-4q-kanyakumari.png`, fullPage: true });
      // Sun 17 Jan 27 start → Kanyakumari night = Fri 22, drop day Sat 23 (palace open); Mon 18 Jan 27 start → drop day Sun 24; Tue 12 Jan 27 start → drop day Mon 18 → no palace on Monday
      const st = { v: 1, s: 'kochi', e: 'trivandrum', d: '2027-01-12', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['kochi', 1], ['kumarakom', 1], ['alleppey', 1], ['varkala', 1], ['kovalam', 1], ['kanyakumari', 1]], x: [], tp: 'kerala-kanyakumari', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      r.kanyakumari.hi = { days: hd, monNoPalace: !/पद्मनाभपुरम/.test(hd[6] || ''), englishLeft: hd.join(' ').match(/Afternoon|Evening|Ferry|Kanyakumari|Kumarakom|Vivekananda|Thiruvalluvar|Padmanabhapuram|Triveni|Gandhi Mandapam|Vembanad|Pathiramanal|Bird Sanctuary/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.kanyakumari.hi.ok = hd.length === 7 && r.kanyakumari.hi.monNoPalace && !r.kanyakumari.hi.englishLeft.length && !r.kanyakumari.hi.overflow;
      r.kanyakumari.ok = r.kanyakumari.ok && r.kanyakumari.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v4.6: Tamil Nadu temple tour (Madurai 1N → Rameswaram 2N → Kanyakumari 1N → Trivandrum), dropdown groups (Kerala/Goa/Sikkim/Bihar/TN places present), HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('tn-rameswaram')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      const opts = await p3.evaluate(() => ({ end: [...document.querySelectorAll('#b-end option')].map(o => o.value), hotel: [...document.querySelectorAll('#h-place option')].map(o => o.value), cab: [...document.querySelectorAll('#c-to option')].map(o => o.value), groups: [...document.querySelectorAll('#h-place optgroup')].map(g => g.label) }));
      r.tamil = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, groups: opts.groups, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.tamil.dropdowns = ['munnar', 'kovalam', 'southgoa', 'gangtok', 'bodhgaya', 'rameswaram', 'kanyakumari'].every(id => opts.hotel.includes(id) && opts.cab.includes(id) && opts.end.includes(id));
      r.tamil.ok = days.length === 5 && /Madurai/.test(days[0]) && /Meenakshi/.test(days[0] + days[1]) && /Rameswaram/.test(days[1] || '') && /Ramanathaswamy/.test(days.slice(1, 3).join(' ')) && /Dhanushkodi/.test(days.slice(1, 3).join(' ')) && /Kanyakumari/.test(days[3] || '') && /Trivandrum/.test(days[4] || '') && r.tamil.dropdowns && opts.groups.includes('Tamil Nadu') && !r.tamil.overflow;
      await p3.screenshot({ path: `${out}/${name}-4r-tamil.png`, fullPage: true });
      const st = { v: 1, s: 'madurai', e: 'trivandrum', d: '2027-01-15', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['madurai', 1], ['rameswaram', 2], ['kanyakumari', 1]], x: [], tp: 'tn-rameswaram', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      r.tamil.hi = { days: hd, englishLeft: hd.join(' ').match(/Afternoon|Evening|Madurai|Rameswaram|Meenakshi|Ramanathaswamy|Dhanushkodi|Arichal|Pamban|Kalam|Agni|Theertham|Nayakkar|Teppakulam|Gandhi Memorial/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.tamil.hi.ok = hd.length === 5 && !r.tamil.hi.englishLeft.length && !r.tamil.hi.overflow;
      r.tamil.ok = r.tamil.ok && r.tamil.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v4.7: Kodaikanal — Madurai 1N → Kodaikanal 2N → Rameswaram 2N → Madurai, EN + HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('tn-kodai')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      r.kodai = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.kodai.ok = days.length === 6 && /Kodaikanal/.test(days[1] || '') && /Kodai Lake|Coaker|Pillar Rocks/.test(days.slice(1, 4).join(' ')) && /Rameswaram/.test(days[3] || '') && /Ramanathaswamy/.test(days.slice(3, 5).join(' ')) && /Madurai/.test(days[5] || '') && !r.kodai.overflow;
      await p3.screenshot({ path: `${out}/${name}-4s-kodai.png`, fullPage: true });
      const st = { v: 1, s: 'madurai', e: 'madurai', d: '2027-01-15', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['madurai', 1], ['kodaikanal', 2], ['rameswaram', 2]], x: [], tp: 'tn-kodai', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      r.kodai.hi = { days: hd, englishLeft: hd.join(' ').match(/Afternoon|Evening|Kodaikanal|Kodai|Coaker|Bryant|Pillar|Guna|Pine Forest|Dolphin|Vattakanal|Silver Cascade|Kurinji|Madurai|Rameswaram/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.kodai.hi.ok = hd.length === 6 && !r.kodai.hi.englishLeft.length && !r.kodai.hi.overflow;
      r.kodai.ok = r.kodai.ok && r.kodai.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v4.8: Ooty — Coimbatore → Ooty 3N → Kodaikanal 2N → Madurai, EN + HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('tn-ooty-kodai')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      r.ooty = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.ooty.ok = days.length === 6 && /Coimbatore/.test(days[0]) && /Ooty/.test(days[0]) && /Botanical Garden|Doddabetta|Ooty Lake/.test(days.slice(0, 3).join(' ')) && /toy train|Coonoor|Pykara/.test(days.slice(1, 3).join(' ')) && /Kodaikanal/.test(days[3] || '') && /Kodai Lake|Coaker|Pillar Rocks/.test(days.slice(3, 5).join(' ')) && /Madurai/.test(days[5] || '') && !r.ooty.overflow;
      await p3.screenshot({ path: `${out}/${name}-4t-ooty.png`, fullPage: true });
      const st = { v: 1, s: 'coimbatore', e: 'madurai', d: '2027-01-15', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['ooty', 3], ['kodaikanal', 2]], x: [], tp: 'tn-ooty-kodai', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      r.ooty.hi = { days: hd, englishLeft: hd.join(' ').match(/Afternoon|Evening|Ooty|Udhagamandalam|Coimbatore|Coonoor|Botanical|Doddabetta|Pykara|Rose Garden|toy train|Nilgiri|Adiyogi|Marudamalai|Kodaikanal|Kodai|Madurai/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.ooty.hi.ok = hd.length === 6 && !r.ooty.hi.englishLeft.length && !r.ooty.hi.overflow;
      r.ooty.ok = r.ooty.ok && r.ooty.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v4.9: Karnataka — Bengaluru → Coorg 2N → Mysuru 1N → Ooty 2N → Coimbatore + Mysuru & Coorg round trip, dropdown group, HI (Tue 12 Jan 27: no zoo)
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 700)));
      await p3.evaluate(() => SuzuTripPlanner.load('kar-mysuru-coorg')); await p3.waitForTimeout(1200);
      const short = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('kar-coorg-ooty')); await p3.waitForTimeout(1200);
      const days = await grab(), groups = await p3.$$eval('#h-place optgroup', x => x.map(g => g.label));
      r.karnataka = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, short, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.karnataka.ok = short.days.length === 5 && /Chamundi|Brindavan/.test(short.days[1]) && /Mysuru Palace/.test(short.days.join(' ')) && /Coorg/.test(short.days[2]) && days.length === 6 && /Coorg/.test(days[0]) && /Abbey Falls|Dubare|Bylakuppe|Talakaveri/.test(days[1]) && /Mysuru/.test(days[2]) && /Mysuru Palace/.test(days[2] + days[3]) && /Ooty/.test(days[3]) && /Coimbatore/.test(days[5]) && groups.includes('Karnataka') && !r.karnataka.overflow;
      r.karnataka.ctlInside = await p3.evaluate(() => [...document.querySelectorAll('.stop .ctl')].every(c => c.getBoundingClientRect().right <= c.closest('.stops').getBoundingClientRect().right + 1));
      r.karnataka.ok = r.karnataka.ok && r.karnataka.ctlInside;
      await p3.screenshot({ path: `${out}/${name}-4u-karnataka.png`, fullPage: true });
      const st = { v: 1, s: 'bengaluru', e: 'bengaluru', d: '2027-01-12', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['mysuru', 2], ['coorg', 2]], x: [], tp: 'kar-mysuru-coorg', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await grab();
      r.karnataka.hi = { days: hd, price: await p3.textContent('#price .big'), tueNoZoo: !/चिड़ियाघर/.test(hd[0]), englishLeft: hd.join(' ').match(/Afternoon|Evening|Kempegowda|Bangalore|Bengaluru|Mysuru|Coorg|Madikeri|Palace|Brindavan|Chamund|Srirangapatna|Philomena|Zoo|Raja|Abbey|Namdroling|Dubare|Talakaveri|Lalbagh|Cubbon/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.karnataka.hi.ok = hd.length === 5 && r.karnataka.hi.tueNoZoo && !r.karnataka.hi.englishLeft.length && !r.karnataka.hi.overflow;
      r.karnataka.ok = r.karnataka.ok && r.karnataka.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.0: Madhya Pradesh — Ujjain 2N → Omkareshwar 1N (4D) + with Maheshwar 2N & Mandu (6D), dropdown group, HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 800)));
      await p3.evaluate(() => SuzuTripPlanner.load('mp-mahakal')); await p3.waitForTimeout(1200);
      const short = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('mp-mahakal-maheshwar')); await p3.waitForTimeout(1200);
      const days = await grab(), groups = await p3.$$eval('#h-place optgroup', x => x.map(g => g.label));
      r.mp = { short, days, price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.mp.ok = short.days.length === 4 && /Mahakaleshwar Jyotirlinga/.test(short.days.slice(0, 2).join(' ')) && /Omkareshwar Jyotirlinga/.test(short.days.slice(2).join(' ')) && days.length === 6 && /Mandu/.test(days[4].split('Also possible')[0]) && /Indore/.test(days[5]) && groups.includes('Madhya Pradesh') && !r.mp.overflow;
      await p3.screenshot({ path: `${out}/${name}-4v-mp.png`, fullPage: true });
      const st = { v: 1, s: 'indore', e: 'indore', d: '2027-01-19', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['ujjain', 2], ['omkareshwar', 1], ['maheshwar', 2]], x: [], tp: 'mp-mahakal-maheshwar', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await grab();
      r.mp.hi = { days: hd, price: await p3.textContent('#price .big'), englishLeft: hd.join(' ').match(/[A-Za-z]{4,}/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.mp.hi.ok = hd.length === 6 && !r.mp.hi.englishLeft.length && !r.mp.hi.overflow;
      r.mp.ok = r.mp.ok && r.mp.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.4: Odisha — Bhubaneswar round trips (3D, 6D), Anasara / Rath Yatra 2027 closure with date edges, Nandankanan Mondays; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'bhubaneswar', e: 'bhubaneswar', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const long = [['bhubaneswar', 2], ['konark', 0], ['puri', 3]], shortP = [['konark', 0], ['puri', 2]], J = /Snana Purnima/, W = (o, re) => o.warns.some(t => re.test(t)), M = o => o.days.map(t => t.split('Also possible')[0]).join(' | ');
      const jan = await open('2027-01-19', long), mon = await open('2027-01-17', long), b18 = await open('2027-06-16', shortP), a19 = await open('2027-06-19', shortP), l16 = await open('2027-07-15', shortP), a17 = await open('2027-07-17', shortP);
      await p3.evaluate(() => SuzuTripPlanner.load('od-puri-konark')); await p3.waitForTimeout(900); const short = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('od-puri-chilika')); await p3.waitForTimeout(900);
      const groups = await p3.$$eval('#h-place optgroup', x => x.map(g => g.label)); await p3.screenshot({ path: `${out}/${name}-4z-odisha.png`, fullPage: true });
      const hi = await open('2027-06-30', long, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4z-odisha-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]);
      const checks = { len: jan.days.length === 6 && short.days.length === 3, lingaraj: /Lingaraj/.test(m[0]), caves: /Udayagiri/.test(m[1]), konark: /Konark Sun Temple/.test(m[2]) && /Puri beach/.test(m[2]), jagannath: /Jagannath Temple darshan/.test(m[3]), chilika: /Chilika/.test(m[4]),
        zooMon: !/Nandankanan/.test(M(mon)), janNo: !W(jan, J), before: !W(b18, J) && /Jagannath Temple darshan/.test(M(b18)), closed: W(a19, J) && !/Jagannath Temple darshan/.test(M(a19)), last: W(l16, J) && !/Jagannath Temple darshan/.test(M(l16)), konarkText: /Stop at Konark — Konark Sun Temple on the way/.test(m[2]), after: !W(a17, J) && /Jagannath Temple darshan/.test(M(a17)), group: groups.includes('Odisha'), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.odisha = { checks, jan, a19, short, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.9: Statue of Unity (Ekta Nagar), Ahmedabad round trip; statue never on a Monday; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'ahmedabad', e: 'ahmedabad', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const so = [['ektanagar', 2]];
      const fri = await open('2027-01-15', so);   // Fri → Sat full day → Sun back
      const sun = await open('2027-01-17', so);   // Sun → Mon full day (statue closed) → Tue back
      await p3.screenshot({ path: `${out}/${name}-4ze-sou.png`, fullPage: true });
      await p3.evaluate(() => SuzuTripPlanner.load('guj-statue-of-unity')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      const hi = await open('2027-01-15', so, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4ze-sou-hi.png`, fullPage: true });
      const m = fri.days.map(t => t.split('Also possible')[0]), ms = sun.days.map(t => t.split('Also possible')[0]);
      const checks = { len: fri.days.length === 3 && tpl.days.length === 3, statue: /Statue of Unity & viewing gallery/.test(m[0] + m[1]), safari: /Jungle Safari/.test(m[0] + m[1] + m[2]), aarti: /Narmada Maha Aarti/.test(m[0] + m[1]), noMon: !/Statue of Unity & viewing gallery/.test(ms[1]), hi: !hi.englishLeft.length && !hi.overflow, overflow: !fri.overflow };
      r.sou = { checks, fri, sun, tpl, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v6.0: Vadodara hub + Pavagadh Mahakali Mata (visit on the way back), Navratri crowd note, Laxmi Vilas never Monday; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1400)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'vadodara', e: 'vadodara', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const so = [['ektanagar', 2], ['pavagadh', 0]];
      const fri = await open('2027-01-15', so);
      await p3.screenshot({ path: `${out}/${name}-4zf-pavagadh.png`, fullPage: true });
      const nav = await open('2027-04-08', [['pavagadh', 1]]);
      const mon = await open('2027-01-17', [['pavagadh', 1]]);   // Sun → Mon back to Vadodara
      await p3.evaluate(() => SuzuTripPlanner.load('guj-vadodara-sou-pavagadh')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('guj-pavagadh-mahakali')); await p3.waitForTimeout(900); const tpl2 = { days: await grab(), price: await p3.textContent('#price .big') };
      const hi = await open('2027-01-15', so, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zf-pavagadh-hi.png`, fullPage: true });
      const m = fri.days.map(t => t.split('Also possible')[0]), mm = mon.days.map(t => t.split('Also possible')[0]);
      const checks = { len: fri.days.length === 3 && tpl.days.length === 3 && tpl2.days.length === 2, statue: /Statue of Unity & viewing gallery/.test(m[0] + m[1]), mahakali: /Mahakali \(Kalika\) Mata Temple/.test(m[2]), mahakali2: /Mahakali \(Kalika\) Mata Temple/.test(tpl2.days.join(' ')), navratri: nav.warns.some(w => /Navratri/.test(w) && /Pavagadh/.test(w)), noMonPalace: !/Laxmi Vilas Palace/.test(mm[1] || ''), hi: !hi.englishLeft.length && !hi.overflow, overflow: !fri.overflow };
      r.pavagadh = { checks, fri, nav: nav.warns, mon: mon.days, tpl, tpl2, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v6.2: Pune hub + Bhimashankar Jyotirlinga, Pune round trips, Trimbakeshwar dated closure still honoured; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1400)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'pune', e: 'pune', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const so = [['bhimashankar', 1], ['nashik', 2], ['shirdi', 1], ['aurangabad', 2]];
      const feb = await open('2027-02-10', so);
      await p3.screenshot({ path: `${out}/${name}-4zh-bhimashankar.png`, fullPage: true });
      const jan = await open('2027-01-10', so);
      await p3.evaluate(() => SuzuTripPlanner.load('mh-bhimashankar')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('mh-jyotirlinga-trail')); await p3.waitForTimeout(900); const tpl2 = { days: await grab(), price: await p3.textContent('#price .big') };
      const hi = await open('2027-02-10', so, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zh-bhimashankar-hi.png`, fullPage: true });
      const m = feb.days.map(t => t.split('Also possible')[0]);
      const checks = { len: feb.days.length === 7 && tpl.days.length === 2 && tpl2.days.length === 7, bhima: /Bhimashankar Jyotirlinga darshan/.test(m[0] + m[1]), tplBhima: /Bhimashankar Jyotirlinga darshan/.test(tpl.days.map(t => t.split('Also possible')[0]).join(' ')), trimbak: /Trimbakeshwar Jyotirlinga darshan/.test(m[1] + m[2]), grish: /Grishneshwar/.test(m.join(' ')), janShut: !/Trimbakeshwar Jyotirlinga darshan/.test(jan.days.map(t => t.split('Also possible')[0]).join(' ')), hi: !hi.englishLeft.length && !hi.overflow, overflow: !feb.overflow };
      r.bhimashankar = { checks, feb, jan: jan.days, tpl, tpl2, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v6.1: Ambaji Mata + Modhera Sun Temple (visit on the way), Ahmedabad round trips, Navratri note, ropeway note; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1400)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'ahmedabad', e: 'ahmedabad', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const so = [['mountabu', 2], ['ambaji', 1], ['modhera', 0]];
      const jan = await open('2027-01-15', so);
      await p3.screenshot({ path: `${out}/${name}-4zg-ambaji.png`, fullPage: true });
      const nav = await open('2027-04-08', [['ambaji', 1]]);
      await p3.evaluate(() => SuzuTripPlanner.load('guj-ambaji-modhera')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('guj-ambaji-mountabu')); await p3.waitForTimeout(900); const tpl2 = { days: await grab(), price: await p3.textContent('#price .big') };
      const hi = await open('2027-01-15', so, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zg-ambaji-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]), all = jan.days.join(' ');
      const checks = { len: jan.days.length === 4 && tpl.days.length === 3 && tpl2.days.length === 4, modhera: /Modhera Sun Temple/.test(m[3]), ambaji: /Arasuri Ambaji Mata Temple/.test(m[2] + m[3]), tplAmbaji: /Arasuri Ambaji Mata Temple/.test(tpl2.days.join(' ')), gabbar: /Gabbar Hill/.test(tpl.days[1].split('Also possible')[0]) && /ropeway is shut/.test(tpl.days.join(' ')), ambaji2: /Arasuri Ambaji Mata Temple/.test(tpl.days.slice(0, 2).map(t => t.split('Also possible')[0]).join(' ')), navratri: nav.warns.some(w => /Navratri/.test(w) && /Ambaji/.test(w)), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.ambaji = { checks, jan, nav: nav.warns, tpl, tpl2, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v6.3: Hubballi hub + Gokarna (Mahabaleshwar Atmalinga, beaches); Hampi – Badami – Gokarna → Hubballi; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'hubballi', e: 'hubballi', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const gk = [['gokarna', 2]];
      const jan = await open('2027-01-14', gk);
      await p3.screenshot({ path: `${out}/${name}-4zi-gokarna.png`, fullPage: true });
      await p3.evaluate(() => SuzuTripPlanner.load('kar-gokarna')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('kar-hampi-badami-gokarna')); await p3.waitForTimeout(900); const tpl2 = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.screenshot({ path: `${out}/${name}-4zi-gokarna-trail.png`, fullPage: true });
      const hi = await open('2027-01-14', gk, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zi-gokarna-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]); const m2 = tpl2.days.map(t => t.split('Also possible')[0]);
      const checks = { len: jan.days.length === 3 && tpl.days.length === 3 && tpl2.days.length === 7, temple: /Mahabaleshwar Temple/.test(m[0] + m[1]), beach: /Om beach|Kudle beach/.test(m.join(' ')), trailTemple: /Mahabaleshwar Temple/.test(m2[4] + m2[5]), trailVittala: /Vittala/.test(m2[0] + m2[1]), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.gokarna = { checks, jan, tpl, tpl2, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v6.4: Chikmagalur (Mullayanagiri, Belur & Halebidu), Bengaluru round trip; Goa & Gokarna Goa round trip; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'bengaluru', e: 'bengaluru', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const ck = [['chikmagalur', 2]];
      const jan = await open('2027-01-14', ck);
      await p3.screenshot({ path: `${out}/${name}-4zj-chikmagalur.png`, fullPage: true });
      await p3.evaluate(() => SuzuTripPlanner.load('kar-chikmagalur')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('goa-gokarna')); await p3.waitForTimeout(900); const tpl2 = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.screenshot({ path: `${out}/${name}-4zj-goa-gokarna.png`, fullPage: true });
      const hi = await open('2027-01-14', ck, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zj-chikmagalur-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]); const m2 = tpl2.days.map(t => t.split('Also possible')[0]);
      const checks = { len: jan.days.length === 3 && tpl.days.length === 3 && tpl2.days.length === 6, peak: /Mullayanagiri/.test(m.join(' ')), belur: /Belur|Halebidu/.test(m.join(' ')), goaTemple: /Mahabaleshwar Temple/.test(m2.join(' ')), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.chikmagalur = { checks, jan, tpl, tpl2, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v6.5: Murudeshwar (temple, Raja Gopura, Kollur Mookambika day), Hubballi round trip; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'hubballi', e: 'hubballi', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const mu = [['murudeshwar', 2]];
      const jan = await open('2027-01-14', mu);
      await p3.screenshot({ path: `${out}/${name}-4zk-murudeshwar.png`, fullPage: true });
      await p3.evaluate(() => SuzuTripPlanner.load('kar-gokarna-murudeshwar')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.screenshot({ path: `${out}/${name}-4zk-murudeshwar-trail.png`, fullPage: true });
      const hi = await open('2027-01-14', mu, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zk-murudeshwar-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]); const m2 = tpl.days.map(t => t.split('Also possible')[0]);
      const checks = { len: jan.days.length === 3 && tpl.days.length === 5, temple: /Murudeshwar Temple/.test(m.join(' ')), kollur: /Kollur Mookambika/.test(jan.days.join(' ')), trail: /Mahabaleshwar Temple/.test(m2.join(' ')) && /Murudeshwar Temple/.test(m2.join(' ')), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.murudeshwar = { checks, jan, tpl, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v6.6: Mangaluru hub + Udupi (Krishna Matha, Malpe, Kollur), Mangaluru round trip + coast to Goa; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'mangaluru', e: 'mangaluru', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const ud = [['udupi', 2]];
      const jan = await open('2027-01-14', ud);
      await p3.screenshot({ path: `${out}/${name}-4zl-udupi.png`, fullPage: true });
      await p3.evaluate(() => SuzuTripPlanner.load('kar-udupi-kollur-murudeshwar')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.screenshot({ path: `${out}/${name}-4zl-udupi-trail.png`, fullPage: true });
      await p3.evaluate(() => SuzuTripPlanner.load('kar-coast-to-goa')); await p3.waitForTimeout(900); const tpl2 = { days: await grab(), price: await p3.textContent('#price .big') };
      const hi = await open('2027-01-14', ud, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zl-udupi-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]); const m2 = tpl.days.map(t => t.split('Also possible')[0]); const m3 = tpl2.days.map(t => t.split('Also possible')[0]);
      const checks = { len: jan.days.length === 3 && tpl.days.length === 4 && tpl2.days.length === 6, krishna: /Sri Krishna Matha/.test(m.join(' ')), kollur: /Kollur Mookambika/.test(jan.days.join(' ')), trail: /Sri Krishna Matha/.test(m2.join(' ')) && /Murudeshwar Temple/.test(m2.join(' ')), goa: /Mahabaleshwar Temple/.test(m3.join(' ')), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.udupi = { checks, jan, tpl, tpl2, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v6.7: Dharmasthala + Kukke Subramanya, Mangaluru round trips (3D + 5D with Udupi); HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'mangaluru', e: 'mangaluru', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const dk = [['dharmasthala', 1], ['kukke', 1]];
      const jan = await open('2027-01-14', dk);
      await p3.screenshot({ path: `${out}/${name}-4zm-dharmasthala.png`, fullPage: true });
      await p3.evaluate(() => SuzuTripPlanner.load('kar-dharmasthala-kukke')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('kar-coastal-temples')); await p3.waitForTimeout(900); const tpl2 = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.screenshot({ path: `${out}/${name}-4zm-coastal-temples.png`, fullPage: true });
      const hi = await open('2027-01-14', dk, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zm-dharmasthala-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]); const m3 = tpl2.days.map(t => t.split('Also possible')[0]);
      const checks = { len: jan.days.length === 3 && tpl.days.length === 3 && tpl2.days.length === 5, manjunatha: /Manjunatha Swamy Temple/.test(m.join(' ')), kukke: /Kukke Sri Subrahmanya Temple/.test(m.join(' ')), trail: /Kukke Sri Subrahmanya/.test(m3.join(' ')) && /Manjunatha Swamy/.test(m3.join(' ')) && /Sri Krishna Matha/.test(m3.join(' ')), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.dharmasthala = { checks, jan, tpl, tpl2, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.8: Hampi + Badami (Aihole, Pattadakal), Bengaluru round trips; Kamalapura museum never on Friday; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'bengaluru', e: 'bengaluru', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const hb = [['hampi', 2], ['badami', 2]];
      const jan = await open('2027-01-14', hb);   // Thu → Hampi; Fri full day at Hampi (museum closed)
      await p3.screenshot({ path: `${out}/${name}-4zd-hampi.png`, fullPage: true });
      await p3.evaluate(() => SuzuTripPlanner.load('kar-hampi')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('kar-hampi-badami')); await p3.waitForTimeout(900); const tpl2 = { days: await grab(), price: await p3.textContent('#price .big') };
      const hi = await open('2027-01-14', hb, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zd-hampi-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]);
      const checks = { len: jan.days.length === 5 && tpl.days.length === 3 && tpl2.days.length === 5, vittala: /Vittala Temple/.test(m[0] + m[1]), virupaksha: /Virupaksha/.test(m[0] + m[1]), noFriMuseum: !/Archaeological Museum, Kamalapura/.test(m[1]), pattadakal: /Pattadakal/.test(m[2] + m[3]), aihole: /Aihole/.test(m[2] + m[3]), caves: /Badami cave temples/.test(m[2] + m[3]), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.hampi = { checks, jan, tpl, tpl2, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.7: Chidambaram on the Pondicherry → Thanjavur day; Vellore Golden Temple on the Tirupati → Tiruvannamalai day; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'chennai', e: 'chennai', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const gt = [['tirupati', 2], ['vellore', 0], ['tiruvannamalai', 1]];
      const jan = await open('2027-01-19', gt);
      await p3.evaluate(() => SuzuTripPlanner.load('ap-tirupati-golden-temple')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.screenshot({ path: `${out}/${name}-4zc-golden.png`, fullPage: true });
      await p3.evaluate(() => SuzuTripPlanner.load('tn-chennai-chola')); await p3.waitForTimeout(900); const chola = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.screenshot({ path: `${out}/${name}-4zc-chidambaram.png`, fullPage: true });
      const hi = await open('2027-01-19', gt, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zc-golden-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]), c = chola.days.map(t => t.split('Also possible')[0]);
      const checks = { len: jan.days.length === 4 && tpl.days.length === 4 && chola.days.length === 6, golden: /Sripuram Golden Temple/.test(m[2]), goldenStop: /Stop at Vellore/.test(m[2]), tiruvannamalai: /Arunachaleswarar/.test(m[2] + m[3]), tirumala: /Tirumala|Balaji|Venkateswara/.test(m[1]), chidambaram: /Thillai Nataraja/.test(c[1]) && /Stop at Chidambaram/.test(c[1]), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.vellore = { checks, jan, tpl, chola, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.6: Chola temples — Trichy (Srirangam) hub + Thanjavur; Trichy → Madurai 5D, Chennai → Madurai 6D; Saraswathi Mahal never on Wednesday; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'trichy', e: 'madurai', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const full = [['trichy', 1], ['thanjavur', 2], ['madurai', 1]];
      const jan = await open('2027-01-19', full);   // Tue start → Thanjavur days are Wed + Thu
      await p3.evaluate(() => SuzuTripPlanner.load('tn-chennai-chola')); await p3.waitForTimeout(900); const long = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('tn-chola-temples')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.screenshot({ path: `${out}/${name}-4zb-chola.png`, fullPage: true });
      const hi = await open('2027-01-19', full, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4zb-chola-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]), all = m.join(' | ');
      const checks = { len: jan.days.length === 5 && long.days.length === 6 && tpl.days.length === 5, srirangam: /Srirangam/.test(all), bigTemple: /Brihadeeswarar/.test(m[1]), srirangamDay1: /Srirangam/.test(m[0]), notWed: !/Saraswathi Mahal/.test(m[1]), libThu: /Saraswathi Mahal/.test(m[2]), darasuram: /Airavatesvara/.test(m[2]), meenakshi: /Meenakshi/.test(m[3] + m[4]), maduraiEnd: /Madurai/.test(m[4]), longPondy: /Pondicherry/.test(long.days.join(' ')), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.chola = { checks, jan, long, tpl, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.5: Pondicherry & Tiruvannamalai — Chennai round trips (5D, 3D); HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'chennai', e: 'chennai', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const full = [['mahabalipuram', 1], ['pondicherry', 2], ['tiruvannamalai', 1]];
      const jan = await open('2027-01-14', full);
      await p3.evaluate(() => SuzuTripPlanner.load('tn-pondy-weekend')); await p3.waitForTimeout(900); const short = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('tn-pondy-tiruvannamalai')); await p3.waitForTimeout(900); const tpl = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.screenshot({ path: `${out}/${name}-4za-pondy.png`, fullPage: true });
      const hi = await open('2027-01-14', full, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4za-pondy-hi.png`, fullPage: true });
      const m = jan.days.map(t => t.split('Also possible')[0]), all = m.join(' | ');
      const checks = { len: jan.days.length === 5 && short.days.length === 3 && tpl.days.length === 5, shore: /Shore Temple/.test(m[0]), promenade: /Promenade Beach/.test(all), auroville: /Auroville/.test(all), arunachala: /Arunachaleswarar/.test(m[3]) || /Arunachaleswarar/.test(m[4]), chennaiEnd: /Chennai/.test(m[4]), weekendPondy: /Pondicherry/.test(short.days.join(' ')), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.pondy = { checks, jan, short, tpl, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.3: Tirupati Balaji — Chennai round trips (3D, 4D), Vaikunta note only 20–29 Dec 2026, darshan-ticket note; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 1100)));
      const open = async (d, p, l) => { const st = { v: 1, s: 'chennai', e: 'chennai', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await p3.$$eval('#warns .warn', x => x.map(y => y.textContent)), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const full = [['mahabalipuram', 1], ['kanchipuram', 0], ['tirupati', 2], ['srikalahasti', 0]], V = /Vaikunta Dwara/, W = (o, re) => o.warns.some(t => re.test(t));
      const jan = await open('2027-01-18', full), dec = await open('2026-12-19', [['tirupati', 2]]), b18 = await open('2026-12-17', [['tirupati', 2]]), a29 = await open('2026-12-28', full), a30 = await open('2026-12-30', [['tirupati', 2]]);
      await p3.evaluate(() => SuzuTripPlanner.load('ap-tirupati')); await p3.waitForTimeout(900); const short = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('ap-tirupati-mahabalipuram')); await p3.waitForTimeout(900);
      const near = await p3.$$eval('#b-sugg .chip small', x => x.map(y => parseInt(y.textContent.replace(/,/g, ''), 10))); const groups = await p3.$$eval('#h-place optgroup', x => x.map(g => g.label)); await p3.screenshot({ path: `${out}/${name}-4y-tirupati.png`, fullPage: true });
      const hi = await open('2026-12-19', full, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4y-tirupati-hi.png`, fullPage: true });
      const main = jan.days.map(t => t.split('Also possible')[0]);
      const checks = { len: jan.days.length === 4 && short.days.length === 3, shore: /Shore Temple/.test(main[0]), kanchi: /Kamakshi Amman/.test(main[1]) && /Padmavathi/.test(main[1]), tirumala: /Tirumala Balaji/.test(main[2]) && /not part of this estimate/.test(main[2]), kalahasti: /Srikalahasti Temple/.test(main[3]),
        janNo: !W(jan, V), dec: W(dec, V), before: !W(b18, V), last: W(a29, V), after: !W(a30, V), near300: near.every(k => k <= 300), group: groups.includes('Andhra Pradesh'), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow };
      r.tirupati = { checks, jan, dec: dec.warns, short, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.2: Maharashtra — dated Trimbakeshwar closure (5 Dec 2026 – 31 Jan 2027), open in February, Ellora never on Tuesday, Kumbh note; HI
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 900)));
      const warns = () => p3.$$eval('#warns .warn', x => x.map(y => y.textContent));
      const open = async (d, p, l, e) => { const st = { v: 1, s: 'mumbai', e: e || 'mumbai', d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p, x: [] }; if (l) st.l = l; await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000); return { days: await grab(), warns: await warns(), price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) }; };
      const full = [['nashik', 2], ['shirdi', 1], ['aurangabad', 2]], T = /Trimbakeshwar Jyotirlinga/, C = /Trimbakeshwar temple is closed/;
      const jan = await open('2027-01-08', full), feb = await open('2027-02-10', full), edge = await open('2027-01-31', full), last = await open('2027-01-30', full);
      const via = await open('2027-01-08', [['nashik', 0], ['shirdi', 1]]), tue = await open('2027-02-12', full), kumbh = await open('2027-08-01', [['nashik', 2]]);
      await p3.evaluate(() => SuzuTripPlanner.load('mh-shirdi-trimbak')); await p3.waitForTimeout(900); const short = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('mh-shirdi-ellora')); await p3.waitForTimeout(900);
      const groups = await p3.$$eval('#h-place optgroup', x => x.map(g => g.label)); await p3.screenshot({ path: `${out}/${name}-4x-maharashtra.png`, fullPage: true });
      const hi = await open('2027-01-08', full, 'hi'); hi.englishLeft = (hi.days.join(' ') + hi.warns.join(' ')).match(/[A-Za-z]{4,}/g) || [];
      await p3.screenshot({ path: `${out}/${name}-4x-maharashtra-hi.png`, fullPage: true });
      const has = (o, re) => o.days.some(t => re.test(t)), W = (o, re) => o.warns.some(t => re.test(t));
      const checks = { janOut: !has(jan, T) && W(jan, C), febIn: has(feb, T) && !W(feb, C), edgeFeb1In: T.test(edge.days[1]) && !W(edge, C), lastOut: !has(last, T) && W(last, C), viaOut: !has(via, T) && W(via, C),
        tueNoEllora: !has(tue, /Ellora Caves/) && W(tue, /Ellora Caves.*closed on Tuesday/), grish: has(feb, /Grishneshwar/) && has(feb, /Ellora Caves/), shirdi: has(feb, /Sai Baba Samadhi/), kumbh: W(kumbh, /Kumbh Mela/) && !W(feb, /Kumbh Mela/), len: feb.days.length === 6 && short.days.length === 4, group: groups.includes('Maharashtra'), hi: !hi.englishLeft.length && !hi.overflow, overflow: !jan.overflow && !feb.overflow };
      r.maharashtra = { checks, jan, feb, tue: { days: tue.days, warns: tue.warns }, short, hi, ok: Object.values(checks).every(Boolean) };
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v5.1: Gujarat — Rajkot round trip (4D) + Ahmedabad round trip with Gir (6D); no jungle safari in July, no Devalia on Wednesday; HI
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      const grab = () => p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 900)));
      const main = a => a.map(t => t.split('Also possible')[0]);
      await p3.evaluate(() => SuzuTripPlanner.load('guj-dwarka-somnath')); await p3.waitForTimeout(1200);
      const short = { days: await grab(), price: await p3.textContent('#price .big') };
      await p3.evaluate(() => SuzuTripPlanner.load('guj-dwarka-somnath-gir')); await p3.waitForTimeout(1200);
      const days = await grab(), groups = await p3.$$eval('#h-place optgroup', x => x.map(g => g.label));
      const sm = main(short.days), dm = main(days);
      r.gujarat = { short, days, price: await p3.textContent('#price .big'), overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.gujarat.ok = sm.length === 4 && /Dwarkadhish Temple/.test(sm[0]) && /Nageshwar Jyotirlinga/.test(sm[1]) && /Beyt Dwarka/.test(sm[1]) && /Somnath Jyotirlinga/.test(sm[2]) && /Rajkot/.test(sm[3]) && dm.length === 6 && /Dwarkadhish Temple/.test(dm[1]) && /Somnath Jyotirlinga/.test(dm[2]) && /Gir jungle safari/.test(dm[4]) && /Ahmedabad/.test(dm[5]) && groups.includes('Gujarat') && !r.gujarat.overflow;
      await p3.screenshot({ path: `${out}/${name}-4w-gujarat.png`, fullPage: true });
      const st = { v: 1, s: 'ahmedabad', e: 'ahmedabad', d: '2027-07-10', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['dwarka', 2], ['somnath', 1], ['gir', 2]], x: [], tp: 'guj-dwarka-somnath-gir', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await grab();
      r.gujarat.hi = { days: hd, price: await p3.textContent('#price .big'), noJungleSafariJuly: !/गिर जंगल सफारी/.test(hd.join(' ')), noDevaliaWed: !/देवलिया/.test(hd[4].split('यह भी')[0]), englishLeft: hd.join(' ').match(/[A-Za-z]{4,}/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.gujarat.hi.ok = hd.length === 6 && r.gujarat.hi.noJungleSafariJuly && r.gujarat.hi.noDevaliaWed && !r.gujarat.hi.englishLeft.length && !r.gujarat.hi.overflow;
      r.gujarat.ok = r.gujarat.ok && r.gujarat.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v4.3: Goa (North Goa 3N → South Goa 2N → North Goa), EN + HI; Dudhsagar only Oct–May, union/tourist-taxi note
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(800);
      await p3.evaluate(() => SuzuTripPlanner.load('goa-beaches')); await p3.waitForTimeout(1200);
      const days = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 600)));
      const bw = await p3.evaluate(() => document.body.innerText);
      r.goa = { title: await p3.textContent('#m-title'), price: await p3.textContent('#price .big'), days, overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.goa.ok = days.length === 6 && /North Goa/.test(days[0]) && /Fort Aguada/.test(days.join(' ')) && /South Goa/.test(days.join(' ')) && /Palolem beach|Colva/.test(days.join(' ')) && /Kashmir, Ladakh and Goa/.test(bw) && !r.goa.overflow;
      await p3.screenshot({ path: `${out}/${name}-4p-goa.png`, fullPage: true });
      const st = { v: 1, s: 'goa', e: 'goa', d: '2027-07-10', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['goa', 3], ['southgoa', 2]], x: [], tp: 'goa-beaches', l: 'hi' };
      await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
      const hd = await p3.$$eval('.tl-day', x => x.map(y => y.textContent.replace(/\s+/g, ' ').slice(0, 600)));
      r.goa.hi = { days: hd, noDudhsagarJuly: !/दूधसागर/.test(hd.join(' ')), englishLeft: hd.join(' ').match(/Aguada|Calangute|Baga|Chapora|Fontainhas|Old Goa|Dudhsagar|Colva|Palolem|Cabo de Rama|Mangueshi|Spice plantation|North Goa|South Goa/g) || [], overflow: await p3.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1) };
      r.goa.hi.ok = r.goa.hi.noDudhsagarJuly && !r.goa.hi.englishLeft.length && !r.goa.hi.overflow;
      r.goa.ok = r.goa.ok && r.goa.hi.ok;
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v2.0 golden-hour slots: sunrise sights first, sunset/aarti last, with IST times (EN + HI)
      const gl = async (l) => { const st = { v: 1, s: 'delhi', e: 'delhi', d: '2026-12-10', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['agra', 1], ['jaipur', 2]], x: [], tp: '' }; if (l) st.l = l;
        await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
        await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
        return p3.$$eval('.tl-day li', x => x.map(y => y.textContent)); };
      const en = await gl(''), hi = await gl('hi');
      const sr = en.filter(t => /^🌅/.test(t)), ss = en.filter(t => /^🌇/.test(t));
      r.golden = { sunrise: sr, sunset: ss, hiSun: hi.filter(t => /^🌅|^🌇/.test(t)), tajWarn: (await p3.$$eval('.warn', x => x.map(y => y.textContent))).length > 0 };
      r.golden.ok = sr.some(t => /about [67]:\d\d AM/.test(t)) && ss.some(t => /about 5:\d\d PM/.test(t)) && r.golden.hiSun.length === sr.length + ss.length && r.golden.hiSun.every(t => /सूर्योदय लगभग|सूर्यास्त लगभग/.test(t) && !/Sunrise|Sunset|Taj Mahal|Nahargarh|Mehtab/.test(t));
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    }
    { // v2.1 Christmas – New Year rush note (Manali 26 Dec; not on 10 Dec) EN + HI
      const xm = async (d, l) => { const st = { v: 1, s: 'chandigarh', e: 'chandigarh', d: d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['shimla', 2], ['manali', 3]], x: [], tp: '' }; if (l) st.l = l;
        await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
        await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
        return p3.$$eval('.warn', x => x.map(y => y.textContent)); };
      const on = await xm('2026-12-26', ''), off = await xm('2026-12-05', ''), hi = await xm('2026-12-26', 'hi');
      r.xmas = { on: on.filter(t => /New Year rush/.test(t)), offHit: off.some(t => /New Year rush/.test(t)), hi: hi.filter(t => /नए साल की भीड़/.test(t)) };
      r.xmas.ok = r.xmas.on.length === 1 && /Shimla/.test(r.xmas.on[0]) && !r.xmas.offHit && r.xmas.hi.length === 1 && !/[A-Za-z]{4,}/.test(r.xmas.hi[0].replace(/Shimla|शिमला/g, ''));
      await p3.screenshot({ path: `${out}/${name}-4j-xmas-hi.png`, fullPage: true });
    }
    { // v2.4 Lahaul in winter (Atal Tunnel day / Sissu stay in Jan; none in May) EN + HI
      const lh = async (d, p, l) => { const st = { v: 1, s: 'chandigarh', e: 'chandigarh', d: d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: p, x: [], tp: '' }; if (l) st.l = l;
        await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
        await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
        return (await p3.$$eval('.warn', x => x.map(y => y.textContent))); };
      const P1 = [['manali', 3]], P2 = [['manali', 2], ['sissu', 1]];
      const day = await lh('2027-01-10', P1, ''), stay = await lh('2027-01-10', P2, ''), off = await lh('2027-05-10', P2, ''), hi = await lh('2027-01-10', P2, 'hi');
      const f = a => a.filter(t => /Atal Tunnel & Lahaul in/.test(t));
      r.lahaul = { day: f(day), stay: f(stay), offHit: f(off).length, hi: hi.filter(t => /अटल टनल और लाहौल/.test(t)) };
      r.lahaul.ok = r.lahaul.day.length === 1 && /Solang Valley\.$/.test(r.lahaul.day[0]) && r.lahaul.stay.length === 1 && /Sissu stay/.test(r.lahaul.stay[0]) && !r.lahaul.offHit && r.lahaul.hi.length === 1 && !/[A-Za-z]{4,}/.test(r.lahaul.hi[0]);
      await p3.screenshot({ path: `${out}/${name}-4l-lahaul-hi.png`, fullPage: true });
    }
    { // v2.5 winter Char Dham seats (char-dham in Dec → 1 note, 4 seats; June → none) EN + HI
      const T = JSON.parse(require('fs').readFileSync(require('path').join(__dirname, '../data/templates.json'), 'utf8')); const tl = (Array.isArray(T) ? T : T.templates).find(x => x.id === 'char-dham');
      const ws = async (d, l) => { const st = { v: 1, s: tl.start, e: tl.end, d: d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: tl.stops, x: [], tp: tl.id }; if (l) st.l = l;
        await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
        await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
        return p3.$$eval('.warn', x => x.map(y => y.textContent)); };
      const on = await ws('2026-12-10', ''), off = await ws('2027-06-10', ''), hi = await ws('2026-12-10', 'hi');
      r.wseat = { on: on.filter(t => /Winter Char Dham/.test(t)), offHit: off.some(t => /Winter Char Dham/.test(t)), hi: hi.filter(t => /शीतकालीन गद्दी/.test(t)) };
      r.wseat.ok = r.wseat.on.length === 1 && (r.wseat.on[0].match(/ for (Maa|Baba|Badri)/g) || []).length === 4 && !r.wseat.offHit && r.wseat.hi.length === 1 && !/[A-Za-z]{4,}/.test(r.wseat.hi[0]);
      await p3.screenshot({ path: `${out}/${name}-4m-wseat-hi.png`, fullPage: true });
    }
    { // v2.6 'Best for <month>' chip + badge (Dec: snow + Rajasthan, no Char Dham; Jun: Char Dham, no Rajasthan) EN + HI
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(900);
      const pick = async d => { await p3.fill('#q-date', d); await p3.dispatchEvent('#q-date', 'change'); await p3.waitForTimeout(300); await p3.click('#tpl-cats [data-cat="best"]'); await p3.waitForTimeout(300);
        return { chip: (await p3.textContent('#tpl-cats [data-cat="best"]')).trim(), ids: await p3.$$eval('#tpl-row .tpl', x => x.map(y => y.dataset.tpl)), badges: await p3.$$eval('#tpl-row .bst', x => x.length) }; };
      const dec = await pick('2026-12-10'), jun = await pick('2027-06-10');
      await p3.click('#tp-lang'); await p3.waitForTimeout(400); const hiChip = (await p3.textContent('#tpl-cats [data-cat="best"]')).trim(), hiBadge = await p3.$eval('#tpl-row .bst', x => x.textContent.trim());
      await p3.screenshot({ path: `${out}/${name}-4n-best-hi.png` }); await p3.click('#tp-lang'); await p3.waitForTimeout(200);
      r.best = { dec: dec.chip + ' ' + dec.ids.length, jun: jun.chip + ' ' + jun.ids.length, hiChip, hiBadge };
      r.best.ok = /Best for December/.test(dec.chip) && dec.ids.includes('shimla-manali') && dec.ids.includes('golden-triangle') && !dec.ids.includes('char-dham') && dec.badges === dec.ids.length
        && /Best for June/.test(jun.chip) && jun.ids.includes('char-dham') && !jun.ids.includes('golden-triangle') && /दिसंबर|जून/.test(hiChip) && !/[A-Za-z]{3,}/.test(hiChip) && /जून में बेहतरीन/.test(hiBadge);
    }
    { // v2.7 long-weekend chips (hero + builder): next 3 gazetted long weekends; tap sets start date; HI clean
      await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
      await p3.goto('about:blank'); await p3.goto(base, { waitUntil: 'load' }); await p3.waitForTimeout(900);
      const chips = await p3.$$eval('#q-lw .chip.lw', x => x.map(y => y.dataset.lw + ' ' + Array.from(y.children).map(c => c.textContent.trim()).join(' ')));
      await p3.click('#q-lw .chip.lw:nth-of-type(2)'); await p3.waitForTimeout(300);
      const qd = await p3.inputValue('#q-date'), qs = (await p3.textContent('#q-date-s')).trim(), pressed = await p3.$$eval('#q-lw .chip.lw[aria-pressed=true]', x => x.map(y => y.dataset.lw));
      await p3.click('#tp-lang'); await p3.waitForTimeout(400); const hi = await p3.$eval('#q-lw', x => Array.from(x.querySelectorAll('b,span,small')).map(c => c.textContent.trim()).join(' '));
      await p3.screenshot({ path: `${out}/${name}-4o-lw-hi.png` }); await p3.click('#tp-lang'); await p3.waitForTimeout(200);
      await p3.click('#q-go'); await p3.waitForTimeout(900);
      const bc = await p3.$$eval('#b-lw .chip.lw', x => x.map(y => y.dataset.lw)); let bd = '';
      if (bc.length) { await p3.click('#b-lw .chip.lw:nth-of-type(3)'); await p3.waitForTimeout(500); bd = await p3.inputValue('#b-date'); }
      await p3.screenshot({ path: `${out}/${name}-4o-lw-builder.png` });
      r.lw = { chips, qd, qs, pressed, hi, bc, bd };
      r.lw.ok = chips.length === 3 && chips.every(c => /^\d{4}-\d\d-\d\d \S.* \d days/.test(c))   /* 25 Dec 2026: was hard-wired to the Christmas chip; now date-agnostic */
        && qd === chips[1].slice(0, 10) && pressed.join() === qd && /छुट्टी|दिन/.test(hi) && !/[A-Za-z]{3,}/.test(hi)
        && bc.length === 3 && bd === bc[2];
    }
    { // v2.8 Rajasthan Oct–Mar peak (rajasthan-royal: Dec → Rajasthan high-season note + higher price than May; shimla-manali Dec → no peak) EN + HI
      const T = JSON.parse(require('fs').readFileSync(require('path').join(__dirname, '../data/templates.json'), 'utf8')); const TT = Array.isArray(T) ? T : T.templates;
      const rp = async (id, d, l) => { const tl = TT.find(x => x.id === id); const st = { v: 1, s: tl.start, e: tl.end, d: d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: tl.stops, x: [], tp: tl.id }; if (l) st.l = l;
        await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
        await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
        return { price: await p3.textContent('#price .big'), warns: (await p3.$$eval('.warn', x => x.map(y => y.textContent))).filter(t => /Peak-season|पीक-सीज़न/.test(t)) }; };
      const dec = await rp('rajasthan-royal', '2026-12-10', ''), may = await rp('rajasthan-royal', '2027-05-10', ''), hi = await rp('rajasthan-royal', '2026-12-10', 'hi'), sm = await rp('shimla-manali', '2026-12-10', '');
      await p3.screenshot({ path: `${out}/${name}-4p-rj-peak-hi.png`, fullPage: true });
      const n = t => +String(t).replace(/[^\d]/g, '');
      r.rjpeak = { dec, may, hi, sm };
      r.rjpeak.ok = dec.warns.length === 1 && /Rajasthan high season, October–March/.test(dec.warns[0]) && !may.warns.some(t => /Rajasthan/.test(t)) && n(dec.price) > n(may.price)
        && hi.warns.length === 1 && /राजस्थान का हाई सीज़न/.test(hi.warns[0]) && !/[A-Za-z]{4,}/.test(hi.warns[0]) && sm.warns.length === 0;
    }
    { // v2.9 Gulmarg ski-season peak (kashmir-classic: 15 Jan → Gulmarg note, higher than 15 Nov; HI clean)
      const T = JSON.parse(require('fs').readFileSync(require('path').join(__dirname, '../data/templates.json'), 'utf8')); const TT = Array.isArray(T) ? T : T.templates;
      const rp = async (id, d, l) => { const tl = TT.find(x => x.id === id); const st = { v: 1, s: tl.start, e: tl.end, d: d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: tl.stops, x: [], tp: tl.id }; if (l) st.l = l;
        await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
        await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
        return { price: await p3.textContent('#price .big'), warns: (await p3.$$eval('.warn', x => x.map(y => y.textContent))).filter(t => /Peak-season|पीक-सीज़न/.test(t)) }; };
      const jan = await rp('kashmir-classic', '2027-01-15', ''), nov = await rp('kashmir-classic', '2027-11-15', ''), hi = await rp('kashmir-classic', '2027-01-15', 'hi'), xm = await rp('kashmir-classic', '2026-12-28', '');
      await p3.screenshot({ path: `${out}/${name}-4p-gm-peak-hi.png`, fullPage: true });
      const n = t => +String(t).replace(/[^\d]/g, '');
      r.gmpeak = { jan, nov, hi, xm };
      r.gmpeak.ok = jan.warns.length === 1 && /\(Gulmarg snow & ski season, mid-December–mid-March\)/.test(jan.warns[0]) && nov.warns.length === 0 && n(jan.price) > n(nov.price)
        && hi.warns.length === 1 && /गुलमर्ग का बर्फ़/.test(hi.warns[0]) && !/[A-Za-z]{4,}/.test(hi.warns[0]) && xm.warns.length === 1 && /mid-Mar–Jun/.test(xm.warns[0]);
    }
    { // v2.3 short winter daylight (Auli → Rishikesh in Dec ends after sunset; not in June) EN + HI
      const T = JSON.parse(require('fs').readFileSync(require('path').join(__dirname, '../data/templates.json'), 'utf8')); const tl = (Array.isArray(T) ? T : T.templates).find(x => x.id === 'auli-chopta');
      const dk = async (d, l) => { const st = { v: 1, s: tl.start, e: tl.end, d: d, a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: tl.stops, x: [], tp: tl.id }; if (l) st.l = l;
        await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
        await p3.goto('about:blank'); await p3.goto(base + '#t=' + v1(st), { waitUntil: 'load' }); await p3.waitForTimeout(1000);
        return p3.$$eval('.warn', x => x.map(y => y.textContent)); };
      const on = await dk('2026-12-10', ''), off = await dk('2026-06-10', ''), hi = await dk('2026-12-10', 'hi');
      r.dark = { on: on.filter(t => /winter daylight/.test(t)), offHit: off.some(t => /winter daylight/.test(t)), hi: hi.filter(t => /सर्दियों में छोटे दिन/.test(t)) };
      r.dark.ok = r.dark.on.length === 1 && /sets about 5:\d\d PM/.test(r.dark.on[0]) && !r.dark.offHit && r.dark.hi.length === 1 && !/[A-Za-z]{4,}/.test(r.dark.hi[0].replace(/PM/g, ''));
      await p3.screenshot({ path: `${out}/${name}-4k-dark-hi.png`, fullPage: true });
    }
    await p3.evaluate(() => { try { localStorage.removeItem('suzuTpLang'); } catch (e) {} });
    await p3.close();
    // agent mode client link
    await p2.click('.tp-mode [data-mode="agent"]'); await p2.waitForTimeout(300);
    await p2.fill('#ag-name', 'Shubh Yatra Holidays'); await p2.fill('#ag-phone', '9812345678'); await p2.fill('#ag-mk', '20'); await p2.waitForTimeout(500);
    r.agentBox = await p2.textContent('#price .agent');
    // v1.4: agent portal polish — GSTIN, logo (browser only), B2B rate card request
    {
      const png = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAgAAAAECAIAAAA8r+mnAAAAFklEQVR4nGP4z8Dwn4GBgYGB4T8DAwAvzAT8S0wLYAAAAABJRU5ErkJggg==', 'base64');
      await p2.fill('#ag-gst', '02abcde1234f1z5');
      await p2.setInputFiles('#ag-logo', { name: 'logo.png', mimeType: 'image/png', buffer: png }); await p2.waitForTimeout(600);
      const ag = { logoShown: await p2.isVisible('#ag-logo-img'), stored: await p2.evaluate(() => { try { const o = JSON.parse(localStorage.getItem('suzuTpAgency')); return !!(o && o.logo && o.gst === '02ABCDE1234F1Z5' && o.g && o.g.n === 'Shubh Yatra Holidays'); } catch (e) { return false; } }) };
      ag.rateBtn = await p2.isVisible('#price [data-act="ratecard"]');
      await p2.click('#price [data-act="ratecard"]'); await p2.waitForTimeout(200);
      ag.modTitle = await p2.textContent('#mod-t');
      await p2.fill('#ld-name', 'TEST Claude'); await p2.fill('#ld-ph', '9876543210'); await p2.click('#ld-go'); await p2.waitForTimeout(400);
      const l = await p2.evaluate(() => window.__tpLastLead);
      ag.rateLead = /B2B AGENT .*B2B RATE CARD/.test(l.destination) && /GSTIN: 02ABCDE1234F1Z5/.test(l.message);
      await p2.click('#mod .x');
      await p2.click('#price [data-act="pdf"]'); await p2.waitForTimeout(2600);
      ag.pdfLogo = await p2.evaluate(() => !!document.querySelector('#doc .dh img.lg'));
      const link = await p2.evaluate(() => SuzuTripPlanner && location.origin + location.pathname + location.hash);
      ag.linkClean = !/GSTIN|data:image|02ABCDE/.test(Buffer.from((link.split('#t=')[1] || '').replace(/-/g, '+').replace(/_/g, '/'), 'base64').toString());
      ag.overflow = await p2.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
      await p2.screenshot({ path: `${out}/${name}-8-agent.png`, fullPage: false });
      r.agentPolish = ag;
    }
    await page.click('#mod .x');
    // cab tab
    await page.click('#tab-cab'); await page.selectOption('#c-from', 'delhi'); await page.selectOption('#c-to', 'shimla'); await page.click('#c-go');
    r.cab = await page.textContent('#c-res .v');
    await page.click('#tab-hotel'); await page.click('#h-go'); r.hotel = await page.textContent('#h-res .v');
    r.overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    // v0.8: Hindi UI toggle (display only — price, lead and link data unchanged)
    if (await page.$('#tp-lang')) {
      const hp = await ctx.newPage(); hp.on('pageerror', e => errs.push('hi: ' + e));
      await hp.route('**/admin-ajax.php', rr => rr.fulfill({ status: 200, body: '{}' }));
      await hp.goto(base, { waitUntil: 'load' }); await hp.evaluate(() => SuzuTripPlanner.load('nau-devi')); await hp.waitForTimeout(900);
      const enPrice = await hp.textContent('#price .big'), enH1 = await hp.textContent('#tp-h1');
      await hp.click('#tp-lang'); await hp.waitForTimeout(400);
      const deva = s => /[ऀ-ॿ]/.test(s || '');
      const hi = { lang: await hp.evaluate(() => document.documentElement.lang), h1: deva(await hp.textContent('#tp-h1')), day1: await hp.textContent('.tl-day h4'),
        warnHi: (await hp.$$eval('.warn', x => x.map(y => y.textContent))).every(deva), samePrice: (await hp.textContent('#price .big')).replace(/[^\d]/g, '') === enPrice.replace(/[^\d]/g, ''),
        cta: await hp.textContent('#price [data-act="price"]') };
      // v1.0: sight names in the day plan are Hindi too (none of the data's English sight names left on screen)
      hi.sightEnglishLeft = await hp.evaluate(() => { const names = SuzuTripPlanner.data.places.flatMap(p => p.sights.map(s => s.n.split(' (')[0])).filter(n => n.length > 5 && !/^[A-Z]{2,}/.test(n)); const t = [...document.querySelectorAll('.tl-day')].map(x => x.textContent).join(' | '); return [...new Set(names.filter(n => t.includes(n)))]; });
      hi.sightsHi = hi.sightEnglishLeft.length === 0;
      await hp.screenshot({ path: `${out}/${name}-7-hindi.png`, fullPage: true });
      await hp.click('#price [data-act="pdf"]'); await hp.waitForTimeout(200); await hp.fill('#ld-name', 'TEST Claude'); await hp.fill('#ld-ph', '9876543210'); await hp.click('#ld-go'); await hp.waitForTimeout(2600);
      const ld = await hp.evaluate(() => window.__tpLastLead);
      hi.leadEnglish = !deva(ld.destination) && /Guest language: Hindi/.test(ld.message) && /D1 /.test(ld.message);
      hi.pdfHi = await hp.evaluate(() => /दिन-ब-दिन/.test(document.querySelector('#doc').textContent));
      // v0.9: region tips + place notes in the PDF are Hindi too (no English sentence left in those lists)
      hi.pdfTipsHi = await hp.evaluate(() => { const li = [...document.querySelectorAll('#doc ul.two li')]; return li.length > 0 && li.every(x => /[ऀ-ॿ]/.test(x.textContent) && !/\b(the|and|for|with|carry|keep)\b/i.test(x.textContent.replace(/^[^:]*:/, ''))); });
      hi.tipEnglishLeft = await hp.evaluate(() => [...document.querySelectorAll('#doc ul.two li')].map(x => x.textContent).filter(t => /\b(the|and|for|with|carry|keep)\b/i.test(t.replace(/^[^:]*:/, ''))));
      await hp.emulateMedia({ media: 'print' }); await hp.screenshot({ path: `${out}/${name}-8-pdf-hindi.png`, fullPage: true }); await hp.emulateMedia({ media: 'screen' });
      hi.linkHasL = await hp.evaluate(() => { const m = location.hash.match(/t=([\w-]+)/); return m ? JSON.parse(decodeURIComponent(escape(atob(m[1].replace(/-/g, '+').replace(/_/g, '/'))))).l === 'hi' : false; });
      // v1.3: compare box in Hindi
      if (await hp.$('#price [data-cmp="keep"]')) { await hp.click('#price [data-cmp="keep"]'); await hp.waitForTimeout(300); await hp.click('#b-tiers [data-t="standard"]'); await hp.waitForTimeout(500);
        hi.compare = { head: await hp.textContent('#price .cmp-h'), msg: await hp.textContent('#price .cmp-d') }; await hp.$eval('#price .cmp', el => el.scrollIntoView()); await hp.screenshot({ path: `${out}/${name}-7b-compare-hindi.png` }); }
      hi.overflow = await hp.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
      await hp.click('#tp-lang'); await hp.waitForTimeout(300);
      hi.backToEn = (await hp.textContent('#tp-h1')) === enH1 && (await hp.evaluate(() => document.documentElement.lang)) === 'en-IN' && !deva(await hp.textContent('.tl-day h4'));
      // a v:1 link carrying l:'hi' opens in Hindi in a fresh browser
      const c2 = await browser.newContext(opts); const hp2 = await c2.newPage();
      await hp2.goto(base + '#t=' + v1({ v: 1, s: 'jammu', e: 'jammu', d: '2027-02-10', a: 2, c: 0, i: 0, r: 1, t: 'deluxe', m: 'MAP', k: 'auto', p: [['katra', 2]], x: [], tp: '', l: 'hi' }), { waitUntil: 'load' }); await hp2.waitForTimeout(900);
      hi.linkOpensHi = deva(await hp2.textContent('.tl-day h4'));
      await c2.close(); await hp.close();
      r.hindi = hi;
    }
    r.errors = errs;
    res[name] = r; await ctx.close();
  }
  console.log(JSON.stringify(res, null, 1));
  await browser.close();
})();
