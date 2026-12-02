#!/usr/bin/env python3
"""Homepage enhancement 2 Dec 2026 (night).
1. #nz-pop: two new link rows ("More packages & travel rules", "New places-to-visit guides")
   = CEO-desk 1-2 Dec link-in list (14 pages, none linked from the homepage before). Date note -> 2 Dec.
2. Trip sheet: "Permits for this trip" note (roadmap 3) for 6 Ladakh trips and 4 Spiti-via-Kinnaur trips,
   only facts from official sources (lahdclehpermit.in / ladakh.gov.in, hpkinnaur.nic.in), checked 2 Dec 2026.
Usage: python3 enh-2026-12-02.py before.html after.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()

def once(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)

assert 'checked 2 Dec 2026.</p>' not in s and 'nz-pop-r nz-pop-new' not in s, 'already applied'

# ---- 1. #nz-pop rows ----
U = 'https://suzutravels.com/'
row = lambda h, items: '<div class="nz-pop-r"><h3>%s</h3><ul>%s</ul></div>' % (h, ''.join('<li><a href="%s%s">%s</a></li>' % (U, u, t) for u, t in items))
R3 = row('More packages &amp; travel rules', [
    ('jaipur-tour-package/', 'Jaipur tour package'),
    ('udaipur-tour-package/', 'Udaipur tour package'),
    ('ladakh-permit/', 'Ladakh permit for Indians &amp; foreigners'),
    ('taj-mahal-tickets/', 'Taj Mahal ticket price &amp; timings'),
    ('delhi-to-srinagar-train/', 'Delhi to Srinagar train'),
    ('pilgrimage-tours/tirupati-balaji/', 'Tirupati Balaji darshan booking'),
])
R4 = row('New: places to visit guides', [
    ('pondicherry-tourist-places/', 'Pondicherry tourist places'),
    ('places-to-visit-in-meghalaya/', 'Places to visit in Meghalaya'),
    ('places-to-visit-in-darjeeling/', 'Places to visit in Darjeeling'),
    ('coorg-tourist-places/', 'Coorg tourist places'),
    ('nainital-tourist-places/', 'Nainital tourist places'),
    ('lachung-yumthang-valley/', 'Lachung &amp; Yumthang Valley'),
    ('ooty-in-december/', 'Ooty in December'),
    ('kerala-in-january/', 'Kerala in January'),
])
R3 = R3.replace('class="nz-pop-r"', 'class="nz-pop-r nz-pop-new"', 1)
once('<a href="https://suzutravels.com/munnar-trip-plan-2-days/">Munnar trip plan for 2 days</a></li></ul></div></div>',
     '<a href="https://suzutravels.com/munnar-trip-plan-2-days/">Munnar trip plan for 2 days</a></li></ul></div>' + R3 + R4 + '</div>')
once('starting prices printed on each package page (checked 30 Nov 2026)', 'starting prices printed on each package page (checked 2 Dec 2026)')

# ---- 2. Refresh the existing trip-sheet permits block (nz-pm-js, 18 Oct) with tonight's official checks ----
i = s.index('<script id="nz-pm-js">'); j = s.index('</script>', i)
blk = s[i:j]
def rep(old, new):
    global blk
    assert blk.count(old) == 1, old[:60]
    blk = blk.replace(old, new)
rep(" lad:{t:'Ladakh green fee (Indian guests)',d:'Leh district collects an environment fee, Red Cross fund and wildlife fee for Nubra, Pangong, Khardung La and other protected areas. Pay online, or ask us to arrange it.',l:'https://www.lahdclehpermit.in/',n:'LAHDC Leh portal'},",
    " lad:{t:'Indian citizens: no Inner Line Permit, pay the Ladakh tourist fee',d:'Leh district collects an environment (green) fee, Red Cross Fund and wildlife fee for Nubra, Pangong, Khardung La and the other listed circuits. Pay online on the official portal and carry the printed slips with a photo ID, or ask us to arrange it.',l:'https://www.lahdclehpermit.in/',n:'LAHDC Leh portal',l2:'https://suzutravels.com/ladakh-permit/',n2:'Our Ladakh permit guide 2026-27'},")
rep(" ilp:{t:'Foreign nationals: Inner Line Permit',d:'Needed for Kinnaur beyond Jangi (Nako, Tabo, Kaza route). Indian citizens need no permit for Spiti.',l:'',n:''},",
    " ilp:{t:'Foreign nationals: Inner Line Permit',d:'Needed beyond the Inner Line: Pooh block in Kinnaur (incl. Nako) and Tabo, Dhankar and Sumdo in Spiti. Given to groups of two or more sponsored by a recognised Indian travel agency; fee ₹200 per person at the e-Governance Centre. Indian citizens need no permit, only a valid photo ID.',l:'https://hpkinnaur.nic.in/tourism-guide/',n:'Kinnaur district tourist guidelines'},")
rep("Rules and fees change by season; the official portals are the final word.</p>",
    "Rules and fees change by season; the official portals are the final word. Ladakh and Kinnaur rules checked 2 Dec 2026.</p>")
rep("/* 18 Oct 2026 — \"Permits for this trip\" note in the trip sheet.", "/* 18 Oct 2026 — \"Permits for this trip\" note in the trip sheet (Ladakh/Kinnaur facts refreshed 2 Dec 2026).")
s = s[:i] + blk + s[j:]

# a11y: 44 px tap targets on phones under the legacy html{zoom:.9}
once("@media (prefers-reduced-motion:reduce){.nz-pm>summary::after{transition:none}}\n</style>",
     "@media (prefers-reduced-motion:reduce){.nz-pm>summary::after{transition:none}}\n@media (max-width:768px){.nz-pm>summary,.nz-pm .nz-pm-all{min-height:49px}.nz-pm a{min-height:49px;line-height:49px}}\n</style>")

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s.encode()))
