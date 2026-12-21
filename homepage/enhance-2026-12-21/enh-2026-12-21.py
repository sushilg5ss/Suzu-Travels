#!/usr/bin/env python3
"""Homepage Enhancement 2026-12-21n.
1) Speed: Sora + Plus Jakarta Sans are self-hosted in /nz/fonts/ (same Google woff2 files, same unicode ranges,
   latin + latin-ext). The Google Fonts CSS hop is gone, and the two desktop font preloads that pointed at OLD
   Google file names (downloaded, never used: ~61 KB wasted per desktop visit) now point at the files the page uses.
2) +38 Explore links to pages published 18-21 Dec (all 200, index, self-canonical).
Usage: python3 enh-2026-12-21.py live.html outdir [preload-media]
   preload-media: "all" (default) = preload Sora + PJS latin on every screen; "desktop" = (min-width: 901px) only.
"""
import sys, re, hashlib, pathlib, shutil
src, out = sys.argv[1], pathlib.Path(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'all'
here = pathlib.Path(__file__).parent
s = open(src, encoding='utf-8').read(); W = 'https://suzutravels.com/'
assert 'id="nz-font-css"' not in s
def one(t, a, b, n=1):
    assert t.count(a) == n, (t.count(a), a[:90]); return t.replace(a, b)

# ---------- 1) self-hosted fonts ----------
LATIN = 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'
gcss = (here / 'google-fonts-2026-12-21.css').read_text()
def rng(fam, sub, style):
    for b in re.findall(r'/\* ([a-z-]+) \*/\s*@font-face \{(.*?)\}', gcss, re.S):
        if b[0] == sub and "'%s'" % fam in b[1] and 'font-style: %s' % style in b[1]:
            return re.search(r'unicode-range: ([^;]+);', b[1]).group(1)
    raise SystemExit('no range ' + fam + sub + style)
FILES = [  # (family, style, weight range, subset, google file, our stem)
 ('Sora', 'normal', '100 800', 'latin', 'xMQbuFFYT72XzQUpDqW1KX4', 'Sora-latin'),
 ('Sora', 'normal', '100 800', 'latin-ext', 'xMQbuFFYT72XzQspDqW1KX7wmA', 'Sora-latinext'),
 ('Plus Jakarta Sans', 'normal', '200 800', 'latin', 'LDIoaomQNQcsA88c7O9yZ4KMCoOg4Ko20yygg_vb', 'PJS-latin'),
 ('Plus Jakarta Sans', 'normal', '200 800', 'latin-ext', 'LDIoaomQNQcsA88c7O9yZ4KMCoOg4Ko40yygg_vbd-E', 'PJS-latinext'),
 ('Plus Jakarta Sans', 'italic', '400', 'latin', 'LDIZaomQNQcsA88c7O9yZ4KMCoOg4KozySKCdSNG9OcqYQ0lCS_XOKyKRN2l', 'PJS-italic-latin'),
 ('Plus Jakarta Sans', 'italic', '400', 'latin-ext', 'LDIZaomQNQcsA88c7O9yZ4KMCoOg4KozySKCdSNG9OcqYQ0lCS_ZOKyKRN2l0Fs', 'PJS-italic-latinext'),
]
fd = out / 'nz' / 'fonts'; fd.mkdir(parents=True, exist_ok=True); faces = []; url = {}
for fam, style, wt, sub, g, stem in FILES:
    b = (here / 'src-fonts' / (g + '.woff2')).read_bytes()
    name = '%s.%s.woff2' % (stem, hashlib.sha256(b).hexdigest()[:8]); (fd / name).write_bytes(b); url[stem] = '/nz/fonts/' + name
    r = rng(fam, sub, style)
    if sub == 'latin': assert r == LATIN, (fam, r)
    faces.append('@font-face{font-family:"%s";font-style:%s;font-weight:%s;font-display:swap;src:url("%s") format("woff2");unicode-range:%s}' % (fam, style, wt, url[stem], r.replace(', ', ',')))
CSS = ('<style id="nz-font-css">/* 2026-12-21: Sora + Plus Jakarta Sans (OFL) self-hosted: the same woff2 files and unicode ranges Google Fonts serves '
       '(latin + latin-ext). No third-party font CSS request any more. Family names unchanged. */' + ''.join(faces) + '</style>')
OLD = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n    <link\n        href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&display=swap"\n'
       '        rel="stylesheet" media="print" onload="this.media=\'all\'" data-nz="nz-font-async"><noscript><link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet"></noscript>')
s = one(s, OLD, CSS)
M = '' if mode == 'all' else ' media="(min-width: 901px)"'
s = one(s, '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preload" as="font" type="font/woff2" crossorigin media="(min-width: 901px)" href="https://fonts.gstatic.com/s/sora/v17/xMQbuFFYT72XzQUpDg.woff2"><link rel="preload" as="font" type="font/woff2" crossorigin media="(min-width: 901px)" href="https://fonts.gstatic.com/s/plusjakartasans/v12/LDIoaomQNQcsA88c7O9yZ4KMCoOg4Ko20yw.woff2">',
        '<link rel="preload" as="font" type="font/woff2" crossorigin%s href="%s"><link rel="preload" as="font" type="font/woff2" crossorigin%s href="%s">' % (M, url['Sora-latin'], M, url['PJS-latin']))
assert 'fonts.googleapis.com' not in s and 'fonts.gstatic.com' not in s

# ---------- 2) Explore links ----------
FOLDS = {
 'More Himachal plans, valleys &amp; guides': [('snowfall-near-delhi/', 'Snowfall near Delhi: 11 nearest places')],
 'More activities': [('adventure/koksar-lahaul/', 'Koksar, Lahaul in snow'), ('adventure/saurabh-van-vihar-palampur/', 'Saurabh Van Vihar, Palampur'), ('adventure/naddi-view-point-dal-lake/', 'Naddi view point &amp; Dal Lake walk')],
 'More peaks, gear &amp; safety guides': [('mountains-of-india/dhauladhar-range/', 'Dhauladhar range'), ('mountains-of-india/karakoram-range/', 'Karakoram range in India'), ('mountains-of-india/siachen-glacier/', 'Siachen Glacier facts')],
 'Temple, Jyotirlinga &amp; Char Dham guides': [('triveni-ghat-rishikesh/', 'Triveni Ghat aarti, Rishikesh'), ('pilgrimage-tours/dharmasthala/', 'Dharmasthala temple'), ('pilgrimage-tours/murudeshwar/', 'Murudeshwar temple'), ('pilgrimage-tours/tarapith/', 'Tarapith temple'),
   ('ganesh-chaturthi-2027/', 'Ganesh Chaturthi 2027'), ('jain-tour-packages/jirawala-nakoda-jain-tirth-yatra/', 'Jirawala &amp; Nakoda Jain yatra'), ('jain-tour-packages/mahavirji-tijara-jain-yatra/', 'Tijara &amp; Shri Mahavirji yatra'), ('jain-tour-packages/jain-food-guide/', 'Jain food guide for travel')],
 'India guides for overseas guests': [('india-tours/coorg/', 'Coorg coffee hills'), ('india-tours/valley-of-flowers/', 'Valley of Flowers trek'), ('india-tours/lucknow/', 'Lucknow: see, eat, get there')],
 'Kerala &amp; Rajasthan guides': [('jaisalmer-tour-package-from-delhi/', 'Jaisalmer tour from Delhi'), ('rajasthan-tour-package-from-bangalore/', 'Rajasthan tour from Bangalore'), ('jaisalmer-desert-festival/', 'Jaisalmer Desert Festival 2027'),
   ('gadisar-lake/', 'Gadisar Lake, Jaisalmer'), ('kuldhara/', 'Kuldhara village'), ('munnar-in-january/', 'Munnar in January')],
 'Goa &amp; South India guides': [('mandovi-river-cruise/', 'Mandovi river cruise, Goa'), ('kolukkumalai/', 'Kolukkumalai sunrise jeep'), ('nandi-hills/', 'Nandi Hills sunrise'), ('agatti-island/', 'Agatti Island, Lakshadweep')],
 'East, North-East &amp; Kutch guides': [('meghalaya-in-january/', 'Meghalaya in January'), ('konark-sun-temple/', 'Konark Sun Temple'), ('nal-sarovar-bird-sanctuary/', 'Nal Sarovar bird sanctuary')],
 'North, West &amp; Central India city guides': [('agra-fort-timings/', 'Agra Fort timings &amp; tickets'), ('amrit-udyan/', 'Amrit Udyan 2027, Delhi'), ('mumbai-to-alibaug-ferry/', 'Mumbai to Alibaug ferry'), ('imagica-ticket-price/', 'Imagica ticket prices')],
 'More cab routes &amp; city taxis': [('cabs/kashmir-taxi-service/', 'Kashmir taxi service'), ('cabs/uttarakhand-taxi-service/', 'Uttarakhand taxi service')],
 'बर्फबारी और न्यू ईयर': [('kashmir-mein-barfbari/', 'कश्मीर में बर्फबारी')],
}
x0 = s.find('<section class="nz nz-explore" id="nz-explore"'); x1 = s.find('</section>', x0); ex = s[x0:x1]; added = 0
for title, items in FOLDS.items():
    m = re.compile(r'(<summary[^>]*>' + re.escape(title) + r' <span>\()(\d+)(\)</span></summary>\s*<ul[^>]*>)(.*?)(</ul>\s*</details>)', re.S).search(ex); assert m, title
    for u, _ in items: assert 'href="' + W + u + '"' not in s, ('dup', u)
    n = int(m[2]) + len(items); assert m[4].count('<li') + len(items) == n, (title, m[4].count('<li'), n)
    li = re.search(r'<li[^>]*>', m[4]).group(0)
    ex = ex[:m.start()] + m[1] + str(n) + m[3] + m[4] + ''.join('%s<a href="%s%s">%s</a></li>' % (li, W, u, t) for u, t in items) + m[5] + ex[m.end():]
    added += len(items)
s = s[:x0] + ex + s[x1:]
(out / 'after.html').write_text(s, encoding='utf-8'); print('fonts', len(FILES), 'preload', mode, '| explore +%d' % added, len(s.encode()))
