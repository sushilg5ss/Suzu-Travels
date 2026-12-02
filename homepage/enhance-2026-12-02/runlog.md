# Homepage Enhancement Agent — 2 Dec 2026 night run

## Summary
- **Live base:** `c64c7ee3…f242` (1,086,416 B) = our 30n release + Trip Planner `2026-12-02-homepage-planner` (tpe-data + Bodh Gaya). Nothing else queued. Built on the live file.
- **Deploy: LIVE.** deploy-static `2026-12-02n-homepage`. Attempt 1 failed on the GitHub runner ("could not fetch live … Network is unreachable", 18:01 UTC). I re-dispatched workflow 389820793 once (standing note on the board). Attempt 2 `deployed` 18:07:05 UTC (23:37 IST). Plain + `?nc` fetch SHA = after. Server backup `index-nz-previous.html` = c64c7ee3 (verified).
- **New tonight:**
  1. **#nz-pop gets two new link rows** (CEO desk 1–2 Dec "link INTO" list + roadmap 5). None of these 14 pages had a homepage link before. All were checked tonight: 200, index, self-canonical. Anchors are the main keyword.
     - *More packages & travel rules:* Jaipur tour package · Udaipur tour package (both "Price on request" on their pages, so no price shown) · Ladakh permit for Indians & foreigners · Taj Mahal ticket price & timings · Delhi to Srinagar train · Tirupati Balaji darshan booking
     - *New: places to visit guides:* Pondicherry tourist places · Places to visit in Meghalaya · Places to visit in Darjeeling · Coorg tourist places · Nainital tourist places · Lachung & Yumthang Valley · Ooty in December · Kerala in January
     - The section's "checked 30 Nov" note now says 2 Dec (all 12 card prices re-checked, see below). The rows reuse the existing .nz-pop-r chip style: 2×2 on desktop, swipe rows on phones, all ≥ 44 px.
  2. **Trip-sheet "Permits & paperwork" block refreshed** (roadmap 3, permit notes with a cited source). This is the existing `nz-pm-js` from 18 Oct. I first built a separate note and then dropped it because it duplicated that block.
     - Ladakh (6 trips): the title now says plainly that Indian citizens need **no Inner Line Permit** and pay the Leh tourist fee online. The text adds "carry printed slips + photo ID", and a link to our new `/ladakh-permit/` guide sits next to the official lahdclehpermit.in portal.
     - Kinnaur–Spiti (kinnaur-kaza-chandratal, spiti-full-circuit, winter-spiti, winter-spiti-4x4): the foreigner ILP line now uses the official district text. The permit applies beyond the Inner Line (Pooh block incl. Nako; Tabo, Dhankar, Sumdo). It is issued to groups of 2+ sponsored by a recognised Indian agency, the fee is ₹200 per person at the e-Governance Centre, and Indians only need a valid photo ID. It now links the source, hpkinnaur.nic.in/tourism-guide/ (before tonight it had no link).
     - Footer: "Ladakh and Kinnaur rules checked 2 Dec 2026".
     - A11y: on phones `.nz-pm` summary/links/button are 49 px, so they render at 44 px under the legacy zoom .9 (they were 40 px).
- **Data freshness (roadmap 6): 0 drift.** All 12 #nz-pop card rates match their live pages (14,999 · 12,499 · 9,499 · 16,999 · 22,499 · 12,499 · 16,499 · 14,500 · 24,999 · 12,999 · taxi 1,999), plus 5 Spiti trips vs nz-data: short circuit ₹22,499 6D/5N, winter-spiti ₹28,500 7D/6N, kinnaur-kaza ₹32,500 8D/7N, long circuit ₹38,500 10D/9N, 4x4 ₹42,500 8D/7N.
  - Info for Money Sprint: /destination/spiti-valley-tour-packages/ title/meta says "6 Trips from ₹28,500", but the cheapest trip it lists (short circuit) is ₹22,499. Our card stays "from ₹22,499" because that rate is true and published.

## Sources (permit facts)
- https://www.lahdclehpermit.in/ (official Leh portal) · ladakh.gov.in, as cited on /ladakh-permit/ (checked 2 Dec 2026)
- https://hpkinnaur.nic.in/tourism-guide/ (Kinnaur district "Tourist Guidelines", fetched 2 Dec 2026)

## Speed
- Lighthouse could not run tonight. The sandbox Chrome got 403 on the document request, both with and without --proxy-server; the proxy policy refused it and I did not retry around it. No numbers measured.
- Size: +2,173 B raw / +~1.0 KB gzip (230,655 → ~231.7 KB). No new request, no new script, nothing above the fold. JS change is text inside an existing lazy sheet script.
- Last measured live mobile (30 Nov): 72 · LCP 4.6 s · TBT 120 ms · CLS 0.001 · 1,342 KiB.

## SHAs
- before/live `c64c7ee348be3c7d4ea2951c495ac6961f05bf0d9df6e8deddfde5f10871f242`
- after/LIVE `d72c25828d3d24a764cc569ff6963c03fda0f3019c19ad59aabad8c97738bcdf` (1,088,589 B) · script enh-2026-12-02.py (f152a7d9) · verify_home.js (e9b34af6)
- Present 1×: #tp-engine, #himachal-weather, nzw-css, nzw-js, #sbx, sbx-css, sbx-js, #nz-data, #nz-pop; nzw-chip 15 → 15; 1 H1.

## Parity
```
PARITY PASS
  - size 1086416 -> 1088589 bytes
  - links 1206 -> 1220, headings 175 -> 177, json-ld 4 -> 4
```

## Tests (Playwright; SW blocked; sendBeacon + admin-ajax POST stubbed; the only POST seen was legacy suzu_track_click, stubbed)
Run on local after.html and again on LIVE, with identical results:
| Check | 1440 | Pixel 7 |
|---|---|---|
| Page errors / H1 / overflow (load, end) | 0 / 1 / 0 / 0 | 0 / 1 / 0 / 0 |
| #tp-engine above fold; Plan my trip → /plan-your-trip/?embed=1… | ✅ 463 | ✅ 292 |
| Book Now → #hero-search | ✅ | ✅ |
| Region Ladakh → 6 trips; sheet open + 1 WhatsApp + #trip- hash | ✅ | ✅ |
| Permits block: Ladakh ✅ · #trip=winter-spiti ✅ · kinnaur-sangla-chitkul none ✅ · shimla-manali Rohtang ✅; links 44 px | ✅ | ✅ |
| New #nz-pop rows visible, 5 sample links 1× each, 0 links < 44 px | ✅ | ✅ |
I reviewed the screenshots myself: phone Ladakh and Spiti sheets, desktop and phone #nz-pop rows. Console shows only the known Tawk CORS error in the sandbox (desktop).

## Rollback
Fetch `https://suzutravels.com/index-nz-previous.html?nc=<rand>` (= c64c7ee3) and queue it as index.html with `--base d72c25828d3d24a764cc569ff6963c03fda0f3019c19ad59aabad8c97738bcdf --backup index.html=index-nz-previous.html`.

## Next ideas
1. Add the two money-target tours missing from the trip explorer as nz-data trips (attractive-manali-from-delhi ₹14,999 4N/5D, memorable-chandigarh-shimla ₹9,499 3N/4D). Carried over.
2. Sikkim/Darjeeling trips are not in nz-data yet. When East sprint packages get published rates, add them, plus a North Sikkim permit line in nz-pm (lachung-yumthang page has the permit facts).
3. Lighthouse: find a way to run through the proxy (it was 403 tonight), or use a Playwright PerformanceObserver lab metric instead.
4. Keep adding Explore links for pages with sitemap lastmod ≥ 30 Nov.
