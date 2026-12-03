import sys,re,json,subprocess,random
url=sys.argv[1]
for u in [url+f"?v={random.randint(1,10**6)}", url]:
    h=subprocess.run(["curl","-sL","-m","40","-w","\n%{http_code}",u],capture_output=True,text=True).stdout
    code=h.rsplit("\n",1)[1]; h=h.rsplit("\n",1)[0]
    t=re.search(r"<title>(.*?)</title>",h,re.S); d=re.search(r'name="description" content="([^"]*)"',h); r=re.search(r'name="robots" content="([^"]*)"',h); c=re.search(r'rel="canonical" href="([^"]*)"',h)
    print(u,code,"| title:",t and t.group(1),"| desc:",d and d.group(1)[:60],"| robots:",r and r.group(1),"| canon:",c and c.group(1),"| H1:",len(re.findall(r"<h1",h)),"| og:image:",bool(re.search('og:image',h)),"| cached:", 'cached@' in h)
    for m in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',h,re.S):
        try:
            j=json.loads(m); 
            if isinstance(j,dict) and j.get("@type")=="FAQPage": print("  FAQPage OK",len(j["mainEntity"]))
        except Exception as e:
            if 'FAQPage' in m: print("  FAQ JSON ERR",e)
    print("  wa.me:",h.count("wa.me/917087488961"),"quote:",h.count("?dest=Ladakh"),"tel:",h.count("tel:+917087488961"))
