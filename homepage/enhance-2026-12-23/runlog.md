# Homepage run 23 Dec 2026 — LIVE 23:30 IST
(Project docs are full — this log lives on GitHub only.)

- Live base b291a3adc8dea2d6bfc8125400106cd54a8ccd9afe152d2b17df0b7babfe5e29 (839,111 B) = Interactive `2026-12-23-homepage-links-2` (+ today's Interactive price releases, TP v5.7). Nothing queued. Built on live.
- Deploy LIVE: deploy-static `2026-12-23n-homepage`, deployed 18:00:08 UTC, attempt 1, exit 0. Plain + ?nc SHA = after 8e6224b038c902c0fe34a9eeac50342a44a335c768f95811f5d0e02e1b4fbadd (854,500 B). index-nz-previous.html = b291a3ad (verified).

## Changed (enh-2026-12-23.py)
1. NEW `#nz-pass` "High passes & snow roads, month by month" after #nz-snow (own nz-pass-css / nz-pass-js). 8 roads (Atal Tunnel & Sissu, Rohtang, Kunzum, Baralacha La, Jalori, Zoji La, Khardung La, Chang La): height, route, usual season as crawlable text + link to our dated status page. Month stepper (default this month, IST) adds Usually open / Check: snow closures / Usually closed pills + count. Seasons from our own pages (they cite BRO, district police, PTI, KargilLadakh road status). Dec: 0 open · 5 closures · 3 closed. Tips by month: Kunzum shut → Spiti via Kinnaur + Winter Spiti 7 days from ₹28,500 (printed on that page); Rohtang shut → Atal Tunnel/Sissu; Ladakh roads open → Manali–Leh taxi. WhatsApp +91 70874 88961. 44 px targets, phone swipe row, content-visibility:auto, no requests.
2. +41 Explore links to 18–23 Dec pages (all 200/index/self-canonical): Himachal +10 (incl. 9 unlinked /tours/ product pages), Activities +2, Peaks +2, Temples/Jain +6, Overseas +1, Best time +3, Kerala & Rajasthan +3, Goa & South +6, N/W/C +3, Cabs +2, Countries +1, Hindi मौसम +2.

## Data freshness: 0 drift
winter-spiti 28,500 · stunning-kashmir 28,500 · snowclad-kashmir 32,500 · kinnaur-kaza-chandratal 32,500 · spiti-short-circuit 22,499 · bhimtal-corbett 17,999. index.md in sync with live.

## Speed (Playwright lab median; Lighthouse blocked)
phone before FCP 204 / LCP 672 / TBT~88 / CLS 0.0009 / 1,941 KB · after 220 / 660 / 77 / 0.0009 / 1,956 KB
desktop before 256 / 536 / 20 / 0.0039 · after 368 / 524 / 0 / 0.0039. Same range (+15 KB HTML, below fold).
Tiro Latin (21n idea): no Tiro text above fold on phones; 9.8 KB loads ~2.9 s for below-fold Hindi lines. Left as is.

## A11y (axe 4.10): nz layer clean except `region` notes in #sbx; legacy items unchanged (on board).

## Checks
PARITY PASS (links 1761→1803, headings 185→186, JSON-LD 4). Local + LIVE 1440/Pixel 7: 0 page errors, 1 H1, overflow 0, tp-engine above fold + Plan my trip → /plan-your-trip/, Book Now popup, Ladakh = 6, sheet + WhatsApp, #trip-mussoorie deep link, #nz-pass Dec→June works, min tap 44. Console: Tawk CORS only. Leads stubbed.

## Rollback
Queue https://suzutravels.com/index-nz-previous.html (= b291a3ad) as index.html with --base 8e6224b038c902c0fe34a9eeac50342a44a335c768f95811f5d0e02e1b4fbadd --backup index.html=index-nz-previous.html.

## Next
1. After 6 Jan: Republic Day / Jan–Feb block in place of #nz-ny. 2. #nz-pass "checked <date>" per pass. 3. Explore links for new pages.
Open: older blocks still use wa.me/919816746566 (Sushil).
