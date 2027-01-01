# Suzu Assistant v1.20 — 1 Jan 2027 (LIVE, release 2027-01-01-assistant)
- Rebuild: `python3 build120.py ../2026-12-29/v119.js out.js` (asserts base 564d35aa…; out sha e26bbd9b…).
- Test: `node test.js <js|live> <tag> ph4.json` (desktop 1440×900 + Pixel 7; beacon and admin-ajax stubbed). Regression set: ph2.json.
- Fresh-session parse probe: `node probe.js v120.js '["baba balak nath"]'`.
- new-urls.txt = the 73 guide URLs added (all 200 on 1 Jan). res-live120.json = live test after deploy; res-reg.json = regression run; res-v120b.json = local run.
- Run log: runlog.md (the Project copy is at claude/suzu-assistant/runs/2027-01-01.md, if saved).
