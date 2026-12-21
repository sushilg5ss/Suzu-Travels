# Suzu Adventure Kit v2.1 (21 Dec 2026)

Design system + build tool for every page under `suzutravels.com/adventure/`.
Owner: Suzu Travels (Sushil Kumar). Used by the scheduled "Suzu Adventure …" agents.

## Files
- `kit.css` — all styles, scoped to `.sza` (plus a small `:has(.sza)` rule that tidies the theme title bar). Never edit per page; improve it here and bump the version.
- `template-activity.html` — the landing-page template for an activity or activity×place page (sample filled for Bir Billing paragliding).
- `build.py` — `python3 build.py page.html > page.min.html` → inlines `kit.css` as `<style>` and minifies to ONE line (WordPress wpautop cannot break it). It REFUSES to build if a placeholder or a ₹/Rs price is left in.
- `media/<slug>/` — HyperFrames videos and stills per page (see Media).

## Business rules baked into the kit (non-negotiable)
1. **No prices anywhere.** Every price slot says "Get Quote". Suzu sends today's rate for the customer's date on request (WhatsApp / quote form).
2. **No operator names and no vendor-network claims.** Vendor onboarding is parked (Sushil, 29 Sep 2026): the pages exist to bring enquiries for Suzu's core packages. Suzu's sales team arranges each activity with a registered local operator on demand. Never write "our vendor network", "authorised/partner/verified vendors" or "2–3 options".
3. Suzu Travels is a **registered Travel Agent with HP Tourism** — see "Business facts" below. Trust-row text: "HP Tourism registered travel agent · Reg. No. DTO-MND-11-243/2022", linked to `/certificates/`. Never "registered DMC".
- **Card badges describe the option, never popularity.** No "Most booked", "Most asked", "Most popular", "Best seller", "Top pick" — Suzu has no published booking data and the rules forbid invented guest counts. Use descriptive badges ("Classic pick", "By the river", "Family pick", "Book early", "Day trip").
4. Every page's CTAs: WhatsApp `https://wa.me/917087488961?text=<url-encoded: Hi Suzu Travels, I want a quote for <activity> in <place>. Travel date: ___ , people: ___>` and `/himachal-tour-packages-quote/`.
5. Facts (seasons, closures, age/weight limits, rules) must be researched and current. Monsoon ban (Kullu, Kangra): 15 Jul – 15 Sep.

## Page anatomy (activity / spot page) — keep this order
1. `.sza-hero` — HyperFrames loop video (`<video autoplay muted loop playsinline preload="metadata" poster>` with WebM + MP4) or a hero image; kicker, big tagline (`p.sza-hero-tag`, NOT a heading — the theme prints the page H1), sub line, 4–6 fact chips, 2 CTAs, trust row.
2. `.sza-nav` — sticky in-page menu (sticks under the 70px site header). One link per section + "Get Quote".
3. `#overview` — `.sza-answer` (answer-first, 40–70 words) + `.sza-facts` (5–6 facts, last one = "Price: Get Quote").
4. `#spots` — `.sza-grid` of `.sza-card` (spots / options / variants), each with its own Get Quote link.
5. `#experience` — `.sza-steps` (what happens) + `.sza-media` (motion graphic / second video / map still).
6. `#season` — `.sza-tbl` month table (inside `.sza-scroll`).
7. `#safety` — `.sza-band` + `.sza-checks` (what we check before we book it).
8. `#booking` — `.sza-steps`: Tell us → We check your date → You get one quote → Confirm and go (hotel + cab included if wanted).
9. `.sza-quote` — big CTA block.
10. `#packages` — contextual links to real `/packages/`, `/tours/` or hub pages (check they return 200).
11. `#faq` — `.sza-faq` `<details>` (6–8 questions). Plain-HTML answers, no JS.
12. `#more` — `.sza-cats` tiles to sibling adventure pages that are LIVE only.

## Hub page anatomy (`/adventure/`) — LIVE, page 11529, built 29 Sep 2026 from `pages/adventure.py`
Each activity card has a unique id `act-<slug>` and a unique WhatsApp link; when a child page goes live the Page Builder switches that card's link to the page ("Explore →") with one targeted replace. Regenerate with `python3 pages/adventure.py && python3 build.py pages/adventure.html > pages/adventure.min.html` only if you also re-apply live card switches.
Hero (montage video) → sticky menu of categories (Air · Water · Snow · Land & Rides · Treks & Camps · Ropeways & Parks · Rentals & Services · By destination) → `.sza-cats` category tiles → one `.sza-sec` per category with a `.sza-grid` of every activity in it (live pages link "Explore →", not-yet-built ones show only "Get Quote →") → "By destination" grid (Manali–Solang, Bir–Kangra, Kullu, Shimla–Kufri–Narkanda, Dharamshala, Bilaspur, Chamba–Dalhousie, Tirthan–Jibhi, Lahaul–Spiti) → safety band → how booking works → quote block → FAQ.

## Changelog
- v2.1 (21 Dec 2026, Adventure QA): phone hero overlay darkened in `kit.css` (`@media (max-width:640px) .sza-hero:after`). Same readability defect needed per-page fixes on naddi-view-point-dal-lake (.sza-nd), kufri-adventure-activities (.sza-kufri) and sethan-valley-manali (QA patch, page 18335). Existing pages keep their inlined CSS: the Builder re-inlines kit.css when it next touches a page.
- v2.0 (7 Nov 2026, alignment pass — Sushil: "videos are different sizes, stuck to images, not aligned with the page"): SUZU-MEDIA-ALIGN block (also live site-wide in Additional CSS between BEGIN/END SUZU-MEDIA-ALIGN markers). Every in-page video/photo row = one 16:9 frame, media 7/12 left + text 5/12 right, 48px gap, 40px vertical rhythm, left edge on the heading line. Stand-alone explainers (`style="…max-width:880px"`, figure or div) no longer float centred: same row, caption on the right with a gold rule. 15-second reel = framed card. **New pages: use `.sza-media` rows for every video; do not centre explainers at 880px.**
- v1.9 (7 Nov 2026, visual pass): `.sza-cathead>p:empty,.sza-cathead>br{display:none}` — wpautop leaves an empty `<p>` after the category-head image (and WP Rocket a `<noscript>`), which took the right grid column and dropped the heading/text under the image on every hub category (big empty gap). Patched live on hub 11529 by targeted replace the same day.
- v1.8 (17 Oct 2026, Visual Studio): hub `#treks` category-head photo → Suzu's own trip photo of Prashar Lake (WP 13994, `treks-cathead-prashar-lake-768x480-1.webp`, 104 KB, 16:10) replacing the generic hikers stock shot; `pages/adventure.py` updated. Undo = swap the src/alt back to `hikers-uphill-snow-peaks-768x512.webp`.
- v1.8 (9 Nov 2026, QA): `kit.css` — theme phone menu drawer now sits above the sticky header (`body:has(.sza) .sidebar-overlay.open` z 100000, `.mobile-sidebar` z 100001, 44 px round close X). Before, the close X was under the header (z 99999) and untappable at 390 px on every /adventure/ page (Mobile/Design hand-off 9 Nov). Hot-patched live the same day on 19976, 15439, 13416 (rule prepended to the inline <style>); every other page needs the new CSS — Builder re-inlines when it next touches a page. Hub 11529 has the same bug.
- v1.7 (16 Oct 2026, QA): badge rule above; `template-activity.html` example badge "Most booked" → "Classic pick" (the template default had spread to 6 live pages). Live pages fixed by targeted replace the same day: 13162, 12711, 13491, 12167, 13389 ("Classic pick"), 13543 ("By the river"), 12250 ("Classic night"); khajjiar + bilaspur sources here updated. No CSS change — no re-inline needed.
- v1.6 (15 Oct 2026, Visual Studio): hub `#services` gets `figure#services-explainer` (12 s "Where can your rental go this week?": scooty town / bike Solang–Sissu / Rohtang ✕ / Spiti multi-day / Leh ask first / after snow 4x4 only) between the services head and its cards; media `media/bike-rent-in-manali/explainer.*` @5adc702, poster WP 13414; `pages/adventure.py` generates it.
- v1.5 (9 Oct 2026, Visual Studio): hub `#destinations` gets `figure#dest-explainer` (12 s "Where to go, and when": 9 regions + best months, facts from the hub's own destination cards) right after the lead line, media `media/adventure-hub/dest-explainer.*` @a3b1360, poster WP 12620; `pages/adventure.py` generates it.
- v1.4 (30 Sep 2026, Page Builder; pushed by QA 4 Oct 2026): `.sza-media>p:empty{display:none}` — the theme leaves a stray empty `<p>` after the video/img in `.sza-media`, which dropped the text column under the media on desktop. Already live on 11632, 11776, 11945, 12099 (inlined); the Builder's own pushes were blocked, so this repo copy was behind the live pages until now. Page sources for kufri / solang / skiing are in Project docs `claude/adventure-pages/*.html|.patch`.
- v1.3 (29 Sep 2026, QA): `.sza-band` gets `scroll-margin-top:140px` — the #safety menu anchor landed under the sticky menu on both live pages. Already patched live on pages 11529 and 11632 (targeted CSS replace); new pages get it from kit.css.
- v1.2 (29 Sep 2026, Page Builder): mobile sticky menu `top:70px` (was 60px, hid under the 70 px header); paragraph text links underlined. Live on 11632; hub 11529 got the 70px fix by QA replace (the underline rule is not on the hub yet — Builder re-inlines when it next touches the hub).
- Note: `pages/adventure.min.html` in this repo is the hub BEFORE the 29 Sep live edits (Explore card switches, #snow-explainer, QA CSS/Rohtang fixes). The live page 11529 is the source of truth — pull it with wp_get_page before regenerating.
- Image rule (QA): never put a full-size upload in a card. Use the WP `-768x…` / `-1024x…` sizes (cards render ~300–660 px wide) so HTML + images stay under 1.5 MB.

## Live child pages (card switches already applied to the live hub)
- `/adventure/snow-activities-manali/` — page 11632 (29 Sep 2026). Its source files were not pushed (Builder's push was blocked); full source + kit v1.2 diff: Project doc `claude/adventure-pages/snow-activities-manali.patch`. Hub cards switched to "Explore →": act-snow-activities-in-solang-valley, act-gulaba-snow-point, act-sledging-and-snow-tubing. If you regenerate the hub from adventure.py, re-apply these.

## Manual hub edits from the Mountains of India section (1 Oct 2026) — keep them
Two hand-made additions on the live hub 11529 link Adventure to the new Mountains section (kit: `mountains` branch, `mountain-kit/`). `pages/adventure.py` does not generate them yet, so **if you regenerate the hub, re-add both** (targeted `wp_replace_in_page`), then log it here:
1. **Category tile**, in `.sza-cats` right after the "Treks & Camps" tile (`href="#treks"`), before "Ropeways & Parks": an `a.sza-cat` with `href="/mountains-of-india/"`, name "Mountaineering", caption "156 peaks · guided climbs" (mountain + flag line icon). Copy the exact HTML from the live page.
2. **Activity card** `#act-peak-climbing` (tag "New", h3 "Peak climbing (5,000–6,500 m)", Where: Manali, Lahaul and Spiti · When: May–Oct (Lahaul–Spiti Jul–Sep)), in `#treks` right before `#act-triund-trek`. Links: "Explore →" `/adventure/himalayan-peak-expeditions/` (page 11846, a child of 11529) and its own WhatsApp "Get Quote →".

The Suzu Mountain SEO & QA agent checks both exist on each run and re-adds them if they vanish. The Mountain agents do not edit anything else on Adventure pages.

## Business facts (verified from the certificates, 29 Sep 2026)
- **HP Tourism:** Certificate of Registration of Travel Agent, Dept. of Tourism & Civil Aviation, Govt. of Himachal Pradesh — Permanent Reg. No. **DTO-MND-11-243/2022**, certificate no. 060925/58761 dated 04-12-2025, **renewal due 03-12-2028**. Name and style: Suzu Travels, NH 103, Road Side, Kulahru, Tehsil Ghumarwin, District Bilaspur, HP.
- **GST:** GSTIN **02BLPPK1401E1ZR**, regular, valid from 13-01-2021; proprietorship of Sushil Kumar.
- **Proof page:** https://suzutravels.com/certificates/ (page 11527). Phone/WhatsApp +91 70874 88961 · info@suzutravels.com.

## Media (HyperFrames)
- Per page: hero loop 1920×1080, 8–15 s, silent, seamless; export `hero.mp4` (H.264, ≤ 4 MB), `hero.webm` (≤ 3 MB), `poster.webp` (first frame, ≤ 200 KB); optional `explainer.mp4` (motion graphic: flight path, map, altitude, how-it-works) and `reel-9x16.mp4` for Instagram.
- Text inside videos: large, few words, brand colours (navy #0b1f33, gold #d4a24c). Keep text clear of the left 45% of the hero frame on desktop (the page's own tagline sits there) and inside the centre 36% for mobile crops.
- Stills and photos: Suzu media library first; else free-licence photos (Pexels / Unsplash) downloaded and re-hosted in the WordPress media library via `wp_upload_media_from_url`. Never present a photo of another place as the named Himachal location — use neutral alt text for generic activity photos.
- Hosting: images → WordPress media library. Videos → this repo's `adventure` branch under `adventure-kit/media/<slug>/`, served through jsDelivr pinned to the commit: `https://cdn.jsdelivr.net/gh/sushilg5ss/suzu-travels@<commit>/adventure-kit/media/<slug>/hero.mp4` (WordPress media upload only accepts images).

## Quality gate (QA agent checks every page)
Live 200 with and without cache-buster · one H1 (theme title) · no ₹/prices · no vendor names · every link 200 · images load · video plays (desktop + 390 px phone screenshot) · sticky menu anchors work · Rank Math title < 60, description < 155 · page weight excl. video < 1.5 MB · no layout overflow at 390 px.
