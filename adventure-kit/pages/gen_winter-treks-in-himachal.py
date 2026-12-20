#!/usr/bin/env python3
"""Generator for /adventure/winter-treks-in-himachal/ — Page Builder (night) 17 Nov 2026.
Brief: Research Lead 16 Nov 2026 · media: Visual Studio night @4ca8be9. Kit v2.0.
Run: python3 gen_winter-treks-in-himachal.py > winter-treks-in-himachal.html"""
from urllib.parse import quote
SLUG = "winter-treks-in-himachal"
M = "https://cdn.jsdelivr.net/gh/sushilg5ss/suzu-travels@ed25ab22885746dfcb89b8611c5dc4c097e53bba/adventure-kit/media/" + SLUG
U = "https://suzutravels.com/wp-content/uploads/"
Q = "/himachal-tour-packages-quote/?activity=" + quote("Winter treks in Himachal")

def wa(what, tag=""):
    t = f"Hi Suzu Travels, I want a quote for {what}. Travel date: ___ , people: ___ (page: {SLUG}{tag})"
    return "https://wa.me/917087488961?text=" + quote(t, safe="")

WA = wa("a winter snow trek in Himachal")
A = f'target="_blank" rel="noopener"'

css = """<style>@media(max-width:900px){.sza-wt .sza-hero video{object-position:20% 50%}.sza-wt .sza-hero:after{background:linear-gradient(180deg,rgba(11,31,51,.5) 0%,rgba(11,31,51,.7) 45%,rgba(11,31,51,.95) 100%)}}.sza-wt .sza-hero-in>*{max-width:640px}@media(min-width:901px){.sza-wt .sza-hero-in>*{max-width:min(560px,44vw)}}.sza-wt .sza-chips{max-width:720px}.sza-wt #spots .sza-grid{grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr))}@media(min-width:1000px){.sza-wt #experience .sza-steps{grid-template-columns:repeat(3,1fr)}}.sza-wt #spots .sza-card .img img{aspect-ratio:3/2;object-fit:cover}.sza-wt .sza-media ul{padding-left:20px;list-style:disc;margin:0}.sza-wt .sza-media ul li{margin:0 0 8px}.sza-wt .sza-checks{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}.sza-wt .go .x{margin-right:14px}.sza-wt .sza-credit{font-size:12px;color:#5b6b7a;margin:14px 0 0}.sza-wt .wt-f{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}.sza-wt .wt-f input{position:absolute;opacity:0;width:1px;height:1px}.sza-wt .wt-f label{cursor:pointer;min-height:44px;display:inline-flex;align-items:center;padding:0 16px;border-radius:999px;border:2px solid #0b1f33;font-weight:700;font-size:14px;color:#0b1f33;background:#fff}.sza-wt .wt-f input:checked+label{background:#0b1f33;color:#fff}.sza-wt .wt-f input:focus-visible+label{outline:3px solid #d4a24c;outline-offset:2px}.sza-wt:has(#wtf-open:checked) .wt-tbl tbody tr:not([data-s=open]),.sza-wt:has(#wtf-ask:checked) .wt-tbl tbody tr:not([data-s=ask]),.sza-wt:has(#wtf-closed:checked) .wt-tbl tbody tr:not([data-s=closed]){display:none}.sza-wt .st{display:inline-block;white-space:nowrap;font-size:13px;font-weight:700;border-radius:999px;padding:3px 10px}.sza-wt .st.o{background:#e5f4e4;color:#1d5e2a}.sza-wt .st.a{background:#f9eeda;color:#7a4b00}.sza-wt .st.c{background:#eceff2;color:#3f4a55}.sza-wt .wt-ph{max-width:760px;margin:22px 0 0;border-radius:16px;overflow:hidden}.sza-wt .wt-ph img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}.sza-wt .wt-ph figcaption{font-size:12px;color:#5b6b7a;padding:8px 2px 0}</style>"""

def card(img, alt, badge, h3, meta, p, link=None, linktxt="Trek guide →", what=None):
    g = f'<a class=x href="{link}">{linktxt}</a>' if link else ""
    return (f'<article class="sza-card"><div class="img"><img src="{U}{img}" alt="{alt}" loading="lazy"><span class="sza-badge">{badge}</span></div>'
            f'<div class="body"><h3>{h3}</h3><div class="meta"><b>{meta}</b></div><p class="meta">{p}</p>'
            f'<div class="go">{g}<a class="q" href="{wa(what)}" {A}>Get Quote →</a></div></div></article>')

cards = "".join([
    card("2026/11/suzu-dalhousie-ka-mausam-g-5-768x364.webp", "Snow on the Dainkund ridge near Dalhousie", "Easiest",
         "Beginner snow walks", "Jogini · Dainkund · Kalatop · Bijli Mahadev",
         'One- to three-hour walks with snow usually from December to February: <a href="/adventure/jogini-waterfall-trek/">Jogini Waterfall</a> (3–4 km from Vashisht), <a href="/adventure/dainkund-peak-trek/">Dainkund</a> (2,755 m), <a href="/adventure/kalatop-khajjiar-sanctuary-trek/">Kalatop</a> and <a href="/adventure/bijli-mahadev-trek/">Bijli Mahadev</a> (2,460 m).',
         "/adventure/treks-near-dalhousie/", "Dalhousie walks →", "a beginner winter snow walk in Himachal"),
    card("2026/10/prashar-lake-aerial-view-768x576.webp", "Prashar Lake and its temple seen from the hilltop", "Best overnight",
         "Prashar Lake", "Baggi, Mandi · 2,730 m · day or overnight",
         "About 7.5–8 km from Baggi to the lake and its pagoda temple. Snow from about mid-December; the road beyond Baggi can close after snowfall.",
         "/adventure/prashar-lake-trek/", "Trek guide →", "the Prashar Lake winter trek"),
    card("2026/10/manali-family-snow-fun-kids-768x1024.webp", "Family with kids having fun in the snow near Manali", "Snow + stay",
         "Sethan Valley, Manali", "~2,700 m · Hamta road",
         'Deep snow in January–February and igloo nights from about mid-January to March. Pair it with <a href="/adventure/igloo-stay-manali/">an igloo stay</a>.',
         "/adventure/sethan-valley-manali/", "Trek guide →", "Sethan snow walks in Manali"),
    card("2026/11/dainkund-peak-trek-snowy-conifer-path-768x960.webp", "Snow-covered path between snowy conifer trees on a winter morning", "Ask first",
         "Seraj: Shangarh &amp; Serolsar", "Sainj valley · Jalori Pass",
         '<a href="/adventure/shangarh-meadow-sainj-valley/">Shangarh meadow</a> (~2,080 m) is a gentle snow walk; <a href="/adventure/serolsar-lake-trek/">Serolsar Lake</a> (~3,100 m) only when the Jalori road (NH-305) is open, with a guide and microspikes.',
         None, None, "a winter walk at Shangarh or Serolsar"),
    card("2026/10/trekkers-snowfield-high-pass-768x576.webp", "Small group of trekkers in red jackets walking across a snowfield below rocky peaks", "Permission",
         "Dhauladhar: Triund &amp; Kareri", "McLeodganj · Kangra",
         '<a href="/adventure/triund-trek/">Triund</a> (~2,850 m) and <a href="/adventure/kareri-lake-trek/">Kareri Lake</a> (2,934 m, frozen in winter) need prior SP Kangra permission under the district winter order; any weather warning cancels it.',
         None, None, "a winter Triund or Kareri trek (permission check)"),
    card("2026/11/snowy-mountain-hamlet-deep-snow-blue-sky-768x355.webp", "A few small houses half-buried in deep fresh snow on an open mountain slope", "Book for 2027",
         "Closed till spring", "Churdhar · Shikari Devi · Kamrunag · high passes · Lahaul-Spiti",
         '<a href="/adventure/churdhar-trek/">Churdhar</a>, <a href="/adventure/shikari-devi-trek/">Shikari Devi</a>, <a href="/adventure/kamrunag-trek/">Kamrunag</a>, <a href="/adventure/indrahar-pass-trek/">Indrahar</a> and the high passes reopen from spring — we book them now for April–June.',
         None, None, "a spring 2027 trek (Churdhar, Kamrunag or a high pass)"),
])

def row(s, name, link, h, why):
    lab = {"open": ("o", "Open"), "ask": ("a", "Ask first"), "closed": ("c", "Closed")}[s]
    nm = f'<a href="{link}">{name}</a>' if link else name
    return f'<tr data-s="{s}"><td>{nm}</td><td><span class="st {lab[0]}">{STAT.get(name, lab[1])}</span></td><td>{h}</td><td>{why}</td></tr>'

STAT = {"Treks near Kasol": "Open (lower trails)", "Triund": "Ask first · permission", "Kareri Lake": "Ask first · permission", "Kheerganga": "Not in winter"}
rows = "".join([
    row("open", "Jogini Waterfall", "/adventure/jogini-waterfall-trek/", "Vashisht → falls, 3–4 km", "Open all year; snow and ice Dec–Feb, wear grip shoes"),
    row("open", "Dainkund Peak", "/adventure/dainkund-peak-trek/", "2,755 m", "Dalhousie's surest snow, Dec–Feb; BRO clears the road"),
    row("open", "Kalatop sanctuary walk", "/adventure/kalatop-khajjiar-sanctuary-trek/", "3 km from Lakkar Mandi", "Snow Dec–Feb"),
    row("open", "Treks near Dalhousie", "/adventure/treks-near-dalhousie/", "Easy–moderate", "Snowy Dec–Feb; finish by mid-afternoon"),
    row("open", "Bijli Mahadev", "/adventure/bijli-mahadev-trek/", "2,460 m", "Snow and ice near the top Dec–Feb"),
    row("open", "Prashar Lake", "/adventure/prashar-lake-trek/", "2,730 m", "Beginner snow trek from mid-Dec; road beyond Baggi may close"),
    row("open", "Sethan Valley", "/adventure/sethan-valley-manali/", "~2,700 m", "Snow Jan–Feb; igloos mid-Jan–Mar"),
    row("open", "Shangarh meadow", "/adventure/shangarh-meadow-sainj-valley/", "~2,080 m", "Snow Dec–Feb"),
    row("open", "Treks near Kasol", "/adventure/treks-near-kasol/", "From 1,580 m", "Higher trails snowy; guide + microspikes"),
    row("ask", "Serolsar Lake", "/adventure/serolsar-lake-trek/", "~3,100 m", "Only when the Jalori road (NH-305) is open; guide + microspikes"),
    row("ask", "Patalsu Peak", "/adventure/patalsu-peak-trek/", "High ridge, Solang", "Deep snow — on conditions only"),
    row("ask", "Triund", "/adventure/triund-trek/", "~2,850 m", "Winter needs SP Kangra permission; an IMD alert cancels it"),
    row("ask", "Kareri Lake", "/adventure/kareri-lake-trek/", "2,934 m", "Frozen Dec–Mar; only if that winter's Kangra order allows"),
    row("closed", "Kheerganga", "/adventure/kheerganga-trek/", "—", "We plan it from spring; in winter stay in Kasol instead"),
    row("closed", "Churdhar", "/adventure/churdhar-trek/", "3,647 m", "Sirmaur closes it from about 1 Dec to Baisakhi (April)"),
    row("closed", "Shikari Devi", "/adventure/shikari-devi-trek/", "3,359 m", "Snow shuts it from mid/late Nov to spring Navratri"),
    row("closed", "Kamrunag", "/adventure/kamrunag-trek/", "3,334 m", "Temple shut for about four months in winter"),
    row("closed", "Indrahar Pass", "/adventure/indrahar-pass-trek/", "Above 3,000 m", "Kangra bars trekking above 3,000 m in winter"),
    row("closed", "High passes &amp; lakes", None, "Chandrakhani, Beas Kund, Bhrigu, Hampta, Pin Parvati, Pin Bhaba, Buran Ghati, Yulla Kanda", "Snowbound, avalanche risk — we book them from spring"),
    row("closed", "All Lahaul-Spiti treks", "/adventure/chandratal-lake-trek-and-camps/", "Chandratal and others", "Trekking and mountaineering prohibited since a November 2024 district order; we check each season"),
])

faqs = [
 ("Which treks in Himachal are open in winter?", 'The low and mid-height ones: Prashar Lake, Jogini Waterfall, Dainkund, Kalatop, Bijli Mahadev, Sethan and Shangarh, plus the lower Kasol trails. Snow usually lies from December to February.'),
 ("Is Triund open in winter?", 'Only with prior permission from the SP Kangra under the district winter order. Trekking above 3,000 m (the snowline beyond Triund) is barred, and any weather warning cancels the permission. See the <a href="/adventure/triund-trek/">Triund trek guide</a>.'),
 ("Can I trek in Lahaul-Spiti in winter?", 'No. A district order of 27 November 2024 prohibits all trekking and mountaineering in Lahaul-Spiti until further orders. We check each season whether it still applies.'),
 ("Is Churdhar open in December?", 'No. The Sirmaur administration closes Churdhar from about 1 December until Baisakhi in April. We can book it for spring — see the <a href="/adventure/churdhar-trek/">Churdhar trek guide</a>.'),
 ("Which winter trek is best for beginners?", 'Prashar Lake — about 7.5–8 km from Baggi to 2,730 m — for a day or an overnight, or short walks like Jogini Waterfall and Dainkund for half a day.'),
 ("When is the snow most reliable?", 'January and February. December snow is likely on the 2,400–2,800 m walks from mid-month, but it varies from year to year.'),
 ("Is Kareri Lake frozen in winter?", 'Yes, usually from early December to March, but a winter visit depends on that year\'s Kangra order and prior permission.'),
 ("What gear do I need?", 'Snow boots or gaiters, microspikes for icy stretches, warm layers and gloves. Boots and spikes can be arranged on request — see <a href="/adventure/snow-suit-and-boots-on-rent-manali/">snow suit and boots on rent</a>.'),
 ("How much does a winter trek cost?", f'It depends on the trek, day walk or overnight, guide and gear, hotel nights and cab. <a href="{WA}" {A}>Send your dates on WhatsApp</a> and get today\'s rate within minutes.'),
]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)

html = f"""<!-- {SLUG} — built by Page Builder (night) 17 Nov 2026 from the Research Lead brief (16 Nov) + Visual Studio night media @4ca8be9. Kit v2.0. Statuses copied from each live trek page's season/safety text (read 16 Nov 2026) — keep in sync. -->
{css}
<div class="sza sza-wt">
<section class="sza-hero">
<video autoplay muted loop playsinline preload="metadata" poster="{U}2026/11/winter-treks-in-himachal-hero-poster.webp" aria-label="Light snowfall over a winter status board: open snow walks, treks that need permission first and treks closed till spring, with heights and the December to February snow window"><source src="{M}/hero.webm" type="video/webm"><source src="{M}/hero.mp4" type="video/mp4"></video>
<div class="sza-hero-in">
<span class="sza-kicker">Treks &amp; Camps · Winter 2026–27</span>
<p class="sza-hero-tag">Snow trails that are open — and the ones that aren't</p>
<p class="sza-hero-sub">Beginner snow walks from 2,400 to 2,800 m, overnight Prashar Lake, Sethan's snow valley — planned with your hotel and cab.</p>
<ul class="sza-chips"><li><b>Snow</b> Dec–Feb</li><li><b>Best snow</b> Jan–Feb</li><li><b>Open</b> 8+ snow walks</li><li><b>Kangra</b> 3,000 m rule</li><li><b>Lahaul-Spiti</b> No trekking</li><li><b>Price</b> Get Quote</li></ul>
<div class="sza-btns"><a class="sza-btn gold" href="{WA}" {A}>Get Quote on WhatsApp</a><a class="sza-btn ghost" href="{Q}">Add to my Himachal trip</a></div>
<div class="sza-trust"><span><a href="https://suzutravels.com/certificates/">HP Tourism registered travel agent · Reg. No. DTO-MND-11-243/2022</a></span><span>Hotel + cab in one quote</span><span>Reply within minutes</span></div>
</div>
</section>
<nav class="sza-nav" aria-label="On this page"><div class="sza-nav-in"><a href="#overview">Overview</a><a href="#board">Open or closed</a><a href="#spots">Best picks</a><a href="#experience">How it works</a><a href="#season">Season</a><a href="#safety">Rules</a><a href="#booking">How booking works</a><a href="#faq">FAQ</a><a class="cta" href="{WA}" {A}>Get Quote</a></div></nav>

<section class="sza-sec" id="overview">
<span class="sza-kicker">Quick answer</span>
<h2>Winter treks in Himachal at a glance</h2>
<p class="sza-answer">In winter, Himachal's safe treks are the low and mid-height ones: Prashar Lake, Jogini Waterfall, Dainkund, Kalatop, Bijli Mahadev, Sethan and Shangarh. Snow usually lies December to February. High passes are shut, Lahaul-Spiti has barred trekking since a November 2024 order, Churdhar closes from about 1 December, and Kangra bars trekking above 3,000 m.</p>
<div class="sza-facts"><div class="sza-fact"><div class="k">Snow season</div><div class="v">Dec–Feb on 2,400–2,800 m walks; most reliable Jan–Feb</div></div><div class="sza-fact"><div class="k">Easiest snow walks</div><div class="v">Jogini (3–4 km), Dainkund (2–3 km), Kalatop (3 km)</div></div><div class="sza-fact"><div class="k">Best overnight</div><div class="v">Prashar Lake, ~7.5–8 km from Baggi, 2,730 m</div></div><div class="sza-fact"><div class="k">Closed for winter</div><div class="v">Churdhar, Shikari Devi, Kamrunag, Chandrakhani, Indrahar, Beas Kund, Bhrigu, all Lahaul-Spiti</div></div><div class="sza-fact"><div class="k">Rules</div><div class="v">Kangra: above 3,000 m barred; Triund/Kareri need SP Kangra permission in winter</div></div><div class="sza-fact"><div class="k">Price</div><div class="v">Get Quote</div></div></div>
<figure class="wt-ph"><img src="{U}2026/11/suzu-dalhousie-ka-mausam-g-6-768x432.webp" alt="Snow-covered forest in the Kalatop–Khajjiar wildlife sanctuary near Dalhousie" loading="lazy" width="768" height="432"><figcaption>Kalatop–Khajjiar sanctuary in winter. Photo: Vishrutpanday, <a href="https://creativecommons.org/licenses/by-sa/4.0" target="_blank" rel="noopener">CC BY-SA 4.0</a>, via <a href="https://commons.wikimedia.org/wiki/File:Kalatop-Khajjiar_Wild_Life_Sanctuary.jpg" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>
</section>

<section class="sza-sec alt" id="board">
<span class="sza-kicker">Winter status board</span>
<h2>Which treks are open this winter — and why</h2>
<p class="sza-lead">Every status comes from the season and safety notes on our own trek guides. Orders change each winter, so we re-check the current district order and the road for your dates before we book.</p>
<div class="wt-f" role="group" aria-label="Filter treks by winter status"><input type="radio" name="wtf" id="wtf-all" checked><label for="wtf-all">All</label><input type="radio" name="wtf" id="wtf-open"><label for="wtf-open">Open</label><input type="radio" name="wtf" id="wtf-ask"><label for="wtf-ask">Ask first</label><input type="radio" name="wtf" id="wtf-closed"><label for="wtf-closed">Closed</label></div>
<div class="sza-scroll"><table class="sza-tbl wt-tbl"><thead><tr><th>Trek</th><th>Winter status</th><th>Height / length</th><th>Why</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="sza-media"><video autoplay muted loop playsinline preload="none" poster="{U}2026/12/winter-treks-in-himachal-explainer-poster-v2.webp" width="1600" height="900" aria-label="How high, and is it open in winter: eight trek heights coloured open, permission first or closed; Triund and Kareri Lake are marked under the Kangra winter order, with a December to February snow strip"><source src="{M}/explainer.webm" type="video/webm"><source src="{M}/explainer.mp4" type="video/mp4"></video><div><h3>How high, and is it open?</h3><ul><li><b>Below ~2,800 m</b> → the open snow walks: Jogini, Bijli Mahadev, Kalatop, Prashar, Dainkund, Sethan.</li><li><b>Around 3,000 m</b> → Triund, Kareri, Serolsar: ask first, permission or road.</li><li><b>Above 3,000 m</b> → Indrahar, Churdhar, Shikari Devi, Kamrunag and the passes: closed till spring.</li></ul><p style="margin-top:8px;font-size:14px">Heights are from our individual trek guides.</p></div></div>
</section>

<section class="sza-sec" id="spots">
<span class="sza-kicker">Best picks</span>
<h2>Six ways to do a snow trek this winter</h2>
<p class="sza-lead">From a one-hour snow walk to a night by a frozen lake — each card links to its full guide.</p>
<div class="sza-grid">{cards}</div>
<p class="sza-credit">Dainkund photo: Abhyuday Bhandari, <a href="https://creativecommons.org/licenses/by-sa/4.0" target="_blank" rel="noopener">CC BY-SA 4.0</a>, via <a href="https://commons.wikimedia.org/wiki/File:Dainkund_Peak.jpg" target="_blank" rel="noopener">Wikimedia Commons</a>. Prashar Lake and the Manali family photo are Suzu's own; other photos are illustrative (Pexels), not the named places.</p>
</section>

<section class="sza-sec alt" id="experience">
<span class="sza-kicker">How it works</span>
<h2>How a winter trek with Suzu works</h2>
<ol class="sza-steps"><li><h3>Tell us your dates</h3><p>WhatsApp your dates, group and comfort level.</p></li><li><h3>We pick an open trek</h3><p>We choose a trail that is open that week and check the current district order (Kangra, Kullu, Sirmaur, Lahaul-Spiti).</p></li><li><h3>Snow and road check</h3><p>The evening before we check snow and roads: Baggi road, Jalori NH-305, Dalhousie–Dainkund, the Hamta road.</p></li><li><h3>Hotel, cab, guide</h3><p>Hotel + cab (4×4 where police allow only 4×4) and a local guide arranged with registered local operators; snow boots, gaiters and microspikes on request.</p></li><li><h3>Early start</h3><p>Start early and turn back by early afternoon; any IMD orange or red alert means we reschedule.</p></li><li><h3>Buffer day</h3><p>We keep a spare day for roads shut after snowfall.</p></li></ol>
</section>

<section class="sza-sec" id="season">
<span class="sza-kicker">When to go</span>
<h2>Winter month by month</h2>
<div class="sza-scroll"><table class="sza-tbl"><thead><tr><th>Month</th><th>What happens</th><th>What we plan</th></tr></thead><tbody><tr><td>Nov</td><td>First snow on the high passes; Shikari Devi closes mid/late Nov; Churdhar closes about 1 Dec</td><td>Last clear month for mid-height treks</td></tr><tr><td>Dec</td><td>Snow arrives on 2,400–2,800 m walks (Prashar from mid-Dec); Kangra's winter order is usually issued</td><td>Dainkund, Kalatop, Jogini, Prashar</td></tr><tr><td>Jan – Feb</td><td>Deepest, most reliable snow; roads shut after storms; Sethan igloos</td><td>Sethan, Prashar, Dalhousie walks — with a buffer day</td></tr><tr><td>Mar</td><td>Thaw, slush, avalanche risk on steep slopes</td><td>Low walks; book April reopenings (Churdhar from Baisakhi, Kamrunag)</td></tr></tbody></table></div>
</section>

<div class="sza-band" id="safety"><div class="sza-band-in">
<span class="sza-kicker">Safety &amp; area rules</span>
<h2>Rules we check before every winter trek</h2>
<p class="sza-lead">Suzu Travels is an HP Tourism registered travel agent (Reg. No. DTO-MND-11-243/2022). Before your trek we check:</p>
<ul class="sza-checks"><li><b>Kangra winter order</b>Recent Kangra winter orders bar trekking above 3,000 m and need prior SP Kangra permission for Kareri, Triund and Adi Himani Chamunda; any IMD warning cancels permits. We check the order in force for your dates.</li><li><b>Kangra check posts</b>Trekkers register at Kangra's check posts at 10 trek entry points where required (November 2025 order).</li><li><b>Lahaul-Spiti</b>A November 2024 district order prohibits all trekking and mountaineering until further orders — no winter treks there.</li><li><b>Churdhar (Sirmaur)</b>Closed from about 1 December to Baisakhi; walking it in the closure can bring legal action.</li><li><b>Snow kit</b>Boots or gaiters, microspikes on iced trails, warm layers; a guide is a must on Serolsar and any snow trail with drop-offs.</li><li><b>Daylight</b>Start by 8–9 am and be down two hours before dark.</li></ul>
</div></div>

<section class="sza-sec" id="booking">
<span class="sza-kicker">How booking works</span>
<h2>Get a quote in minutes</h2>
<ol class="sza-steps"><li><h3>Tell us</h3><p>WhatsApp or the quote form — dates, people and pickup city.</p></li><li><h3>We check your date</h3><p>Open trek, district order, snow and road.</p></li><li><h3>You get one quote</h3><p>Guide, hotel and cab together.</p></li><li><h3>Confirm and go</h3><p>We send the plan and stay in touch on WhatsApp.</p></li></ol>
<p class="sza-lead">Your quote depends on the trek and base town (Dalhousie, Manali, Mandi/Baggi, Jibhi, Kasol, McLeodganj), a day walk or an overnight, a local guide and snow gear on request, hotel nights and room type (Christmas–New Year are peak dates), the cab and pickup city with any 4×4 days, and your group size and buffer day.</p>
</section>

<section class="sza-sec alt" id="reel"><div style="display:flex;flex-wrap:wrap;align-items:center;gap:32px"><div style="flex:0 0 auto;width:min(300px,100%);margin:0 auto"><video poster="{U}2026/11/winter-treks-in-himachal-reel-poster.webp" autoplay muted loop playsinline preload="metadata" width="300" height="533" style="display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:18px;background:#0b1f33;box-shadow:0 12px 32px rgba(11,31,51,.25)" aria-label="15-second reel: snow in a deodar forest, a snowy path, a hamlet in deep snow and a family playing in the snow; beginner snow walks such as Prashar Lake, Dainkund, Kalatop, Jogini and Sethan are open with snow usually December to February; high passes, Churdhar and Lahaul-Spiti treks are closed till spring"><source src="{M}/reel-web.webm" type="video/webm"><source src="{M}/reel-web.mp4" type="video/mp4"></video></div><div style="flex:1 1 320px;min-width:0"><span class="sza-kicker">Watch in 15 seconds</span><h2>Which snow treks are open this winter?</h2><p>Tell us your dates: we pick an open trail for that week, check the current district order and road, then book your hotel and cab in one quote.</p><div class="sza-btns"><a class="sza-btn gold" href="{wa('a winter snow trek in Himachal (trek + hotel + cab)', ' reel')}" {A}>Get Quote on WhatsApp</a><a class="sza-btn" href="/adventure/trekking-in-himachal/" style="background:#fff;color:#0b1f33;border:2px solid #0b1f33">All Himachal treks</a></div></div></div></section>

<section class="sza-quote"><div><span class="sza-kicker">Winter treks</span><h2>Get your winter trek quote</h2><p>Tell us your dates and group size. We pick an open trail and reply with today's rate — guide, hotel and cab included.</p></div><div class="sza-btns"><a class="sza-btn gold" href="{WA}" {A}>Get Quote on WhatsApp</a><a class="sza-btn ghost" href="{Q}">Plan full trip</a></div></section>

<section class="sza-sec" id="packages">
<span class="sza-kicker">Make it a trip</span>
<h2>Pair a snow walk with a winter holiday</h2>
<p><b>Dalhousie snow (2–3 nights):</b> Dainkund + Kalatop, with our <a href="/dalhousie/">Dalhousie guide</a>. <b>Manali winter:</b> Jogini + Sethan or an <a href="/adventure/igloo-stay-manali/">igloo night</a> + <a href="/adventure/snow-activities-manali/">snow activities</a>; getting there: <a href="/cabs/delhi-to-manali-taxi/">Delhi to Manali taxi</a>. <b>Mandi–Seraj:</b> Prashar + Shangarh + <a href="/jalori-pass/">Jalori Pass</a>. Shimla side: <a href="/adventure/snow-and-skiing-in-narkanda/">snow and skiing in Narkanda</a> and <a href="/hatu-peak-narkanda/">Hatu Peak</a>.</p>
<p><b>Plan the rest</b>: <a href="/himachal-in-december/">Himachal in December</a>, <a href="/himachal-in-january/">Himachal in January</a>, <a href="/packages/">all packages</a>. All trek regions: <a href="/adventure/trekking-in-himachal/">trekking in Himachal</a> and <a href="/adventure/trekking-in-manali/">trekking in Manali</a>, or <a href="{Q}">ask for a custom plan</a>.</p>
</section>

<section class="sza-sec sza-faq" id="faq">
<span class="sza-kicker">FAQ</span>
<h2>Winter treks in Himachal — questions</h2>
{faq_html}
</section>

<section class="sza-sec alt" id="more">
<span class="sza-kicker">More adventures</span>
<h2>Explore more in Himachal</h2>
<div class="sza-cats"><a class="sza-cat" href="/adventure/trekking-in-himachal/"><span class="ic">🥾</span><span class="n">Trekking in Himachal</span><span class="c">All regions</span></a><a class="sza-cat" href="/adventure/prashar-lake-trek/"><span class="ic">🏞️</span><span class="n">Prashar Lake trek</span><span class="c">Mandi</span></a><a class="sza-cat" href="/adventure/dainkund-peak-trek/"><span class="ic">🏔️</span><span class="n">Dainkund Peak</span><span class="c">Dalhousie</span></a><a class="sza-cat" href="/adventure/igloo-stay-manali/"><span class="ic">❄️</span><span class="n">Igloo stay</span><span class="c">Sethan, Manali</span></a><a class="sza-cat" href="/adventure/camping-in-himachal/"><span class="ic">⛺</span><span class="n">Camping in Himachal</span><span class="c">All regions</span></a><a class="sza-cat" href="/adventure/"><span class="ic">🧭</span><span class="n">All adventures</span><span class="c">Air · Water · Snow · Land</span></a></div>
</section>
</div>
"""
print(html)
