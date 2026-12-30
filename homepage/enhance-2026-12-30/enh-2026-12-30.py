#!/usr/bin/env python3
"""Homepage 30 Dec 2026 night: +168 Explore links (pages published 24-30 Dec, all 200/index/self-canonical),
new fold 'India basics', #nz-pop Spiti 'from' rate = cheapest live Spiti trip, rates re-checked date."""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from links import L,NEW,O
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
a=s.find('<section class="nz nz-explore" id="nz-explore"'); b=s.find('</section>',a); assert a>0 and b>a
ex=s[a:b]
B='https://suzutravels.com/'
for u,_,_ in L: assert ('href="'+B+u+'"') not in s, 'already linked '+u
def li(u,t): return '<li><a href="%s%s">%s</a></li>'%(B,u,t)
folds={}
for u,f,t in L: folds.setdefault(f,[]).append((u,t))
for f,items in folds.items():
    if f==NEW: continue
    m=re.search(r'<details class="nz-xm"><summary>'+re.escape(f)+r' <span>\((\d+)\)</span></summary><ul>',ex)
    assert m and ex.count('<summary>'+f+' <span>')==1, f
    end=ex.find('</ul></details>',m.end())
    n=int(m.group(1)); body=ex[m.end():end]; assert body.count('<li>')==n,(f,n,body.count('<li>'))
    ex=ex[:end]+''.join(li(u,t) for u,t in items)+ex[end:]
    ex=ex[:m.start()]+m.group(0).replace('(%d)'%n,'(%d)'%(n+len(items)))+ex[m.end():]
# new fold after the overseas fold (same card)
m=re.search(r'<details class="nz-xm"><summary>'+re.escape(O)+r' <span>\(\d+\)</span></summary><ul>',ex)
end=ex.find('</ul></details>',m.end())+len('</ul></details>')
items=folds[NEW]
ex=ex[:end]+'<details class="nz-xm"><summary>India basics: food, culture, wildlife &amp; trains <span>(%d)</span></summary><ul>'%len(items)+''.join(li(u,t) for u,t in items)+'</ul></details>'+ex[end:]
s=s[:a]+ex+s[b:]
# #nz-pop: Spiti hub card = cheapest live trip in that hub (spiti-valley-short-circuit ₹22,499, live page checked 30 Dec)
old='<b>Spiti Valley tour packages</b><span class="sub">6 road trips</span><span class="pr">from ₹28,500</span>'
assert s.count(old)==1; s=s.replace(old,old.replace('₹28,500','₹22,499'))
old='Rates are the starting prices printed on each package page (checked 25 Dec 2026)'
assert s.count(old)==1; s=s.replace(old,old.replace('25 Dec','30 Dec'))
open(dst,'w',encoding='utf-8').write(s)
print('ok', len(L), 'links')
