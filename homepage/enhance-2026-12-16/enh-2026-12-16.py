#!/usr/bin/env python3
"""Homepage Enhancement 2026-12-16n.
1) #nz-lang: "India guides in your language" - 9 languages, 94 links (none had a homepage link).
   A chip in the Explore head jumps to it; the fold matching the visitor's browser language opens itself.
2) Tiro Devanagari self-hosted subset in /nz/fonts/ (126 KB -> 44 KB, no Google Fonts CSS request).
3) Explore links to pages published/updated 30 Oct - 16 Dec without a homepage link, incl. 2 new folds
   (Kashmir & Ladakh month by month, Best time to visit); #nz-pop: Sikkim + Mount Abu cards, 4 package pills,
   12 card rates re-checked 16 Dec.
Usage: python3 enh-2026-12-16.py live.html after.html DEVA.woff2 LATIN.woff2   (font file names in /nz/fonts/)
"""
import sys, re
src, dst, DEVA, LATIN = sys.argv[1:5]
s = open(src, encoding='utf-8').read()
assert 'id="nz-lang"' not in s and 'nz-tiro-css' not in s, 'already applied'
W = 'https://suzutravels.com/'

# ---------------- 1) fonts ----------------
old = re.search(r'<link href="https://fonts\.googleapis\.com/css2\?family=Tiro\+Devanagari\+Hindi&display=swap"[^>]*data-nz="nz-font-async"><noscript>.*?</noscript>', s, re.S)
assert old and s.count('family=Tiro+Devanagari+Hindi') == 2
FACE = ('<style id="nz-tiro-css">/* Tiro Devanagari Hindi (OFL), subset 2026-12-16: all base letters + common conjuncts. Family name unchanged. */'
 '@font-face{font-family:"Tiro Devanagari Hindi";font-style:normal;font-weight:400;font-display:swap;src:url("/nz/fonts/%s") format("woff2");unicode-range:U+0900-097F,U+200C-200D,U+20B9,U+25CC}'
 '@font-face{font-family:"Tiro Devanagari Hindi";font-style:normal;font-weight:400;font-display:swap;src:url("/nz/fonts/%s") format("woff2");unicode-range:U+0020-007E,U+00A0,U+00B7,U+2013-2014,U+2018-201D,U+2026}</style>' % (DEVA, LATIN))
s = s[:old.start()] + FACE + s[old.end():]
G = 'https://fonts.gstatic.com/s/tirodevanagarihindi/v7/55xyezN7P8T4e0_CfIJrwdodg9HoYw0i-M9v'
for tail, f in (('TuMPTG0.woff2', DEVA), ('T-MP.woff2', LATIN)):
    assert s.count(G + tail) == 1, tail
    s = s.replace(G + tail, '/nz/fonts/' + f)
assert 'tirodevanagarihindi' not in s

# ---------------- 2) nz-pop ----------------
a = s.find('<section class="nz nz-pop" id="nz-pop"'); b = s.find('</section>', a)
pop = s[a:b]
assert pop.count('(checked 11 Dec 2026)') == 1
pop = pop.replace('(checked 11 Dec 2026)', '(checked 16 Dec 2026)')
def card(u, t, sub):
    return '<li><a class="nz-pop-c" href="%s%s"><b>%s</b><span class="sub">%s</span><span class="pr rq">Price on request</span></a></li>' % (W, u, t, sub)
k = pop.find('<ul class="nz-pop-g nz-pop-g2">'); e = pop.find('</ul>', k); assert 0 < k < e
assert pop[k:e].count('<li>') == 6
pop = pop[:e] + card('sikkim-tour-package/', 'Sikkim tour package', 'Gangtok · Tsomgo · Lachung · 5N/6D') + card('mount-abu-tour-package/', 'Mount Abu tour package', 'Nakki Lake · Dilwara · 2–5 days') + pop[e:]
r = pop.find('<h3>More packages &amp; travel rules</h3><ul>'); assert r > 0; r += len('<h3>More packages &amp; travel rules</h3><ul>')
pop = pop[:r] + ''.join('<li><a href="%s%s">%s</a></li>' % (W, u, t) for u, t in [
    ('dharamshala-dalhousie-tour-package/', 'Dharamshala Dalhousie tour package'),
    ('bir-billing-tour-package/', 'Bir Billing tour package'),
    ('rajasthan-tour-package-10-days/', 'Rajasthan tour package, 10 days')]) + pop[r:]
q = '<h3>From your city</h3><ul>'; assert pop.count(q) == 1
pop = pop.replace(q, q + '<li><a href="%sshimla-tour-package-from-delhi/">Shimla tour package from Delhi</a></li>' % W)
s = s[:a] + pop + s[b:]
c0 = '.nz-pop-g.nz-pop-g2{grid-template-columns:repeat(3,1fr)}'; assert s.count(c0) == 1
s = s.replace(c0 + '\n', '')  # 8 cards now: inherit the base 4/3/2-column grid

# ---------------- 3) Explore links ----------------
FOLDS = {
 'More Himachal plans, valleys &amp; guides': [
  ('shimla-kufri-tour-package/', 'Shimla Kufri tour package'), ('jibhi-in-winter/', 'Jibhi in winter'),
  ('manali-snowfall-prediction/', 'Manali snowfall prediction'), ('lahaul-valley/', 'Lahaul Valley guide'),
  ('spiti-via-shimla-or-manali/', 'Spiti via Shimla or Manali?'), ('spiti-homestay-vs-hotel/', 'Spiti: homestay or hotel?')],
 'Routes, towns &amp; where to stay': [
  ('shimla-to-manali/', 'Shimla to Manali by road'), ('delhi-to-spiti-valley-road-trip/', 'Delhi to Spiti road trip'),
  ('hill-road-trip-delayed-weather-road-closure-what-happens/', 'If a hill road is shut by weather')],
 'More activities': [
  ('adventure/things-to-do-in-dharamshala/', 'Things to do in Dharamshala'), ('adventure/things-to-do-in-dalhousie/', 'Things to do in Dalhousie'),
  ('adventure/things-to-do-in-kasauli/', 'Things to do in Kasauli'), ('adventure/vashisht-hot-springs-manali/', 'Vashisht hot springs, Manali'),
  ('adventure/van-vihar-and-club-house-manali/', 'Van Vihar &amp; Club House, Manali'), ('adventure/sethan-valley-manali/', 'Sethan Valley snow &amp; igloos'),
  ('adventure/chandrakhani-pass-trek/', 'Chandrakhani Pass trek'), ('sandakphu-trek/', 'Sandakphu trek')],
 'More peaks, gear &amp; safety guides': [
  ('mountains-of-india/saltoro-kangri/', 'Saltoro Kangri (7,742 m)'), ('mountains-of-india/hardeol/', 'Hardeol (7,151 m)'),
  ('mountains-of-india/kangto/', 'Kangto (7,090 m)'), ('mountains-of-india/siniolchu/', 'Siniolchu (6,888 m)'),
  ('mountains-of-india/kalanag/', 'Kalanag / Black Peak (6,387 m)')],
 'More Kashmir guides': [
  ('betaab-valley/', 'Betaab Valley, Pahalgam'), ('kashmir-tour-package-from-ahmedabad/', 'Kashmir tour from Ahmedabad'),
  ('kashmir-tour-package-from-pune/', 'Kashmir tour from Pune'), ('ladakh-road-trip-2026-essential-step-by-step-planning-guide/', 'Ladakh road trip planning')],
 'Temple, Jyotirlinga &amp; Char Dham guides': [
  ('pilgrimage-tours/gangotri/', 'Gangotri opening date 2027'), ('pilgrimage-tours/yamunotri/', 'Yamunotri opening date 2027'),
  ('pilgrimage-tours/hemkund-sahib/', 'Hemkund Sahib Yatra 2027'), ('pilgrimage-tours/shrikhand-mahadev-yatra/', 'Shrikhand Mahadev Yatra'),
  ('pilgrimage-tours/chidambaram/', 'Chidambaram Natarajar temple'), ('lohri-2027/', 'Lohri 2027'), ('magh-mela-2027/', 'Magh Mela 2027 snan dates'),
  ('saraswati-puja-2027/', 'Saraswati Puja 2027'), ('mahashivratri-2027/', 'Mahashivratri 2027'),
  ('jain-tour-packages/ayodhya-varanasi-jain-tirth-yatra/', 'Ayodhya &amp; Varanasi Jain yatra'),
  ('jain-tour-packages/haridwar-badrinath-jain-yatra/', 'Haridwar &amp; Badrinath Jain yatra'),
  ('jain-tour-packages/taranga-kutch-jain-tirth-yatra/', 'Taranga &amp; Kutch Jain yatra'),
  ('jain-tour-packages/maharashtra-jain-tirth-yatra/', 'Maharashtra Jain yatra'),
  ('jain-tour-packages/kerala-jain-temples-tour/', 'Kerala Jain temples tour')],
 'India guides for overseas guests': [
  ('india-travel-guide-first-time-visitors/', 'India for first-time visitors'), ('golden-triangle-tours-from-delhi/', 'Golden Triangle: 4, 5 or 6 days'),
  ('himachal-tour-packages-for-international-travellers/', 'Himachal tours (US$)'), ('ladakh-tour-packages-for-international-travellers/', 'Ladakh tours for overseas guests'),
  ('rajasthan-tour-packages-for-international-travellers/', 'Rajasthan tours for overseas guests'), ('kerala-tour-packages-for-international-travellers/', 'Kerala tours (US$)'),
  ('india-tour-packages-from-canada/', 'India tours from Canada'), ('himachal-tour-from-australia/', 'Himachal from Australia'),
  ('kashmir-tour-package-from-dubai/', 'Kashmir from Dubai &amp; UAE'), ('kashmir-tour-from-malaysia/', 'Kashmir from Malaysia &amp; Singapore'),
  ('luxury-india-tours-guide/', 'Luxury India tours'), ('local-tour-operator-india/', 'Booking with a local operator'), ('what-is-a-dmc-in-travel/', 'What is a DMC?'),
  ('shimla-for-international-travellers/', 'Shimla for international travellers'), ('dalhousie-for-international-travellers/', 'Dalhousie for international travellers'),
  ('chandigarh-to-shimla-for-foreigners/', 'Chandigarh to Shimla: car, train or bus'), ('manali-to-leh-for-foreigners/', 'Manali to Leh: passes &amp; altitude'),
  ('delhi-to-amritsar-for-foreigners/', 'Delhi to Amritsar: train, flight or car'), ('india-tours/mussoorie/', 'Mussoorie &amp; Landour'), ('india-tours/ooty/', 'Ooty &amp; the Nilgiris'),
  ('india-in-february/', 'India in February'), ('india-tours/india-in-april/', 'India in April'), ('agra-in-january/', 'Agra in January'),
  ('delhi-to-agra-train/', 'Delhi to Agra train'), ('mehtab-bagh/', 'Mehtab Bagh sunset view'), ('lotus-temple/', 'Lotus Temple, Delhi'), ('surajkund-mela/', 'Surajkund Mela 2027')],
 'Kerala &amp; Rajasthan guides': [
  ('things-to-do-in-jaipur/', 'Things to do in Jaipur'), ('galtaji-temple/', 'Galtaji (Monkey Temple), Jaipur'), ('albert-hall-museum-jaipur/', 'Albert Hall Museum, Jaipur'),
  ('saheliyon-ki-bari/', 'Saheliyon ki Bari, Udaipur'), ('bundi/', 'Bundi palace &amp; stepwells'), ('rat-temple-india/', 'Karni Mata (rat) temple'),
  ('keoladeo-national-park/', 'Keoladeo bird park, Bharatpur'), ('jodhpur-travel-guide/', 'Jodhpur travel guide'), ('jaisalmer-travel-guide/', 'Jaisalmer travel guide'),
  ('rajasthan-tour-package-from-pune/', 'Rajasthan tour from Pune'), ('kerala-in-march/', 'Kerala in March'), ('things-to-do-in-kerala/', 'Things to do in Kerala'),
  ('munnar-travel-guide/', 'Munnar travel guide'), ('kochi-water-metro/', 'Kochi Water Metro fares')],
 'Goa &amp; South India guides': [
  ('fort-aguada/', 'Fort Aguada'), ('chapora-fort/', 'Chapora Fort'), ('old-goa-churches/', 'Old Goa churches'),
  ('ooty-toy-train/', 'Ooty toy train fares'), ('ooty-in-january/', 'Ooty in January'), ('mysore-zoo/', 'Mysore Zoo timings'), ('paradise-beach-pondicherry/', 'Paradise Beach, Pondicherry')],
 'East, North-East &amp; Kutch guides': [
  ('places-to-visit-in-arunachal-pradesh/', 'Places to visit in Arunachal'), ('mawlynnong-village/', 'Mawlynnong village'), ('gir-safari-booking/', 'Gir safari booking')],
 'North, West &amp; Central India city guides': [
  ('khajuraho-temple-timings/', 'Khajuraho timings &amp; tickets'), ('elephanta-caves-timings/', 'Elephanta Caves ferry &amp; tickets'), ('matheran-toy-train/', 'Matheran toy train')],
 'More cab routes &amp; city taxis': [
  ('cabs/srinagar-to-leh-taxi/', 'Srinagar to Leh taxi'), ('cabs/shimla-to-chandigarh-taxi/', 'Shimla to Chandigarh taxi'), ('cabs/amritsar-to-delhi-taxi/', 'Amritsar to Delhi taxi'),
  ('cabs/jammu-to-delhi-taxi/', 'Jammu to Delhi taxi'), ('cabs/rishikesh-to-delhi-taxi/', 'Rishikesh to Delhi taxi')],
 'कैसे जाएं, खर्चा और दूरी': [('atal-tunnel-kahan-hai/', 'अटल टनल कहाँ है?')],
}
NEW = [
 ('More Kashmir guides', 'Kashmir &amp; Ladakh, month by month', [('kashmir-in-winter/', 'Kashmir in winter')] +
  [('kashmir-in-%s/' % m.lower(), 'Kashmir in ' + m) for m in 'April May June July August September October'.split()] +
  [('ladakh-in-%s/' % m.lower(), 'Ladakh in ' + m) for m in 'May June July August September October'.split()]),
 ('India guides for overseas guests', 'Best time to visit, place by place', [
  ('best-time-to-visit-golden-triangle/', 'Golden Triangle'), ('best-time-to-visit-taj-mahal/', 'Taj Mahal'), ('best-time-to-visit-jaipur/', 'Jaipur'),
  ('best-time-to-visit-udaipur/', 'Udaipur'), ('best-time-to-visit-jaisalmer/', 'Jaisalmer'), ('best-time-to-visit-varanasi/', 'Varanasi'),
  ('best-time-to-visit-amritsar/', 'Amritsar'), ('best-time-to-visit-dharamshala/', 'Dharamshala'), ('best-time-to-visit-gulmarg/', 'Gulmarg'),
  ('best-time-to-visit-ladakh/', 'Ladakh'), ('best-time-to-visit-goa/', 'Goa'), ('best-time-to-visit-lakshadweep/', 'Lakshadweep')]),
]
x0 = s.find('<section class="nz nz-explore" id="nz-explore"'); x1 = s.find('</section>', x0); assert 0 < x0 < x1
ex = s[x0:x1]
li = lambda u, t: '<li><a href="%s%s">%s</a></li>' % (W, u, t)
def fold_re(t): return re.compile(r'(<summary>' + re.escape(t) + r' <span>\()(\d+)(\)</span></summary><ul>)(.*?)(</ul></details>)', re.S)
added = 0
for title, items in FOLDS.items():
    m = fold_re(title).search(ex); assert m, title
    for u, _ in items: assert 'href="' + W + u + '"' not in ex, ('dup', u)
    n = int(m[2]) + len(items)
    assert m[4].count('<li>') + len(items) == n, ('count', title, m[4].count('<li>'), m[2])
    ex = ex[:m.start()] + m[1] + str(n) + m[3] + m[4] + ''.join(li(*i) for i in items) + m[5] + ex[m.end():]
    added += len(items)
for after, title, items in NEW:
    m = fold_re(after).search(ex); assert m, after
    for u, _ in items: assert 'href="' + W + u + '"' not in ex, ('dup', u)
    ex = ex[:m.end()] + '<details class="nz-xm"><summary>%s <span>(%d)</span></summary><ul>%s</ul></details>' % (title, len(items), ''.join(li(*i) for i in items)) + ex[m.end():]
    added += len(items)

# ---------------- 4) language block ----------------
LANGS = [
 ('de', 'Deutsch', '', [('nordindien-rundreise', 'Nordindien Rundreise'), ('goldenes-dreieck-indien', 'Goldenes Dreieck'), ('rajasthan-rundreise', 'Rajasthan Rundreise'), ('ladakh-reise', 'Ladakh Reise'),
   ('beste-reisezeit-indien', 'Beste Reisezeit'), ('indien-visum', 'Indien Visum'), ('delhi-sehenswuerdigkeiten', 'Delhi'), ('agra-taj-mahal-reisefuehrer', 'Agra &amp; Taj Mahal'), ('jaipur-sehenswuerdigkeiten', 'Jaipur'),
   ('varanasi-reisefuehrer', 'Varanasi'), ('amritsar-reisefuehrer', 'Amritsar'), ('udaipur-reisefuehrer', 'Udaipur'), ('jodhpur-reisefuehrer', 'Jodhpur'), ('pushkar-reisefuehrer', 'Pushkar'),
   ('shimla-reisefuehrer', 'Shimla'), ('rishikesh-yoga-indien', 'Yoga in Rishikesh')]),
 ('fr', 'Français', '', [('circuit-inde-du-nord', 'Circuit Inde du Nord'), ('voyage-rajasthan', 'Voyage au Rajasthan'), ('voyage-ladakh', 'Voyage au Ladakh'), ('meilleure-periode-pour-aller-en-inde', 'Meilleure période'),
   ('e-visa-inde', 'e-Visa Inde'), ('agra-taj-mahal-inde', 'Agra et le Taj Mahal'), ('jaipur-inde', 'Jaipur'), ('udaipur-inde', 'Udaipur'), ('jodhpur-inde', 'Jodhpur'), ('jaisalmer-inde', 'Jaisalmer'), ('pushkar-inde', 'Pushkar'),
   ('varanasi-inde', 'Varanasi (Bénarès)'), ('amritsar-inde', 'Amritsar'), ('rishikesh-inde', 'Rishikesh'), ('dharamsala-inde', 'Dharamsala'), ('manali-inde', 'Manali'), ('shimla-inde', 'Shimla')]),
 ('es', 'Español', '', [('india-triangulo-de-oro', 'Triángulo de Oro'), ('viaje-ladakh', 'Viaje a Ladakh'), ('mejor-epoca-para-viajar-a-india', 'Mejor época para viajar'), ('visado-india', 'Visado India'),
   ('agra-taj-mahal-guia', 'Agra y el Taj Mahal'), ('jaipur-guia', 'Jaipur'), ('varanasi-guia', 'Varanasi (Benarés)'), ('amritsar-guia', 'Amritsar'), ('rishikesh-guia', 'Rishikesh'), ('dharamsala-guia', 'Dharamsala'), ('manali-guia', 'Manali')]),
 ('it', 'Italiano', '', [('triangolo-doro-india', 'Triangolo d’Oro'), ('viaggio-in-ladakh', 'Viaggio in Ladakh'), ('quando-andare-in-india', 'Quando andare in India'), ('visto-india', 'Visto India'),
   ('agra-taj-mahal-cosa-vedere', 'Agra e il Taj Mahal'), ('jaipur-cosa-vedere', 'Jaipur'), ('varanasi-cosa-vedere', 'Varanasi (Benares)'), ('amritsar-tempio-doro', 'Amritsar'), ('rishikesh-cosa-vedere', 'Rishikesh'),
   ('dharamsala-cosa-vedere', 'Dharamsala'), ('manali-cosa-vedere', 'Manali')]),
 ('ru', 'Русский', '', [('zolotoy-treugolnik-indii', 'Золотой треугольник'), ('radzhastan-putevoditel', 'Раджастан'), ('ladakh-putevoditel', 'Ладакх'), ('pogoda-v-indii', 'Погода по месяцам'), ('viza-v-indiyu', 'Виза в Индию'),
   ('deli-putevoditel', 'Дели'), ('tadzh-makhal-agra', 'Тадж-Махал и Агра'), ('dzhaypur', 'Джайпур'), ('udaypur', 'Удайпур'), ('dzhaysalmer', 'Джайсалмер'), ('pushkar-indiya', 'Пушкар'), ('varanasi-indiya', 'Варанаси'),
   ('amritsar-indiya', 'Амритсар'), ('rishikesh-indiya', 'Ришикеш'), ('dharamsala-indiya', 'Дхарамсала'), ('manali-indiya', 'Манали')]),
 ('he', 'עברית', ' dir="rtl"', [('tzafon-hodu', 'צפון הודו – 3 שבועות'), ('rajasthan-hodu', 'רג׳סטאן'), ('ladakh-hodu', 'לדאק'), ('spiti-hodu', 'עמק ספיטי'), ('visa-hodu', 'ויזה להודו'), ('delhi-hodu', 'דלהי'), ('taj-mahal-hodu', 'הטאג׳ מהאל'),
   ('jaipur-hodu', 'ג׳איפור'), ('udaipur-hodu', 'אודייפור'), ('pushkar-hodu', 'פושקר'), ('rishikesh-hodu', 'רישיקש'), ('dharamsala-hodu', 'דרמסאלה'), ('bir-hodu', 'ביר בילינג'), ('manali-hodu', 'מנאלי'), ('kasol-hodu', 'קסול'), ('shimla-hodu', 'שימלה')]),
 ('pt', 'Português', '', [('triangulo-dourado-india', 'Triângulo Dourado'), ('visto-para-india', 'Visto para a Índia'), ('jaipur-o-que-ver', 'Jaipur'), ('varanasi-o-que-ver', 'Varanasi (Benares)')]),
 ('nl', 'Nederlands', '', [('beste-reistijd-india', 'Beste reistijd India'), ('visum-india', 'Visum India')]),
 ('ms', 'Bahasa Melayu', '', [('pakej-kashmir', 'Pakej Kashmir dari Malaysia')]),
]
nl = sum(len(x[3]) for x in LANGS)
for L in LANGS:
    for u, _ in L[3]: assert 'href="%s%s/"' % (W, u) not in s, u
folds = ''.join('<details class="nz-xm" lang="%s"%s><summary>%s <span>(%d)</span></summary><ul>%s</ul></details>' % (c, d, n, len(it), ''.join('<li><a href="%s%s/">%s</a></li>' % (W, u, t) for u, t in it)) for c, n, d, it in LANGS)
BLOCK = ('<div class="nz-hi nz-lang" id="nz-lang"><div class="nz-hi-h"><h3 id="nz-lang-h">India guides in your language</h3>'
 '<p>Routes, visa, best season and city guides for overseas guests, in nine languages. Choose yours; you can message us in English on WhatsApp for a private trip.</p></div>'
 '<div class="nz-hi-g">' + folds + '</div></div>')
CSS = '''<style id="nz-lang-css">
/* nz-lang 2026-12-16: guides in 9 languages, reuses .nz-hi / .nz-xm */
.nz-lang{--c:var(--nz-glacier)}
.nz-lang::before{background:linear-gradient(90deg,var(--nz-glacier),var(--nz-lagoon))}
.nz-lang .nz-hi-g>details:first-child:not([open]){grid-column:auto}
.nz-lang.nz-hi .nz-xm summary{font:700 .95rem system-ui,"Segoe UI",Arial,sans-serif;color:color-mix(in srgb,var(--nz-glacier) 45%,#000)}
.nz-lang .nz-xm[dir=rtl] summary span{margin-right:0;margin-left:auto}
.nz-lang.nz-hi li a{font-family:system-ui,"Segoe UI",Arial,sans-serif;background:color-mix(in srgb,var(--nz-glacier) 8%,#fff);border-color:color-mix(in srgb,var(--nz-glacier) 30%,#fff)}
.nz-lang.nz-hi li a:hover{background:color-mix(in srgb,var(--nz-glacier) 16%,#fff);border-color:var(--nz-glacier)}
.nz-hi-jump.nz-lang-jump{margin-left:6px;background:color-mix(in srgb,var(--nz-glacier) 10%,#fff);border-color:color-mix(in srgb,var(--nz-glacier) 35%,#fff)}
.nz-hi-jump.nz-lang-jump:hover{border-color:var(--nz-glacier)}
#nz-lang{scroll-margin-top:90px}
@media (max-width:600px){.nz-hi-jump.nz-lang-jump{margin-left:0}}
</style>'''
JS = '''<script id="nz-lang-js">
/* open the fold that matches the browser language (iw = old code for he) */
(function(){try{var b=document.getElementById('nz-lang'),l=navigator.languages||[navigator.language||''];
for(var i=0;b&&i<l.length;i++){var c=String(l[i]).slice(0,2).toLowerCase();if(c==='en'||c==='hi')return;var d=b.querySelector('details[lang="'+(c==='iw'?'he':c)+'"]');if(d){d.open=true;return}}}catch(e){}})();
</script>'''
# after #nz-hi (last block inside the section's .nz-wrap)
h0 = ex.find('<div class="nz-hi" id="nz-hi"'); assert h0 > 0
m = re.compile(r'</details></div></div>').search(ex, h0); assert m
assert ex[m.end():].strip().startswith('</div>'), ex[m.end():m.end()+80]
ex = ex[:m.end()] + BLOCK + CSS + JS + ex[m.end():]
j = '<span aria-hidden="true">↓</span></a></p>'; assert ex.count(j) == 1
ex = ex.replace(j, '<span aria-hidden="true">↓</span></a> <a class="nz-hi-jump nz-lang-jump" href="#nz-lang">Guides in 9 languages <span aria-hidden="true">↓</span></a></p>')
s = s[:x0] + ex + s[x1:]
open(dst, 'w', encoding='utf-8').write(s)
print('ok explore +%d, languages %d links' % (added, nl))
