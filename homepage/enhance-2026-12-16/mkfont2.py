import subprocess,hashlib,os,sys
import uharfbuzz as hb
from fontTools.ttLib import TTFont
W=open('deva_words.txt').read().split('\n')
# future-proof: common conjuncts (half forms, reph, rakar) so new Hindi words keep correct joins
C='कखगघचछजझटठडढणतथदधनपफबभमयरलवशषसह'
X=[c+'\u094d'+d+m for c in C for d in 'यरतनमवलटक' for m in ('','ी','ि')]+['र\u094d'+c+m for c in C for m in ('','ी','ि','े','ो','ं')]+[a+'\u094d'+b for a in 'नसम' for b in C]+['द्ध','द्द','द्व','ट्ट','ट्ठ','ड्ड','च्च','च्छ','ज्ज','ल्ल','प्प','ब्ब','श्च','ष्ट','ष्ठ','क्ष','ज्ञ','त्त','ह्म','क्स','फ़्ट','ड्ढ','ख़','ज़','फ़','ड़','ढ़','ज़्य']
W=W+X
f=TTFont('font/deva.woff2'); f.flavor=None; f.save('/tmp/d.ttf'); order=f.getGlyphOrder()
face=hb.Face(hb.Blob.from_file_path('/tmp/d.ttf')); font=hb.Font(face)
keep=set()
def shape(w,track=None):
    b=hb.Buffer(); b.add_str(w); b.guess_segment_properties()
    if track is not None:
        def msg(m):
            for i in b.glyph_infos: track.add(i.codepoint)
            return True
        b.set_message_func(msg)
    hb.shape(font,b,{}); 
    if track is not None:
        for i in b.glyph_infos: track.add(i.codepoint)
    return [(i.codepoint,p.x_advance,p.x_offset,p.y_offset) for i,p in zip(b.glyph_infos,b.glyph_positions)]
for w in W: shape(w,keep)
keep={g for g in keep if g<len(order)}
# every single Devanagari codepoint stays, so an unknown word still renders in Tiro
cps=[c for c in f.getBestCmap() if 0x900<=c<=0x97F or c in (0x200c,0x200d,0x25cc,0x20b9)]
print('glyphs',len(order),'kept by shaping',len(keep))
open('/tmp/g.txt','w').write('\n'.join(order[g] for g in sorted(keep)))
subprocess.run(['pyftsubset','/tmp/d.ttf','--glyphs-file=/tmp/g.txt','--unicodes='+','.join('%X'%c for c in cps),'--no-layout-closure','--layout-features=*','--no-hinting','--desubroutinize','--glyph-names','--name-IDs=0,1,2,13,14','--output-file=/tmp/s.ttf'],check=True)
# verify: identical shaping for every word
s=TTFont('/tmp/s.ttf'); so=s.getGlyphOrder(); sf=hb.Font(hb.Face(hb.Blob.from_file_path('/tmp/s.ttf')))
bad=0
for w in W:
    a=[(order[g],x,y,z) for g,x,y,z in shape(w)]
    b=hb.Buffer(); b.add_str(w); b.guess_segment_properties(); hb.shape(sf,b,{})
    c=[(so[i.codepoint],p.x_advance,p.x_offset,p.y_offset) for i,p in zip(b.glyph_infos,b.glyph_positions)]
    if a!=c: bad+=1; print('DIFF',w,a,c) if bad<5 else 0
print('words',len(W),'diff',bad,'glyphs',len(so))
def out(ttf,name):
    g=TTFont(ttf); g['post'].formatType=3.0; g.flavor='woff2'; g.save('/tmp/o.woff2'); b=open('/tmp/o.woff2','rb').read(); h=hashlib.sha256(b).hexdigest()[:8]
    n=f'{name}.{h}.woff2'; open('build/nz/fonts/'+n,'wb').write(b); print(n,len(b))
for x in os.listdir('build/nz/fonts'): os.remove('build/nz/fonts/'+x)
out('/tmp/s.ttf','TiroDeva-sub')
subprocess.run(['pyftsubset','font/latin.woff2','--unicodes=U+20-7E,U+A0,U+B7,U+2013,U+2014,U+2018-201D,U+2026','--layout-features=kern,liga','--no-hinting','--desubroutinize','--glyph-names','--name-IDs=0,1,2,13,14','--output-file=/tmp/l.ttf'],check=True)
out('/tmp/l.ttf','TiroLatin-sub')
