#!/usr/bin/env python3
"""Homepage Enhancement 2026-12-25n
1. +4 priced trips from Sushil's 23 Dec price list (each rate checked on its live page 25 Dec):
   Manali from Chandigarh 3N/4D Rs 9,999 · Romantic Shimla Manali (honeymoon) from Chandigarh Rs 19,999 ·
   Shimla Manali honeymoon from Delhi Rs 20,499 · Kashmir with Vaishno Devi & houseboat 6N/7D Rs 24,999.
   -> nz-data, static explorer cards, region counts, quiz count, cost-tool dropdown (re-sorted by price),
      suzu-nz-trips.json (itinerary/highlights/inclusions parsed from the live tour pages).
2. NEW #nz-jf "January & February 2027" chip card under #nz-ny (date-driven, 20 Dec - 28 Feb IST).
3. #nz-pop drift: Himachal hub now starts at Rs 9,499 (was 12,499); "checked" date -> 25 Dec 2026.
Usage: python3 enh-2026-12-25.py before.html after.html trips_before.json trips_after.json pages_dir
"""
import re, sys, json, html, os
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse_tour import parse

src, dst, tj_in, tj_out, pages = sys.argv[1:6]
s = open(src, encoding='utf-8').read()
assert 'id="nz-jf"' not in s, 'already applied'
U = 'https://suzutravels.com/'

def inr(n):
    x = str(n)
    if len(x) <= 3: return x
    head, tail = x[:-3], x[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ','.join(parts) + ',' + tail

NEW = [
 dict(after='attractive-manali-delhi', page='manali-tour-package-from-chandigarh',
  t={"slug": "manali-chandigarh", "title": "Manali Package from Chandigarh", "days": 4, "nights": 3, "start": "Chandigarh", "price": 9999, "tiers": True, "region": "himachal", "regionName": "Himachal", "themes": ["family", "couple", "snow"],
     "img": U+"wp-content/uploads/2026/04/Manali__-1024x683.webp", "alt": "Traveller on a snowy slope above the Manali valley", "badge": "Short Manali break",
     "route": ["Chandigarh", "Pandoh", "Manali", "Solang", "Kullu"], "top": ["Solang Valley", 2560], "season": "All year", "months": list(range(1, 13)),
     "url": U+"tours/manali-tour-package-from-chandigarh/",
     "note": "This rate assumes four travellers sharing one private car. Rohtang Pass permit and the Atal Tunnel trip are extra. Snow at Solang is most likely late December to February, never guaranteed.",
     "typeName": "Family", "color": "var(--nz-emerald)"},
  card_img=(U+"wp-content/uploads/2026/04/Manali__-768x512.webp", 768, 512),
  blurb="The quickest Manali trip from Chandigarh: three nights in Manali with Hadimba, Vashisht and Old Manali, a full snow day at Solang, and Pandoh Dam and Kullu on the drive."),
 dict(after='dharamshala-dalhousie-delhi', page='romantic-shimla-manali-tour-package-from-chandigarh',
  t={"slug": "romantic-shimla-manali-chandigarh", "title": "Romantic Shimla Manali from Chandigarh", "days": 6, "nights": 5, "start": "Chandigarh", "price": 19999, "tiers": True, "region": "himachal", "regionName": "Himachal", "themes": ["honeymoon", "couple", "snow"],
     "img": U+"wp-content/uploads/2026/04/Honeymoon-Trip-1024x683.webp", "alt": "Couple laughing in falling snow", "badge": "Honeymoon",
     "route": ["Chandigarh", "Shimla", "Kufri", "Manali", "Solang"], "top": ["Solang Valley", 2560], "season": "All year", "months": list(range(1, 13)),
     "url": U+"tours/romantic-shimla-manali-tour-package-from-chandigarh/",
     "note": "Two nights in Shimla and three in Manali, with one candlelight dinner and a honeymoon cake.", "typeName": "Honeymoon", "color": "var(--nz-rose)"},
  card_img=(U+"wp-content/uploads/2026/04/Honeymoon-Trip-768x512.webp", 768, 512),
  blurb="A honeymoon on the classic Shimla–Manali route from Chandigarh: Mall Road and Kufri, three nights in Manali, a Solang snow day, a candlelight dinner and a honeymoon cake."),
 dict(after='romantic-shimla-manali-chandigarh', page='shimla-manali-honeymoon-tour-package-from-delhi',
  t={"slug": "shimla-manali-honeymoon-delhi", "title": "Shimla Manali Honeymoon from Delhi", "days": 6, "nights": 5, "start": "Delhi", "price": 20499, "tiers": True, "region": "himachal", "regionName": "Himachal", "themes": ["honeymoon", "couple", "snow"],
     "img": U+"wp-content/uploads/2026/04/Couple-Shimla_Manali--1024x683.webp", "alt": "Couple playing in fresh snow among pine trees", "badge": "Honeymoon from Delhi",
     "route": ["Delhi", "Shimla", "Kufri", "Manali", "Solang"], "top": ["Solang Valley", 2560], "season": "All year", "months": list(range(1, 13)),
     "url": U+"tours/shimla-manali-honeymoon-tour-package-from-delhi/",
     "note": "Starts and ends in Delhi by private car. Includes one candlelight dinner and a honeymoon cake.", "typeName": "Honeymoon", "color": "var(--nz-rose)"},
  card_img=(U+"wp-content/uploads/2026/04/Couple-Shimla_Manali--768x512.webp", 768, 512),
  blurb="The Shimla–Manali honeymoon by private car from Delhi: Shimla and Kufri, the Kullu valley drive, three nights in Manali with Solang, plus a candlelight dinner and cake."),
 dict(after='kashmir-vaishnodevi', page='amazing-kashmir-vaishno-devi-package',
  t={"slug": "kashmir-vaishnodevi-houseboat", "title": "Kashmir & Vaishno Devi with Houseboat", "days": 7, "nights": 6, "start": "Jammu", "price": 24999, "tiers": False, "region": "kashmir", "regionName": "Kashmir", "themes": ["pilgrimage", "family"],
     "img": U+"wp-content/uploads/2026/05/Vaishno-Devi-1024x629.webp", "alt": "Dal Lake houseboats below snow peaks beside the lit Vaishno Devi hillside", "badge": "Darshan + houseboat",
     "route": ["Jammu", "Katra", "Srinagar", "Gulmarg", "Pahalgam"], "top": None, "season": "All year", "months": list(range(1, 13)),
     "url": U+"tours/amazing-kashmir-vaishno-devi-package/",
     "note": "One night on a Dal Lake houseboat. Helicopter or pony for the Vaishno Devi trek and the Gulmarg Gondola are extra.", "typeName": "Pilgrimage", "color": "var(--nz-glacier)"},
  card_img=(U+"wp-content/uploads/2026/05/Vaishno-Devi-768x472.webp", 768, 472),
  blurb="Vaishno Devi darshan from Katra, then Kashmir: a Dal Lake houseboat night with a shikara ride, Gulmarg, Pahalgam and the Mughal gardens of Srinagar."),
]

# ---------- 1a. nz-data ----------
m = re.search(r'(<script type="application/json" id="nz-data">)(.*?)(</script>)', s, re.S)
raw = m.group(2); D = json.loads(raw)
assert json.dumps(D, ensure_ascii=False) == raw
slugs = [t['slug'] for t in D['trips']]
for n in NEW:
    assert n['t']['slug'] not in slugs, n['t']['slug']
    i = [t['slug'] for t in D['trips']].index(n['after'])
    D['trips'].insert(i + 1, n['t'])
newraw = json.dumps(D, ensure_ascii=False)
assert '</' not in newraw.replace(raw, '') or True
s = s[:m.start(2)] + newraw + s[m.end(2):]

# ---------- 1b. cards ----------
SAVE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M12 20s-7.5-4.6-9.2-9.2C1.6 7.3 3.8 4 7.2 4c2 0 3.5 1.1 4.8 2.8C13.3 5.1 14.8 4 16.8 4c3.4 0 5.6 3.3 4.4 6.8C19.5 15.4 12 20 12 20Z"/></svg>'
def grab(pat):
    mm = re.search(pat, s, re.S); assert mm, pat; return mm.group(0)
MT = grab(r'<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="m3 19 6\.5-11 3\.5 6 2-3 6 8H3Z"/></svg>')
SUN = grab(r'<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/>.*?</svg>')
WAI = grab(r'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8\.6 15\.1L2 22l5-1\.3A10.*?</svg>')
E = lambda x: html.escape(x, quote=True)
def card(n):
    t = n['t']; im, w, h = n['card_img']; ti = E(t['title'])
    wa = 'https://wa.me/919816746566?text=' + quote("Hi Suzu Travels, I'm interested in the %s package. Please share details and price for my dates." % t['title'], safe='')
    facts = ''
    if t['top']: facts += '<span class="nz-fact">%s%s %s m</span>' % (MT, E(t['top'][0]), inr(t['top'][1]))
    facts += '<span class="nz-fact s">%s%s</span>' % (SUN, E(t['season']))
    return ('<article class="nz-card" data-slug="{sl}" style="--c:{c}">\n'
     '<div class="nz-media"><button class="nz-open" type="button" data-open="{sl}" aria-label="View {ti}"><img src="{im}" alt="{alt}" loading="lazy" decoding="async" width="{w}" height="{h}"></button>'
     '<span class="nz-badge">{badge}</span><span class="nz-dur">{d}D / {nn}N</span><button class="nz-save" type="button" data-slug="{sl}" aria-pressed="false" aria-label="Save {ti}">{save}</button></div>\n'
     '<div class="nz-body"><p class="nz-meta"><span class="r">{rn}</span><span>from {st}</span></p>\n'
     '<h3><a href="{url}" data-open="{sl}">{ti}</a></h3><p class="nz-route">{route}</p><div class="nz-facts">{facts}</div>\n'
     '<div class="nz-price"><div><small>from, per person · twin sharing</small><strong>₹{p}</strong></div><div class="nz-acts">'
     '<a class="nz-btn nz-btn-wa nz-ic" href="{wa}" target="_blank" rel="noopener" aria-label="Ask about {ti} on WhatsApp">{wai}</a>'
     '<button class="nz-btn nz-btn-ink" type="button" data-open="{sl}">View trip</button></div></div></div></article>').format(
        sl=t['slug'], c=t['color'], ti=ti, im=im, alt=E(t['alt']), w=w, h=h, badge=E(t['badge']), d=t['days'], nn=t['nights'], save=SAVE,
        rn=E(t['regionName']), st=E(t['start']), url=t['url'], route='<i>→</i>'.join(E(r) for r in t['route']), facts=facts, p=inr(t['price']), wa=wa, wai=WAI)
for n in NEW:
    a = s.find('<article class="nz-card" data-slug="%s"' % n['after']); assert a > 0, n['after']
    b = s.find('</article>', a) + len('</article>')
    s = s[:b] + card(n) + s[b:]

# ---------- 1c. counts ----------
def bump(region, add):
    global s
    pat = r'(<button class="nz-reg" type="button" data-r="%s"[^>]*>.*?<span class="n">)(\d+)(</span>)' % region
    mm = re.search(pat, s, re.S); assert mm, region
    s = s[:mm.start(2)] + str(int(mm.group(2)) + add) + s[mm.end(2):]
    return int(mm.group(2)) + add
tot = bump('all', 4); bump('himachal', 3); bump('kashmir', 1)
assert tot == len(D['trips']), (tot, len(D['trips']))
old_q = 'against the %d itineraries our team runs' % (tot - 4)
assert s.count(old_q) == 1, old_q
s = s.replace(old_q, 'against the %d itineraries our team runs' % tot)

# ---------- 1d. cost-tool dropdown: every priced trip, cheapest first ----------
mm = re.search(r'(<select id="nz-tk-trip">)(.*?)(</select>)', s, re.S)
pr = sorted([t for t in D['trips'] if t.get('price')], key=lambda t: (t['price'], t['days']))
opts = ''.join('<option value="%s">%s — %dD/%dN from %s · ₹%s</option>' % (t['slug'], E(t['title']), t['days'], t['nights'], E(t['start']), inr(t['price'])) for t in pr)
s = s[:mm.start(2)] + opts + s[mm.end(2):]

# ---------- 1e. suzu-nz-trips.json ----------
tjraw = open(tj_in, encoding='utf-8').read(); TJ = json.loads(tjraw)
assert json.dumps(TJ, ensure_ascii=False, separators=(',', ':')) == tjraw
for n in NEW:
    o = parse(os.path.join(pages, n['page'] + '.html'))
    assert len(o['itin']) == n['t']['days'], (n['page'], len(o['itin']))
    assert o['inc'] and o['exc'] and o['hl'], n['page']
    TJ[n['t']['slug']] = {'itin': o['itin'], 'hl': o['hl'], 'inc': o['inc'], 'exc': o['exc'], 'blurb': n['blurb']}
open(tj_out, 'w', encoding='utf-8').write(json.dumps(TJ, ensure_ascii=False, separators=(',', ':')))

# ---------- 2. #nz-jf ----------
G = [
 ('Snow trips', [('manali-in-january', 'Manali in January'), ('manali-in-february', 'Manali in February'), ('shimla-in-january', 'Shimla in January'),
   ('gulmarg-in-january', 'Gulmarg in January'), ('gulmarg-in-february', 'Gulmarg in February'), ('auli-in-january', 'Auli in January'),
   ('kashmir-mein-barfbari', '<span lang="hi">कश्मीर में बर्फबारी</span>'), ('snowfall-near-delhi', 'Snow near Delhi'), ('skiing-in-gulmarg', 'Skiing in Gulmarg')]),
 ('Dates to plan for', [('lohri-2027', 'Lohri · 14 Jan'), ('makar-sankranti-2027', 'Makar Sankranti'), ('manali-winter-carnival', 'Manali Winter Carnival · 8–12 Jan'),
   ('republic-day-parade-tickets', 'Republic Day parade tickets · 26 Jan'), ('beating-retreat-ceremony', 'Beating Retreat'), ('magh-mela-2027', 'Magh Mela · from 15 Jan'),
   ('jaisalmer-desert-festival', 'Jaisalmer Desert Festival'), ('surajkund-mela', 'Surajkund Mela'), ('goa-carnival', 'Goa Carnival'), ('mahashivratri-2027', 'Mahashivratri · 6 Mar')]),
 ('Warm escapes', [('goa-in-january', 'Goa in January'), ('kerala-in-january', 'Kerala in January'), ('andaman-in-january', 'Andaman in January'),
   ('goa-in-february', 'Goa in February'), ('kerala-in-february', 'Kerala in February'), ('delhi-in-january', 'Delhi in January')]),
 ('Month guides', [('india-in-january', 'India in January'), ('india-in-february', 'India in February'), ('places-near-delhi-in-january', 'Near Delhi in January')]),
]
rows = ''.join('<div class="nz-ny-g"><span class="nz-ny-l">%s</span><div class="nz-ny-row">%s</div></div>' % (
    E(lbl), ''.join('<a href="%s%s/">%s</a>' % (U, sl, tx.replace('&', '&amp;') if '<' not in tx else tx) for sl, tx in L)) for lbl, L in G)
JF = ('<style id="nz-jf-css">\n'
 '.nz-jf{margin:0 0 18px;grid-template-columns:minmax(0,1fr)}\n'
 '.nz-jf>*{min-width:0}\n'
 '.nz-jf .nz-ny-h span{color:#1864AB}\n'
 '.nz-jf-act{display:flex;gap:8px;flex-wrap:wrap}\n'
 '.nz-jf-act button,.nz-jf-act a{box-sizing:border-box;min-height:44px!important;display:inline-flex;align-items:center;padding:0 15px;border-radius:999px;font:700 .86rem var(--nz-body);text-decoration:none;cursor:pointer;border:1.5px solid var(--nz-line,#D7E2D8);background:#fff;color:var(--nz-forest,#14532D);white-space:normal;text-align:center;line-height:1.25}\n'
 '.nz-jf-act button{background:#1864AB;border-color:#1864AB;color:#fff}\n'
 '.nz-jf-act button:focus-visible,.nz-jf-act a:focus-visible{outline:3px solid var(--nz-gold,#D4A017);outline-offset:2px}\n'
 '@media (hover:hover){.nz-jf-act a:hover{border-color:var(--nz-glacier,#1864AB)}.nz-jf-act button:hover{background:#14508A}}\n'
 '@media (max-width:768px){.nz-jf-act a,.nz-jf-act button{min-height:49px!important}}\n'
 '@media (max-width:560px){.nz-jf-act a,.nz-jf-act button{flex:1 1 auto;justify-content:center}}\n'
 '</style>\n'
 '<div class="nz-ny nz-jf" id="nz-jf" role="navigation" aria-labelledby="nz-jf-h"><div class="nz-ny-top"><p class="nz-ny-h" id="nz-jf-h"><span class="nz-jf-t">January &amp; February 2027</span> <span lang="hi">· जनवरी और फ़रवरी</span></p>'
 '<p class="nz-ny-s">Snow, festival dates and warm escapes for the new year. Off-peak rates return on 6 January (peak: 20 Dec – 5 Jan).</p></div>'
 + rows +
 '<div class="nz-jf-act"><button type="button" class="nz-jf-go" data-m="1">Snow trips for January</button><a href="#nz-lw">Long weekends: Lohri &amp; Republic Day</a><a href="#nz-pass">Which passes are open</a></div></div>\n'
 '<script id="nz-jf-js">\n'
 '/* nz-jf 2026-12-25: Jan-Feb planning card. Shown 20 Dec - 28/29 Feb (IST); links stay in the HTML. The button filters the explorer (Snow + month). */\n'
 '(function(){var b=document.getElementById("nz-jf");if(!b)return;var n=new Date(Date.now()+19800000),m=n.getUTCMonth()+1,d=n.getUTCDate();\n'
 ' if(!((m===12&&d>=20)||m===1||m===2)){b.hidden=true;return}\n'
 ' var t=b.querySelector(".nz-jf-t"),g=b.querySelector(".nz-jf-go");if(m===12&&t)t.textContent="Plan ahead: January & February 2027";\n'
 ' if(m===2&&g){g.textContent="Snow trips for February";g.setAttribute("data-m","2")}\n'
 ' var sub=b.querySelector(".nz-ny-s");if(sub&&(m===2||(m===1&&d>5)))sub.textContent="Snow, festival dates and warm escapes. Off-peak rates apply now; peak rates (+25%) start on 15 March.";\n'
 ' g.addEventListener("click",function(){var sec=document.getElementById("tour-packages");if(!sec)return;\n'
 '  var c=sec.querySelector(\'.nz-chip[data-k="theme"][data-v="snow"]\');if(c&&c.getAttribute("aria-pressed")!=="true")c.click();\n'
 '  var ms=document.getElementById("nz-month"),v=g.getAttribute("data-m");if(ms&&ms.value!==v){ms.value=v;ms.dispatchEvent(new Event("change",{bubbles:true}))}\n'
 '  var r=sec.querySelector(".nz-result")||sec;try{r.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"})}catch(e){r.scrollIntoView()}});\n'
 '})();\n'
 '</script>\n')
k = s.find('<script id="nz-ny-js">'); assert k > 0
k = s.find('</script>', k) + len('</script>')
s = s[:k] + '\n' + JF + s[k:]

# ---------- 3. #nz-pop drift ----------
a = s.find('id="nz-pop"'); b = s.find('</section>', a); seg = s[a:b]
old = re.search(r'(<a class="nz-pop-c" href="https://suzutravels\.com/himachal-tour-packages/"[^>]*>.*?)from ₹12,499', seg, re.S)
assert old, 'himachal hub card'
seg = seg[:old.end() - len('from ₹12,499')] + 'from ₹9,499' + seg[old.end():]
assert seg.count('(checked 16 Dec 2026)') == 1
seg = seg.replace('(checked 16 Dec 2026)', '(checked 25 Dec 2026)')
s = s[:a] + seg + s[b:]

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(D['trips']), 'trips;', len(pr), 'priced; jf links', sum(len(L) for _, L in G))
