import sys, re, random, json, subprocess, html
from urllib.parse import urljoin, urlparse, unquote
import requests
from bs4 import BeautifulSoup

S = requests.Session()
S.headers['User-Agent'] = 'curl/8.5.0'
slug = sys.argv[1]
base = f'https://suzutravels.com/adventure/{slug}/'
out = {'slug': slug}

def head_info(h):
    s = BeautifulSoup(h, 'html.parser')
    t = s.title.get_text() if s.title else ''
    d = s.find('meta', attrs={'name': 'description'})
    r = s.find('meta', attrs={'name': 'robots'})
    c = s.find('link', rel='canonical')
    return dict(title=t, tlen=len(t), desc=d['content'] if d else None, dlen=len(d['content']) if d else 0,
                robots=r['content'] if r else None, canon=c['href'] if c else None, h1=len(s.find_all('h1')))

r1 = S.get(base, timeout=60); r2 = S.get(base + f'?v={random.randint(1,10**9)}', timeout=60)
out['plain'] = (r1.status_code, head_info(r1.text)); out['bust'] = (r2.status_code, head_info(r2.text))
htmltxt = r2.text
soup = BeautifulSoup(htmltxt, 'html.parser')
sza = soup.select('.sza')
out['sza_count'] = len(sza)
z = sza[0] if sza else soup
text = z.get_text(' ')
raw = str(z)
bad = {}
for pat in [r'₹', r'\bRs\.?\s?\d', r'\bINR\b', r'starting from', r'vendor', r'\bpartner', r'authori[sz]ed', r'verified', r'registered DMC', r'2[–-]3 options', r'\bper person\b', r'\b\d{1,2},\d{3}\s*(/-|only)']:
    m = re.findall(pat, text, re.I)
    if m: bad[pat] = m[:5]
out['bad'] = bad
out['reg_line'] = 'HP Tourism registered travel agent · Reg. No. DTO-MND-11-243/2022' in text
out['reg_link'] = any('/certificates' in (a.get('href') or '') for a in z.find_all('a'))
out['other_reg'] = re.findall(r'Reg\.?\s*No\.?\s*[A-Z0-9/-]+', text)
phones = set(re.findall(r'(?:\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}', text))
out['phones_text'] = sorted(phones)
hrefs = []
for a in z.find_all('a'):
    h = a.get('href')
    if h: hrefs.append(h)
wa = [h for h in hrefs if 'wa.me' in h or 'whatsapp' in h]
out['wa'] = [(urlparse(h).path, unquote(urlparse(h).query)[:90]) for h in wa]
tel = [h for h in hrefs if h.startswith('tel:')]
out['tel'] = sorted(set(tel))
anchors = [h for h in hrefs if h.startswith('#')]
ids = {t.get('id') for t in soup.find_all(id=True)}
out['anchors_missing'] = sorted({h for h in anchors if h[1:] and h[1:] not in ids})
ext = sorted({urljoin(base, h).split('#')[0] for h in hrefs if not h.startswith(('#', 'tel:', 'mailto:')) and 'wa.me' not in h})
bad_links = []
for u in ext:
    try:
        rr = S.get(u, timeout=40, allow_redirects=True)
        if rr.status_code != 200: bad_links.append((u, rr.status_code))
    except Exception as e:
        bad_links.append((u, str(e)[:60]))
out['links_n'] = len(ext); out['bad_links'] = bad_links
media = set()
for t in z.find_all(['img', 'source', 'video']):
    for k in ['src', 'data-src', 'poster', 'data-poster']:
        v = t.get(k)
        if v and not v.startswith('data:'): media.add(urljoin(base, v))
    for k in ['srcset', 'data-srcset']:
        v = t.get(k)
        if v:
            for part in v.split(','):
                p = part.strip().split(' ')[0]
                if p: media.add(urljoin(base, p))
for m in re.findall(r'url\((["\']?)(https?://[^)"\']+)\1\)', raw):
    media.add(m[1])
bad_media = []; sizes = {}
for u in sorted(media):
    try:
        rr = S.get(u, timeout=60)
        ct = rr.headers.get('content-type', '')
        sizes[u] = len(rr.content)
        if rr.status_code != 200 or not (ct.startswith('image') or ct.startswith('video')):
            bad_media.append((u, rr.status_code, ct))
    except Exception as e:
        bad_media.append((u, str(e)[:60]))
out['media_n'] = len(media); out['bad_media'] = bad_media
jsd = [u for u in media if 'jsdelivr' in u]
out['jsd_unpinned'] = [u for u in jsd if not re.search(r'@[0-9a-f]{40}/', u)]
out['jsd_shas'] = sorted({re.search(r'@([0-9a-f]{7,40})', u).group(1)[:7] for u in jsd if re.search(r'@([0-9a-f]{7,40})', u)})
img_total = sum(v for u, v in sizes.items() if not re.search(r'\.(webm|mp4)(\?|$)', u))
vids = {u.split('/')[-1]: round(v / 1e6, 2) for u, v in sizes.items() if re.search(r'\.(webm|mp4)(\?|$)', u)}
out['html_kb'] = round(len(r1.content) / 1024)
out['img_mb_all_variants'] = round(img_total / 1e6, 2)
out['videos_mb'] = vids
print(json.dumps(out, indent=1, ensure_ascii=False))
