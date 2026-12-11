#!/usr/bin/env python3
"""Homepage Enhancement 2026-12-11 night.
1) #nz-pop: second card row "New package guides" (Andaman, Lakshadweep, Darjeeling & Gangtok,
   Sundarbans, Rajasthan for couples, Auli snow trip). These pages publish itineraries and
   real-cost snapshots but no Suzu package rate -> every card says "Price on request".
   Data freshness: the Spiti card linked an archive that now prints "6 Trips from Rs 28,500"
   (the Rs 22,499 Manali short circuit runs only when Kunzum is open) -> card shows Rs 28,500.
   All other 11 card rates re-checked tonight -> intro date "checked 11 Dec 2026".
2) +75 Explore links to pages published/updated 9-11 Dec (all 200, index, self-canonical),
   incl. a new fold "North, West & Central India city guides" (21).
Usage: python3 enh-2026-12-11.py live.html after.html
"""
import sys, re

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
assert 'nz-pop-g2' not in s, 'already applied'
W = 'https://suzutravels.com/'

def esc(t):
    return t.replace('&', '&amp;')

# ---------------- 1) nz-pop ----------------
a = s.find('<section class="nz nz-pop" id="nz-pop"'); assert a > 0
b = s.find('</section>', a) + len('</section>')
pop = s[a:b]

old_intro = '(checked 2 Dec 2026)'
assert pop.count(old_intro) == 1, 'intro date'
pop = pop.replace(old_intro, '(checked 11 Dec 2026)')

old_spiti = ('<span class="sub">6 road trips</span><span class="pr">from ₹22,499</span>')
assert pop.count(old_spiti) == 1, 'spiti card'
pop = pop.replace(old_spiti, '<span class="sub">6 road trips</span><span class="pr">from ₹28,500</span>')

CARDS = [
    ('andaman-tour-package/', 'Andaman tour package', 'Havelock · Neil · 5–7 days'),
    ('lakshadweep-tour-package/', 'Lakshadweep tour package', 'Agatti from Kochi · e-permit'),
    ('darjeeling-tour-package/', 'Darjeeling tour package', 'With Gangtok &amp; Kalimpong · 3–7 nights'),
    ('sundarbans-tour-package/', 'Sundarbans tour package', 'From Kolkata · boat trips'),
    ('rajasthan-couple-tour-package/', 'Rajasthan couple tour package', 'Udaipur · Jaipur · dune camp'),
    ('auli-tour-package/', 'Auli tour package', 'Snow trip from Delhi · 4 days'),
]
g2 = ''.join('<li><a class="nz-pop-c" href="%s%s"><b>%s</b><span class="sub">%s</span>'
             '<span class="pr rq">Price on request</span></a></li>' % (W, u, t, sub) for u, t, sub in CARDS)
NEWROW = ('<h3 class="nz-pop-sh">New package guides <span>islands, the East, desert &amp; snow — '
          'day-by-day routes and real costs; we quote your exact rate</span></h3>'
          '<ul class="nz-pop-g nz-pop-g2">' + g2 + '</ul>')
k = pop.find('</ul><div class="nz-pop-rows">'); assert k > 0
pop = pop[:k + 5] + NEWROW + pop[k + 5:]

CSS = '''<style id="nz-pop2-css">
/* nz-pop2 2026-12-11: second card row "New package guides" */
.nz-pop{contain-intrinsic-size:auto 1080px}
.nz-pop .nz-pop-sh{margin:26px 0 12px;font-size:1.02rem;display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px}
.nz-pop .nz-pop-sh span{font:500 .86rem var(--nz-body);color:var(--nz-muted)}
.nz-pop-g.nz-pop-g2{grid-template-columns:repeat(3,1fr)}
.nz-pop-g2 .nz-pop-c{background:#fff;border-style:dashed}
.nz-pop-g2 .nz-pop-c:hover{border-style:solid}
@media (max-width:768px){.nz-pop-g.nz-pop-g2{grid-template-columns:1fr 1fr}.nz-pop .nz-pop-sh{margin-top:20px}}
</style>'''
s = s[:a] + pop + CSS + s[b:]

# ---------------- 2) Explore links ----------------
FOLDS = {
    'More activities': [
        ('adventure/palampur-tea-garden-walk/', 'Palampur tea garden walk'),
        ('adventure/nehru-kund-manali/', 'Nehru Kund, Manali'),
    ],
    'More peaks, gear &amp; safety guides': [
        ('mountains-of-india/dunagiri/', 'Dunagiri (7,066 m)'),
        ('mountains-of-india/apsarasas-kangri/', 'Apsarasas Kangri (7,245 m)'),
    ],
    'More Kashmir guides': [
        ('delhi-to-leh-flight/', 'Delhi to Leh flight'),
        ('jain-tour-packages/kashmir-ladakh-jain-food/', 'Kashmir &amp; Ladakh tour with Jain food'),
    ],
    'Temple, Jyotirlinga &amp; Char Dham guides': [
        ('pilgrimage-tours/kailash-mansarovar-yatra/', 'Kailash Mansarovar Yatra 2027'),
        ('pilgrimage-tours/srirangam/', 'Srirangam temple'),
        ('sarnath/', 'Sarnath tickets &amp; timings'),
        ('dashashwamedh-ghat/', 'Dashashwamedh Ghat aarti'),
        ('places-to-visit-in-haridwar/', 'Places to visit in Haridwar'),
        ('places-to-visit-in-vrindavan/', 'Places to visit in Vrindavan'),
        ('places-to-visit-in-mathura/', 'Places to visit in Mathura'),
        ('places-to-visit-in-ujjain/', 'Places to visit in Ujjain'),
        ('jain-tour-packages/madhya-pradesh-jain-tirth-yatra/', 'MP Jain tirth yatra'),
        ('rishikesh-tourist-places/', 'Rishikesh tourist places'),
        ('makar-sankranti-2027/', 'Makar Sankranti 2027 date'),
    ],
    'India guides for overseas guests': [
        ('india-tours/bodh-gaya/', 'Bodh Gaya &amp; the Buddhist circuit'),
        ('india-tours/kolkata/', 'Kolkata for international visitors'),
        ('india-itinerary-2-weeks/', 'India itinerary: 2 weeks'),
        ('unveiling-the-best-time-to-visit-india/', 'Best time to visit India by region'),
        ('indian-culture-and-tradition/', 'Indian culture &amp; traditions'),
        ('statue-of-unity-tickets/', 'Statue of Unity tickets'),
    ],
    'Kerala &amp; Rajasthan guides': [
        ('fateh-sagar-lake/', 'Fateh Sagar Lake, Udaipur'),
        ('ranthambore-national-park/', 'Ranthambore safari &amp; zones'),
        ('places-to-visit-in-bikaner/', 'Places to visit in Bikaner'),
        ('rajasthan-travel-guide-2026-step-by-step-budget-itinerary/', 'Rajasthan on a budget'),
        ('eravikulam-national-park/', 'Eravikulam National Park'),
    ],
    'Goa &amp; South India guides': [
        ('goa-in-march/', 'Goa in March'),
        ('places-to-visit-in-gokarna/', 'Places to visit in Gokarna'),
        ('places-to-visit-in-bangalore/', 'Places to visit in Bangalore'),
        ('hill-stations-near-bangalore/', 'Hill stations near Bangalore'),
        ('places-to-visit-in-mysore/', 'Places to visit in Mysore'),
        ('places-to-visit-in-chikmagalur/', 'Places to visit in Chikmagalur'),
        ('places-to-visit-in-hampi/', 'Places to visit in Hampi'),
        ('places-to-visit-in-hyderabad/', 'Places to visit in Hyderabad'),
        ('places-to-visit-in-chennai/', 'Places to visit in Chennai'),
        ('mahabalipuram-tourist-places/', 'Mahabalipuram tourist places'),
        ('places-to-visit-in-madurai/', 'Places to visit in Madurai'),
        ('kodaikanal-tourist-places/', 'Kodaikanal tourist places'),
        ('places-to-visit-in-kanyakumari/', 'Places to visit in Kanyakumari'),
    ],
    'East, North-East &amp; Kutch guides': [
        ('sikkim-in-january/', 'Sikkim in January'),
        ('sikkim-permit/', 'Sikkim permit'),
        ('places-to-visit-in-gangtok/', 'Places to visit in Gangtok'),
        ('darjeeling-in-january/', 'Darjeeling in January'),
        ('best-time-to-visit-darjeeling/', 'Best time to visit Darjeeling'),
        ('kalimpong-tourist-places/', 'Kalimpong tourist places'),
        ('places-to-visit-in-shillong/', 'Places to visit in Shillong'),
        ('places-to-visit-in-kolkata/', 'Places to visit in Kolkata'),
        ('places-to-visit-in-kutch/', 'Places to visit in Kutch'),
        ('rann-of-kutch-weather/', 'Rann of Kutch weather'),
        ('places-to-visit-in-ahmedabad/', 'Places to visit in Ahmedabad'),
    ],
    'More cab routes &amp; city taxis': [
        ('cabs/dehradun-to-delhi-taxi/', 'Dehradun to Delhi taxi'),
        ('cabs/srinagar-to-pahalgam-taxi/', 'Srinagar to Pahalgam taxi'),
    ],
}
NEWFOLD_AFTER = 'East, North-East &amp; Kutch guides'
NEWFOLD_TITLE = 'North, West &amp; Central India city guides'
NEWFOLD = [
    ('places-to-visit-in-delhi/', 'Places to visit in Delhi'),
    ('places-to-visit-near-delhi/', 'Places to visit near Delhi'),
    ('hill-stations-near-delhi/', 'Hill stations near Delhi'),
    ('places-to-visit-in-agra/', 'Places to visit in Agra'),
    ('places-to-visit-in-lucknow/', 'Places to visit in Lucknow'),
    ('places-to-visit-in-chandigarh/', 'Places to visit in Chandigarh'),
    ('places-to-visit-in-amritsar/', 'Places to visit in Amritsar'),
    ('places-to-visit-in-gwalior/', 'Places to visit in Gwalior'),
    ('places-to-visit-in-bhopal/', 'Places to visit in Bhopal'),
    ('places-to-visit-in-indore/', 'Places to visit in Indore'),
    ('pachmarhi-tourist-places/', 'Pachmarhi tourist places'),
    ('places-to-visit-in-mumbai/', 'Places to visit in Mumbai'),
    ('hill-stations-near-mumbai/', 'Hill stations near Mumbai'),
    ('places-to-visit-in-lonavala/', 'Places to visit in Lonavala'),
    ('places-to-visit-in-mahabaleshwar/', 'Places to visit in Mahabaleshwar'),
    ('places-to-visit-in-pune/', 'Places to visit in Pune'),
    ('places-to-visit-near-pune/', 'Places to visit near Pune'),
    ('places-to-visit-in-nashik/', 'Places to visit in Nashik'),
    ('places-to-visit-in-aurangabad/', 'Places to visit in Aurangabad'),
    ('snowfall-places-in-india/', 'Snowfall places in India'),
    ('best-hill-stations-in-india/', 'Best hill stations in India'),
]

x0 = s.find('<section class="nz nz-explore" id="nz-explore"'); assert x0 > 0
x1 = s.find('</section>', x0)
ex = s[x0:x1]

def li(u, t):
    return '<li><a href="%s%s">%s</a></li>' % (W, u, t)

added = 0
for title, items in FOLDS.items():
    pat = re.compile(r'(<summary>' + re.escape(title) + r' <span>\()(\d+)(\)</span></summary><ul>)(.*?)(</ul></details>)', re.S)
    m = pat.search(ex); assert m, title
    body = m.group(4)
    new = [li(u, t) for u, t in items if (W + u) not in ex]
    assert len(new) == len(items), ('dup in fold', title)
    n = int(m.group(2)) + len(new)
    assert body.count('<li>') + len(new) == n, ('count mismatch', title, body.count('<li>'), m.group(2))
    ex = ex[:m.start()] + m.group(1) + str(n) + m.group(3) + body + ''.join(new) + m.group(5) + ex[m.end():]
    added += len(new)

# new fold after the East fold
pat = re.compile(r'<details class="nz-xm"><summary>' + re.escape(NEWFOLD_AFTER) + r' <span>\(\d+\)</span></summary><ul>.*?</ul></details>', re.S)
m = pat.search(ex); assert m
for u, t in NEWFOLD: assert (W + u) not in ex, u
fold = ('<details class="nz-xm"><summary>%s <span>(%d)</span></summary><ul>%s</ul></details>'
        % (NEWFOLD_TITLE, len(NEWFOLD), ''.join(li(u, t) for u, t in NEWFOLD)))
ex = ex[:m.end()] + fold + ex[m.end():]
added += len(NEWFOLD)
s = s[:x0] + ex + s[x1:]

open(dst, 'w', encoding='utf-8').write(s)
print('ok: nz-pop new row (%d cards), explore +%d links' % (len(CARDS), added))
