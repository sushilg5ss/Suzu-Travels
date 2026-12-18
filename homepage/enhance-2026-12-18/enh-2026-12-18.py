#!/usr/bin/env python3
"""Homepage Enhancement 2026-12-18n.
1) #nz-lw "Long weekends 2027": 11 breaks (Christmas 2026 - Christmas 2027) with a day strip (holiday / optional /
   leave / weekend), peak or off-peak tag, 3 fitting trips from nz-data at that date's rate, guides, WhatsApp, .ics.
   Skips past breaks by itself (IST). Fills the gap when #nz-ny hides on 7 Jan.
2) Festival calendar: Holi 22 -> 23 Mar 2027, Lohri 13 -> 14 Jan 2027, + Republic Day.
3) nz-trip-date event in the nature JS: a trip opened from a weekend shows the rate for that weekend.
4) Explore links to pages of 16-18 Dec.
Usage: python3 enh-2026-12-18.py live.html jsdir outdir
"""
import sys, re, json, hashlib, html, pathlib, datetime as dt
src, jsd, out = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
s = open(src, encoding='utf-8').read(); W = 'https://suzutravels.com/'
assert 'id="nz-lw"' not in s
def one(t, a, b, n=1):
    assert t.count(a) == n, (t.count(a), a[:80]); return t.replace(a, b)
def ship(old, new_text, stem):
    """write a hashed JS file, repoint the page at it"""
    global s
    name = '%s.%s.js' % (stem, hashlib.sha256(new_text.encode()).hexdigest()[:8])
    p = out / 'nz' / 'js'; p.mkdir(parents=True, exist_ok=True); (p / name).write_text(new_text, encoding='utf-8')
    s = one(s, '/nz/js/' + old, '/nz/js/' + name); print('js', name)

# ---------- festival dates ----------
js = (jsd / 'nz-tk-js.801dae27.js').read_text(encoding='utf-8')
js = one(js, '{"s": "2027-01-13", "e": "", "t": "Lohri"', '{"s": "2027-01-14", "e": "", "t": "Lohri"')
js = one(js, '{"s": "2027-03-22", "e": "", "t": "Holi"', '{"s": "2027-03-23", "e": "", "t": "Holi"')
js = one(js, '{"s": "2027-02", "e": "", "t": "Losar', '{"s": "2027-01-26", "e": "", "t": "Republic Day", "w": "Delhi · All India", "n": "Parade on Kartavya Path; a Tuesday, so one day off makes four.", "u": "https://suzutravels.com/republic-day-parade-tickets/", "x": true}, {"s": "2027-02", "e": "", "t": "Losar')
js = one(js, "'In '+days+' days'", "days===1?'Tomorrow':'In '+days+' days'")
ship('nz-tk-js.801dae27.js', js, 'nz-tk-js')
s = one(s, 'data-s="2027-01-13"><div class="d"><b>13</b>', 'data-s="2027-01-14"><div class="d"><b>14</b>')
s = one(s, 'data-s="2027-03-22"><div class="d"><b>22</b>', 'data-s="2027-03-23"><div class="d"><b>23</b>')
L = '<a class="nz-tk-fe" href="/winter-spiti-valley-guide-2026-27/" data-s="2027-02">'
s = one(s, L, '<a class="nz-tk-fe" href="/republic-day-parade-tickets/" data-s="2027-01-26"><div class="d"><b>26</b><span>Jan 27</span></div><div><h4>Republic Day</h4><p>Delhi · All India · Parade on Kartavya Path; a Tuesday, so one day off makes four.</p></div><span class="in">Fixed date</span></a>' + L)

# ---------- quiz: stale "63 trips" ----------
q = (jsd / 'nz-quiz-js.be48984f.js').read_text(encoding='utf-8')
ship('nz-quiz-js.be48984f.js', one(q, 'Browse all 63 trips', 'Browse all trips'), 'nz-quiz-js')

# ---------- nature JS: open a trip for a given date ----------
n = (jsd / 'suzu-nature-2026-10-js.4952e1e3.js').read_text(encoding='utf-8')
n = one(n, "fromHash();window.addEventListener('hashchange',fromHash);",
 "fromHash();window.addEventListener('hashchange',fromHash);\n/* nz-trip-date 2026-12-18: other blocks can open a trip for a travel date, so the sheet shows that date's rate */\n"
 "document.addEventListener('nz-trip-date',function(e){var d=e.detail||{};if(!BY[d.slug]||!/^\\d{4}-\\d\\d-\\d\\d$/.test(d.date||''))return;e.preventDefault();sel.date=d.date;openTrip(d.slug)});")
ship('suzu-nature-2026-10-js.4952e1e3.js', n, 'suzu-nature-2026-10-js')

# ---------- long weekends ----------
T = {t['slug']: t for t in json.loads(re.search(r'id="nz-data"[^>]*>(.*?)</script>', s, re.S)[1])['trips']}
# start, day codes (W weekend, H gazetted holiday, R optional/restricted holiday, L leave, X holiday lost to a weekend), name, leave text, note, guides, trips
LW = [
 ('2026-12-25', 'HWW', 'Christmas', 'No leave', 'Christmas Day is a Friday this year, so the weekend comes free. Hill hotels are at peak rates.',
  [('christmas-in-shimla', 'Christmas in Shimla'), ('christmas-new-year-manali-packages', 'Manali Christmas trips'), ('snow-tracker', 'Live snow tracker')], ['gifts-of-nature', 'udaipur-2n', 'corbett']),
 ('2027-01-01', 'RWW', 'New Year', '0–1 day’s leave', 'New Year’s Day is a Friday and an optional holiday, so check if your office gives it.',
  [('new-year-in-shimla', 'New Year in Shimla'), ('new-year-in-rishikesh', 'New Year in Rishikesh'), ('new-year-in-goa', 'New Year in Goa')], ['gifts-of-nature', 'goa-weekend', 'udaipur-2n']),
 ('2027-01-14', 'RRWW', 'Lohri &amp; Sankranti', '1–2 days’ leave', 'Lohri bonfires on Thursday night, then a snow-month weekend after peak rates end on 5 January.',
  [('lohri-2027', 'Lohri 2027 guide'), ('manali-snowfall-prediction', 'Manali snowfall prediction'), ('snowfall-places-in-india', '20 places to see snow')], ['chandigarh-shimla', 'mussoorie', 'udaipur-kumbhalgarh']),
 ('2027-01-23', 'WWLH', 'Republic Day', '1 day’s leave', 'Take Monday off and you get four days in the snow month, at off-peak rates.',
  [('republic-day-parade-tickets', 'Parade tickets'), ('mussoorie-in-january', 'Mussoorie in January'), ('manali-winter-carnival', 'Manali Winter Carnival')], ['chandigarh-shimla', 'mussoorie', 'rajasthan-3n']),
 ('2027-03-20', 'WWRHLLHWW', 'Holi &amp; Good Friday', '2–3 days’ leave', 'Holi on Tuesday and Good Friday fall in one week: nine days off for two or three days of leave, long enough for a full Himachal loop.',
  [('manali-in-march', 'Manali in March'), ('india-tours/holi-festival-tour', 'Holi festival guide'), ('kashmir-in-march', 'Kashmir in March')], ['incredible-himachal-delhi', 'unforgettable-himachal-chandigarh', 'magical-kashmir']),
 ('2027-04-15', 'HLWWH', 'Ram Navami &amp; Mahavir Jayanti', '1 day’s leave', 'Take Friday off for five days. Mild weather in Dharamshala and Dalhousie, spring flowers in Kashmir.',
  [('chaitra-navratri-2027', 'Chaitra Navratri 2027'), ('kashmir-in-april', 'Kashmir in April'), ('long-weekends-2027', 'All 2027 long weekends')], ['dharamshala-dalhousie-delhi', 'attractive-manali-delhi', 'luxury-kashmir']),
 ('2027-05-15', 'WWHLLHLWW', 'Bakrid &amp; Buddha Purnima', '3 days’ leave', 'Nine days as summer holidays begin. Bakrid follows the moon and may move by a day.',
  [('manali-in-may', 'Manali in May'), ('kashmir-in-may', 'Kashmir in May'), ('ladakh-in-may', 'Ladakh in May')], ['kinnaur-sangla-chitkul', 'incredible-himachal-delhi', 'magical-kashmir']),
 ('2027-08-14', 'WXLR', 'Independence Day &amp; Rakhi', '1–2 days’ leave', 'Monsoon rain can close hill roads in Himachal, so the drier side, Ladakh, is the safer choice. Rakhi is an optional holiday.',
  [('ladakh-in-august', 'Ladakh in August'), ('kashmir-in-august', 'Kashmir in August')], ['glimpses-ladakh', 'ladakh-bike']),
 ('2027-10-08', 'RXW', 'Dussehra', '0–1 day’s leave', 'Dussehra is a Saturday; the optional Friday holiday makes it three days. Kullu’s fair starts this weekend.',
  [('kashmir-in-october', 'Kashmir in October'), ('ladakh-in-october', 'Ladakh in October'), ('long-weekends-2027', 'All 2027 long weekends')], ['gifts-of-nature', 'udaipur-2n', 'goa-weekend']),
 ('2027-10-29', 'HWW', 'Diwali', 'No leave', 'Diwali is a Friday, so three days come free.',
  [('diwali-2027', 'Diwali 2027 dates'), ('rajasthan-tour-packages', 'Rajasthan tour packages'), ('long-weekends-2027', 'All 2027 long weekends')], ['gifts-of-nature', 'udaipur-2n', 'corbett']),
 ('2027-12-24', 'RXW', 'Christmas 2027', '0–1 day’s leave', 'Christmas is a Saturday; the optional Christmas Eve holiday on Friday makes it three days.',
  [('christmas-in-shimla', 'Christmas in Shimla'), ('christmas-in-goa', 'Christmas in Goa'), ('christmas-in-kerala', 'Christmas in Kerala')], ['gifts-of-nature', 'goa-weekend', 'udaipur-2n']),
]
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); WD = 'Mon Tue Wed Thu Fri Sat Sun'.split()
KIND = {'W': ('w', 'weekend'), 'H': ('h', 'holiday'), 'R': ('r', 'optional holiday'), 'L': ('l', 'take leave'), 'X': ('h', 'holiday, on a weekend')}
def peak(d): return (d.month == 3 and d.day >= 15) or d.month in (4, 5, 6, 10) or (d.month == 12 and d.day >= 20) or (d.month == 1 and d.day <= 5)
def inr(v):
    v = str(int(v)); h, t = v[:-3], v[-3:]
    return '₹' + (h + ',' if h else '') + t
def rng(a, b): return ('%d–%d %s' % (a.day, b.day, MON[a.month - 1])) if a.month == b.month else '%d %s–%d %s' % (a.day, MON[a.month-1], b.day, MON[b.month-1])
tabs = panels = ''
for i, (st, code, name, leave, note, guides, trips) in enumerate(LW):
    a = dt.date.fromisoformat(st); L = len(code); b = a + dt.timedelta(L - 1); pk = peak(a); assert pk == peak(b)
    days = ''
    for k, c in enumerate(code):
        d = a + dt.timedelta(k)
        assert (d.weekday() >= 5) == (c in 'WX'), (st, k, c)
        cl, lab = KIND[c]
        days += '<li class="%s"><small>%s</small><b>%d</b><span>%s</span></li>' % (cl, WD[d.weekday()], d.day, {'w': 'Weekend', 'h': 'Holiday', 'r': 'Optional', 'l': 'Leave'}[cl])
    rows = ''
    for sl in trips:
        t = T[sl]; assert a.month in t['months'], (st, sl)
        extra = t['days'] - L
        fit = '%dD/%dN from %s' % (t['days'], t['nights'], html.escape(t['start']))
        if extra > 0: fit += ' · %d more day%s off' % (extra, '' if extra == 1 else 's')
        if t['price']:
            v = int(t['price'] * 1.25 + .5) if pk else t['price']
            pr = '<b>%s</b><small>per person, %s</small>' % (inr(v), 'peak rate' if pk else 'off-peak')
        else: pr = '<b class="rq">Price on request</b>'
        rows += '<li><a href="#trip-%s" data-lw-trip="%s"><span class="t">%s</span><span class="m">%s</span><span class="p">%s</span></a></li>' % (sl, sl, html.escape(t['title']), fit, pr)
    g = ''.join('<a href="%s%s/">%s</a>' % (W, u, x) for u, x in guides)
    yr = " ’%02d" % (a.year % 100) if a.year == 2026 else ''
    on = i == 0
    tabs += ('<button type="button" role="tab" id="nz-lw-t%d" aria-controls="nz-lw-p%d" aria-selected="%s"%s data-a="%s" data-b="%s"><b>%s%s</b><span>%s</span><small>%d days · %s</small></button>'
             % (i, i, 'true' if on else 'false', '' if on else ' tabindex="-1"', a, b, rng(a, b), yr, name, L, leave.lower()))
    panels += ('<div class="nz-lw-p" role="tabpanel" id="nz-lw-p%d" aria-labelledby="nz-lw-t%d"%s><div class="nz-lw-l"><p class="nz-lw-tags"><span class="nz-lw-pk%s">%s</span><span>%s</span></p><h3>%s, %s %d</h3><p>%s</p><ol class="nz-lw-days" data-n="%d">%s</ol>'
               '<p class="nz-lw-g"><span>Read first</span>%s</p></div><div class="nz-lw-r"><p class="nz-lw-rh">Trips that fit these dates</p><ul>%s</ul><div class="nz-lw-act"><button type="button" class="nz-btn nz-btn-line" data-lw-ics>Add to calendar</button></div></div></div>'
               % (i, i, '' if on else ' hidden', ' on' if pk else '', 'Peak rates, +25%' if pk else 'Off-peak rates', leave, name, rng(a, b), a.year, note, L, days, g, rows))
SEC = ('<!-- SUZU NATURE 2026-12-18: long weekends -->\n<section class="nz nz-lw" id="nz-lw" aria-labelledby="nz-lw-h"><div class="nz-wrap"><div class="nz-lw-top"><span class="nz-eyebrow">Long weekends to the end of 2027</span>'
 '<h2 id="nz-lw-h">Take one day off, get four days away</h2><span class="hi" lang="hi">एक दिन की छुट्टी, चार दिन का सफ़र</span>'
 '<p>Pick a break to see which days are holidays, how much leave it needs, and trips that fit with the rate for those dates.</p></div>'
 '<div class="nz-lw-rail" role="tablist" aria-label="Long weekends">' + tabs + '</div>' + panels +
 '<p class="nz-lw-n">Holidays follow the central government list for 2027 (DoPT, 16 July 2026); state and office calendars differ. Trip days count from the start city shown. '
 '<a href="' + W + 'long-weekends-2027/">Full list with leave plans</a></p></div></section>\n')
CSS = '''<style id="nz-fix-css">
/* 2026-12-18: .nz a{color:inherit} was painting WhatsApp buttons dark green on green (65 cards, sheet, toolkit) */
.nz a.nz-btn-wa{color:#fff}
.nz button.nz-btn{font-family:inherit}
.nz-sheet .nz-sc>.nz-qf{padding:12px 22px}
</style>
<style id="nz-lw-css">
/* nz-lw 2026-12-18 */
.nz-lw{padding:clamp(40px,6vw,72px) 0 8px;background:linear-gradient(180deg,#fff,var(--nz-snow));content-visibility:auto;contain-intrinsic-size:auto 900px;scroll-margin-top:70px}
.nz-lw-top{display:grid;gap:8px;justify-items:start;margin-bottom:20px}
.nz-lw-top h2{font-size:clamp(1.55rem,3.2vw,2.3rem);line-height:1.15}
.nz-lw-top .hi{font-family:var(--nz-deva);color:#9A4A07;font-size:1.12rem}
.nz-lw-top p{color:var(--nz-muted);max-width:60ch}
.nz-lw-rail{display:flex;gap:10px;overflow-x:auto;scrollbar-width:thin;padding:4px 4px 12px;margin:0 -4px;scroll-padding-left:4px}
.nz-lw-rail button{flex:0 0 auto;min-width:154px;min-height:44px;text-align:left;display:grid;gap:3px;align-content:start;padding:12px 14px;border-radius:16px;border:1.5px solid var(--nz-line);background:#fff;color:var(--nz-text);font:500 .84rem/1.35 var(--nz-body);cursor:pointer}
.nz-lw-rail b{font:800 1.02rem/1.2 var(--nz-display);color:var(--nz-ink);white-space:nowrap}
.nz-lw-rail span{font-weight:700;white-space:nowrap}
.nz-lw-rail small{color:var(--nz-muted);font-size:.78rem;white-space:nowrap}
.nz-lw-rail button[aria-selected=true]{background:var(--nz-forest);border-color:var(--nz-forest);color:#fff}
.nz-lw-rail button[aria-selected=true] b{color:#fff}.nz-lw-rail button[aria-selected=true] small{color:#D8EBDD}
@media (hover:hover){.nz-lw-rail button:not([aria-selected=true]):hover{border-color:var(--nz-emerald)}}
.nz-lw-p{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:26px;background:#fff;border:1px solid var(--nz-line);border-radius:var(--nz-r);box-shadow:var(--nz-shadow);padding:clamp(16px,2.6vw,28px);margin-top:4px}
.nz-lw-l{display:grid;gap:12px;align-content:start}
.nz-lw-l h3{font-size:1.28rem;line-height:1.25}
.nz-lw-tags{display:flex;flex-wrap:wrap;gap:8px}
.nz-lw-tags span{font:700 .8rem/1 var(--nz-body);padding:8px 12px;border-radius:999px;background:var(--nz-mint);color:var(--nz-forest)}
.nz-lw-tags .on{background:#FFEBDD;color:#8A3A05}
.nz-lw-days{list-style:none;margin:4px 0;padding:0;display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:6px}
.nz-lw-days[data-n="3"]{grid-template-columns:repeat(3,minmax(0,110px))}.nz-lw-days[data-n="4"]{grid-template-columns:repeat(4,minmax(0,110px))}.nz-lw-days[data-n="5"]{grid-template-columns:repeat(5,minmax(0,100px))}
.nz-lw-days li{display:grid;justify-items:center;gap:3px;padding:9px 2px;border-radius:12px;background:var(--nz-mint);color:var(--nz-forest);min-width:0}
.nz-lw-days small{font:600 .74rem/1 var(--nz-body)}
.nz-lw-days b{font:800 1.25rem/1.1 var(--nz-display)}
.nz-lw-days span{font:600 .7rem/1.1 var(--nz-body)}
.nz-lw-days .h{background:var(--nz-forest);color:#fff}
.nz-lw-days .r{background:var(--nz-gold-soft);color:#6B4D00;box-shadow:inset 0 0 0 1.5px #D9B64A}
.nz-lw-days .l{background:#fff;color:#8A3A05;box-shadow:inset 0 0 0 2px #E8590C}
.nz-lw-g{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.nz-lw-g span{font:700 .84rem var(--nz-body);color:var(--nz-muted);margin-right:2px}
.nz-lw-g a{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border-radius:999px;border:1.5px solid var(--nz-line);background:var(--nz-snow);color:var(--nz-forest);font:700 .86rem var(--nz-body);text-decoration:none}
.nz-lw-rh{font:800 1rem/1.3 var(--nz-display);color:var(--nz-ink)}
.nz-lw-r{display:grid;gap:12px;align-content:start}
.nz-lw-r ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.nz-lw-r li a{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 14px;align-items:center;padding:12px 14px;border-radius:14px;border:1.5px solid var(--nz-line);text-decoration:none;color:var(--nz-text);background:var(--nz-snow)}
.nz-lw-r li .t{font-weight:700;color:var(--nz-ink)}
.nz-lw-r li .m{grid-column:1;font-size:.84rem;color:var(--nz-muted)}
.nz-lw-r li .p{grid-column:2;grid-row:1/3;text-align:right;display:grid}
.nz-lw-r li .p b{font:800 1.08rem/1.2 var(--nz-display);color:var(--nz-forest)}
.nz-lw-r li .p .rq{font-size:.86rem}
.nz-lw-r li .p small{font-size:.74rem;color:var(--nz-muted)}
@media (hover:hover){.nz-lw-r li a:hover,.nz-lw-g a:hover{border-color:var(--nz-emerald);background:#fff}}
.nz-lw-act{display:flex;flex-wrap:wrap;gap:10px}
.nz-lw-act .nz-btn{min-height:46px}
.nz-lw-n{margin-top:14px!important;font-size:.84rem;color:var(--nz-muted)}
.nz-lw-n a{color:var(--nz-forest);font-weight:700;text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:14px 0;margin:-14px 0}
@media (max-width:768px){.nz-lw-g a,.nz-lw-act .nz-btn{min-height:49px}.nz-lw-n a{padding:17px 0;margin:-17px 0}}
@media (max-width:860px){.nz-lw-p{grid-template-columns:minmax(0,1fr);gap:20px}}
@media (max-width:600px){.nz-lw-days[data-n="9"]{grid-template-columns:repeat(5,minmax(0,1fr))}.nz-lw-act .nz-btn{flex:1 1 100%}}
@media (prefers-reduced-motion:no-preference){.nz-lw-p.in{animation:nzlwin .28s ease both}@keyframes nzlwin{from{opacity:0;transform:translateY(8px)}}}
</style>
'''
JS = '''<script id="nz-lw-js">
/* nz-lw 2026-12-18: long-weekend tabs. Past breaks are hidden (IST); trips open in the sheet with the weekend's date, so the rate matches. */
(function(){
 var R=document.getElementById('nz-lw');if(!R)return;
 var T=[].slice.call(R.querySelectorAll('[role=tab]')),now=new Date(Date.now()+19800000).toISOString().slice(0,10);
 var live=T.filter(function(t){var p=t.getAttribute('data-a')<=now;if(p)t.hidden=true;return !p});
 function pan(t){return document.getElementById(t.getAttribute('aria-controls'))}
 if(!live.length){R.hidden=true;return}
 /* same WhatsApp number as the page's bottom bar */
 var w=document.querySelector('#szcta a[href*="wa.me/"]')||document.querySelector('a[href*="wa.me/9"]'),num=w&&(w.getAttribute('href').match(/wa\\.me\\/(\\d+)/)||[])[1];
 function text(t){return t.querySelector('span').textContent+', '+t.querySelector('b').textContent+' ('+t.querySelector('small').textContent+')'}
 if(num)live.forEach(function(t){var a=document.createElement('a');a.className='nz-btn nz-btn-wa';a.target='_blank';a.rel='noopener';a.textContent='Plan this break on WhatsApp';
  a.href='https://wa.me/'+num+'?text='+encodeURIComponent('Hi Suzu Travels, please plan a trip for the long weekend: '+text(t)+'. We are 2 adults, starting from ');pan(t).querySelector('.nz-lw-act').insertBefore(a,pan(t).querySelector('[data-lw-ics]'))});
 function pick(t,user){T.forEach(function(x){var on=x===t,p=pan(x);x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;p.hidden=!on;p.classList.toggle('in',on&&!!user)});
  if(user){var r=t.parentNode;try{r.scrollTo({left:t.offsetLeft-r.offsetLeft-12,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}catch(e){}}}
 pick(live[0]);
 R.addEventListener('keydown',function(e){var t=e.target.closest('[role=tab]');if(!t)return;var i=live.indexOf(t),k={ArrowRight:i+1,ArrowLeft:i-1,Home:0,End:live.length-1}[e.key];if(k===undefined)return;e.preventDefault();t=live[(k+live.length)%live.length];pick(t,1);t.focus()});
 function nx(d){var x=new Date(d+'T00:00:00Z');x.setUTCDate(x.getUTCDate()+1);return x.toISOString().slice(0,10)}
 R.addEventListener('click',function(e){
  var t=e.target.closest('[role=tab]');if(t){pick(t,1);return}
  var cur=T.filter(function(x){return x.getAttribute('aria-selected')==='true'})[0],a=cur.getAttribute('data-a'),b=cur.getAttribute('data-b');
  var l=e.target.closest('[data-lw-trip]');
  if(l){if(e.metaKey||e.ctrlKey||e.shiftKey)return;var ev=new CustomEvent('nz-trip-date',{cancelable:true,detail:{slug:l.getAttribute('data-lw-trip'),date:a}});if(!document.dispatchEvent(ev))e.preventDefault();return}
  if(e.target.closest('[data-lw-ics]')){
   var z=function(d){return d.replace(/-/g,'')},n=cur.querySelector('span').textContent,s=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Suzu Travels//Long weekends//EN','BEGIN:VEVENT','UID:lw-'+a+'@suzutravels.com','DTSTAMP:'+new Date().toISOString().replace(/[-:]|\\.\\d+/g,''),'DTSTART;VALUE=DATE:'+z(a),'DTEND;VALUE=DATE:'+z(nx(b)),'SUMMARY:Long weekend: '+n.replace(/,/g,'\\\\,'),'DESCRIPTION:Trip ideas: https://suzutravels.com/#nz-lw','TRANSP:TRANSPARENT','END:VEVENT','END:VCALENDAR',''].join('\\r\\n');
   var u=URL.createObjectURL(new Blob([s],{type:'text/calendar'})),d=document.createElement('a');d.href=u;d.download='long-weekend-'+a+'.ics';document.body.appendChild(d);d.click();d.remove();setTimeout(function(){URL.revokeObjectURL(u)},4000)}
 });
})();
</script>
'''
Q = '<!-- SUZU NATURE 2026-10-10: trip finder quiz -->'
s = one(s, Q, CSS + SEC + JS + '\n' + Q)

# ---------- Explore links ----------
FOLDS = {
 'More activities': [('adventure/things-to-do-in-jibhi/', 'Things to do in Jibhi'), ('adventure/things-to-do-in-kasol/', 'Things to do in Kasol')],
 'More peaks, gear &amp; safety guides': [('mountains-of-india/mountain-ranges-of-india/', 'Mountain ranges of India'), ('mountains-of-india/pir-panjal-range/', 'Pir Panjal range')],
 'More Himachal plans, valleys &amp; guides': [('snow-leopard-conservation-spiti/', 'Snow leopards in Spiti')],
 'More Kashmir guides': [('jammu-to-srinagar-train/', 'Jammu to Srinagar train'), ('thiksey-monastery/', 'Thiksey Monastery, Ladakh'), ('ladakh-snow-leopard-safari-2026-routes-season-and-booking/', 'Ladakh snow leopard safari')],
 'Temple, Jyotirlinga &amp; Char Dham guides': [('vaishno-devi-in-january/', 'Vaishno Devi in January'), ('chaitra-navratri-2027/', 'Chaitra Navratri 2027'), ('pilgrimage-tours/ambaji/', 'Ambaji temple, Gujarat'), ('pilgrimage-tours/sanwaliya-seth/', 'Sanwaliya Seth temple'),
   ('places-to-visit-in-prayagraj/', 'Places to visit in Prayagraj'), ('jain-tour-packages/jain-dharamshala/', 'Jain dharamshala booking'), ('jain-tour-packages/goa-jain-temples-tour/', 'Goa Jain temples tour')],
 'India guides for overseas guests': [('india-tours/gwalior/', 'Gwalior: the fort &amp; palace'), ('india-tours/nainital/', 'Nainital &amp; the Kumaon hills'), ('india-trip-planner/', 'Plan an India trip in 5 steps')],
 'Kerala &amp; Rajasthan guides': [('mandawa/', 'Mandawa painted havelis'), ('jodhpur-tour-package/', 'Jodhpur tour package'), ('jatayu-earth-center/', 'Jatayu Earth’s Center')],
 'Goa &amp; South India guides': [('anjuna-flea-market/', 'Anjuna flea market days'), ('pichavaram-mangrove-forest/', 'Pichavaram mangroves'), ('ramoji-film-city-ticket-price/', 'Ramoji Film City tickets'), ('havelock-island/', 'Havelock Island ferries')],
 'East, North-East &amp; Kutch guides': [('dawki-river/', 'Dawki river boating')],
 'North, West &amp; Central India city guides': [('landour/', 'Landour, Mussoorie'), ('tadoba-safari-booking/', 'Tadoba safari booking'), ('mahabaleshwar-strawberry-season/', 'Mahabaleshwar strawberries')],
 'More cab routes &amp; city taxis': [('cabs/srinagar-airport-taxi/', 'Srinagar airport taxi'), ('cabs/kashmir-taxi-package/', 'Kashmir taxi package, 5 days')],
}
x0 = s.find('<section class="nz nz-explore" id="nz-explore"'); x1 = s.find('</section>', x0); ex = s[x0:x1]; added = 0
for title, items in FOLDS.items():
    m = re.compile(r'(<summary>' + re.escape(title) + r' <span>\()(\d+)(\)</span></summary><ul>)(.*?)(</ul></details>)', re.S).search(ex); assert m, title
    for u, _ in items: assert 'href="' + W + u + '"' not in ex, ('dup', u)
    n = int(m[2]) + len(items); assert m[4].count('<li>') + len(items) == n, title
    ex = ex[:m.start()] + m[1] + str(n) + m[3] + m[4] + ''.join('<li><a href="%s%s">%s</a></li>' % (W, u, t) for u, t in items) + m[5] + ex[m.end():]
    added += len(items)
s = s[:x0] + ex + s[x1:]
(out / 'after.html').write_text(s, encoding='utf-8'); print('explore +%d' % added, len(s.encode()))
