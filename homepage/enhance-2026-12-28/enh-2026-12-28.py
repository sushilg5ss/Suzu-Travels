#!/usr/bin/env python3
"""Homepage enhancement 28 Dec 2026 (night).
1. #nz-lw long-weekend tabs: trip rates now come from #nz-data at runtime (same peak rule
   and rounding as the trip sheet), so a rate change in the data shows here too.
   Static HTML rates refreshed for crawlers / no-JS (11 rows were 'Price on request'
   although the trips have approved prices since 26 Dec).
2. Manali from Chandigarh (Rs 9,999, 4D/3N) added to the Lohri and Republic Day tabs.
Usage: python3 enh-2026-12-28.py before.html after.html"""
import re, sys, json
A = open(sys.argv[1], encoding='utf-8').read()
s = A
d = json.loads(re.search(r'<script type="application/json" id="nz-data">(.*?)</script>', s, re.S).group(1))
T = {t['slug']: t for t in d['trips']}

def peak(ds):
    m, dd = int(ds[5:7]), int(ds[8:10])
    return (m == 3 and dd >= 15) or 4 <= m <= 6 or m == 10 or (m == 12 and dd >= 20) or (m == 1 and dd <= 5)

def inr(n):
    return '{:,}'.format(n)  # all values < 1 lakh

lw0 = s.index('id="nz-lw"'); lw1 = s.index('<script id="nz-lw-js">')
sec = s[lw0:lw1]
assert 'data-lw-trip="manali-chandigarh"' not in sec, 'already applied'

# 2. add Manali from Chandigarh as first trip in the Lohri (p2) and Republic Day (p3) panels
t = T['manali-chandigarh']
li = ('<li><a href="#trip-manali-chandigarh" data-lw-trip="manali-chandigarh"><span class="t">Manali from Chandigarh</span>'
      '<span class="m">%dD/%dN from %s</span><span class="p"><b>x</b></span></a></li>' % (t['days'], t['nights'], t['start']))
for n in (2, 3):
    i = sec.index('id="nz-lw-p%d"' % n)
    j = sec.index('<p class="nz-lw-rh">Trips that fit these dates</p><ul>', i) + len('<p class="nz-lw-rh">Trips that fit these dates</p><ul>')
    sec = sec[:j] + li + sec[j:]

# 1a. static rates from data, per panel start date
tabs = dict(re.findall(r'aria-controls="(nz-lw-p\d+)"[^>]*data-a="(\d{4}-\d\d-\d\d)"', sec))
out, pos, changed = [], 0, []
for pm in re.finditer(r'id="(nz-lw-p\d+)"', sec):
    pass
parts = re.split(r'(?=<div class="nz-lw-p" role="tabpanel" id="nz-lw-p\d+")', sec)
new = []
for part in parts:
    m = re.match(r'<div class="nz-lw-p" role="tabpanel" id="(nz-lw-p\d+)"', part)
    if not m:
        new.append(part); continue
    ds = tabs[m.group(1)]; k = peak(ds)
    tag = re.search(r'class="nz-lw-pk( on)?">', part)
    assert bool(tag.group(1)) == k, ('peak tag mismatch', m.group(1))
    def rep(a):
        slug = a.group(1); tr = T[slug]; v = tr.get('price') or 0
        if v:
            p = '<b>₹%s</b><small>per person, %s</small>' % (inr(round(v * (1.25 if k else 1))), 'peak rate' if k else 'off-peak')
        else:
            p = '<b class="rq">Price on request</b>'
        old = a.group(3)
        if old != p: changed.append((m.group(1), slug, re.sub('<[^>]+>', ' ', old).strip(), re.sub('<[^>]+>', ' ', p).strip()))
        return a.group(0).replace('<span class="p">' + old + '</span>', '<span class="p">' + p + '</span>')
    part = re.sub(r'data-lw-trip="([^"]+)"><span class="t">([^<]*)</span><span class="m">[^<]*</span><span class="p">(.*?)</span></a>', rep, part)
    new.append(part)
sec = ''.join(new)
s = s[:lw0] + sec + s[lw1:]

# 1b. runtime repricing in nz-lw-js
JS_OLD = " pick(live[0]);\n"
assert s.count(JS_OLD) == 1
JS_NEW = (" /* nz-lw 2026-12-28: rates come from #nz-data for the break's first day (same peak rule and rounding as the trip sheet),\n"
          "    so a price change in the data shows here too. Parsed once, on idle or on the first tab tap. */\n"
          " var PR=null;function rates(){if(PR)return PR;PR={};try{JSON.parse(document.getElementById('nz-data').textContent).trips.forEach(function(t){PR[t.slug]=t.price||0})}catch(e){}return PR}\n"
          " function pk(s){var m=+s.slice(5,7),d=+s.slice(8,10);return (m===3&&d>=15)||(m>=4&&m<=6)||m===10||(m===12&&d>=20)||(m===1&&d<=5)}\n"
          " function inr(n){try{return n.toLocaleString('en-IN')}catch(e){return String(n)}}\n"
          " function fill(t){var p=pan(t);if(!p||p.getAttribute('data-pr'))return;p.setAttribute('data-pr','1');var r=rates(),k=pk(t.getAttribute('data-a'));\n"
          "  [].forEach.call(p.querySelectorAll('[data-lw-trip]'),function(l){var s=l.getAttribute('data-lw-trip'),o=l.querySelector('.p');if(!o||!(s in r))return;var v=r[s];\n"
          "   o.innerHTML=v?'<b>\\u20b9'+inr(Math.round(v*(k?1.25:1)))+'</b><small>per person, '+(k?'peak rate':'off-peak')+'</small>':'<b class=\"rq\">Price on request</b>'})}\n"
          " pick(live[0]);\n"
          " (window.requestIdleCallback||function(f){setTimeout(f,1500)})(function(){fill(live[0])});\n")
s = s.replace(JS_OLD, JS_NEW)
PK_OLD = "function pick(t,user){T.forEach("
assert s.count(PK_OLD) == 1
s = s.replace(PK_OLD, "function pick(t,user){if(user)fill(t);T.forEach(")
open(sys.argv[2], 'w', encoding='utf-8').write(s)
for c in changed: print('  ', c)
print('rows changed:', len(changed))
