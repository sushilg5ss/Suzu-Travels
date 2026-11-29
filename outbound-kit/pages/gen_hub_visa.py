#!/usr/bin/env python3
"""Hub 11347: 'Visa for Indian passports — quick finder' block (29 Nov 2026, BACKLOG #117).

Groups every destination page by entry type, using ONLY the entry facts already on each page's
visa section / the hub comparison table (each officially checked on the date shown there).
Builds three one-line snippets for wp_replace_in_page:
  visa-block.html   inserted before <section id="compare-destinations" ...>
  visa-faq.html     new FAQ <details> inserted after the first FAQ ("Do you handle visas?")
  visa-ld.json.txt  new FAQPage Question inserted before the "Are flights included?" Question
Re-check groups whenever a country's entry rule changes (esp. Malaysia scheme end 31 Dec 2026).
"""
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hub-visa')
os.makedirs(OUT, exist_ok=True)
S = 'https://suzutravels.com/'
def u(slug, anchor=True):
    return S + slug + '/' + ('#visa-and-entry' if anchor else '')

GROUPS = [
 ('hx-vg1', 'No visa needed', 'Visa-free or visa exemption for ordinary Indian passports — conditions and day limits apply.', [
   ('Nepal', u('nepal-tour-packages', False), 'passport or voter ID'),
   ('Bhutan', u('bhutan-tour-packages', False), 'entry permit at the border'),
   ('Thailand', u('thailand-tour-packages', False), 'up to 30 days'),
   ('Malaysia', u('malaysia-tour-packages', False), 'up to 30 days · scheme to 31 Dec 2026'),
   ('Philippines', u('philippines-tour-packages'), 'up to 14 days + eTravel form'),
   ('Kazakhstan', u('kazakhstan-tour-packages'), 'up to 14 days'),
   ('Hong Kong', u('hong-kong-tour-packages'), 'online pre-arrival registration, 14 days'),
   ('Macau', u('hong-kong-tour-packages'), 'up to 30 days'),
   ('Mauritius', u('mauritius-tour-packages'), 'entry conditions apply'),
   ('Seychelles', u('seychelles-tour-packages'), 'permit on arrival + online Travel Authorisation'),
 ]),
 ('hx-vg2', 'Visa on arrival', 'Issued when you land — with forms or documents to sort out before you fly.', [
   ('Maldives', u('maldives-tour-packages', False), 'IMUGA form before you fly'),
   ('Bali', u('bali-tour-packages', False), 'or e-VOA online, 30 days'),
 ]),
 ('hx-vg3', 'Apply online before you fly', 'e-Visa or electronic travel authorisation on the official portal.', [
   ('Sri Lanka', u('sri-lanka-tour-packages', False), 'ETA, free for Indians'),
   ('Vietnam', u('vietnam-tour-packages', False), 'e-visa'),
   ('Cambodia', u('cambodia-tour-packages'), 'e-Visa + e-Arrival form'),
   ('Oman', u('oman-tour-packages'), 'ROP eVisa'),
   ('Georgia', u('georgia-tour-packages'), 'e-Visa'),
   ('Azerbaijan', u('azerbaijan-tour-packages'), 'ASAN e-visa'),
   ('Armenia', u('armenia-tour-packages'), 'e-visa'),
   ('Uzbekistan', u('uzbekistan-tour-packages'), 'e-visa'),
   ('Kyrgyzstan', u('kazakhstan-tour-packages'), 'e-visa'),
   ('Egypt', u('egypt-tour-packages'), 'tourist e-Visa'),
   ('Russia', u('russia-tour-packages'), 'e-visa, up to 30 days'),
   ('Kenya', u('kenya-tour-packages'), 'eTA for every traveller'),
   ('Tanzania', u('tanzania-tour-packages'), 'online visa, or on arrival'),
   ('South Africa', u('south-africa-tour-packages'), 'ETA, or visa via VFS'),
   ('Australia', u('australia-tour-packages'), 'Visitor visa in ImmiAccount'),
   ('New Zealand', u('new-zealand-tour-packages'), 'Visitor Visa online'),
 ]),
 ('hx-vg4', 'Visa arranged in India before you fly', 'Through an embassy, visa application centre or authorised channel — allow the most lead time.', [
   ('Dubai & UAE', u('dubai-tour-packages'), 'visit visa via an authorised channel'),
   ('Singapore', u('singapore-tour-packages', False), 'via an authorised visa agent'),
   ('Europe (Schengen)', u('europe-tour-packages'), 'Schengen short-stay visa'),
   ('Switzerland', u('switzerland-tour-packages'), 'Schengen visa'),
   ('Iceland', u('iceland-tour-packages'), 'Schengen visa via VFS'),
   ('Norway', u('norway-tour-packages'), 'Schengen visa'),
   ('United Kingdom', u('uk-tour-packages'), 'Standard Visitor visa'),
   ('Turkey', u('turkey-tour-packages'), 'e-Visa only with a valid Schengen/US/UK/Ireland visa'),
   ('Japan', u('japan-tour-packages'), 'eVISA via a Japan Visa Application Centre'),
   ('South Korea', u('south-korea-tour-packages'), 'Korea Visa Portal + KVAC'),
   ('China', u('china-tour-packages'), 'Tourist (L) visa, embassy/consulate'),
 ]),
]

CSS = ('<style>.hx .hx-visa{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:18px}'
 '.hx .hx-vg{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 16px 12px;position:relative;overflow:hidden}'
 '.hx .hx-vg:before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--gold)}'
 '.hx .hx-vg.hx-vg2:before{background:#7FB3D5}.hx .hx-vg.hx-vg3:before{background:#5B8C6E}.hx .hx-vg.hx-vg4:before{background:var(--ink)}'
 '.hx .hx-vg b.hx-vh{display:block;font-family:"Sora","Plus Jakarta Sans",sans-serif;color:var(--ink);font-size:17px;margin:2px 0 4px}'
 '.hx .hx-vg em.hx-vd{display:block;font-style:normal;color:var(--mut);font-size:12.5px;line-height:1.45;margin-bottom:10px}'
 '.hx .hx-vg ul{list-style:none;margin:0;padding:0}.hx .hx-vg li{margin:0;padding:7px 0;border-top:1px solid var(--line);font-size:14px;line-height:1.35}'
 '.hx .hx-vg li a{color:var(--ink);font-weight:800;text-decoration:none;border-bottom:2px solid var(--gold)}.hx .hx-vg li a:hover{color:#8a6d12}'
 '.hx .hx-vg li small{display:block;color:var(--mut);font-size:12px;margin-top:2px}.hx .hx-vg p{margin:0}'
 '.hx .hx-vnote{font-size:13px;color:var(--mut);margin-top:12px}.hx .hx-vnote a{color:var(--ink);font-weight:700}'
 '@media(max-width:1100px){.hx .hx-visa{grid-template-columns:repeat(2,minmax(0,1fr))}}'
 '@media(max-width:620px){.hx .hx-visa{grid-template-columns:1fr;gap:10px}.hx .hx-vg{padding:14px 14px 8px}}</style>')

def esc(t):
    return t.replace('&', '&amp;')

def block():
    cards = []
    for cls, title, desc, items in GROUPS:
        lis = ''.join('<li><a href="%s">%s</a><small>%s</small></li>' % (h, esc(n), esc(note)) for n, h, note in items)
        cards.append('<div class="hx-vg %s"><b class="hx-vh">%s</b><em class="hx-vd">%s</em><ul>%s</ul></div>' % (cls, esc(title), esc(desc), lis))
    return ('<section id="visa-for-indians" class="hx-sec">' + CSS +
            '<span class="hx-eye">Visa finder</span><h2>Visa for Indian passports: which destinations are easiest?</h2>'
            '<p class="hx-sub">Every destination we plan, grouped by how ordinary Indian passport holders enter. Each one links to the full, officially sourced visa section on its page — the date each rule was checked is in the comparison table below.</p>'
            '<div class="hx-visa">' + ''.join(cards) + '</div>'
            '<p class="hx-vnote">Entry rules change, sometimes at short notice, so we re-check them against the official sources before you book. Visa or entry approval is always the decision of the country you are visiting — we never promise an outcome. Not sure which fits your dates and budget? <a href="https://wa.me/917087488961?text=Hi%20Suzu%20Travels%2C%20which%20international%20destination%20is%20easiest%20for%20visa%20for%20my%20dates%3F" target="_blank" rel="noopener">Ask us on WhatsApp</a> and we reply with options and a costed quote, usually within 24 hours.</p></section>')

Q = 'Which countries can Indians visit without a visa?'
A = ('Among the destinations we plan, Nepal and Bhutan need no visa (Bhutan issues an entry permit at the border), and Thailand, Malaysia, the Philippines, Kazakhstan, Mauritius, Seychelles, Hong Kong and Macau currently let ordinary Indian passport holders visit without a visa, each with its own day limit and conditions. '
     'The Maldives and Bali give a visa on arrival. Our visa finder on this page groups every destination and links to the officially sourced, dated visa section on each page. Rules change, and entry is always the decision of the country you visit.')

def faq():
    return '<details class="hx-faq"><summary>%s</summary><div class="hx-ans"><p>%s</p></div></details>' % (Q, A)

def ld():
    return json.dumps({'@type': 'Question', 'name': Q, 'acceptedAnswer': {'@type': 'Answer', 'text': A}}, ensure_ascii=False) + ', '

if __name__ == '__main__':
    for name, s in (('visa-block.html', block()), ('visa-faq.html', faq()), ('visa-ld.json.txt', ld())):
        assert '\n' not in s
        open(os.path.join(OUT, name), 'w').write(s)
        print(name, len(s))
