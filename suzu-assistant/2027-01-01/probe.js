const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const pg = await b.newPage();
 await pg.route(/googletagmanager|google-analytics|googleadservices|doubleclick|facebook|clarity/, r => r.abort());
 await pg.route(/admin-ajax\.php/, r => r.fulfill({ status: 200, body: '{}' }));
 await pg.route(/suzu-assistant\.js/, r => r.fulfill({ status: 200, contentType: 'application/javascript', body: fs.readFileSync(process.argv[2], 'utf8') }));
 await pg.goto('https://suzutravels.com/?nc=' + Date.now(), { waitUntil: 'load', timeout: 90000 }); await pg.waitForFunction(() => window.SuzuAssistant, null, { timeout: 30000 });
 const r = await pg.evaluate(ps => ps.map(p => { const x = SuzuAssistant.parse(p); const g = SuzuAssistant.guide ? SuzuAssistant.guide(p) : null; return p + ' => ' + JSON.stringify(x) + ' | guide ' + (g && g.url) + ' | ' + SuzuAssistant.best(x).map(t => t.title).join(' / '); }), JSON.parse(process.argv[3]));
 console.log(r.join('\n')); await b.close(); })();
