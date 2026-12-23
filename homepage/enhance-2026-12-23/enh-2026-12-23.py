#!/usr/bin/env python3
"""Homepage Enhancement 2026-12-23n (nature layer only).
1) NEW #nz-pass "High passes & snow roads, month by month" card right after the Snow Radar (#nz-snow):
   8 roads (Atal Tunnel/Sissu, Rohtang, Kunzum, Baralacha La, Jalori, Zoji La, Khardung La, Chang La) with
   height, route and the usual season as plain crawlable text; a small script adds a status pill for the
   chosen month (IST, default = this month) and a planning tip (Spiti via Kinnaur when Kunzum is shut,
   Sissu snow when Rohtang is shut). Every row links to the site's own dated status page. Typical seasons
   only, taken from those pages (BRO / district police / PTI reports cited there). Prices: only the
   two starting rates printed on the linked package pages.
2) +41 Explore links to pages published/updated 18-23 Dec (all 200, index, self-canonical on 23 Dec).
Usage: python3 enh-2026-12-23.py IN.html OUT.html
"""
import re, sys
W = 'https://suzutravels.com/'
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
assert 'id="nz-pass"' not in s, 'already applied'

def one(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:90]); return t.replace(a, b)

# ---------- 2) Explore links (done first so the dup check sees the base page only) ----------
FOLDS = {
 'More Himachal plans, valleys &amp; guides': [
   ('discover-the-best-package-for-manali/', 'How to choose a Manali package'),
   ('tours/shimla-manali-tour-package-from-delhi/', 'Shimla Manali tour from Delhi 5N/6D'),
   ('tours/shimla-manali-tour-package-from-chandigarh/', 'Shimla Manali snow trip from Chandigarh'),
   ('tours/manali-tour-package-from-chandigarh/', 'Manali tour from Chandigarh 3N/4D'),
   ('tours/shimla-manali-honeymoon-tour-package-from-delhi/', 'Shimla Manali honeymoon from Delhi'),
   ('tours/romantic-shimla-manali-tour-package-from-chandigarh/', 'Shimla Manali honeymoon from Chandigarh'),
   ('tours/impressive-himachal-tour-package-with-amritsar-from-delhi/', 'Himachal with Amritsar from Delhi 9N/10D'),
   ('tours/magnificent-dharamshala-dalhousie-tour-package-from-pathankot/', 'Dharamshala Dalhousie from Pathankot 4N/5D'),
   ('tours/memorable-spiti-valley-tour-package-from-manali/', 'Spiti Valley tour from Manali 6D/5N'),
   ('tours/winter-spiti-expedition/', 'Winter Spiti expedition from Shimla 6N/7D')],
 'More activities': [
   ('adventure/things-to-do-in-palampur/', 'Things to do in Palampur'),
   ('adventure/tattapani-hot-springs-shimla/', 'Tattapani hot springs, Shimla')],
 'More peaks, gear &amp; safety guides': [
   ('mountains-of-india/mountain-passes-in-india/', 'Mountain passes in India: heights &amp; open months'),
   ('mountains-of-india/gangotri-glacier/', 'Gangotri Glacier &amp; Gaumukh')],
 'Temple, Jyotirlinga &amp; Char Dham guides': [
   ('pilgrimage-tours/brihadeeswarar-temple/', 'Brihadeeswarar Temple, Thanjavur'),
   ('pilgrimage-tours/kukke-subramanya/', 'Kukke Subramanya temple'),
   ('varanasi-to-ayodhya/', 'Varanasi to Ayodhya by road &amp; train'),
   ('navratri-2027/', 'Navratri 2027 dates'),
   ('jain-tour-packages/kesariyaji-chittorgarh-jain-yatra/', 'Kesariyaji &amp; Chittorgarh Jain yatra'),
   ('jain-tour-packages/jaisalmer-jain-temples-tour/', 'Jaisalmer Jain temples tour')],
 'India guides for overseas guests': [
   ('india-tours/india-in-may/', 'India in May: heat &amp; where to go')],
 'Best time to visit, place by place': [
   ('best-time-to-visit-india-for-your-dream-trip/', 'Best time to visit India, month by month'),
   ('best-places-for-summer-vacation-in-india/', 'Best places for a summer vacation'),
   ('best-time-to-visit-meghalaya/', 'Best time to visit Meghalaya')],
 'Kerala &amp; Rajasthan guides': [
   ('rajasthan-tour-package-from-kolkata/', 'Rajasthan tour from Kolkata'),
   ('patwon-ki-haveli/', 'Patwon ki Haveli, Jaisalmer'),
   ('delhi-to-jaipur-train/', 'Delhi to Jaipur trains')],
 'Goa &amp; South India guides': [
   ('reis-magos-fort/', 'Reis Magos Fort, Goa'),
   ('banasura-sagar-dam/', 'Banasura Sagar Dam, Wayanad'),
   ('salar-jung-museum/', 'Salar Jung Museum, Hyderabad'),
   ('gingee-fort/', 'Gingee Fort'),
   ('andaman-in-january/', 'Andaman in January'),
   ('cellular-jail/', 'Cellular Jail timings &amp; show')],
 'North, West &amp; Central India city guides': [
   ('gurudwara-bangla-sahib/', 'Gurudwara Bangla Sahib, Delhi'),
   ('new-year-in-chandigarh/', 'New Year in Chandigarh'),
   ('thol-lake/', 'Thol Lake bird sanctuary')],
 'More cab routes &amp; city taxis': [
   ('cabs/haldwani-to-delhi-taxi/', 'Haldwani to Delhi taxi'),
   ('cabs/tempo-traveller-26-seater/', '26-seater tempo traveller')],
 'More countries': [
   ('best-time-to-visit-europe/', 'Best time to visit Europe')],
 'मौसम — जगह के हिसाब से': [
   ('manali-kab-jaye/', 'मनाली कब जाएँ'),
   ('shimla-kab-jaye/', 'शिमला कब जाएँ')],
}
x0 = s.find('<section class="nz nz-explore" id="nz-explore"'); x1 = s.find('</section>', x0); ex = s[x0:x1]; added = 0
for title, items in FOLDS.items():
    m = re.compile(r'(<summary[^>]*>' + re.escape(title) + r' <span>\()(\d+)(\)</span></summary>\s*<ul[^>]*>)(.*?)(</ul>\s*</details>)', re.S).search(ex); assert m, title
    for u, _ in items: assert 'href="' + W + u + '"' not in s, ('dup', u)
    n = int(m[2]) + len(items); assert m[4].count('<li') + len(items) == n, (title, m[4].count('<li'), n)
    li = re.search(r'<li[^>]*>', m[4]).group(0)
    hi = ' lang="hi"' if re.search('[\u0900-\u097F]', items[0][1]) and 'lang="hi"' not in m[4][:400] else ''
    ex = ex[:m.start()] + m[1] + str(n) + m[3] + m[4] + ''.join('%s<a href="%s%s"%s>%s</a></li>' % (li, W, u, hi, t) for u, t in items) + m[5] + ex[m.end():]
    added += len(items)
s = s[:x0] + ex + s[x1:]

# ---------- 1) #nz-pass ----------
# months Jan..Dec: o = usually open, c = open but snow closures / opening-closing month (check), x = usually closed for the season
PASSES = [
 ('Atal Tunnel &amp; Sissu', '~3,000 m', 'Manali ↔ Lahaul', 'All year; heavy snow shuts it for a day or more', 'cccooooooooc', 'adventure/atal-tunnel-sissu-snow-trip/'),
 ('Rohtang Pass', '3,978 m', 'Manali ↔ Lahaul · permit', 'About mid-May to Oct–Nov', 'xxxxcooooocx', 'rohtang-pass-permit-himachal-road-status/'),
 ('Kunzum Pass', '4,551 m', 'Lahaul ↔ Spiti', 'About June/July to October', 'xxxxxcooocxx', 'mountains-of-india/mountain-passes-in-india/'),
 ('Baralacha La', '4,850 m', 'Manali–Leh highway', 'About May to October', 'xxxxcooooxxx', 'cabs/manali-to-leh-taxi/'),
 ('Jalori Pass', '3,120 m', 'Jibhi ↔ Ani (Seraj)', 'About April to mid-December', 'xxxcoooooooc', 'jalori-pass/'),
 ('Zoji La', '3,528 m', 'Srinagar ↔ Leh', 'Most of the year; winter snow closures, often one-way', 'ccccoooooocc', 'zojila-pass/'),
 ('Khardung La', '5,359 m', 'Leh ↔ Nubra', 'Kept open all year by BRO; shuts after snowfall', 'ccccoooooooc', 'khardung-la/'),
 ('Chang La', '5,360 m', 'Leh ↔ Pangong', 'Kept open all year by BRO; shuts after snowfall', 'ccccoooooooc', 'chang-la/'),
]
# Baralacha typical "about May to October": May = c (opening), Jun-Sep = o, Oct = c? keep Oct as check:
PASSES[3] = PASSES[3][:4] + ('xxxxcoooocxx',) + PASSES[3][5:]
for p in PASSES: assert len(p[4]) == 12 and set(p[4]) <= set('ocx'), p
for _, _, _, _, _, u in PASSES: assert ('href="' + W + u + '"') in s, ('pass link must already be a live, linked page', u)

rows = ''.join(
    '<li class="nz-pass-i" data-m="%s"><div class="nz-pass-t"><b>%s</b><span class="nz-pass-st" aria-hidden="true"></span></div>'
    '<span class="nz-pass-meta">%s · %s</span><span class="nz-pass-s">Season: %s</span>'
    '<a class="nz-pass-a" href="%s%s">Status &amp; guide<span class="nz-sr"> for %s</span> →</a></li>' % (m, n, h, r, season, W, u, n)
    for n, h, r, season, m, u in PASSES)

CSS = '''<style id="nz-pass-css">
.nz-pass{content-visibility:auto;contain-intrinsic-size:auto 760px}
.nz-pass .nz-pass-card{background:#fff;border:1.5px solid var(--nz-line,#D7E2D8);border-radius:var(--nz-r,22px);padding:18px;display:grid;gap:14px;box-shadow:var(--nz-shadow)}
.nz-pass-hi{font-family:var(--nz-deva);font-weight:400;color:#C2255C;font-size:1rem}
.nz-pass-bar{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px}
.nz-pass-mo{display:inline-flex;align-items:center;gap:6px;background:var(--nz-snow,#F7FAF6);border:1.5px solid var(--nz-line,#D7E2D8);border-radius:999px;padding:3px}
.nz-pass-mo button{min-width:44px;min-height:44px;border:0;border-radius:999px;background:#fff;color:var(--nz-forest,#14532D);font:800 1.05rem var(--nz-body);cursor:pointer}
.nz-pass-mo button:focus-visible,.nz-pass-a:focus-visible,.nz-pass-tip a:focus-visible{outline:3px solid var(--nz-gold,#D4A017);outline-offset:2px}
.nz-pass-mo output{min-width:7.5em;text-align:center;font:800 .98rem var(--nz-display);color:var(--nz-ink,#10261A)}
.nz-pass-sum{margin:0;font:600 .9rem/1.45 var(--nz-body);color:var(--nz-text,#2D3F33)}
.nz-pass-g{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}
.nz-pass-i{display:grid;gap:4px;align-content:start;border:1.5px solid var(--nz-line,#D7E2D8);border-radius:16px;padding:12px 14px;background:var(--nz-snow,#F7FAF6)}
.nz-pass-t{display:flex;align-items:center;justify-content:space-between;gap:8px}
.nz-pass-t b{font:800 1rem/1.25 var(--nz-display);color:var(--nz-ink,#10261A)}
.nz-pass-st{flex:none;font:800 .72rem/1 var(--nz-body);letter-spacing:.02em;border-radius:999px;padding:6px 9px;white-space:nowrap}
.nz-pass-st:empty{display:none}
.nz-pass-i[data-s="o"] .nz-pass-st{background:#E3F4E8;color:#13693A}
.nz-pass-i[data-s="c"] .nz-pass-st{background:#FFF1DC;color:#8A4500}
.nz-pass-i[data-s="x"] .nz-pass-st{background:#FDE8EF;color:#A3194A}
.nz-pass-i[data-s="o"]{border-color:#BFE3CB}.nz-pass-i[data-s="x"]{border-color:#F4C7D6}.nz-pass-i[data-s="c"]{border-color:#F3D5A8}
.nz-pass-meta{font:700 .82rem var(--nz-body);color:var(--nz-muted,#5E7064)}
.nz-pass-s{font:500 .84rem/1.4 var(--nz-body);color:var(--nz-text,#2D3F33)}
.nz-pass-a{justify-self:start;display:inline-flex;align-items:center;min-height:44px;font:700 .86rem var(--nz-body);color:var(--nz-forest,#14532D);text-decoration:underline;text-underline-offset:3px}
.nz-pass-tip{margin:0;display:grid;gap:6px}
.nz-pass-tip p{margin:0;border-left:4px solid var(--nz-gold,#D4A017);background:var(--nz-gold-soft,#FFF4D6);border-radius:0 12px 12px 0;padding:10px 12px;font:500 .9rem/1.5 var(--nz-body);color:var(--nz-text,#2D3F33)}
.nz-pass-tip a{color:var(--nz-forest,#14532D);font-weight:800}
.nz-pass-note{margin:0;font:500 .8rem/1.5 var(--nz-body);color:var(--nz-muted,#5E7064)}
.nz-pass-note a{color:var(--nz-forest,#14532D);font-weight:700;display:inline-block;padding:6px 0}
.nz-sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (max-width:640px){.nz-pass .nz-pass-card{padding:14px}.nz-pass-g{display:flex;overflow-x:auto;-webkit-overflow-scrolling:touch;scroll-snap-type:x mandatory;scrollbar-width:none;padding-bottom:4px}.nz-pass-g::-webkit-scrollbar{display:none}.nz-pass-i{flex:0 0 78%;scroll-snap-align:start}}
@media (max-width:768px){.nz-pass-mo button,.nz-pass-a{min-height:49px}.nz-pass-mo button{min-width:49px}}
@media (prefers-reduced-motion:no-preference){.nz-pass-st{transition:opacity .25s}.nz-pass-g{scroll-behavior:smooth}}
</style>'''

BLOCK = (CSS + '\n<!-- SUZU NATURE 2026-12-23: high passes & snow roads, month by month (typical seasons; links to dated status pages) -->\n'
 '<section class="nz nz-pass" id="nz-pass" aria-labelledby="nz-pass-h"><div class="nz-wrap">'
 '<div class="nz-head"><div class="st"><span class="nz-eyebrow">Mountain roads · <span lang="hi" class="nz-pass-hi">पहाड़ी दर्रे</span></span>'
 '<h2 id="nz-pass-h">High passes &amp; snow roads, <span>month by month</span></h2></div>'
 '<p>Which mountain roads are usually open in the month you travel. These are typical seasons: snow can close any of them on any day, so open the status page before you drive.</p></div>'
 '<div class="nz-pass-card">'
 '<div class="nz-pass-bar"><div class="nz-pass-mo" role="group" aria-label="Choose month">'
 '<button type="button" data-d="-1" aria-label="Previous month">‹</button><output id="nz-pass-m" aria-live="polite">All months</output>'
 '<button type="button" data-d="1" aria-label="Next month">›</button></div>'
 '<p class="nz-pass-sum" id="nz-pass-sum"></p></div>'
 '<ul class="nz-pass-g" aria-label="Mountain passes and their usual season">' + rows + '</ul>'
 '<div class="nz-pass-tip" id="nz-pass-tip">'
 '<p data-when="kunzum-x"><b>Spiti while Kunzum is shut:</b> go in from Shimla through Kinnaur (Kalpa, Nako, Tabo, Kaza). '
 '<a href="' + W + 'tours/winter-spiti-reasonable-euphoria/">Winter Spiti, 7 days from Shimla</a> — from ₹28,500 per person, as printed on the package page.</p>'
 '<p data-when="rohtang-x"><b>Snow without Rohtang:</b> the Atal Tunnel takes you to the Sissu snow fields, about 40 km from Manali, no Rohtang permit needed. '
 '<a href="' + W + 'adventure/atal-tunnel-sissu-snow-trip/">Atal Tunnel &amp; Sissu snow trip</a></p>'
 '<p data-when="ladakh-o"><b>Road trip season:</b> Manali–Leh and Srinagar–Leh both usually run this month. '
 '<a href="' + W + 'cabs/manali-to-leh-taxi/">Manali to Leh by taxi</a></p></div>'
 '<p class="nz-pass-note">Typical seasons from our dated status pages (BRO, district police and PTI reports cited there). '
 '<a href="' + W + 'mountains-of-india/mountain-passes-in-india/">All passes: heights &amp; open months</a> · '
 '<a href="https://wa.me/917087488961?text=' + 'Hi%20Suzu%20Travels%2C%20please%20tell%20me%20today%27s%20road%20status%20for%20my%20trip.' + '" target="_blank" rel="noopener">Ask us today\'s road status on WhatsApp</a></p>'
 '</div></div></section>\n'
 '<script id="nz-pass-js">\n/* nz-pass 2026-12-23: status pill per pass for the chosen month (IST, default this month). No requests. */\n'
 '(function(){var r=document.getElementById("nz-pass");if(!r)return;'
 'var M=["January","February","March","April","May","June","July","August","September","October","November","December"],'
 'L={o:"Usually open",c:"Check: snow closures",x:"Usually closed"},'
 'it=r.querySelectorAll(".nz-pass-i"),out=r.querySelector("#nz-pass-m"),sum=r.querySelector("#nz-pass-sum"),tip=r.querySelectorAll("#nz-pass-tip p"),'
 'm=new Date(Date.now()+19800000).getUTCMonth();'
 'function st(i){return it[i].getAttribute("data-m").charAt(m)}'
 'function show(){var n={o:0,c:0,x:0},i,s;for(i=0;i<it.length;i++){s=st(i);n[s]++;it[i].setAttribute("data-s",s);'
 'var e=it[i].querySelector(".nz-pass-st");e.textContent=L[s];e.removeAttribute("aria-hidden");}'
 'out.value=out.textContent=M[m];'
 'sum.textContent=M[m]+": "+n.o+" usually open · "+n.c+" open with snow closures · "+n.x+" usually closed.";'
 'var k=st(2)==="x",ro=st(1)==="x",la=st(3)==="o"&&st(5)==="o";'
 'for(i=0;i<tip.length;i++){var w=tip[i].getAttribute("data-when");tip[i].hidden=!((w==="kunzum-x"&&k)||(w==="rohtang-x"&&ro)||(w==="ladakh-o"&&la));}}'
 'r.querySelectorAll(".nz-pass-mo button").forEach(function(b){b.addEventListener("click",function(){m=(m+12+(+b.getAttribute("data-d")))%12;show();});});'
 'show();})();\n</script>\n')

ANCH = '</div></div></section>\n<!-- SUZU NATURE 2026-10-12: 3D Himalaya fly-over map -->'
i = s.find('<section class="nz nz-snow" id="nz-snow"'); assert i > 0
j = s.find(ANCH, i); assert j > 0 and s.count(ANCH) == 1
s = s[:j] + '</div></div></section>\n' + BLOCK + s[j + len('</div></div></section>\n'):]
open(dst, 'w', encoding='utf-8').write(s)
print('explore +%d, nz-pass rows %d, bytes %d' % (added, len(PASSES), len(s.encode())))
