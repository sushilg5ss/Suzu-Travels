import re, hashlib, subprocess, os, sys
names=open('names.txt').read().split()
W={'regular':('ph','Phosphor','Phosphor'),'bold':('ph-bold','Phosphor-Bold','Phosphor-Bold'),'fill':('ph-fill','Phosphor-Fill','Phosphor-Fill')}
css_out=[]; files={}
for w,(cls,fam,fn) in W.items():
    css=open(f'ph/package/src/{w}/style.css').read()
    cps={}
    for n in names:
        m=re.search(r'\.'+re.escape(cls)+r'\.ph-'+re.escape(n)+r':before\s*\{\s*content:\s*"\\([0-9a-f]+)";',css)
        if not m: sys.exit(f'missing {w} {n}')
        cps[n]=m.group(1)
    tmp=f'/tmp/{fn}.woff2'
    subprocess.run(['pyftsubset',f'ph/package/src/{w}/{fn}.woff2','--unicodes='+','.join('U+'+c for c in sorted(set(cps.values()))),
        '--flavor=woff2','--layout-features=','--no-hinting','--desubroutinize','--name-IDs=1,2','--output-file='+tmp],check=True)
    b=open(tmp,'rb').read(); h=hashlib.sha256(b).hexdigest()[:8]
    out=f'{fn}-sub.{h}.woff2'; open('build/nz/ph/'+out,'wb').write(b); files[w]=(out,len(b))
    base=re.search(r'\.'+re.escape(cls)+r'\s*\{(.*?)\}',css,re.S).group(1)
    base=re.sub(r'/\*.*?\*/','',base,flags=re.S); base=';'.join(x.strip() for x in base.split(';') if x.strip())
    css_out.append('@font-face{font-family:"%s";src:url("/nz/ph/%s") format("woff2");font-weight:normal;font-style:normal;font-display:block}'%(fam,out))
    css_out.append('.%s{%s}'%(cls,base))
    css_out.append(','.join(f'.{cls}.ph-{n}:before' for n in [])+'')
    for n in names: css_out.append('.%s.ph-%s:before{content:"\\%s"}'%(cls,n,cps[n]))
css=''.join(c for c in css_out if c)
open('build/nz-ph.css','w').write(css)
print(files, len(css))
