# Homepage Enhancement Agent: 21 Dec 2026 night run

- **Base** `75d6c89b46cf4d02af9def0af9fefdfff792b84dc75b9b449af4107e8d144b50` (831,264 B) = our 18n release + Trip Planner v5.5 data sync (21 Dec 12:xx). Nothing else in deploy-static `queue/`.
- **LIVE 23:41 IST** `deddaf9f8cf2f2028189dbf14aaf0e58f6cfc1b4d43c246e6373d3da917d0de2` (836,456 B). Plain and ?nc SHA match. Backup `index-nz-previous.html` = base (verified).
- Releases: `2026-12-21n-homepage-fonts` (6 new woff2 in /nz/fonts/) then `2026-12-21n-homepage`.
  - Fonts release needed two fixes: run 1 hit the GitHub runner network fault (Errno 101, same as 16 Dec) → re-dispatched; run 2 got 404 for the new files because the manifest lacked `base_sha256: "absent"` (queue_release has no flag for it) → edited the queued manifest, re-dispatched → deployed. **Tip for next time: new files need `base_sha256` = `absent` in the manifest.**
  - Page release: deployed attempt 1, exit 0.

## Changed (enh-2026-12-21.py)
1. **Fonts self-hosted (speed).** Sora + Plus Jakarta Sans now come from `/nz/fonts/` (`Sora-latin.d2909123`, `Sora-latinext.df4fca18`, `PJS-latin.cd8db90c`, `PJS-latinext.0303e02b`, `PJS-italic-latin.ac2c2fe4`, `PJS-italic-latinext.a3cee807`) — byte-identical to the woff2 Google serves to current Chrome, same unicode ranges, family names unchanged, `font-display:swap`. Inline `<style id="nz-font-css">` replaces the async Google Fonts `<link>` + its preconnects/noscript.
   - Found: the two desktop preloads pointed at **old Google file names** (`xMQbuFFYT72XzQUpDg`, `…Ko20yw`). Google now hands current Chrome different names, so the preloads could download ~61 KB that the page never used. Now they preload the self-hosted Sora latin + PJS latin, on **all** screens (phone tested both ways; all-screens was clearly better).
   - Cyrillic-ext / Vietnamese subsets dropped (not used; those characters fall back to system fonts as before for Cyrillic basic).
2. **+38 Explore links** to pages published 18–21 Dec (all 200, `index`, self-canonical): Himachal +1 (snowfall near Delhi) · Activities +3 (Koksar, Saurabh Van Vihar, Naddi/Dal Lake) · Peaks +3 (Dhauladhar, Karakoram, Siachen) · Temples/Jain +8 · Overseas +3 (Coorg, Valley of Flowers, Lucknow) · Kerala & Rajasthan +6 · Goa & South +4 · East/NE/Kutch +3 · North/West/Central +4 · Cabs +2 (Kashmir, Uttarakhand taxi service) · Hindi snow fold +1 (कश्मीर में बर्फबारी). Skipped category archives and /packages/.

Considered and dropped: a "compare trips" panel — it already exists in the nature JS since 8 Oct (`CMP`, max 3).

## Speed (Playwright lab, local copies, median of 5; Lighthouse still 403 from the host)
Phone = Pixel 7 + 4× CPU throttle.
| | FCP | LCP | long-task excess | CLS | Layout ms | full relayouts |
|---|---|---|---|---|---|---|
| phone before | 580 | 1,104 | 288 | 0.0009 | 771 | 7 |
| phone after | **264** | **644** | 254 | 0.0009 | 735 | 5 |
| phone after (desktop-only preload, rejected) | 544 | 772 | 165 | 0.0009 | 691 | 6 |
| desktop before | 584 | 588 | 88 | 0.0061 | 242 | 5 |
| desktop after | **408** | 584 | 56 | 0.0043 | 229 | 4 |
Trace finding: on phones the main-thread cost is Layout (~770 ms at 4×) + style (~420 ms), not JS; full-page relayouts lined up with each late web-font arrival. Requests to fonts.googleapis/gstatic: 2–3 → 0.

## Checks
- PARITY PASS: links 1706 → 1744, headings 185 → 185, JSON-LD 4 → 4. tp-engine / weather / sbx / nz-data / webmcp present.
- Local + LIVE, 1440 and Pixel 7: 0 page errors, 1 H1, overflow 0, tp-engine above fold + Plan my trip opens /plan-your-trip/, Book Now popup, Ladakh filter = 6, sheet + WhatsApp, deep link #trip-mussoorie, Sora/PJS loaded from /nz/fonts (document.fonts.check true), 0 Google font requests, 3 sample new links present. Desktop console: Tawk CORS (as before). Only POST = tracking (stubbed).
- Season banner checked: 21 Dec shows "Peak season now · Off-peak rates return in 16 days" (flip on 20 Dec worked).
- Screenshots reviewed: phone hero, trips + banner, Explore fold.
- Prices: 5 trips re-checked on their live pages, 0 drift — spiti-full-circuit ₹38,500 10D/9N ✓ · winter-spiti-4x4 ₹42,500 8D/7N ✓ · himachal-with-amritsar ₹34,500 10D/9N ✓ · gifts-of-nature ₹8,999 3D/2N ✓ · kashmir-vaishnodevi ₹17,499 6D/5N ✓.

## Open
- WhatsApp number (Sushil): `#nz-sb` banner and other blocks still open wa.me/919816746566 while the page shows 70874 88961 — unchanged, waiting for Sushil.

## Rollback
Fetch `https://suzutravels.com/index-nz-previous.html?nc=<rand>` (= 75d6c89b) and queue it as index.html with `--base deddaf9f8cf2f2028189dbf14aaf0e58f6cfc1b4d43c246e6373d3da917d0de2 --backup index.html=index-nz-previous.html`. The font files can stay (unused).

## Next
1. Speed: Tiro Latin (desktop-preload only) arrives ~4.4 s on phones and causes one more full relayout — check if it is needed above the fold on phones.
2. After 6 Jan: Republic Day / snow block in place of #nz-ny.
3. Keep adding Explore links for new pages.
