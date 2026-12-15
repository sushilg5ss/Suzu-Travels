#!/usr/bin/env python3
"""GTTAA Allied Member certificate (watermarked web copy) + footer emblem, same style as /certificates/."""
import sys
from PIL import Image, ImageDraw
src=open(sys.argv[1]).read().split('# 1) MQA')[0]
ns={}; exec(src,ns)
im=Image.open('cert-1.png').convert('RGB'); print(im.size)
im=im.resize((1800,round(im.height*1800/im.width)),Image.LANCZOS)
out=ns['watermark'](im); out.save('suzu-travels-gttaa-allied-membership-certificate-2026-27.webp','WEBP',quality=82,method=6); print(out.size)
# round emblem, transparent outside the ring
e=Image.open(sys.argv[2]).convert('RGB'); n=e.width
m=Image.new('L',(n*2,n*2),0); ImageDraw.Draw(m).ellipse((8,8,n*2-9,n*2-9),fill=255)
e.putalpha(m.resize((n,n),Image.LANCZOS))
e.resize((240,240),Image.LANCZOS).save('gttaa-member-logo.webp','WEBP',quality=88,method=6)
w=Image.open(sys.argv[3]).convert('RGB'); w.resize((900,round(w.height*900/w.width)),Image.LANCZOS).save('gttaa-logo-wide.webp','WEBP',quality=86,method=6)
