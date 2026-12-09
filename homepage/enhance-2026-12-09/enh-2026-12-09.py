#!/usr/bin/env python3
"""Homepage Enhancement 2026-12-09n — +27 Explore links (pages updated 7-9 Dec, CEO 9 Dec link-into list).
Usage: python3 enh-2026-12-09.py IN.html OUT.html
Appends links to the end of existing #nz-explore folds and bumps the (count). Idempotent: aborts if already applied."""
import re, sys
B = 'https://suzutravels.com/'
ADD = {
 'More Himachal plans, valleys &amp; guides': [
  ('himachal-trip-with-parents-and-senior-citizens/', 'Himachal trip with parents &amp; seniors'),
  ('kasol-in-january/', 'Kasol in January')],
 'More activities': [
  ('adventure/anjani-mahadev-trek/', 'Anjani Mahadev trek'),
  ('adventure/rahala-waterfall/', 'Rahala waterfall, Manali')],
 'More peaks, gear &amp; safety guides': [
  ('mountains-of-india/bandarpunch/', 'Bandarpunch peak'),
  ('mountains-of-india/bhagirathi-peaks/', 'Bhagirathi peaks')],
 'More Kashmir guides': [
  ('umling-la/', 'Umling La pass')],
 'Temple, Jyotirlinga &amp; Char Dham guides': [
  ('places-to-visit-in-varanasi/', 'Places to visit in Varanasi'),
  ('assi-ghat/', 'Assi Ghat, Varanasi'),
  ('manikarnika-ghat/', 'Manikarnika Ghat'),
  ('pilgrimage-tours/mahalaxmi-kolhapur/', 'Mahalaxmi temple, Kolhapur'),
  ('pilgrimage-tours/himachal-temples/', 'Famous temples in Himachal'),
  ('uttarakhand-tourist-places/', 'Uttarakhand tourist places')],
 'India guides for overseas guests': [
  ('ellora-caves-timings/', 'Ellora &amp; Ajanta caves timings'),
  ('kala-ghoda-arts-festival/', 'Kala Ghoda Arts Festival 2027'),
  ('mumbai-in-january/', 'Mumbai in January')],
 'Kerala &amp; Rajasthan guides': [
  ('thekkady-boating/', 'Thekkady boating'),
  ('rajasthan-itinerary-7-days/', 'Rajasthan itinerary 7 days')],
 'Goa &amp; South India guides': [
  ('goa-in-february/', 'Goa in February'),
  ('andaman-trip-cost/', 'Andaman trip cost'),
  ('lakshadweep-trip-cost/', 'Lakshadweep trip cost')],
 'East, North-East &amp; Kutch guides': [
  ('tawang-in-december/', 'Tawang in December'),
  ('arunachal-inner-line-permit/', 'Arunachal inner line permit'),
  ('india-tours/odisha/', 'Odisha travel guide'),
  ('india-tours/sundarbans/', 'Sundarbans guide')],
 'More cab routes &amp; city taxis': [
  ('cabs/shimla-to-delhi-taxi/', 'Shimla to Delhi taxi'),
  ('cabs/kasol-taxi-service/', 'Kasol taxi service')],
}

def main(a, b):
    h = open(a, encoding='utf-8').read()
    ex = h.find('id="nz-explore"'); assert ex > 0
    n_total = 0
    for summ, items in ADD.items():
        for slug, _ in items:
            assert ('href="%s%s"' % (B, slug)) not in h, 'already linked: ' + slug
        pat = re.compile(r'(<summary>' + re.escape(summ) + r' <span>\()(\d+)(\)</span></summary><ul>)(.*?)(</ul></details>)', re.S)
        m = pat.search(h, ex)
        assert m, 'fold not found: ' + summ
        cnt = int(m.group(2)); body = m.group(4)
        assert body.count('<li>') == cnt, (summ, cnt, body.count('<li>'))
        new = ''.join('<li><a href="%s%s">%s</a></li>' % (B, s, t) for s, t in items)
        h = h[:m.start()] + m.group(1) + str(cnt + len(items)) + m.group(3) + body + new + m.group(5) + h[m.end():]
        n_total += len(items)
    assert n_total == 27, n_total
    open(b, 'w', encoding='utf-8').write(h)
    print('added', n_total)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
