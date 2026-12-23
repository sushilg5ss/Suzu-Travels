#!/usr/bin/env python3
"""Build /index.md (the Markdown twin of the static homepage) from the live homepage HTML.
Trips/prices come from #nz-data and the menu from the header <nav>, so re-running it after a
homepage release keeps the twin in step.  Usage: python3 home_md.py index.html index.md"""
import datetime, html, json, re, sys
from collections import OrderedDict

src, dst = sys.argv[1:3]
s = open(src, encoding='utf-8').read()
U = 'https://suzutravels.com/'
title = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)).strip()
desc = html.unescape(re.search(r'<meta name="description" content="([^"]+)"', s).group(1))
org = [o for o in (json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)) if isinstance(o, dict) and o.get('@id') == U + '#organization'][0]
trips = json.loads(re.search(r'id="nz-data">(.*?)</script>', s, re.S).group(1))['trips']

b = s.find('<body'); n = s.find('<nav', b); e = s.find('</nav>', n)
nav, seen = [], set()
for u, t in re.findall(r'<a[^>]*href="(https://suzutravels.com/[^"]*)"[^>]*>(.*?)</a>', s[n:e], re.S):
    t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t))).strip()
    if t and u not in seen and '#' not in u:
        seen.add(u); nav.append((t, u))

def inr(p): return '₹{:,}'.format(p) if p else 'price on request'
by = OrderedDict()
RANK = ['himachal', 'kashmir', 'ladakh', 'uttarakhand', 'spiritual', 'rajasthan', 'goa', 'kerala']
for t in sorted(trips, key=lambda t: (RANK.index(t['region']) if t['region'] in RANK else 99, t['regionName'], t['price'] or 9e9)):
    by.setdefault(t['regionName'], []).append(t)

a = org['address']; r = org.get('aggregateRating', {})
L = ['---', 'title: "%s"' % title.replace('"', "'"), 'url: %s' % U, 'canonical: %s' % U, 'lang: en-IN',
     'updated: %s' % datetime.date.today().isoformat(), '---', '',
     '# Suzu Travels — Himachal tour packages, travel agency & DMC', '', desc, '',
     org['description'], '',
     '## Contact and booking', '',
     '- Phone / WhatsApp: +91 70874 88961 (09:00–20:00 IST, every day)',
     '- Email: info@suzutravels.com',
     '- Office: %s, %s, %s %s, India' % (a['streetAddress'], a['addressLocality'], a['addressRegion'], a['postalCode']),
     '- Registration: HP Tourism DTO-MND-11-243/2022 · GST registered · founded 2019',
     ]
if r: L.append('- Google rating: %s/5 from %s reviews' % (r['ratingValue'], r['reviewCount']))
L += ['- Every trip is customised. An advance confirms the booking; the balance is paid before the trip starts.',
      '- Plan a trip online: %splan-your-trip/ · Payment & booking: %spayment/' % (U, U),
      '- Policies: [Terms](%sterms-and-conditions/) · [Cancellation & refund](%scancellation-and-refund-policy/) · [Privacy](%sprivacy-policy/)' % (U, U, U),
      '', '## Tour packages with starting prices', '',
      'Prices are per person starting rates in INR; the final quote depends on dates, hotel category and group size.', '']
for reg, ts in by.items():
    L += ['### %s' % reg, '', '| Package | Duration | From | Price from | Best season |', '|---|---|---|---|---|']
    for t in ts:
        L.append('| [%s](%s) | %dD/%dN | %s | %s | %s |' % (t['title'].replace('|', '/'), t['url'], t['days'], t['nights'],
                                                     t['start'], inr(t['price']), t.get('season') or '-'))
    L.append('')
# Section for visitors from abroad (US-dollar prices): edit tools/home_md_visitors.md when prices change
import pathlib
_v = pathlib.Path(__file__).resolve().parent / 'home_md_visitors.md'
if _v.exists(): L += [_v.read_text(encoding='utf-8').strip(), '']
L += ['## Explore the site', '']
L += ['- [%s](%s)' % (t, u) for t, u in nav]
L += ['', '## For AI agents', '',
      '- Site index for language models: %sllms.txt' % U,
      '- XML sitemap: %ssitemap_index.xml' % U,
      '- MCP server (read-only package search): %swp-json/suzu/v1/mcp — card at %s.well-known/mcp/server-card.json' % (U, U),
      '- On the homepage, WebMCP tools are registered for in-browser agents: search_tour_packages, get_trip_details, request_trip_quote, get_contact_and_booking_info.', '']
open(dst, 'w', encoding='utf-8').write('\n'.join(L))
print('ok', len('\n'.join(L).encode()), 'trips', len(trips), 'nav', len(nav))
