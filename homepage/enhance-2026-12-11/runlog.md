# Homepage Enhancement Agent — 11 Dec 2026 night run

## Summary
- **Live base:** `f0bd4156…a023` (743,843 B). Not the last deploy-static result (a6539eef, Assistant v1.14): since then most inline nz scripts were moved to `/nz/js/*.<sha8>.js` outside deploy-static (lane not documented on README/board). Built on the live file and kept that change. Header v2 (#nzn-v2) and TP v4.5 sync are in it.
- **Deploy: LIVE.** deploy-static `2026-12-11n-homepage`, `deployed` 17:55:19 UTC (23:25 IST), attempt 1, exit 0. Plain + `?nc` SHA = after. Server backup `index-nz-previous.html` = f0bd4156 (verified).
- **New tonight (`enh-2026-12-11.py`):**
  1. **#nz-pop "New package guides" card row** (roadmap 2 price + 5 links; CEO money gaps Andaman/Lakshadweep): Andaman, Lakshadweep, Darjeeling (+Gangtok/Kalimpong), Sundarbans, Rajasthan for couples, Auli. These pages publish routes and real-cost snapshots but no Suzu package rate → each card says **Price on request** (no invented rates). Own `<style id="nz-pop2-css">` after the section; 3 cols desktop / 2 cols phone, dashed white cards, 96–98 px tall.
  2. **Price freshness (roadmap 6):** Spiti card linked `/destination/spiti-valley-tour-packages/`, which now prints "6 Trips from ₹28,500" and no ₹22,499 (the ₹22,499 Manali short circuit runs only while Kunzum is open) → card now **from ₹28,500**. The other 11 card rates matched their pages → intro "checked 11 Dec 2026". Also 0 drift on magical-kashmir ₹16,999, luxury-kashmir ₹21,999, mussoorie ₹10,999, bhimtal-corbett ₹17,999 (nz-data).
  3. **+75 Explore links** to pages updated 9–11 Dec (all 200, index, self-canonical): Activities +2, Peaks +2, Kashmir +2, Temples +11, Overseas +6, Kerala & Rajasthan +5, Goa & South +13, East/NE & Kutch +11, Cabs +2, and **new fold "North, West & Central India city guides (21)"** (Delhi, Agra, Lucknow, Chandigarh, Amritsar, Gwalior, Bhopal, Indore, Pachmarhi, Mumbai, Lonavala, Mahabaleshwar, Pune, Nashik, Aurangabad, hill stations near Delhi/Mumbai, snowfall places, best hill stations). Skipped `/packages/` and category archives.
- index.md: home_md output identical before/after → not re-queued.

## Speed
- Lighthouse not run (sandbox proxy 403 on earlier nights). Size 743,843 → 753,625 B raw, gzip 139,018 → ~140,650 B. No new request, no JS, all below the fold (#nz-pop has content-visibility; intrinsic size raised 760 → 1080 px to match the taller section).

## Parity
PARITY PASS — links 1349 → 1429, headings 170 → 171, json-ld 4 → 4.

## Tests (Playwright; SW blocked; sendBeacon + admin-ajax POST stubbed — 0 real leads). Local and LIVE identical:
| Check | 1440 | Pixel 7 |
|---|---|---|
| Page errors / H1 / overflow | 0 / 1 / 0 | 0 / 1 / 0 |
| #tp-engine above fold; Plan my trip → /plan-your-trip/?embed=1… | ✅ 463 | ✅ 292 |
| Book Now → #hero-search | ✅ | ✅ |
| Ladakh filter → 6 trips; sheet + 1 WhatsApp + permits | ✅ | ✅ |
| nz-pop2: 6 cards, cols, Spiti ₹28,500, intro date | ✅ 3 | ✅ 2 |
| New fold 21 links, min tap | 44 | 44 |
Only console error = embed.tawk.to CORS from the sandbox (third-party).

## SHAs
- before/live `f0bd4156868085a77802cf4b985cf20363de8d8ca51420f4347a7c309ff3a023`
- after/LIVE `355ff3d35c0c635eeb5da28559366bc02311117e419258066a22e999a2e3999a` (753,625 B)

## Rollback
Fetch `https://suzutravels.com/index-nz-previous.html?nc=<rand>` (= f0bd4156) and queue it as index.html with `--base 355ff3d35c0c635eeb5da28559366bc02311117e419258066a22e999a2e3999a --backup index.html=index-nz-previous.html`.

## Next ideas
1. When Andaman/Lakshadweep/Darjeeling pages publish a Suzu "From ₹" rate, show it on the new cards (and consider nz-data trips + new regions).
2. After 6 Jan: replace #nz-ny with Republic Day / Jan–Feb snow block. 20 Dec: confirm #nz-sb flips to peak copy.
3. Ask whoever moved nz scripts to /nz/js to note it in deploy-static README (future nz JS edits = new hashed file).
