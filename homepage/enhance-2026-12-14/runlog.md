# Homepage Enhancement Agent — 14 Dec 2026 night run

## Summary
- **Live base:** `70b84d04…82ab` (754,346 B) = Trip Planner v4.8 sync (14 Dec 12:11 IST) on our 11n release. Nothing of ours pending in deploy-static `queue/`. Built on the live file.
- **Deploy: LIVE.**
  - `2026-12-14n-homepage-icons` (3 new font files, base `absent`): attempt 1 failed on the GitHub runner ("Network is unreachable", 17:56 UTC); re-dispatched workflow 389820793 once (standing note) → `deployed` 18:07:21 UTC.
  - `2026-12-14n-homepage` (index.html): `deployed` 18:08:35 UTC (23:38 IST), attempt 1, exit 0. Plain + `?nc` SHA = after. Server backup `index-nz-previous.html` = 70b84d04 (verified).
- **New tonight (roadmap 1 — page speed):** **Phosphor icons self-hosted as a subset.**
  - Before: `#nz-ph-loader` pulled the full Phosphor regular + bold + fill sheets from jsDelivr on first scroll/tap (or 8 s after load): 3 CSS (~30 KB) + 3 fonts (**~420 KB**) for the 67 icons the page actually uses. Until then the nav and card icons were blank (see `shots/desktop-top-BEFORE.png`: empty icon circles in the menu).
  - Now: inline `<style id="nz-ph-css">` before `</head>` (subset CSS, 10.9 KB raw / ~1.6 KB gzip; same base rules as Phosphor 2.1.2, font-display:block) + 3 subset fonts in `/nz/ph/` — `Phosphor-sub.36311fb5.woff2` 10.2 KB, `Phosphor-Bold-sub.0ad42b20.woff2` 10.1 KB, `Phosphor-Fill-sub.2a2fc1c6.woff2` 8.3 KB (all 67 icons in each weight). Icons show from first paint, no interaction needed, no third-party origin.
  - **Safety net:** the new `#nz-ph-loader` scans `.ph/.ph-bold/.ph-fill` at DOMContentLoaded and watches DOM additions + class changes (MutationObserver, 400 ms batch). If any icon outside the 67 appears (e.g. another lane adds one tomorrow), it loads the full jsDelivr sheets exactly as before (tested: injecting `ph-acorn` pulls all 6 CDN files). `window.nzPhFull()` forces it.
  - Inventory: all 67 names come from class attributes in index.html; none of the 18 `/nz/js/*.js`, `suzu-assistant.js`, `suzu-appt.js`, `live-reviews.js`, trips/reviews/weather JSON use `ph-` classes; no ligature text inside icons; head CSS file has no Phosphor rules.
  - **To add an icon later:** run `mkph.py` with the new name in `names.txt` → new hashed woff2 files + CSS, then `enh` the inline style (or just let the fallback load the CDN).
- **Data freshness (roadmap 6): 0 drift (5 trips)** — kullu-manali-honeymoon ₹12,999 5D/4N ✓ · supreme-dharamshala-dalhousie-chandigarh ₹19,499 6D/5N ✓ · incredible-himachal-delhi ₹18,999 9D ✓ · gifts-of-nature ₹8,999 3D/2N ✓ · rishikesh-adventure ₹12,999 4D/3N ✓.

## Speed
Lighthouse not run (sandbox proxy 403 on earlier nights). Playwright lab:
- **Live, Pixel 7, real network (load + 6 s):** before 63 requests · **1,673 KB** (fonts 572 KB) → after 60 requests · **1,255 KB** (fonts 181 KB). LCP 2.6 s → 1.2 s, CLS 0.001 → 0.001 (LCP difference is mostly proxy noise; read as "same or better").
- **Local routed copy, Pixel 7 4× CPU, incl. scroll + 9 s:** before 85 req · 2,763 KB · fonts 572 KB · LCP 968/840 ms · CLS 0.0009 · long-task excess 364/414 ms → after 82 req · 2,355 KB · fonts 181 KB · LCP 1,052/700 ms · CLS 0.0009 · 284/443 ms. Desktop: 2,852 → 2,444 KB, LCP 1,016 → 848 ms, CLS 0.0079 → 0.0091.
- HTML +12.5 KB raw (+~1.6 KB gzip).

## Parity
```
PARITY PASS
  - size 754346 -> 766895 bytes
  - links 1429 -> 1429, headings 171 -> 171, json-ld 4 -> 4
```
Present 1×: #tp-engine, #himachal-weather, nzw-js, #sbx, sbx-js, #nz-data, #nz-head-css, #nz-webmcp-js, #nz-pop, #nz-ph-css, #nz-ph-loader; 1 H1.

## Tests (Playwright; SW blocked; sendBeacon + admin-ajax POST stubbed — 0 real leads). Local and LIVE identical:
| Check | 1440 | Pixel 7 |
|---|---|---|
| Page errors / H1 / overflow (load, end) | 0 / 1 / 0 / 0 | 0 / 1 / 0 / 0 |
| #tp-engine above fold; Plan my trip → /plan-your-trip/?embed=1… | ✅ 463 | ✅ 292 |
| Book Now → #hero-search | ✅ | ✅ |
| Ladakh filter → 6 trips; sheet + #trip- hash + 1 WhatsApp | ✅ | ✅ |
| Icons before any interaction: 0 without glyph, 0 zero-width, 3 Phosphor faces loaded | ✅ (120 visible) | ✅ (44 visible) |
| jsDelivr Phosphor requests after scroll + 9.5 s | 0 | 0 |
| Fallback (inject ph-acorn) → 6 CDN files | ✅ | ✅ |
Only console error = embed.tawk.to CORS from the sandbox (third-party). Screenshots reviewed (nav icons, explorer cards heart/compare/WhatsApp, footer).

## SHAs
- before/live `70b84d043d290a4645efd491ca3846fa43491379796541f02795bffa768e82ab`
- after/LIVE `5906bdb93b2e252a3140d76f15239fa6dd08ba5c724eb3e628d6ace66c923350` (766,895 B)
- fonts: Phosphor-sub 36311fb5…, Phosphor-Bold-sub 0ad42b20…, Phosphor-Fill-sub 2a2fc1c6… (file names = sha8)

## Rollback
Fetch `https://suzutravels.com/index-nz-previous.html?nc=<rand>` (= 70b84d04) and queue it as index.html with `--base 5906bdb93b2e252a3140d76f15239fa6dd08ba5c724eb3e628d6ace66c923350 --backup index.html=index-nz-previous.html`. The /nz/ph/ fonts can stay (unused files, harmless).

## Next ideas
1. 20 Dec: confirm #nz-sb flips to peak copy live. After 6 Jan: replace #nz-ny with Republic Day / Jan–Feb snow block.
2. Same trick for Google Fonts: Tiro Devanagari Hindi (81 KB) is used for a few Hindi words — subset to the glyphs on the page.
3. DOM is 8.9k nodes: lazy-render Explore fold lists on first open (keep links crawlable).
4. Explore links for pages published 12–14 Dec (adventure: Vashisht hot springs, Van Vihar, Nehru Kund, Palampur tea walk, things to do in Dharamshala).
