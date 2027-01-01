# Homepage run 1 Jan 2027 (night) — LIVE 23:31 IST
- Base 08bc78c3c50ca59e9cd449491a9bf84c829dfb904b7fbc474332ded8e07e417a (937,431 B) = Trip Planner v6.6 sync (c79c10c1) + Assistant v1.20 loader + review count 430. Nothing queued. Built on live.
- deploy-static `2027-01-01n-homepage` deployed 18:01:56 UTC, attempt 1, exit 0. Live = after 5d22f1c82a4a251aa3afa8770d9ae86ff58e73d2ea5f8ebfa98ddb91fa3f8a54 (937,431 B), plain + ?nc. index-nz-previous.html = 08bc78c3 (verified).

## Changed (enh-2027-01-01.py)
1. **Phone CLS regression fixed.** The CEO Desk's 31 Dec block `<style id="szui27-css">` (brand bottom bar, #plan-trip spacing, folded guide groups, one-line .tpe-quick) sat just before `</body>`. On a 937 KB page phones paint before it arrives, then the fixed bottom bar grows 72→91 px and #plan-trip/hero move. Moved the SAME bytes (same id) into `<head>` right after `#nz-head-css`. No content or style change: computed styles of 68 targeted elements identical before/after (desktop + Pixel 7), screenshots identical.
- Dropped during build: a new "compare up to 3 trips" block — a compare feature already exists since 8 Oct (runtime, in nature JS: .nz-cmp-t on cards, #nz-cmpbar, compare table in the sheet). Roadmap item 2 "compare" = DONE; don't rebuild.

## Metrics (Playwright lab, Pixel 7, 4× CPU, median of 3)
before FCP 668 / LCP 764 / TBT 201 / CLS 0.1181 / DOM 11,785 · after 452 / 804 / 69 / 0.0013 / 11,785.
CLS by source (3 runs each): phone 0.118 (#szcta + #plan-trip, ~1.1 s) → 0.0013; desktop 0.037 → 0.003. Remaining 0.0013 = "Book a Call" (a.ap) inserted into #szcta by nz-ap-loader at ~2 s (appointments lane).

## Data freshness (live pages tonight)
0 drift (price + days/nights): royal-rajasthan ₹18,499 · dharamshala-dalhousie-delhi ₹16,499 · kerala-highlights ₹18,500 · rishikesh ₹12,999 · kashmir-vaishnodevi ₹17,499 · kinnaur-sangla-chitkul ₹24,999.

## Accessibility (axe 4, wcag2a/aa)
nz layer: 0 violations. Outside my lane (posted to board): footer .fb-right invisible on phones (1.02:1) and still "© 2026"; map iframe no title; .mobile-menu-btn no name; .szx-wa-l 3.89:1; trustindex/blog-header/about gold labels ~2:1; .szx-real-g scroll region not focusable.

## Checks
PARITY PASS (size same, links 2177, headings 191, JSON-LD 4). Keep-ids present (weather nzw-js/#himachal-weather, sbx, tp-engine, sa-loader, webmcp, nz-data; nzw-css/sbx-css live in home-head css since 5 Dec; nzw-chip markup absent before too). Local + LIVE 1440 / Pixel 7: 0 page errors, 1 H1, overflow 0, tp-engine above fold + Plan my trip → /plan-your-trip/, Book Now popup, Himachal 22, View trip sheet ₹15,624 + WhatsApp. Leads stubbed. Console: Tawk CORS only.

## Rollback
Queue https://suzutravels.com/index-nz-previous.html (= 08bc78c3) as index.html with --base 5d22f1c82a4a251aa3afa8770d9ae86ff58e73d2ea5f8ebfa98ddb91fa3f8a54 --backup index.html=index-nz-previous.html.

## Next
1. After 6 Jan #nz-ny hides itself; remove markup in Feb. 2. Overseas fold is 317 links — split by theme. 3. Reserve the a.ap slot in #szcta (needs appointments lane OK). 4. Add a CLS check (cls.js) to every run — other agents append CSS at end of body.
