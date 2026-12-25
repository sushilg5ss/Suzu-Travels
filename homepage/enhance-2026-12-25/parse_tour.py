import re,html,json,sys
def clean(x): 
    x=re.sub(r'<[^>]+>','\n',x); x=html.unescape(x); return [l.strip() for l in x.split('\n') if l.strip()]
def parse(path):
    raw=open(path).read()
    s=re.sub(r'<script.*?</script>|<style.*?</style>','',raw,flags=re.S)
    out={}
    m=re.search(r'<meta property="og:image" content="([^"]+)"',raw); out['img']=m and m.group(1)
    m=re.search(r'<title>(.*?)</title>',raw,re.S); out['title']=html.unescape(m.group(1).strip()) if m else ''
    m=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S); out['h1']=' '.join(clean(m.group(1))) if m else ''
    L=clean(s)
    def idx(lbl,start=0):
        for i in range(start,len(L)):
            if L[i]==lbl or L[i].startswith(lbl): return i
        return -1
    a=idx('Tour Highlights'); b=idx('Day-by-Day Itinerary'); c=idx("What's Included"); d=idx('Places Covered')
    hl=L[a+1:b]; out['hl']=[[hl[i+1],hl[i+2]] for i in range(0,len(hl)-2,3)]
    it=L[b+1:c]; days=[]; i=0
    while i<len(it):
        if it[i]=='DAY':
            j=i+2; blk=[]
            while j<len(it) and it[j]!='DAY': blk.append(it[j]); j+=1
            place=blk[0].replace('📍','').strip(); title=blk[1]; desc=blk[2]; rest=' '.join(blk[3:])
            stay=''; meals=''
            mm=re.match(r'🏨\s*(.*?)\s*&\s*🍳\s*(.*)',rest)
            if mm: stay,meals=mm.group(1),mm.group(2)
            else:
                mm=re.match(r'🍳\s*(.*)',rest); meals=mm.group(1) if mm else rest
            days.append({'place':place,'title':title,'desc':desc,'stay':stay,'meals':meals}); i=j
        else: i+=1
    out['itin']=days
    ie=L[c+1:d]; inc=[];exc=[];mode=None
    for x in ie:
        if x.startswith('✅ Package Inclusions'): mode='i';continue
        if x.startswith('❌ Package Exclusions'): mode='e';continue
        if x in('✅','❌'):continue
        t=re.sub(r'^\S+\s*\|\s*','',x)
        (inc if mode=='i' else exc).append(t)
    out['inc']=inc; out['exc']=exc
    return out
if __name__=='__main__':
    for p in sys.argv[1:]:
        o=parse(p); print('=====',p); print(json.dumps(o,ensure_ascii=False,indent=0)[:3000])
