#!/usr/bin/env python3
"""Homepage Enhancement 2026-12-14n: self-hosted Phosphor icon subset.
Usage: python3 enh-2026-12-14.py live.html after.html  (needs nz-ph.css + names.txt beside it)
Replaces the 3 jsDelivr Phosphor sheets (~430 KB fonts+CSS, loaded on first interaction / 8 s)
with an inline subset CSS (#nz-ph-css) + 3 subset woff2 files in /nz/ph/ (~29 KB).
Fallback: if any .ph/.ph-bold/.ph-fill icon outside the subset appears (now or later, e.g. another
lane adds one), the loader pulls the full CDN sheets exactly as before."""
import sys, re, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()
assert 'id="nz-ph-css"' not in h, 'already applied'
css = open(os.path.join(here, 'nz-ph.css'), encoding='utf-8').read().strip()
css = re.sub(r':\s+', ':', css)
names = open(os.path.join(here, 'names.txt')).read().split()
old = re.search(r'<script id="nz-ph-loader">.*?</script>', h, re.S)
assert old and h.count('id="nz-ph-loader"') == 1
assert 'cdn.jsdelivr.net/npm/@phosphor-icons/web@2.1.2' in old.group(0)
K = '|' + '|'.join(names) + '|'
js = ('(function(){var K="%s",d=false,q=[],t=0,mo,W={"ph":1,"ph-bold":1,"ph-fill":1};'
      'function full(){if(d)return;d=true;if(mo)mo.disconnect();["regular","fill","bold"].forEach(function(v){var l=document.createElement("link");l.rel="stylesheet";l.href="https://cdn.jsdelivr.net/npm/@phosphor-icons/web@2.1.2/src/"+v+"/style.css";document.head.appendChild(l)})}'
      'function bad(e){var c=e.classList,w=0,u=0;if(!c)return 0;for(var i=0;i<c.length;i++){var x=c[i];if(W[x])w=1;else if(x.indexOf("ph-")===0&&K.indexOf("|"+x.slice(3)+"|")<0)u=1}return w&&u}'
      'function scan(r,deep){if(d||!r||r.nodeType!==1)return;if(bad(r))return full();if(!deep)return;var a=r.querySelectorAll(".ph,.ph-bold,.ph-fill");for(var i=0;i<a.length;i++)if(bad(a[i]))return full()}'
      'function flush(){t=0;var x=q;q=[];for(var i=0;i<x.length&&!d;i++)scan(x[i][0],x[i][1])}'
      'function start(){scan(document.documentElement,1);if(d||!window.MutationObserver)return;mo=new MutationObserver(function(rs){for(var i=0;i<rs.length;i++){var r=rs[i];if(r.type==="attributes")q.push([r.target,0]);else for(var j=0;j<r.addedNodes.length;j++)if(r.addedNodes[j].nodeType===1)q.push([r.addedNodes[j],1])}if(q.length&&!t)t=setTimeout(flush,400)});mo.observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:["class"]})}'
      'if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);else start();window.nzPhFull=full})();') % K
new = '<script id="nz-ph-loader">' + js + '</script>'
h = h[:old.start()] + new + h[old.end():]
assert h.count('</head>') == 1
h = h.replace('</head>', '<style id="nz-ph-css">' + css + '</style>\n</head>', 1)
open(dst, 'w', encoding='utf-8').write(h)
print('ok', len(h))
