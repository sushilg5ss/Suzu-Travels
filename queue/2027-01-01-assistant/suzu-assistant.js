/*! Suzu Assistant v1.20 — 1 Jan 2027 (v1.19 29 Dec) (v1 13 Oct 2026) — suzutravels.com
 * Floating "Hi, I'm Suzu" trip helper: speak or type a trip -> 3 matching packages -> name + WhatsApp -> lead.
 * Rule-based (no paid AI yet). Speech-to-text = the browser's own service. Leads go to the same WordPress
 * handler as the homepage planner (action suzu_submit_landing_form) with source tag "Suzu Assistant".
 * Owner lane: this file only. index.html carries just the loader <script id="nz-sa-loader">.
 */
(function () {
  'use strict';
  if (window.__suzuSA) return; window.__suzuSA = 1;
  var D = document, W = window, VER = '1.20';
  var WA = '919816746566', PHONE = '+91 70874 88961', TEL = 'tel:' + PHONE.replace(/ /g, '');
  var SR = W.SpeechRecognition || W.webkitSpeechRecognition;

  /* ---------- data from the homepage (optional) ---------- */
  var TRIPS = [];
  try { var nz = D.getElementById('nz-data'); if (nz) TRIPS = (JSON.parse(nz.textContent).trips || []); } catch (e) {}

  /* ---------- language ---------- */
  var lang = 'hi';
  try { var L0 = localStorage.getItem('suzuSaLang'); if (L0 === 'en' || L0 === 'hi') lang = L0; else if (!/^hi|^mr|^pa/i.test(navigator.language || '')) lang = 'en'; } catch (e) {}
  function T(hi, en) { return lang === 'hi' ? hi : en; }

  /* ---------- styles ---------- */
  var css = `
#sz-sa,#sz-sa *{box-sizing:border-box}
#sz-sa{--e:var(--nz-emerald,#1f7a45);--f:var(--nz-forest,#123d26);--g:var(--nz-gold,#c9962b);--m:var(--nz-mint,#e9f5ee);--l:var(--nz-line,#d9e6dd);--ink:#10261a;--mut:#5b6b62;font:15px/1.45 var(--nz-body,'Plus Jakarta Sans',system-ui,sans-serif);color:var(--ink)}
#sz-sa .dv{font-family:var(--nz-deva,'Tiro Devanagari Hindi',serif)}
.sa-launch{position:fixed;left:18px;bottom:calc(78px + env(safe-area-inset-bottom,0px));z-index:99990;display:flex;align-items:center;gap:10px;padding:6px 18px 6px 6px;min-height:60px;border:0;border-radius:999px;background:linear-gradient(135deg,#fff 0%,#f3faf6 100%);color:var(--f);box-shadow:0 12px 30px -10px rgba(16,61,38,.45),0 0 0 1.5px rgba(31,122,69,.18);cursor:pointer;transition:transform .25s ease,opacity .25s ease;font:inherit;text-align:left}
.sa-launch:hover{transform:translateY(-2px)}
.sa-launch:focus-visible,.sa-panel button:focus-visible,.sa-panel a:focus-visible,.sa-panel input:focus-visible{outline:3px solid var(--g);outline-offset:2px}
.sa-av{position:relative;flex:0 0 auto;width:48px;height:48px;border-radius:50%;display:block}
.sa-av svg{width:100%;height:100%;display:block;border-radius:50%}
.sa-dot{position:absolute;right:-1px;bottom:-1px;width:18px;height:18px;border-radius:50%;background:var(--g);border:2px solid #fff;display:grid;place-items:center}
.sa-dot svg{width:10px;height:10px}
.sa-ring{position:absolute;inset:-4px;border-radius:50%;border:2px solid rgba(31,122,69,.45);animation:saPulse 2.4s ease-out infinite}
@keyframes saPulse{0%{opacity:.9;transform:scale(.92)}100%{opacity:0;transform:scale(1.35)}}
.sa-lt{display:grid;line-height:1.15}.sa-lt b{font-size:15px;font-weight:800;letter-spacing:-.01em}.sa-lt small{font-size:12.5px;color:var(--mut);font-weight:600}
.sa-launch.mini{padding-right:6px}.sa-launch.mini .sa-lt{display:none}
.sa-launch.hide{opacity:0;pointer-events:none;transform:translateY(20px)}
.sa-bub{position:fixed;left:18px;bottom:calc(150px + env(safe-area-inset-bottom,0px));z-index:99990;max-width:290px;padding:14px 46px 14px 16px;border-radius:18px 18px 18px 6px;background:#fff;box-shadow:0 18px 40px -14px rgba(16,61,38,.45),0 0 0 1px var(--l);font-size:14.5px;cursor:pointer;opacity:0;transform:translateY(10px) scale(.96);transform-origin:left bottom;transition:opacity .3s ease,transform .3s ease;pointer-events:none}
.sa-bub.on{opacity:1;transform:none;pointer-events:auto}
.sa-bub b{display:block;font-size:15.5px;margin-bottom:2px}
.sa-bub .x{position:absolute;top:0;right:0;width:44px;height:44px;border:0;background:none;color:var(--mut);font-size:20px;cursor:pointer;border-radius:50%}
.sa-panel{position:fixed;left:18px;bottom:calc(78px + env(safe-area-inset-bottom,0px));z-index:2147483000;width:392px;height:min(640px,calc(100vh - 150px));display:flex;flex-direction:column;background:#fbfdfb;border-radius:24px;box-shadow:0 30px 70px -20px rgba(10,40,25,.55),0 0 0 1px var(--l);overflow:hidden;opacity:0;transform:translateY(16px) scale(.98);transform-origin:left bottom;transition:opacity .25s ease,transform .25s ease;pointer-events:none}
.sa-panel.on{opacity:1;transform:none;pointer-events:auto}
.sa-panel[hidden]{display:none}
.sa-hd{display:flex;align-items:center;gap:10px;padding:12px 10px 12px 14px;background:linear-gradient(120deg,var(--f) 0%,var(--e) 100%);color:#fff}
.sa-hd .sa-av{width:42px;height:42px}
.sa-ht{flex:1;min-width:0;line-height:1.2}.sa-ht b{display:block;font-size:16px}.sa-ht small{font-size:12.5px;opacity:.9}
.sa-ht small i{display:inline-block;width:8px;height:8px;border-radius:50%;background:#6ee7a0;margin-right:5px;vertical-align:1px;font-style:normal}
.sa-lg{display:flex;padding:3px;background:rgba(255,255,255,.16);border-radius:999px}
.sa-lg button{min-width:44px;min-height:44px;padding:0 10px;border:0;border-radius:999px;background:transparent;color:#fff;font:700 13px/1 var(--nz-body,system-ui);cursor:pointer}
.sa-lg button[aria-pressed=true]{background:#fff;color:var(--f)}
.sa-x{width:44px;height:44px;border:0;border-radius:50%;background:transparent;color:#fff;font-size:24px;cursor:pointer}
.sa-log{flex:1;overflow-y:auto;padding:16px 14px 8px;display:flex;flex-direction:column;gap:10px;overscroll-behavior:contain;scroll-behavior:smooth}
.sa-log>*{flex-shrink:0}
.sa-m{max-width:88%;padding:10px 13px;border-radius:16px;font-size:14.5px;animation:saIn .25s ease both;word-wrap:break-word}
@keyframes saIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.sa-m.b{align-self:flex-start;background:#fff;border:1px solid var(--l);border-bottom-left-radius:6px}
.sa-m.u{align-self:flex-end;background:var(--e);color:#fff;border-bottom-right-radius:6px}
.sa-m a{color:var(--e);font-weight:700}
.sa-m.u a{color:#fff}
.sa-tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.sa-tags span{padding:2px 10px;border-radius:999px;background:var(--m);color:var(--f);font-weight:700;font-size:12.5px}
.sa-typing{align-self:flex-start;display:flex;gap:4px;padding:12px 14px;background:#fff;border:1px solid var(--l);border-radius:16px}
.sa-typing i{width:7px;height:7px;border-radius:50%;background:#9bb5a6;animation:saDot 1s infinite}
.sa-typing i:nth-child(2){animation-delay:.15s}.sa-typing i:nth-child(3){animation-delay:.3s}
@keyframes saDot{0%,60%,100%{opacity:.35;transform:none}30%{opacity:1;transform:translateY(-3px)}}
.sa-chips{display:flex;flex-wrap:wrap;gap:7px;align-self:flex-start;max-width:100%}
.sa-chips button,.sa-chips a{min-height:44px;padding:0 14px;border:1.5px solid var(--l);border-radius:999px;background:#fff;color:var(--f);font:700 13.5px/1 var(--nz-body,system-ui);cursor:pointer;display:inline-flex;align-items:center;gap:6px;text-decoration:none}
.sa-chips button:hover,.sa-chips a:hover{border-color:var(--e);background:var(--m)}
.sa-chips .p{background:var(--e);border-color:var(--e);color:#fff}
.sa-chips .wa{background:#15803d;border-color:#15803d;color:#fff}
.sa-chips .p:hover{background:var(--f);border-color:var(--f);color:#fff}
.sa-chips .wa:hover{background:#116530;border-color:#116530;color:#fff}
.sa-cards{display:flex;gap:10px;overflow-x:auto;padding:2px 2px 6px;align-self:stretch;scroll-snap-type:x mandatory}
.sa-card{flex:0 0 230px;scroll-snap-align:start;background:#fff;border:1px solid var(--l);border-radius:16px;overflow:hidden;display:flex;flex-direction:column}
.sa-card img{width:100%;height:110px;object-fit:cover;display:block;background:var(--m)}
.sa-card .cb{padding:10px 12px 12px;display:flex;flex-direction:column;gap:4px;flex:1}
.sa-card b{font-size:14px;line-height:1.25}
.sa-card .mt{font-size:12.5px;color:var(--mut)}
.sa-card .pr{font-weight:800;color:var(--f);font-size:14px}.sa-card .pr small{font-weight:600;color:var(--mut)}
.sa-card .ab{margin-top:auto;display:flex;gap:6px;padding-top:6px}
.sa-card .ab button{flex:1;min-height:44px;border-radius:12px;border:1.5px solid var(--e);background:#fff;color:var(--e);font:700 13px/1 var(--nz-body,system-ui);cursor:pointer}
.sa-card .ab button.p{background:var(--e);color:#fff}
.sa-form{align-self:stretch;background:#fff;border:1px solid var(--l);border-radius:16px;padding:12px;display:grid;gap:8px}
.sa-form label{font-size:12.5px;font-weight:700;color:var(--mut)}
.sa-form input{width:100%;min-height:46px;padding:0 12px;border:1.5px solid var(--l);border-radius:12px;font:inherit;background:#fbfdfb}
.sa-form input:focus{border-color:var(--e);outline:none}
.sa-form .er{color:#b42318;font-size:13px}
.sa-form button{min-height:48px;border:0;border-radius:12px;background:var(--e);color:#fff;font:800 15px/1 var(--nz-body,system-ui);cursor:pointer}
.sa-form small{color:var(--mut);font-size:12px}
.sa-in{display:flex;align-items:center;gap:8px;padding:10px 10px 12px;border-top:1px solid var(--l);background:#fff}
.sa-in input{flex:1;min-width:0;min-height:48px;padding:0 14px;border:1.5px solid var(--l);border-radius:999px;font:inherit;background:#fbfdfb}
.sa-in input:focus{border-color:var(--e);outline:none}
.sa-mic,.sa-send{flex:0 0 auto;width:48px;height:48px;border:0;border-radius:50%;display:grid;place-items:center;cursor:pointer;position:relative}
.sa-mic{background:var(--m);color:var(--f)}
.sa-mic[aria-pressed=true]{background:#d9475b;color:#fff}
.sa-mic[aria-pressed=true]::after{content:"";position:absolute;inset:-5px;border-radius:50%;border:2px solid #d9475b;animation:saPulse 1.2s ease-out infinite}
.sa-send{background:var(--e);color:#fff}
.sa-mic svg,.sa-send svg{width:22px;height:22px}
.sa-ft{padding:0 14px 10px;background:#fff;font-size:11px;color:var(--mut);text-align:center}
.nz-open .sa-launch,.nz-open .sa-bub{display:none!important}
@media (max-width:768px){
 .sa-launch{left:12px;bottom:calc(86px + env(safe-area-inset-bottom,0px));padding-right:16px;min-height:56px}
 .sa-av{width:44px;height:44px}
 .sa-lt b{font-size:14px}.sa-lt small{font-size:12px}
 .sa-bub{left:12px;bottom:calc(152px + env(safe-area-inset-bottom,0px));max-width:calc(100vw - 110px)}
 .sa-panel{left:0;right:0;bottom:0;width:auto;height:min(88vh,calc(100dvh - 40px));border-radius:22px 22px 0 0}
 .sa-in{padding-bottom:calc(12px + env(safe-area-inset-bottom,0px))}
 /* site sets html{zoom:.9} on phones: 49 css px = 44 px on screen */
 #sz-sa .sa-chips button,#sz-sa .sa-chips a,#sz-sa .sa-card .ab button,#sz-sa .sa-lg button,#sz-sa .sa-form button,#sz-sa .sa-in input,#sz-sa .sa-form input{min-height:49px}
 #sz-sa .sa-lg button{min-width:49px}
 #sz-sa .sa-x,#sz-sa .sa-mic,#sz-sa .sa-send,#sz-sa .sa-bub .x{width:49px;height:49px}
}
@media (prefers-reduced-motion:reduce){.sa-ring,.sa-mic[aria-pressed=true]::after{animation:none;display:none}.sa-m{animation:none}.sa-launch,.sa-panel,.sa-bub{transition:none}}
`;

  var AV = '<svg viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="saG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a9d63"/><stop offset="1" stop-color="#0f5a3a"/></linearGradient></defs><rect width="64" height="64" fill="url(#saG)"/><circle cx="45" cy="19" r="7" fill="#f3c969"/><path d="M-2 52 L20 26 L30 37 L40 24 L66 52 Z" fill="#cfe9dc"/><path d="M20 26 L14 33 L18 32 L21 35 L24 30 Z M40 24 L35 30 L39 29 L42 32 L45 29 Z" fill="#fff"/><path d="M-2 56 Q16 46 32 52 T66 50 V66 H-2Z" fill="#165c3a"/><circle cx="25" cy="46" r="1.6" fill="#10261a"/><circle cx="35" cy="46" r="1.6" fill="#10261a"/><path d="M26.5 50 Q30 53 33.5 50" stroke="#10261a" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>';
  var ICO = {
    mic: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
    send: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>',
    spark: '<svg viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2l2.2 6.3L20 10l-5.8 1.7L12 18l-2.2-6.3L4 10l5.8-1.7z"/></svg>'
  };

  /* ---------- helpers ---------- */
  function el(tag, cls, html) { var e = D.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(x) { return String(x == null ? '' : x).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function inr(n) { return '₹' + Number(n).toLocaleString('en-IN'); }
  function srcTag() { try { return localStorage.getItem('szl_src') || 'DR'; } catch (e) { return 'DR'; } }
  function ev(name, p) { try { if (typeof gtag === 'function') gtag('event', name, p || {}); } catch (e) {} }

  /* ---------- understanding (Hindi + English + Hinglish) ---------- */
  var MON = [['january', 'jan', 'जनवरी'], ['february', 'feb', 'फरवरी', 'फ़रवरी'], ['march', 'mar', 'मार्च'], ['april', 'apr', 'अप्रैल', 'अप्रेल'], ['may', 'मई'], ['june', 'jun', 'जून'], ['july', 'jul', 'जुलाई'], ['august', 'aug', 'अगस्त'], ['september', 'sept', 'sep', 'सितंबर', 'सितम्बर'], ['october', 'oct', 'अक्टूबर', 'अक्तूबर'], ['november', 'nov', 'नवंबर', 'नवम्बर'], ['december', 'dec', 'दिसंबर', 'दिसम्बर']];
  var MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var MNH = ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'];
  var NUM = { 'एक': 1, 'दो': 2, 'तीन': 3, 'चार': 4, 'पांच': 5, 'पाँच': 5, 'छह': 6, 'छः': 6, 'छे': 6, 'सात': 7, 'आठ': 8, 'नौ': 9, 'दस': 10, 'बारह': 12, 'पंद्रह': 15, 'बीस': 20, 'पच्चीस': 25, 'तीस': 30, 'चालीस': 40, 'पचास': 50,
    'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'twelve': 12, 'fifteen': 15, 'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50,
    'teen': 3, 'char': 4, 'paanch': 5, 'panch': 5, 'chhe': 6, 'saat': 7, 'aath': 8, 'das': 10, 'bees': 20, 'pachees': 25, 'tees': 30, 'chalis': 40 };
  var WHO = [['women', /women|\bladies\b|girls|महिला|लड़कियों|female|\blady\b|akeli\b|अकेली/], ['couple', /honeymoon|हनीमून|couple|कपल|wife|पत्नी|husband|पति|romantic|रोमांटिक/],
    ['family', /family|फैमिली|परिवार|parivar|bachch|बच्च|\bkids?\b|child|\bbab(?:y|ies)\b|infant|toddler|\bbach(?:a|e|i|on)\b|parents|माता|मम्मी|पापा|senior citizens?|\bseniors?\b|elderly|buzu?rg|बुज़ुर्ग|बुजुर्ग|grand ?parents|दादा[- ]दादी/],
    ['pilgrimage', /pilgrim|तीर्थ|mandir|मंदिर|temple|darshan|दर्शन|devi|देवी|dham|धाम|yatra|यात्रा|शक्तिपीठ|shakti|jyotirling|ज्योतिर्लिंग|balak ?nath|बालक ?नाथ|baglamukhi|बगलामुखी|baijnath|बैजनाथ|brajeshwari|bajreshwari|manimahesh|मणिमहेश|shrikhand|श्रीखंड|kainchi|कैंची|neem ?karoli|hemkund|हेमकुंड|gangotri|गंगोत्री|yamunotri|यमुनोत्री|kumbh(?!al)|कुंभ(?!ल)|कुम्भ(?!ल)/],
    ['snow', /snow|बर्फ|\bbarf|snowfall|बर्फबारी|\bice\b/],
    ['friends', /friend|दोस्त|dost|adventure|एडवेंचर|trek|ट्रेक|rafting|राफ्टिंग|paragliding|पैराग्लाइडिंग|bike|बाइक|camping|कैंपिंग/],
    ['beach', /beach|बीच|समुद्र|\bsea\b|heritage|हेरिटेज|\bforts?\b|किला/]];
  var THEME = { women: ['women'], couple: ['couple', 'honeymoon'], family: ['family'], pilgrimage: ['pilgrimage'], snow: ['snow'], friends: ['adventure', 'biking', 'offbeat'], beach: ['beach', 'heritage'] };
  var WHOL = { women: ['महिला / ladies ट्रिप', 'Women / ladies trip'], couple: ['कपल / हनीमून', 'Couple / honeymoon'], family: ['फैमिली', 'Family'], pilgrimage: ['तीर्थ यात्रा', 'Pilgrimage'], snow: ['बर्फ़ / स्नो', 'Snow'], friends: ['दोस्त / एडवेंचर', 'Friends / adventure'], beach: ['बीच / हेरिटेज', 'Beach & heritage'] };
  /* places -> region (+ word to match in trip title/route) */
  var PLACES = [
    [/himachal|हिमाचल/, 'himachal', ''], [/balak ?nath|बालक ?नाथ|deotsidh|baglamukhi|बगलामुखी|baijnath|बैजनाथ|kangra (?:devi|mata)|brajeshwari|bajreshwari|ब्रजेश्वरी|manimahesh|मणिमहेश|shrikhand|srikhand|श्रीखंड/, 'himachal', ''], [/manali|मनाली|solang|सोलंग|rohtang|रोहतांग|\batal\b|sissu|hampta|हम्पटा|beas ?kund|bhrigu|jogini|sethan|lahaul|लाहौल|keylong|केलांग|jispa|जिस्पा|koksar|कोकसर|darcha|baralacha|बारालाचा|suraj ?tal|सूरज ताल|naggar|नग्गर|hidimba|hadimba|हिडिंबा|हिडिम्बा|vash?isht|वशिष्ठ|zorbing|van ?vihar/, 'himachal', 'manali'], [/shimla|शिमला|kufri|कुफरी|kasauli|कसौली|\bchail\b|narkanda|नारकंडा|naldehra|mashobra|नालदेहरा|मशोबरा|solan|सोलन|barog|dagshai|haripur ?dhar|हरिपुरधार|churdhar|चूड़धार|renuka|रेणुका|\bnahan\b|नाहन|sirmaur|सिरमौर|tatt?apani|तत्तापानी|chadwick|sadhu ?pul|jakhu|जाखू/, 'himachal', 'shimla'],
    [/dharamshala|धर्मशाला|mcleod|मैक्लोड|triund|त्रियुंड|bhagsu|भागसू|dharamkot|kareri|करेरी|\bbir\b|बीर|palampur|पालमपुर/, 'himachal', 'dharamshala'], [/dalhousie|डलहौजी|डलहौज़ी|khajjiar|खज्जियार|dainkund|chamera|chamba|चंबा|bharmour|भरमौर|kala ?top|panch ?pula|sach ?pass|pangi|पांगी|killar/, 'himachal', 'dalhousie'], [/spiti|स्पीति|kaza|काज़ा|chandratal/, 'himachal', 'spiti'],
    [/kinnaur|किन्नौर|yulla|युल्ला|kinn?er ?kailash|किन्नर ?कैलाश|sangla|सांगला|chitkul|छितकुल|\bkalpa\b|कल्पा/, 'himachal', 'kinnaur'], [/kasol|कसोल|kheer ?ganga|खीरगंगा|parvati|पार्वती|manikaran|मणिकरण|\btosh\b|malana|मलाणा/, 'himachal', 'manali', 'manikaran'], [/kullu|कुल्लू|jibhi|जीभी|जिभी|tirthan|तीर्थन|jalori|जलोड़ी|\bshoja\b|शोजा/, 'himachal', 'manali', 'kullu'], [/amritsar|अमृतसर/, 'himachal', 'amritsar'],
    [/gulmarg|गुलमर्ग/, 'kashmir', 'gulmarg'], [/pahalgam|पहलगाम|betaab|aru valley/, 'kashmir', 'pahalgam'], [/sonmarg|sonamarg|सोनमर्ग|सोनमार्ग/, 'kashmir', 'sonamarg'],
    [/kashmir|कश्मीर|srinagar|श्रीनगर|gulmarg|गुलमर्ग|pahalgam|पहलगाम|sonmarg|doodhpathri|yusmarg|gurez/, 'kashmir', ''], [/vaishno|वैष्णो/, 'kashmir', 'vaishno'], [/amarnath|अमरनाथ/, 'kashmir', 'amarnath'],
    [/ladakh|लद्दाख|\bleh\b|लेह|pangong|पैंगोंग|nubra|zanskar|turtuk|tso moriri|khardung/, 'ladakh', ''],
    [/prayag|प्रयाग|allahabad/, 'spiritual', 'prayagraj'], [/char ?dham|चारधाम|चार धाम|do ?dham|gangotri|गंगोत्री|yamunotri|यमुनोत्री/, 'uttarakhand', 'dham'], [/kedarnath|केदारनाथ/, 'uttarakhand', 'kedarnath'], [/badrinath|बद्रीनाथ/, 'uttarakhand', 'badrinath'],
    [/nainital|नैनीताल|bhimtal|kainchi|kenchi|कैंची|neem ?karoli|नीम ?करोली/, 'uttarakhand', 'nainital'], [/mussoorie|मसूरी|landour|लंढौर|लैंडोर|lal tibba/, 'uttarakhand', 'mussoorie'], [/rishikesh|ऋषिकेश/, 'uttarakhand', 'rishikesh'], [/corbett|कॉर्बेट/, 'uttarakhand', 'corbett'],
    [/uttarakhand|उत्तराखंड|nainital|नैनीताल|mussoorie|मसूरी|rishikesh|ऋषिकेश|haridwar|हरिद्वार|corbett|कॉर्बेट|bhimtal|\bauli\b|औली|chopta|चोपता|tungnath|kedarkantha|केदारकांठा|valley of flowers|har ki dun|dehradun|देहरादून|lansdowne|almora|ranikhet|kausani|munsiyari|panch ?kedar|पंच ?केदार|mansa ?devi|मनसा ?देवी|kumbh(?!al)|कुंभ(?!ल)|कुम्भ(?!ल)/, 'uttarakhand', ''],
    [/udaipur|उदयपुर/, 'rajasthan', 'udaipur'], [/jaisalmer|जैसलमेर/, 'rajasthan', 'jaisalmer'], [/jaipur|जयपुर/, 'rajasthan', 'jaipur'],
    [/rajasthan|राजस्थान|jaipur|जयपुर|udaipur|उदयपुर|jodhpur|जोधपुर|jaisalmer|जैसलमेर|mount abu|माउंट आबू|bikaner|chittorgarh|ranthambore|kumbhalgarh/, 'rajasthan', ''], [/pushkar|पुष्कर|ajmer|अजमेर/, 'rajasthan', 'pushkar'],
    [/\bgoa\b|गोवा/, 'goa', ''], [/kerala|केरल|munnar|मुन्नार|alleppey|अलेप्पी|guruvayoor|kochi|cochin|कोच्चि|thekkady|wayanad|kovalam|varkala/, 'kerala', ''],
    [/varanasi|वाराणसी|kashi|काशी|banaras|बनारस|ayodhya|अयोध्या/, 'spiritual', 'varanasi']];
  var RNAME = { himachal: ['हिमाचल', 'Himachal'], kashmir: ['कश्मीर', 'Kashmir'], ladakh: ['लद्दाख', 'Ladakh'], uttarakhand: ['उत्तराखंड', 'Uttarakhand'], rajasthan: ['राजस्थान', 'Rajasthan'], goa: ['गोवा', 'Goa'], kerala: ['केरल', 'Kerala'], spiritual: ['तीर्थ (वाराणसी)', 'Spiritual India'] };

  function norm(t) { return (' ' + String(t || '').toLowerCase().replace(/[,.?!।]/g, ' ').replace(/[०-९]/g, function (d) { return '०१२३४५६७८९'.indexOf(d); }).replace(/\s+/g, ' ') + ' ').replace(/(\S+ )?travell?er(s)?(?= )/g, function (m, a, pl) { a = a || ''; return !/^(?:tempo|force|\S*seater|टेम्पो) $/.test(a) && (pl || /^(?:solo|female|women|woman|lady|senior|single|indian|foreign|\d+) $/.test(a)) ? a + 'persons' : m; }); }
  function numIn(str) { var m = str.match(/(\d+(?:\.\d+)?)/); if (m) return parseFloat(m[1]); var best = 0; Object.keys(NUM).forEach(function (w) { if (str.indexOf(' ' + w + ' ') > -1 && w.length > (best ? best.l : 0)) best = { l: w.length, v: NUM[w] }; }); return best ? best.v : 0; }
  /* a phone number typed in the chat: Indian mobile, or +country code. Returns { ph, rest } */
  function phoneIn(raw) {
    var x = String(raw || '').replace(/[०-९]/g, function (d) { return '०१२३४५६७८९'.indexOf(d); }), m = /()(\+(?!91)[1-9][\d\s()-]{7,18}\d)/.exec(x), p = '';
    if (m) { p = '+' + m[2].replace(/\D/g, ''); if (p.length < 9 || p.length > 16) p = ''; }
    /* real phone groupings only, so dates and "70000 80000" budgets are not read as numbers */
    else if ((m = /(^|[^\d+])((?:\+?91[\s-]*|0[\s-]?)?([6-9](?:\d{9}|\d{4}[\s-]\d{5}|\d\d[\s-]\d{3}[\s-]?\d{4}|\d{3}[\s-]\d{3}[\s-]?\d{3}|\d(?:[\s-]\d\d){4})))(?!\d)/.exec(x)) && !/0{3}[\s-]\d\d0{3}$/.test(m[3])) p = m[3].replace(/\D/g, '');
    return p ? { ph: p, rest: (x.slice(0, m.index) + m[1] + ' ' + x.slice(m.index + m[0].length)).trim() } : null;
  }
  function parse(raw) {
    var pn = phoneIn(raw); if (pn) raw = pn.rest;
    var t = norm(raw).replace(/ (may i|may be|maybe|i may|you may|we may|it may) /g, ' '), r = {};
    var nowM = new Date().getMonth() + 1;
    if (/next month|अगले महीने|agle mahine/.test(t)) r.month = nowM % 12 + 1;
    else if (/this month|इस महीने|is mahine/.test(t)) r.month = nowM;
    else MON.forEach(function (ws, i) { ws.forEach(function (w) { if (t.indexOf(' ' + w + ' ') > -1 || t.indexOf(' ' + w + 'में') > -1) r.month = i + 1; }); });
    if (/diwali|दिवाली|दीवाली/.test(t) && !r.month) r.month = 11;
    if (XNY.test(t) && !r.month) r.month = 12;
    if (/republic day|गणतंत्र/.test(t) && !r.month) r.month = 1;
    if (/valentine|वैलेंटाइन/.test(t)) { if (!r.month) r.month = 2; r.who = 'couple'; }
    if (/\bholi\b|होली /.test(t) && !r.month) r.month = 3;
    if (!r.month) { if (/winter|सर्दी|सर्दियों|sardi|sardiyon/.test(t)) r.season = 'winter'; else if (/summer|गर्मी|गर्मियों|garmi|garmiyon/.test(t)) r.season = 'summer'; else if (/monsoon|मानसून|barsaat|barsat|बरसात/.test(t)) r.season = 'monsoon'; }
    var b = 0, m;
    if ((m = t.match(/(?:₹|rs\.? |rupees? )?\s?(\d[\d ]*\d|\d)\s?(?:k\b|हज़ार|हजार|hazar|hazaar|thousand)/))) b = parseFloat(m[1].replace(/ /g, '')) * 1000;
    else if ((m = t.match(/(\d[\d,]{3,})\s?(?:₹|rs|rupees?|रुपये|रुपए)?/))) b = parseFloat(m[1].replace(/,/g, ''));
    else if ((m = t.match(/(\S+(?: \S+)?) (?:हज़ार|हजार|hazar|thousand)/))) { var n = numIn(' ' + m[1] + ' '); if (n) b = n * 1000; }
    if (/लाख|lakh/.test(t)) { var lm = t.match(/(\d+(?:\.\d+)?)\s?(?:लाख|lakh)/); b = (lm ? parseFloat(lm[1]) : 1) * 100000; }
    if (b >= 3000 && b <= 5000000) r.bud = b;
    var d = 0, dm = t.match(/(\d+)\s?(?:-|to|से)?\s?(?:\d+\s?)?(day|days|din|दिन|night|nights|raat|रात|रातें)/);
    if (dm) { d = parseInt(dm[1], 10); if (/night|raat|रात/.test(dm[2])) d += 1; }
    else { var wm = t.match(/(\S+) (?:day|days|din|दिन|night|nights|रात)/); if (wm) { d = numIn(' ' + wm[1] + ' '); if (d && /night|रात/.test(t)) d += 1; } }
    if (!d && /weekend|वीकेंड/.test(t)) d = 3;
    if (!d && /(?:one|एक|ek|1) (?:week|हफ्ते|हफ़्ते|हफ्ता|hafte)|a week/.test(t)) d = 7;
    if (!d && /(?:two|दो|2) (?:weeks|हफ्ते|हफ़्ते)/.test(t)) d = 14;
    if (d && d < 40) r.days = d;
    for (var i = 0; i < WHO.length && !r.who; i++) if (WHO[i][1].test(t)) { r.who = WHO[i][0]; break; }
    if (r.who === 'couple' && /\bkids?\b|child|\bbab(?:y|ies)\b|infant|toddler|bachch|\bbach(?:a|e|i|on)\b|बच्च/.test(t)) r.who = 'family'; /* a couple with a child plans a family trip */
    for (var j = 0; j < PLACES.length; j++) if (PLACES[j][0].test(t)) { r.region = PLACES[j][1]; if (PLACES[j][2]) r.place = PLACES[j][2]; if (PLACES[j][3]) r.near = PLACES[j][3]; break; }
    if (r.who === 'beach' && /^(?:himachal|kashmir|ladakh|uttarakhand)$/.test(r.region || '') && !/beach|बीच|heritage|हेरिटेज/.test(t)) delete r.who; /* v1.19: Kamru Fort etc. */
    if (/senior|elderly|buzu?rg|बुज़ुर्ग|बुजुर्ग|grand ?parents|दादा[- ]दादी/.test(t)) r.senior = 1;
    var dt = /(?:^|\s)(\d{1,2})(?:st|nd|rd|th)? ?(?:of )?(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*(?=\s)/.exec(t) || /(?:^|\s)(\d{1,2}) ?(जनवरी|फरवरी|फ़रवरी|मार्च|अप्रैल|मई|जून|जुलाई|अगस्त|सितंबर|अक्टूबर|अक्तूबर|नवंबर|दिसंबर)/.exec(t);
    /* "kal nikalna hai manali": a real date for the lead */
    var rl = /(?:^| )(aaj|today|आज|kal|tomorrow|कल|parso|परसों) /.exec(t);
    if (rl && !dt && r.region && /nikal|\bjana\b|\bjaana\b|\bja rah|leav|going|travel|\bgo\b|निकल|जाना|जा रह/.test(t)) { var rd = new Date(); rd.setDate(rd.getDate() + (/aaj|today|आज/.test(rl[1]) ? 0 : /parso|परसों/.test(rl[1]) ? 2 : 1)); r.date = rd.getDate(); r.month = rd.getMonth() + 1; }
    if (dt && +dt[1] > 0 && +dt[1] < 32 && r.month) r.date = +dt[1];
    var pm = t.match(/(\d+)\s?(?:log|लोग|people|persons|adults|pax|members|सदस्य)/); if (!pm) pm = t.match(/group of (\d+)/) || t.match(/(\d+) (?:\S+ )?(?:students?|friends|dost|दोस्त|couples?|स्टूडेंट)/); if (pm) r.pax = parseInt(pm[1], 10) * (/couple/.test(pm[0]) && pm[1] > 1 ? 2 : 1);
    else if ((pm = t.match(/(\S+) (?:log|लोग|people|persons)/)) && (NUM[pm[1]] || pm[1] === 'do')) r.pax = NUM[pm[1]] || 2;
    var km = t.match(/(\d+)\s?(?:kids?|child(?:ren)?|bach?che|bachch[ae]|बच्चे|बच्चों|बच्चा)/);
    if (km) { r.kids = parseInt(km[1], 10); if (r.pax) r.pax += r.kids; } else if (r.pax) r.kids = 0;
    return r;
  }
  var CONTACT = /address|एड्रेस|\boffice\b|ऑफिस|दफ़्तर|दफ्तर|located|where are you based|kahan (?:par )?(?:ho|hai aapka|hai office)|whatsapp (?:number|no\b)|व्हाट्सएप नंबर|व्हाट्सऐप नंबर|(?:phone|mobile|contact) (?:number|no\b)|number (?:do|dijiye|dena|batao|bataiye|chahiye|send)|नंबर (?:दो|दीजिए|दें|बताओ|बताइए|चाहिए)|\bemail\b|ईमेल/;
  var OTHER = /(?:hotel|होटल) (?:only|booking|book|chahiye)|only hotel|sirf hotel|सिर्फ़? होटल|flight|फ्लाइट|फ़्लाइट|air ?ticket|plane ticket|train ticket|ट्रेन टिकट|bus ticket|बस टिकट|\bvisa\b|वीज़ा|वीजा|passport|पासपोर्ट/;
  var GROUP = /\bgroup\b|ग्रुप|student|स्टूडेंट|college|कॉलेज|\bschool\b|स्कूल|corporate|कॉर्पोरेट|office (?:trip|tour|outing|team)|team outing|offsite|off-site/;
  var CHEAP = /sasta|saste|सस्ता|सस्ते|सस्ती|\bcheap|lowest|low budget|kam budget|कम बजट|affordable|economical|budget (?:trip|package|tour)|बजट (?:ट्रिप|पैकेज)|kam (?:paise|kharch)|कम खर्च/;
  function intent(raw) {
    var t = norm(raw);
    if (/\b(hi|hello|hey|namaste|namaskar)\b|नमस्ते|नमस्कार|हेलो|हाय/.test(t) && t.length < 22) return 'hello';
    if (CONTACT.test(t)) return 'contact';
    if (/human|real person|live agent|talk to (?:an? )?(?:agent|person)|insaan|इंसान|call me|call back|callback|कॉल|फ़ोन|फोन|phone|\bbaat\b|बात|\btalk|contact|संपर्क|your number|mobile number/.test(t)) return 'human';
    if (/payment|pay |advance|एडवांस|token|refund|रिफंड|cancel|कैंसल|रद्द|razorpay|upi|भुगतान|booking process|बुकिंग कैसे/.test(t)) return 'pay';
    if (/registered|registration|रजिस्टर्ड|trust|भरोसा|genuine|real company|fraud|certificate|license|लाइसेंस/.test(t)) return 'trust';
    if (/(?:taxi|cab|टैक्सी|कैब) ?(?:package|पैकेज)/.test(t)) return 'cab';
    if (/pickup|pick up|पिकअप/.test(t) && /kahan|kaha |where|कहाँ|कहां|kaun|which|included|free/.test(t) && !/cab|taxi|टैक्सी|कैब|airport/.test(t)) return '';
    if (/\bcabs?\b|taxi|टैक्सी|कैब|गाड़ी|gaadi|car rent|car hire|innova|इनोवा|ertiga|अर्टिगा|fortuner|फॉर्च्यूनर|फॉर्चूनर|urbania|अर्बनिया|tempo|टेम्पो|traveller|ट्रैवलर|\d+ ?seater|one ?way|\bdrop\b|pickup|pick up|airport transfer/.test(t) && !/package|पैकेज|\btour\b|honeymoon|हनीमून|\d+ ?(?:days?|din|दिन|nights?)/.test(t)) return 'cab';
    if (/price|cost|\brate\b|kitne(?! din)|kitna|कितने(?! दिन)|कितना|\bdaam\b|दाम|kharcha|खर्च|budget kya|कीमत|keemat/.test(t)) return 'price';
    if (/weather|मौसम|mausam|temperature|तापमान|road status|road open|रास्ता खुला/.test(t)) return 'weather';
    if (/snow ?fall|बर्फबारी|snow kab|बर्फ कब|snow radar|is there snow|snow abhi/.test(t)) return 'snownow';
    if (/thank|धन्यवाद|शुक्रिया|shukriya|ok bye|bye/.test(t)) return 'thanks';
    return '';
  }

  /* ---------- cab routes: live /cabs/ pages (page-sitemap1/2/3.xml; 103 pages, the 7 newest verified 200 on 1 Jan 2027) ---------- */
  var CITY = [['delhi', /delhi|दिल्ली|dilli/], ['chandigarh', /chandigarh|चंडीगढ़|चण्डीगढ़|चंडीगढ/], ['shimla', /shimla|शिमला/], ['manali', /manali|मनाली/], ['amritsar', /amritsar|अमृतसर/], ['jammu', /jammu|जम्मू/], ['srinagar', /srinagar|श्रीनगर/], ['pathankot', /pathankot|पठानकोट/], ['dharamshala', /dharamshala|dharamsala|धर्मशाला/], ['nainital', /nainital|नैनीताल/], ['dehradun', /dehradun|देहरादून|jolly ?grant|जॉली ग्रांट/], ['mussoorie', /mussoorie|मसूरी/], ['rishikesh', /rishikesh|ऋषिकेश/], ['haridwar', /haridwar|हरिद्वार/], ['kalka', /kalka|कालका/], ['ambala', /ambala|अंबाला|अम्बाला/], ['agra', /\bagra\b|आगरा/], ['haldwani', /haldwani|हल्द्वानी/], ['kasol', /kasol|कसोल/], ['gulmarg', /gulmarg|गुलमर्ग/], ['pahalgam', /pahalgam|पहलगाम/], ['leh', /\bleh\b|लेह|ladakh|लद्दाख/], ['sonmarg', /sonamarg|sonmarg|सोनमर्ग/], ['katra', /katra|कटरा|vaishno|वैष्णो/], ['dalhousie', /dalhousie|डलहौजी|डलहौज़ी|khajjiar|खज्जियार/], ['jaipur', /jaipur|जयपुर/], ['vrindavan', /vrindavan|vrindaban|वृंदावन|वृन्दावन|mathura|मथुरा/], ['kathgodam', /kathgodam|काठगोदाम/], ['kasauli', /kasauli|कसौली/], ['corbett', /corbett|कॉर्बेट|कार्बेट|ramnagar|रामनगर/], ['chardham', /char ?dham|चार ?धाम|चारधाम|kedarnath|केदारनाथ|badrinath|बद्रीनाथ|do ?dham/]];
  var CNAME = { kashmir: ['कश्मीर', 'Kashmir'], uttarakhand: ['उत्तराखंड', 'Uttarakhand'], delhi: ['दिल्ली', 'Delhi'], chandigarh: ['चंडीगढ़', 'Chandigarh'], shimla: ['शिमला', 'Shimla'], manali: ['मनाली', 'Manali'], gulmarg: ['गुलमर्ग', 'Gulmarg'], pahalgam: ['पहलगाम', 'Pahalgam'], sonmarg: ['सोनमर्ग', 'Sonmarg'], amritsar: ['अमृतसर', 'Amritsar'], jammu: ['जम्मू', 'Jammu'], srinagar: ['श्रीनगर', 'Srinagar'], pathankot: ['पठानकोट', 'Pathankot'], dharamshala: ['धर्मशाला', 'Dharamshala'], nainital: ['नैनीताल', 'Nainital'], dehradun: ['देहरादून', 'Dehradun'], mussoorie: ['मसूरी', 'Mussoorie'], rishikesh: ['ऋषिकेश', 'Rishikesh'], haridwar: ['हरिद्वार', 'Haridwar'], kalka: ['कालका', 'Kalka'], ambala: ['अंबाला', 'Ambala'], agra: ['आगरा', 'Agra'], haldwani: ['हल्द्वानी', 'Haldwani'], kasol: ['कसोल', 'Kasol'], leh: ['लेह', 'Leh'], katra: ['कटरा (वैष्णो देवी)', 'Katra (Vaishno Devi)'], dalhousie: ['डलहौजी', 'Dalhousie'], jaipur: ['जयपुर', 'Jaipur'], vrindavan: ['वृंदावन / मथुरा', 'Vrindavan / Mathura'], kathgodam: ['काठगोदाम', 'Kathgodam'], kasauli: ['कसौली', 'Kasauli'], corbett: ['जिम कॉर्बेट', 'Jim Corbett'], kedarnath: ['केदारनाथ', 'Kedarnath'], badrinath: ['बद्रीनाथ', 'Badrinath'], chardham: ['चार धाम यात्रा', 'Char Dham Yatra'] };
  var CABR = ' amritsar-chandigarh katra-srinagar leh-manali mussoorie-dehradun rishikesh-mussoorie srinagar-jammu dehradun-rishikesh srinagar-gulmarg jammu-srinagar pathankot-dharamshala delhi-amritsar shimla-manali delhi-manali delhi-jammu delhi-nainital dehradun-mussoorie delhi-mussoorie delhi-rishikesh delhi-haridwar chandigarh-manali delhi-chandigarh delhi-shimla delhi-dehradun kalka-shimla chandigarh-shimla chandigarh-dharamshala delhi-agra delhi-dharamshala delhi-haldwani delhi-kasol manali-leh delhi-katra jammu-katra pathankot-dalhousie delhi-jaipur delhi-vrindavan kathgodam-nainital amritsar-dalhousie chandigarh-amritsar chandigarh-kasauli amritsar-dharamshala chandigarh-delhi chandigarh-kasol haridwar-rishikesh manali-delhi manali-chandigarh dehradun-delhi shimla-delhi srinagar-pahalgam srinagar-leh amritsar-delhi jammu-delhi rishikesh-delhi shimla-chandigarh haldwani-delhi ';
  var CABC = ' kasauli jammu rishikesh amritsar haridwar manali nainital srinagar dharamshala dehradun chandigarh shimla mussoorie pathankot dalhousie haldwani katra leh kalka ambala kasol ';
  function cabMatch(raw) {
    var t = norm(raw), hits = [];
    CITY.forEach(function (c) { var m = c[1].exec(t); if (m) hits.push([m.index, c[0]]); });
    hits.sort(function (a, b) { return a[0] - b[0]; });
    var cs = hits.map(function (h) { return h[1]; }), from = cs[0], to = cs[1], r = { from: from || '', to: to || '' };
    /* "manali from delhi" / "दिल्ली से मनाली" both work: if the 2nd city is preceded by from/से-less wording, keep reading order */
    if (from && to && /\b(?:from|se)\b|से/.test(t)) { var fi = t.search(/\bfrom\b/); if (fi > -1 && hits[1][0] > fi && hits[0][0] < fi) { r.from = to; r.to = from; from = r.from; to = r.to; } }
    if (cs.indexOf('chardham') > -1) { var oc = cs.filter(function (c) { return c !== 'chardham'; })[0]; r.from = oc || 'chardham'; r.to = oc ? 'chardham' : ''; r.url = '/cabs/char-dham-yatra-taxi/';
      /* one dham only (no "char/do dham"): the Haridwar → Kedarnath / Badrinath page */
      var ke = /kedarnath|केदारनाथ/.test(t), ba = /badrinath|बद्रीनाथ/.test(t);
      if (ke !== ba && !/char ?dham|चार ?धाम|चारधाम|do ?dham/.test(t)) { r.from = oc || 'haridwar'; r.to = ke ? 'kedarnath' : 'badrinath'; r.url = '/cabs/haridwar-to-' + r.to + '-taxi/'; } }
    else if (cs.indexOf('corbett') > -1) { r.from = (cs.filter(function (c) { return c !== 'corbett'; })[0]) || 'delhi'; r.to = 'corbett'; r.url = '/cabs/delhi-to-jim-corbett-taxi/'; }
    else if (/urbania|अर्बनिया/.test(t)) r.url = '/cabs/urbania-on-rent/';
    else if (/(?:^|\D)(?:2[0-6]) ?seater|26 ?सीटर/.test(t)) r.url = '/cabs/tempo-traveller-26-seater/';
    else if (/tempo|टेम्पो|traveller|ट्रैवलर/.test(t) && (/kashmir|कश्मीर/.test(t) || cs.indexOf('srinagar') > -1 || cs.indexOf('gulmarg') > -1 || cs.indexOf('pahalgam') > -1)) { if (!r.from) r.from = 'kashmir'; r.url = '/cabs/tempo-traveller-kashmir/'; }
    else if (/tempo|टेम्पो|traveller|ट्रैवलर/.test(t) && cs.indexOf('manali') > -1) r.url = '/cabs/tempo-traveller-manali/';
    else if (/tempo|टेम्पो|traveller|ट्रैवलर|12 ?seater|17 ?seater/.test(t) && (from === 'chandigarh' || to === 'chandigarh')) r.url = '/cabs/tempo-traveller-chandigarh/';
    else if (/(?:^|\D)(?:15|16|17|18|19) ?seater/.test(t)) r.url = '/cabs/tempo-traveller-17-seater/';
    else if (/(?:^|\D)(?:9|10|11|12|13|14) ?seater/.test(t)) r.url = '/cabs/tempo-traveller-12-seater/';
    else if (/tempo|टेम्पो|traveller|ट्रैवलर/.test(t)) r.url = '/cabs/tempo-traveller-hire-delhi/';
    else if (/(?:taxi|cab|टैक्सी|कैब) ?(?:package|पैकेज)/.test(t) && (/kashmir|कश्मीर/.test(t) || cs.indexOf('srinagar') > -1)) { r.from = 'srinagar'; r.to = ''; r.url = '/cabs/kashmir-taxi-package/'; }
    else if ((/airport|एयरपोर्ट/.test(t) && cs.indexOf('srinagar') > -1 && CABR.indexOf(' ' + from + '-' + to + ' ') < 0) || (cs.indexOf('sonmarg') > -1 && (cs.length === 1 || cs.indexOf('srinagar') > -1))) { if (!from || from === 'sonmarg') { r.from = 'srinagar'; r.to = from || ''; } r.url = '/cabs/srinagar-airport-taxi/'; }
    else if (/airport|एयरपोर्ट/.test(t) && cs.indexOf('jammu') > -1) r.url = '/cabs/jammu-airport-taxi/';
    else if (/airport|एयरपोर्ट/.test(t) && cs.indexOf('chandigarh') > -1) r.url = '/cabs/chandigarh-airport-taxi/';
    else if ((/airport|एयरपोर्ट/.test(t) && cs.indexOf('dehradun') > -1) || /jolly ?grant|जॉली ग्रांट/.test(t)) r.url = '/cabs/dehradun-airport-taxi/';
    else if (/(?:taxi|cab|टैक्सी|कैब) ?(?:package|पैकेज)/.test(t) && cs.indexOf('manali') > -1) r.url = '/cabs/manali-taxi-package/';
    else if (from && to && CABR.indexOf(' ' + from + '-' + to + ' ') > -1) r.url = '/cabs/' + from + '-to-' + to + '-taxi/';
    else if (from && to && CABR.indexOf(' ' + to + '-' + from + ' ') > -1) r.url = '/cabs/' + to + '-to-' + from + '-taxi/';
    else if (!cs.length && /kashmir|कश्मीर/.test(t)) { r.from = 'kashmir'; r.url = '/cabs/kashmir-taxi-service/'; }
    else if (!cs.length && /uttarakhand|उत्तराखंड|उत्तराखण्ड|garhwal|kumaon|गढ़वाल|कुमाऊं/.test(t)) { r.from = 'uttarakhand'; r.url = '/cabs/uttarakhand-taxi-service/'; }
    else if (cs.length === 1 && (from === 'gulmarg' || from === 'pahalgam')) { r.from = 'srinagar'; r.to = from; r.url = '/cabs/srinagar-to-' + from + '-taxi/'; }
    else if (/airport|एयरपोर्ट|\bigi\b|\bt3\b|terminal ?3/.test(t) && cs.indexOf('delhi') > -1) r.url = '/cabs/delhi-airport-taxi/';
    else if (/innova|इनोवा|crysta/.test(t)) r.url = '/cabs/innova-crysta-on-rent/';
    else if (/ertiga|अर्टिगा/.test(t)) r.url = '/cabs/ertiga-on-rent/';
    else if (/fortuner|फॉर्च्यूनर|फॉर्चूनर/.test(t)) r.url = '/cabs/fortuner-on-rent/';
    else if (/one ?way|वन ?वे|एक तरफ़?ा?|ek taraf/.test(t) && (cs.indexOf('delhi') > -1 || !cs.length)) { r.url = '/cabs/one-way-taxi-delhi/'; if (!r.from) r.from = 'delhi'; }
    else if (from === 'delhi' && !to) r.url = '/cabs/outstation-cab-delhi/';
    else if (from && CABC.indexOf(' ' + from + ' ') > -1) r.url = '/cabs/' + from + '-taxi-service/';
    else if (to && CABC.indexOf(' ' + to + ' ') > -1) r.url = '/cabs/' + to + '-taxi-service/';
    else if (from === 'delhi') r.url = '/cabs/outstation-cab-delhi/';
    else r.url = '/cabs/';
    return r;
  }

  /* ---------- guide pages (live, page-sitemap.xml, all verified 200 on 23 Oct 2026) ---------- */
  var GUIDE = [
    /* 1 Jan 2027 (v1.20): 60 temple / yatra pages + 8 Himachal spot pages (live sitemap, all 200) */
    [/(?:51|52|इक्यावन) ?(?:shakti|शक्ति)/, '/pilgrimage-tours/51-shakti-peeth/', ['51 शक्तिपीठ गाइड', '51 Shakti Peeth guide']],
    [/khatu ?shyam|खाटू ?श्याम/, '/pilgrimage-tours/khatu-shyam/', ['खाटू श्याम जी', 'Khatu Shyam Ji']],
    [/salasar|सालासर/, '/pilgrimage-tours/salasar-balaji/', ['सालासर बालाजी', 'Salasar Balaji']],
    [/mehandipur|menhdipur|mehndipur|मेहंदीपुर/, '/pilgrimage-tours/mehandipur-balaji/', ['मेहंदीपुर बालाजी', 'Mehandipur Balaji']],
    [/nathdwara|shrinath ?ji|नाथद्वारा|श्रीनाथ ?जी/, '/pilgrimage-tours/nathdwara/', ['नाथद्वारा (श्रीनाथजी)', 'Nathdwara (Shrinathji)']],
    [/sanwaliya|sawariya|saanwariya|सांवलिया|साँवलिया/, '/pilgrimage-tours/sanwaliya-seth/', ['सांवलिया सेठ', 'Sanwaliya Seth']],
    [/brahma (?:temple|mandir)|ब्रह्मा मंदिर/, '/pilgrimage-tours/pushkar-brahma-temple/', ['पुष्कर ब्रह्मा मंदिर', 'Pushkar Brahma Temple']],
    [/kainchi|kenchi|कैंची|neem ?karoli|नीम ?करोली/, '/pilgrimage-tours/kainchi-dham/', ['कैंची धाम', 'Kainchi Dham']],
    [/hemkund|हेमकुंड/, '/pilgrimage-tours/hemkund-sahib/', ['हेमकुंड साहिब', 'Hemkund Sahib']],
    [/^(?!.*(?:char|do|चार|दो) ?dham)(?!.*चारधाम).*(?:gangotri|गंगोत्री)/, '/pilgrimage-tours/gangotri/', ['गंगोत्री धाम', 'Gangotri Dham']],
    [/^(?!.*(?:char|do|चार|दो) ?dham)(?!.*चारधाम).*(?:yamunotri|यमुनोत्री)/, '/pilgrimage-tours/yamunotri/', ['यमुनोत्री धाम', 'Yamunotri Dham']],
    [/panch ?kedar|पंच ?केदार/, '/pilgrimage-tours/panch-kedar/', ['पंच केदार', 'Panch Kedar']],
    [/mansa ?devi|मनसा ?देवी/, '/pilgrimage-tours/mansa-devi/', ['मनसा देवी', 'Mansa Devi']],
    [/^(?!.*prayag|.*प्रयाग|.*allahabad).*(?:kumbh(?!al)|कुंभ(?!ल)|कुम्भ(?!ल))/, '/pilgrimage-tours/haridwar-kumbh-2027/', ['हरिद्वार कुंभ 2027', 'Haridwar Kumbh 2027']],
    [/adi ?kailash|आदि ?कैलाश|om parvat|ॐ पर्वत/, '/pilgrimage-tours/adi-kailash-yatra/', ['आदि कैलाश यात्रा', 'Adi Kailash Yatra']],
    [/mansarovar|मानसरोवर|kailash (?:yatra|parvat)|mount kailash|कैलाश (?:यात्रा|पर्वत)/, '/pilgrimage-tours/kailash-mansarovar-yatra/', ['कैलाश मानसरोवर यात्रा', 'Kailash Mansarovar Yatra']],
    [/balak ?nath|बालक ?नाथ|deotsidh/, '/pilgrimage-tours/baba-balak-nath/', ['बाबा बालक नाथ', 'Baba Balak Nath']],
    [/baglamukhi|बगलामुखी/, '/pilgrimage-tours/baglamukhi/', ['बगलामुखी मंदिर', 'Baglamukhi temple']],
    [/baijnath|बैजनाथ/, '/pilgrimage-tours/baijnath/', ['बैजनाथ मंदिर', 'Baijnath temple']],
    [/hidimba|hadimba|हिडिंबा|हिडिम्बा/, '/pilgrimage-tours/hidimba-devi/', ['हिडिंबा देवी मंदिर', 'Hidimba Devi temple']],
    [/jakhu (?:temple|mandir)|जाखू (?:मंदिर|हनुमान)|(?:jakhu|जाखू).*hanuman|hanuman.*jakhu/, '/pilgrimage-tours/jakhu-temple/', ['जाखू मंदिर, शिमला', 'Jakhu Temple, Shimla']],
    [/kangra (?:devi|mata)|brajeshwari|bajreshwari|vajreshwari|ब्रजेश्वरी|बज्रेश्वरी|कांगड़ा (?:देवी|माता)/, '/pilgrimage-tours/kangra-devi/', ['कांगड़ा देवी (ब्रजेश्वरी)', 'Kangra Devi (Brajeshwari)']],
    [/manimahesh|मणिमहेश/, '/pilgrimage-tours/manimahesh-yatra/', ['मणिमहेश यात्रा', 'Manimahesh Yatra']],
    [/shrikhand|srikhand|श्रीखंड/, '/pilgrimage-tours/shrikhand-mahadev-yatra/', ['श्रीखंड महादेव यात्रा', 'Shrikhand Mahadev Yatra']],
    [/ayodhya|अयोध्या|ram ?mandir|राम ?मंदिर/, '/pilgrimage-tours/ayodhya-ram-mandir/', ['अयोध्या राम मंदिर', 'Ayodhya Ram Mandir']],
    [/banke ?bihari|बांके ?बिहारी|बाँके ?बिहारी/, '/pilgrimage-tours/banke-bihari/', ['बांके बिहारी मंदिर', 'Banke Bihari temple']],
    [/prem ?mandir|प्रेम ?मंदिर/, '/pilgrimage-tours/prem-mandir/', ['प्रेम मंदिर, वृंदावन', 'Prem Mandir, Vrindavan']],
    [/shirdi|शिरडी|sai ?baba|साईं ?बाबा|साई ?बाबा/, '/pilgrimage-tours/shirdi-sai-baba/', ['शिरडी साईं बाबा', 'Shirdi Sai Baba']],
    [/shingnapur|shani shingnapur|शिंगणापुर|शिंगनापुर/, '/pilgrimage-tours/shani-shingnapur/', ['शनि शिंगणापुर', 'Shani Shingnapur']],
    [/siddhivinayak|सिद्धिविनायक/, '/pilgrimage-tours/siddhivinayak/', ['सिद्धिविनायक मंदिर', 'Siddhivinayak temple']],
    [/trimbak|त्र्यंबक|त्रयंबक/, '/pilgrimage-tours/12-jyotirlinga/trimbakeshwar/', ['त्र्यंबकेश्वर ज्योतिर्लिंग', 'Trimbakeshwar Jyotirlinga']],
    [/bhimashankar|भीमाशंकर/, '/pilgrimage-tours/12-jyotirlinga/bhimashankar/', ['भीमाशंकर ज्योतिर्लिंग', 'Bhimashankar Jyotirlinga']],
    [/gh?rishneshwar|घृष्णेश्वर/, '/pilgrimage-tours/12-jyotirlinga/grishneshwar/', ['घृष्णेश्वर ज्योतिर्लिंग', 'Grishneshwar Jyotirlinga']],
    [/mallikarjun|srisailam|मल्लिकार्जुन|श्रीशैलम/, '/pilgrimage-tours/12-jyotirlinga/mallikarjuna/', ['मल्लिकार्जुन ज्योतिर्लिंग', 'Mallikarjuna Jyotirlinga']],
    [/nageshwar|नागेश्वर/, '/pilgrimage-tours/12-jyotirlinga/nageshwar/', ['नागेश्वर ज्योतिर्लिंग', 'Nageshwar Jyotirlinga']],
    [/baidyanath|vaidyanath|deoghar|बैद्यनाथ|वैद्यनाथ|देवघर/, '/pilgrimage-tours/12-jyotirlinga/baidyanath/', ['बैद्यनाथ धाम, देवघर', 'Baidyanath Dham, Deoghar']],
    [/kolhapur|कोल्हापुर/, '/pilgrimage-tours/mahalaxmi-kolhapur/', ['महालक्ष्मी, कोल्हापुर', 'Mahalaxmi, Kolhapur']],
    [/sabarimala|sabrimala|ayyappa|सबरीमाला|अयप्पा/, '/pilgrimage-tours/sabarimala/', ['सबरीमाला', 'Sabarimala']],
    [/guruva?yo?o?r|गुरुवायूर/, '/pilgrimage-tours/guruvayur/', ['गुरुवायूर मंदिर', 'Guruvayur temple']],
    [/padmanabha|पद्मनाभ/, '/pilgrimage-tours/padmanabhaswamy/', ['पद्मनाभस्वामी मंदिर', 'Padmanabhaswamy temple']],
    [/meenakshi|मीनाक्षी/, '/pilgrimage-tours/meenakshi-temple/', ['मीनाक्षी मंदिर, मदुरै', 'Meenakshi Temple, Madurai']],
    [/srirangam|श्रीरंगम/, '/pilgrimage-tours/srirangam/', ['श्रीरंगम', 'Srirangam']],
    [/chidambaram|चिदंबरम/, '/pilgrimage-tours/chidambaram/', ['चिदंबरम', 'Chidambaram']],
    [/brihadeesh?warar?|brihadishwar|thanjavur|tanjore|बृहदेश्वर|तंजावुर/, '/pilgrimage-tours/brihadeeswarar-temple/', ['बृहदेश्वर मंदिर, तंजावुर', 'Brihadeeswarar Temple, Thanjavur']],
    [/arunachaleswar|tiruvannamalai|अरुणाचलेश्वर|तिरुवन्नामलाई/, '/pilgrimage-tours/arunachaleswarar-temple/', ['अरुणाचलेश्वर मंदिर', 'Arunachaleswarar Temple']],
    [/kalahasti|कालहस्ती/, '/pilgrimage-tours/srikalahasti/', ['श्रीकालहस्ती', 'Srikalahasti']],
    [/kanaka ?durga|vijayawada|कनक ?दुर्गा/, '/pilgrimage-tours/kanaka-durga-temple/', ['कनक दुर्गा मंदिर', 'Kanaka Durga Temple']],
    [/simhachalam|सिंहाचलम/, '/pilgrimage-tours/simhachalam/', ['सिंहाचलम', 'Simhachalam']],
    [/chilkur|चिलकुर/, '/pilgrimage-tours/chilkur-balaji/', ['चिलकुर बालाजी', 'Chilkur Balaji']],
    [/mookambika|kollur|मूकाम्बिका/, '/pilgrimage-tours/mookambika/', ['मूकाम्बिका मंदिर', 'Mookambika temple']],
    [/udupi|उडुपी/, '/pilgrimage-tours/udupi-krishna-temple/', ['उडुपी कृष्ण मंदिर', 'Udupi Krishna Temple']],
    [/murudeshwar|मुरुडेश्वर/, '/pilgrimage-tours/murudeshwar/', ['मुरुडेश्वर', 'Murudeshwar']],
    [/kukke|subramanya|कुक्के/, '/pilgrimage-tours/kukke-subramanya/', ['कुक्के सुब्रमण्य', 'Kukke Subramanya']],
    [/dharmasthala|धर्मस्थल/, '/pilgrimage-tours/dharmasthala/', ['धर्मस्थल', 'Dharmasthala']],
    [/kalighat|कालीघाट/, '/pilgrimage-tours/kalighat/', ['कालीघाट, कोलकाता', 'Kalighat, Kolkata']],
    [/dakshineswar|दक्षिणेश्वर/, '/pilgrimage-tours/dakshineswar/', ['दक्षिणेश्वर काली मंदिर', 'Dakshineswar Kali Temple']],
    [/belur ?math|बेलूर ?मठ/, '/pilgrimage-tours/belur-math/', ['बेलूर मठ', 'Belur Math']],
    [/tarapith|tarapeeth|तारापीठ/, '/pilgrimage-tours/tarapith/', ['तारापीठ', 'Tarapith']],
    [/ambaji|अंबाजी/, '/pilgrimage-tours/ambaji/', ['अंबाजी मंदिर', 'Ambaji temple']],
    [/sammed|shikharji|शिखरजी|सम्मेद/, '/jain-tour-packages/sammed-shikharji-yatra/', ['सम्मेद शिखरजी यात्रा', 'Sammed Shikharji Yatra']],
    [/palitana|girnar|पालीताणा|पालिताना|गिरनार/, '/jain-tour-packages/palitana-girnar-yatra/', ['पालीताणा–गिरनार यात्रा', 'Palitana–Girnar Yatra']],
    [/winter treks?|snow treks?|(?:december|january|february|दिसंबर|जनवरी|फरवरी|सर्दी|sardi) (?:me |में |mein )?treks?\b|treks? (?:in |for )?(?:winter|december|january|february)/, '/adventure/winter-treks-in-himachal/', ['हिमाचल के winter treks', 'Winter treks in Himachal']],
    [/jispa|जिस्पा/, '/adventure/jispa-lahaul/', ['जिस्पा (लाहौल)', 'Jispa, Lahaul']],
    [/baralacha|बारालाचा|suraj ?tal|सूरज ?ताल/, '/adventure/baralacha-la-suraj-tal/', ['बारालाचा ला और सूरज ताल', 'Baralacha La & Suraj Tal']],
    [/sach ?pass|साच ?पास|pangi|पांगी|killar|किलाड़/, '/adventure/sach-pass-pangi-valley/', ['साच पास और पांगी वैली', 'Sach Pass & Pangi Valley']],
    [/vash?isht|वशिष्ठ|वशिष्ट/, '/adventure/vashisht-hot-springs-manali/', ['वशिष्ठ गर्म पानी के कुंड, मनाली', 'Vashisht hot springs, Manali']],
    [/zorbing|ज़ॉर्बिंग|जॉर्बिंग|\batv\b|quad bike/, '/adventure/zorbing-and-atv-in-manali/', ['मनाली में zorbing और ATV', 'Zorbing & ATV in Manali']],
    [/van ?vihar|वन ?विहार|manali club ?house|club ?house manali/, '/adventure/van-vihar-and-club-house-manali/', ['वन विहार और क्लब हाउस, मनाली', 'Van Vihar & Club House, Manali']],
    [/waichin|वाइचिन/, '/adventure/waichin-valley-trek/', ['वाइचिन वैली ट्रेक', 'Waichin Valley trek']],
    [/yulla|युल्ला/, '/adventure/yulla-kanda-trek/', ['युल्ला कांडा ट्रेक', 'Yulla Kanda trek']],
    /* 29 Dec 2026 (v1.19): live sitemap pages — spots, Lahaul, Sirmaur, solo travel (all 200) */
    [/solo.*(?:female|woman|women|girl|lady)|(?:female|woman|girl|lady).*solo|akeli|अकेली/, '/india-tours/is-india-safe-for-solo-female-travellers/', ['Solo महिला travellers के लिए गाइड', 'Solo female travel guide']],
    [/\bsolo\b|सोलो|akele|अकेले/, '/india-tours/india-solo-travel/', ['Solo travel गाइड', 'Solo travel in India']],
    [/keylong|केलांग|केलोंग/, '/keylong-lahaul/', ['केलांग (लाहौल) गाइड', 'Keylong, Lahaul guide']],
    [/koksar|कोकसर/, '/adventure/koksar-lahaul/', ['कोकसर (लाहौल)', 'Koksar, Lahaul']],
    [/lahaul|लाहौल|jispa|जिस्पा|darcha|दारचा|baralacha|बारालाचा|suraj ?tal|सूरज ताल/, '/lahaul-valley/', ['लाहौल वैली गाइड', 'Lahaul Valley guide']],
    [/haripur ?dhar|हरिपुरधार/, '/adventure/haripurdhar-sirmaur/', ['हरिपुरधार (सिरमौर)', 'Haripurdhar, Sirmaur']],
    [/churdhar|चूड़धार|चूड़धार/, '/adventure/churdhar-trek/', ['चूड़धार ट्रेक', 'Churdhar trek']],
    [/renuka|रेणुका/, '/renuka-lake/', ['रेणुका झील', 'Renuka Lake']],
    [/\bnahan\b|नाहन/, '/nahan/', ['नाहन गाइड', 'Nahan guide']],
    [/kamru ?nag|कमरुनाग|कमरूनाग/, '/adventure/kamrunag-trek/', ['कमरुनाग ट्रेक', 'Kamrunag trek']],
    [/kamru|कामरू/, '/adventure/kamru-fort-sangla/', ['कामरू किला, सांगला', 'Kamru Fort, Sangla']],
    [/bangoru/, '/adventure/bangoru-waterfall-bir/', ['बंगोरू झरना, बीर', 'Bangoru waterfall, Bir']],
    [/jibhi.*(?:waterfall|fall|झरना)|(?:waterfall|झरना).*jibhi/, '/adventure/jibhi-waterfall/', ['जीभी झरना', 'Jibhi waterfall']],
    [/(?:(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)).*(?:jibhi|जीभी|जिभी)|(?:jibhi|जीभी|जिभी).*(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)/, '/adventure/things-to-do-in-jibhi/', ['जीभी में क्या करें', 'Things to do in Jibhi']],
    [/anjani ?mahadev|अंजनी महादेव/, '/adventure/anjani-mahadev-trek/', ['अंजनी महादेव ट्रेक', 'Anjani Mahadev trek']],
    [/bijli ?mahadev|बिजली महादेव/, '/adventure/bijli-mahadev-trek/', ['बिजली महादेव ट्रेक', 'Bijli Mahadev trek']],
    [/bahadurpur/, '/adventure/bahadurpur-fort-trek/', ['बहादुरपुर किला ट्रेक', 'Bahadurpur Fort trek']],
    [/raghupur/, '/adventure/raghupur-fort-trek/', ['रघुपुर किला ट्रेक', 'Raghupur Fort trek']],
    [/beas ?kund|ब्यास ?कुंड/, '/adventure/beas-kund-trek/', ['ब्यास कुंड ट्रेक', 'Beas Kund trek']],
    [/bhrigu|भृगु/, '/adventure/bhrigu-lake-trek/', ['भृगु झील ट्रेक', 'Bhrigu Lake trek']],
    [/buran ?ghati|बुरान/, '/adventure/buran-ghati-trek/', ['बुरान घाटी ट्रेक', 'Buran Ghati trek']],
    [/chadwick/, '/adventure/chadwick-falls-shimla/', ['चैडविक फॉल्स, शिमला', 'Chadwick Falls, Shimla']],
    [/chamera|चमेरा/, '/adventure/chamera-lake-boating/', ['चमेरा झील boating', 'Chamera Lake boating']],
    [/chandrakhani/, '/adventure/chandrakhani-pass-trek/', ['चंद्रखनी पास ट्रेक', 'Chandrakhani Pass trek']],
    [/chandra ?tal|चंद्रताल|चन्द्रताल/, '/adventure/chandratal-lake-trek-and-camps/', ['चंद्रताल झील: ट्रेक और कैंप', 'Chandratal Lake: trek and camps']],
    [/chanshal/, '/adventure/chanshal-pass/', ['चांशल पास', 'Chanshal Pass']],
    [/dain ?kund|dayan ?kund|डैनकुंड/, '/adventure/dainkund-peak-trek/', ['डैनकुंड पीक ट्रेक', 'Dainkund Peak trek']],
    [/skyway|(?:dharamshala|dharamsala|mcleod|धर्मशाला).*(?:ropeway|cable car|रोपवे)|(?:ropeway|cable car|रोपवे).*(?:dharamshala|dharamsala|mcleod|धर्मशाला)/, '/adventure/dharamshala-skyway/', ['धर्मशाला स्काईवे', 'Dharamshala Skyway']],
    [/(?:solang|सोलंग).*(?:ropeway|cable|रोपवे)|(?:ropeway|cable car|रोपवे).*(?:solang|सोलंग)/, '/adventure/solang-ropeway/', ['सोलंग रोपवे', 'Solang ropeway']],
    [/jakhu|जाखू/, '/adventure/jakhu-ropeway-shimla/', ['जाखू रोपवे, शिमला', 'Jakhu ropeway, Shimla']],
    [/(?:naina devi|नैना देवी).*(?:ropeway|cable|रोपवे)|(?:ropeway|cable car|रोपवे).*(?:naina devi|नैना देवी)/, '/adventure/naina-devi-ropeway/', ['नैना देवी रोपवे', 'Naina Devi ropeway']],
    [/dome ?(?:stay|tent)|डोम/, '/adventure/dome-stay-in-manali/', ['मनाली में dome stay', 'Dome stay in Manali']],
    [/heli ?ski/, '/adventure/heli-skiing-in-manali/', ['मनाली heli-skiing', 'Heli-skiing in Manali']],
    [/(?:narkanda|नारकंडा).*(?:ski|snow|बर्फ|स्की)|(?:ski|snow|बर्फ|स्की).*(?:narkanda|नारकंडा)/, '/adventure/snow-and-skiing-in-narkanda/', ['नारकंडा में बर्फ़ और skiing', 'Snow and skiing in Narkanda']],
    [/gilbert/, '/adventure/gilbert-trail-kasauli/', ['गिल्बर्ट ट्रेल, कसौली', 'Gilbert Trail, Kasauli']],
    [/monkey point/, '/adventure/monkey-point-kasauli/', ['मंकी पॉइंट, कसौली', 'Monkey Point, Kasauli']],
    [/grahan/, '/adventure/grahan-village-trek/', ['ग्रहण गाँव ट्रेक', 'Grahan village trek']],
    [/great himalayan|\bghnp\b/, '/adventure/great-himalayan-national-park-trek/', ['Great Himalayan National Park ट्रेक', 'Great Himalayan National Park trek']],
    [/shangarh|शांघड़|sainj|सैंज/, '/adventure/shangarh-meadow-sainj-valley/', ['शांघड़ (सैंज वैली)', 'Shangarh meadow, Sainj Valley']],
    [/^(?!.*raft).*(?:tatt?apani|तत्तापानी)/, '/adventure/tattapani-hot-springs-shimla/', ['तत्तापानी गर्म पानी के चश्मे', 'Tattapani hot springs']],
    [/hot ?springs?/, '/adventure/hot-springs-in-himachal/', ['हिमाचल के गर्म पानी के चश्मे', 'Hot springs in Himachal']],
    [/indrahar|इंद्रहार/, '/adventure/indrahar-pass-trek/', ['इंद्रहार पास ट्रेक', 'Indrahar Pass trek']],
    [/\bjana\b.*(?:fall|waterfall)|जाना झरना/, '/adventure/jana-waterfall-naggar/', ['जाना झरना, नग्गर', 'Jana waterfall, Naggar']],
    [/jogini|जोगिनी/, '/adventure/jogini-waterfall-trek/', ['जोगिनी झरना ट्रेक', 'Jogini waterfall trek']],
    [/kala ?top|कालाटोप/, '/adventure/kalatop-khajjiar-sanctuary-trek/', ['कालाटोप–खज्जियार ट्रेक', 'Kalatop–Khajjiar trek']],
    [/karol ?(?:ka )?tibba/, '/adventure/karol-tibba-trek/', ['करोल टिब्बा ट्रेक', 'Karol Tibba trek']],
    [/kol ?dam|कोल ?डैम/, '/adventure/kol-dam-water-sports/', ['कोल डैम water sports', 'Kol Dam water sports']],
    [/kuppar/, '/adventure/kuppar-bugyal-trek/', ['कुप्पड़ बुग्याल ट्रेक', 'Kuppar Bugyal trek']],
    [/lama ?dugh/, '/adventure/lamadugh-trek/', ['लामाडुग ट्रेक', 'Lamadugh trek']],
    [/naddi|नड्डी/, '/adventure/naddi-view-point-dal-lake/', ['नड्डी व्यू पॉइंट', 'Naddi view point']],
    [/(?:naldehra|नालदेहरा).*golf|golf.*(?:naldehra|नालदेहरा|shimla)/, '/adventure/naldehra-golf-course/', ['नालदेहरा गोल्फ कोर्स', 'Naldehra golf course']],
    [/nehru kund|नेहरू कुंड/, '/adventure/nehru-kund-manali/', ['नेहरू कुंड, मनाली', 'Nehru Kund, Manali']],
    [/(?:palampur|पालमपुर).*(?:tea|chai|चाय)|(?:tea|chai|चाय).*(?:palampur|पालमपुर)/, '/adventure/palampur-tea-garden-walk/', ['पालमपुर चाय बागान', 'Palampur tea garden walk']],
    [/saurabh van/, '/adventure/saurabh-van-vihar-palampur/', ['सौरभ वन विहार', 'Saurabh Van Vihar']],
    [/panch ?pula|पंचपुला/, '/adventure/panchpula-waterfall-dalhousie/', ['पंचपुला झरना, डलहौजी', 'Panchpula waterfall, Dalhousie']],
    [/(?:paragliding|para gliding|पैराग्लाइडिंग).*(?:shimla|शिमला|junga)|(?:shimla|शिमला).*(?:paragliding|पैराग्लाइडिंग)/, '/adventure/paragliding-in-shimla/', ['शिमला पैराग्लाइडिंग', 'Paragliding in Shimla']],
    [/patalsu/, '/adventure/patalsu-peak-trek/', ['पतालसू पीक ट्रेक', 'Patalsu Peak trek']],
    [/pin ?bhaba|bhaba pass/, '/adventure/pin-bhaba-pass-trek/', ['पिन भाबा पास ट्रेक', 'Pin Bhaba Pass trek']],
    [/pin ?parvati/, '/adventure/pin-parvati-pass-trek/', ['पिन पार्वती पास ट्रेक', 'Pin Parvati Pass trek']],
    [/pong ?dam|पौंग|maharana pratap sagar/, '/adventure/pong-dam-bird-watching-water-sports/', ['पौंग डैम: पक्षी और water sports', 'Pong Dam: birds and water sports']],
    [/pulga|kalga|fairy forest/, '/adventure/pulga-kalga-fairy-forest/', ['पुलगा–कलगा fairy forest', 'Pulga–Kalga fairy forest']],
    [/rahala|rahla|राहला/, '/adventure/rahala-waterfall/', ['राहला झरना', 'Rahala waterfall']],
    [/rajgundha/, '/adventure/rajgundha-valley-trek/', ['राजगुंधा वैली ट्रेक', 'Rajgundha Valley trek']],
    [/sadhu ?pul|साधुपुल/, '/adventure/sadhupul-chail/', ['साधुपुल, चायल', 'Sadhupul, Chail']],
    [/sar pass|सार पास/, '/adventure/sar-pass-trek/', ['सार पास ट्रेक', 'Sar Pass trek']],
    [/serolsar|सरोलसर/, '/adventure/serolsar-lake-trek/', ['सरोलसर झील ट्रेक', 'Serolsar Lake trek']],
    [/sethan|सेथन/, '/adventure/sethan-valley-manali/', ['सेथन वैली, मनाली', 'Sethan Valley, Manali']],
    [/shali ?tibba/, '/adventure/shali-tibba-trek/', ['शाली टिब्बा ट्रेक', 'Shali Tibba trek']],
    [/shikari ?devi|शिकारी देवी/, '/adventure/shikari-devi-trek/', ['शिकारी देवी ट्रेक', 'Shikari Devi trek']],
    [/thatharana/, '/adventure/thatharana-trek/', ['थथराणा ट्रेक', 'Thatharana trek']],
    [/(?:camp|कैंप).*(?:shimla|kasauli|शिमला|कसौली)|(?:shimla|kasauli|शिमला|कसौली).*(?:camp|कैंप)/, '/adventure/camping-near-shimla-kasauli/', ['शिमला–कसौली के पास कैंपिंग', 'Camping near Shimla & Kasauli']],
    [/(?:camp|कैंप).*(?:\bbir\b|billing|बीर)|(?:\bbir\b|billing|बीर).*(?:camp|कैंप)/, '/adventure/camping-in-bir-billing/', ['बीर बिलिंग कैंपिंग', 'Camping in Bir Billing']],
    [/(?:camp|कैंप).*(?:dharamshala|dharamsala|mcleod|धर्मशाला)|(?:dharamshala|dharamsala|mcleod|धर्मशाला).*(?:camp|कैंप)/, '/adventure/camping-in-dharamshala/', ['धर्मशाला कैंपिंग', 'Camping in Dharamshala']],
    [/(?:camp|कैंप).*(?:manali|मनाली)|(?:manali|मनाली).*(?:camp|कैंप)/, '/adventure/camping-in-manali/', ['मनाली कैंपिंग', 'Camping in Manali']],
    /* 18 Dec 2026: small Himachal places + Landour (200 + self-canonical) */
    [/tirthan|तीर्थन/, '/tirthan-valley/', ['तीर्थन वैली गाइड', 'Tirthan Valley guide']],
    [/jalori|जलोड़ी|serolsar/, '/jalori-pass/', ['जलोड़ी पास: road status और ट्रेक', 'Jalori Pass: road status and treks']],
    [/\bshoja\b|शोजा/, '/shoja/', ['शोजा गाइड', 'Shoja guide']],
    [/jibhi|जीभी|जिभी/, '/jibhi/', ['जीभी ट्रैवल गाइड', 'Jibhi travel guide']],
    [/\bbarot\b|बरोट/, '/barot-valley/', ['बरोट वैली गाइड', 'Barot Valley guide']],
    [/chitkul|छितकुल/, '/chitkul/', ['छितकुल गाइड', 'Chitkul guide']],
    [/\bkalpa\b|कल्पा/, '/kalpa-himachal/', ['कल्पा गाइड', 'Kalpa guide']],
    [/narkanda|नारकंडा/, '/narkanda/', ['नारकंडा गाइड', 'Narkanda guide']],
    [/naldehra|mashobra|नालदेहरा|मशोबरा/, '/naldehra-mashobra/', ['नालदेहरा और मशोबरा', 'Naldehra & Mashobra']],
    [/landour|लंढौर|लैंडोर|lal tibba/, '/landour/', ['लंढौर (मसूरी): जगहें और गाड़ी का नियम', 'Landour, Mussoorie: places and the car-entry rule']],
    [/toy train|टॉय ट्रेन/, '/india-tours/shimla-toy-train/', ['कालका–शिमला toy train', 'Kalka–Shimla toy train']],
    /* 15 Dec 2026: festivals, long weekends, parents, yatras, more cities (all 200 + self-canonical) */
    [/republic.*(?:parade|ticket)|(?:parade|ticket).*republic/, '/republic-day-parade-tickets/', ['Republic Day परेड टिकट', 'Republic Day parade tickets']],
    [/republic day|गणतंत्र|26 ?(?:jan|जनवरी)|long ?weekend|लॉन्ग वीकेंड|लंबा वीकेंड/, '/long-weekends-2027/', ['2027 के long weekends और कहाँ जाएँ', 'Long weekends 2027 and where to go']],
    [/\bholi\b|होली /, '/india-tours/holi-festival-tour/', ['होली 2027 (23 मार्च): कहाँ मनाएँ', 'Holi 2027 (23 March): where to go']],
    [/senior citizen|senior persons|elderly|buzu?rg|बुज़ुर्ग|बुजुर्ग|wheel ?chair|old parents|dada ?dadi|दादा|दादी/, '/himachal-trip-with-parents-and-senior-citizens/', ['माता-पिता / बुज़ुर्गों के साथ हिमाचल', 'Himachal with parents & senior citizens']],
    [/amarnath|अमरनाथ/, '/pilgrimage-tours/amarnath-yatra/', ['अमरनाथ यात्रा: registration, रूट, dates', 'Amarnath Yatra: registration, routes, dates']],
    [/vaishno|वैष्णो/, '/pilgrimage-tours/vaishno-devi-yatra/', ['वैष्णो देवी यात्रा गाइड', 'Vaishno Devi yatra guide']],
    [/mathura|मथुरा/, '/places-to-visit-in-mathura/', ['मथुरा घूमने की जगहें', 'Places to visit in Mathura']],
    [/vrindavan|vrindaban|वृंदावन|वृन्दावन/, '/places-to-visit-in-vrindavan/', ['वृंदावन घूमने की जगहें', 'Places to visit in Vrindavan']],
    [/mumbai|मुंबई/, '/places-to-visit-in-mumbai/', ['मुंबई घूमने की जगहें', 'Places to visit in Mumbai']],
    [/lonavala|लोनावला/, '/places-to-visit-in-lonavala/', ['लोनावला घूमने की जगहें', 'Places to visit in Lonavala']],
    [/kanyakumari|कन्याकुमारी/, '/places-to-visit-in-kanyakumari/', ['कन्याकुमारी घूमने की जगहें', 'Places to visit in Kanyakumari']],
    [/madurai|मदुरै/, '/places-to-visit-in-madurai/', ['मदुरै घूमने की जगहें', 'Places to visit in Madurai']],
    [/arunachal|अरुणाचल|tawang|तवांग/, '/places-to-visit-in-arunachal-pradesh/', ['अरुणाचल घूमने की जगहें', 'Places to visit in Arunachal']],
    /* 8 Dec 2026: Uttarakhand spots + places with no listed trip */
    [/kedarkantha|केदारकांठा|केदारकंठा/, '/kedarkantha-weather/', ['केदारकांठा मौसम और बर्फ़ (Sankri)', 'Kedarkantha weather & snow (Sankri)']],
    [/\bauli\b|औली/, '/auli-tour-package/', ['औली snow trip plan', 'Auli snow trip plan']],
    [/chopta|चोपता|tungnath|तुंगनाथ/, '/chopta-in-winter/', ['चोपता–तुंगनाथ सर्दियों में', 'Chopta & Tungnath in winter']],
    [/meghalaya|मेघालय|shillong|शिलांग|cherrapunji|dawki/, '/places-to-visit-in-meghalaya/', ['मेघालय घूमने की जगहें', 'Places to visit in Meghalaya']],
    [/kaziranga|काज़ीरंगा|काजीरंगा/, '/india-tours/kaziranga-national-park/', ['काज़ीरंगा नेशनल पार्क', 'Kaziranga National Park']],
    [/kamakhya|कामाख्या/, '/pilgrimage-tours/kamakhya/', ['कामाख्या मंदिर', 'Kamakhya Temple']],
    [/\booty\b|ऊटी/, '/ooty-tourist-places/', ['ऊटी घूमने की जगहें', 'Places to visit in Ooty']],
    [/coorg|कूर्ग/, '/coorg-tourist-places/', ['कूर्ग घूमने की जगहें', 'Places to visit in Coorg']],
    [/pondicherry|puducherry|पांडिचेरी/, '/pondicherry-tourist-places/', ['पांडिचेरी घूमने की जगहें', 'Places to visit in Pondicherry']],
    [/hampi|हम्पी/, '/india-tours/hampi/', ['हम्पी गाइड', 'Hampi guide']],
    [/mysore|mysuru|मैसूर/, '/india-tours/mysore/', ['मैसूर पैलेस गाइड', 'Mysore Palace guide']],
    [/\bkutch\b|कच्छ|rann utsav/, '/india-tours/rann-of-kutch/', ['रण ऑफ़ कच्छ', 'Rann of Kutch']],
    [/jagannath|जगन्नाथ|\bpuri\b/, '/pilgrimage-tours/jagannath-puri/', ['जगन्नाथ पुरी', 'Jagannath Puri']],
    [/tirupati|तिरुपति/, '/pilgrimage-tours/tirupati-balaji/', ['तिरुपति बालाजी', 'Tirupati Balaji']],
    [/rameshwaram|रामेश्वरम/, '/pilgrimage-tours/12-jyotirlinga/rameshwaram/', ['रामेश्वरम', 'Rameshwaram']],
    [/dwarka|द्वारका/, '/pilgrimage-tours/dwarkadhish/', ['द्वारकाधीश, द्वारका', 'Dwarkadhish, Dwarka']],
    [/snow leopard|स्नो लेपर्ड|हिम तेंदुआ/, '/adventure/snow-leopard-safari-spiti/', ['Spiti स्नो लेपर्ड सफ़ारी', 'Snow leopard safari, Spiti']],
    [/(?:spiti|स्पीति).*(?:bike|motorcycle|बाइक)|(?:bike|motorcycle|बाइक).*(?:spiti|स्पीति)/, '/adventure/spiti-bike-trip/', ['Spiti बाइक ट्रिप', 'Spiti bike trip']],
    [/(?:bike|scooty|scooter|बाइक).*(?:rent|hire|किराये|किराए)|(?:rent|hire|किराये|किराए).*(?:bike|scooty|बाइक)/, '/adventure/bike-rent-in-manali/', ['मनाली में बाइक किराये पर', 'Bike rent in Manali']],
    [/(?:paragliding|para gliding|पैराग्लाइडिंग).*(?:bir|billing|बीर)|(?:bir|billing|बीर).*(?:paragliding|पैराग्लाइडिंग)/, '/adventure/paragliding-in-bir-billing/', ['बीर बिलिंग पैराग्लाइडिंग', 'Paragliding in Bir Billing']],
    [/(?:paragliding|पैराग्लाइडिंग).*(?:manali|solang|मनाली)|(?:manali|solang|मनाली).*(?:paragliding|पैराग्लाइडिंग)/, '/adventure/paragliding-in-manali/', ['मनाली पैराग्लाइडिंग', 'Paragliding in Manali']],
    [/(?:paragliding|पैराग्लाइडिंग).*(?:dharamshala|dharamsala|indrunag|धर्मशाला)|(?:dharamshala|धर्मशाला).*(?:paragliding|पैराग्लाइडिंग)/, '/adventure/paragliding-in-dharamshala/', ['धर्मशाला पैराग्लाइडिंग', 'Paragliding in Dharamshala']],
    [/(?:paragliding|पैराग्लाइडिंग).*(?:khajjiar|dalhousie|खज्जियार|डलहौजी)|(?:khajjiar|dalhousie).*(?:paragliding)/, '/adventure/paragliding-in-khajjiar-dalhousie/', ['खज्जियार पैराग्लाइडिंग', 'Paragliding in Khajjiar']],
    [/(?:paragliding|पैराग्लाइडिंग).*(?:bilaspur|बिलासपुर)/, '/adventure/paragliding-in-bilaspur/', ['बिलासपुर पैराग्लाइडिंग', 'Paragliding in Bilaspur']],
    [/paragliding|para gliding|पैराग्लाइडिंग/, '/adventure/paragliding-in-himachal/', ['हिमाचल में पैराग्लाइडिंग', 'Paragliding in Himachal']],
    [/(?:rafting|राफ्टिंग).*(?:shimla|tattapani|tatapani|शिमला|तत्तापानी)|(?:shimla|tattapani).*(?:rafting)/, '/adventure/rafting-in-shimla-tattapani/', ['तत्तापानी (शिमला) राफ्टिंग', 'Rafting at Tattapani, Shimla']],
    [/rafting|राफ्टिंग/, '/adventure/river-rafting-in-kullu-manali/', ['कुल्लू-मनाली रिवर राफ्टिंग', 'River rafting in Kullu-Manali']],
    [/triund|त्रियुंड/, '/adventure/triund-trek/', ['त्रियुंड ट्रेक', 'Triund trek']],
    [/kheer ?ganga|खीरगंगा/, '/adventure/kheerganga-trek/', ['खीरगंगा ट्रेक', 'Kheerganga trek']],
    [/hampta|हम्पटा/, '/adventure/hampta-pass-trek/', ['हम्पटा पास ट्रेक', 'Hampta Pass trek']],
    [/kareri|करेरी/, '/adventure/kareri-lake-trek/', ['करेरी लेक ट्रेक', 'Kareri Lake trek']],
    [/prashar|पराशर/, '/adventure/prashar-lake-trek/', ['पराशर लेक ट्रेक', 'Prashar Lake trek']],
    [/stok kangri|स्टोक कांगड़ी/, '/mountains-of-india/stok-kangri/', ['स्टोक कांगड़ी', 'Stok Kangri']],
    [/friendship peak/, '/mountains-of-india/friendship-peak/', ['Friendship Peak', 'Friendship Peak']],
    [/yunam/, '/mountains-of-india/yunam-peak/', ['Yunam Peak', 'Yunam Peak']],
    [/hanuman tibba/, '/mountains-of-india/hanuman-tibba/', ['Hanuman Tibba', 'Hanuman Tibba']],
    [/deo tibba/, '/mountains-of-india/deo-tibba/', ['Deo Tibba', 'Deo Tibba']],
    [/reo purgyil/, '/mountains-of-india/reo-purgyil/', ['Reo Purgyil', 'Reo Purgyil']],
    [/altitude sickness|\bams\b|ऊँचाई की बीमारी/, '/mountains-of-india/altitude-sickness/', ['Altitude sickness गाइड', 'Altitude sickness guide']],
    [/\bimf\b|permit fee/, '/mountains-of-india/imf-permit-fees/', ['IMF permit fees', 'IMF permit fees']],
    [/mountaineering course|climbing course/, '/mountains-of-india/mountaineering-courses/', ['Mountaineering courses', 'Mountaineering courses']],
    [/expedition|mountaineering|peak climb|climb(?:ing)? (?:a )?peak|summit|6000 ?m|पर्वतारोहण/, '/adventure/himalayan-peak-expeditions/', ['हिमालयन पीक expeditions', 'Himalayan peak expeditions']],
    [/\bski(?:ing)?\b|स्कीइंग/, /gulmarg|गुलमर्ग|kashmir|कश्मीर/, '/india-tours/gulmarg-ski-holiday/', '/adventure/skiing-in-himachal/', ['स्कीइंग', 'Skiing']],
    [/igloo|इग्लू/, '/adventure/igloo-stay-manali/', ['मनाली इग्लू स्टे', 'Igloo stay, Manali']],
    [/ice skating|आइस स्केटिंग/, '/adventure/ice-skating-shimla/', ['शिमला आइस स्केटिंग', 'Ice skating, Shimla']],
    [/snow kingdom/, '/adventure/snow-kingdom-kufri/', ['Snow Kingdom कुफरी', 'Snow Kingdom, Kufri']],
    [/snow suit|snow boots|स्नो सूट/, '/adventure/snow-suit-and-boots-on-rent-manali/', ['स्नो सूट / बूट किराये पर', 'Snow suit & boots on rent']],
    [/atal tunnel|sissu|अटल टनल|सिस्सू/, '/adventure/atal-tunnel-sissu-snow-trip/', ['अटल टनल – सिस्सू', 'Atal Tunnel – Sissu snow trip']],
    [/solang|सोलंग/, '/adventure/solang-valley-activities/', ['सोलंग वैली activities', 'Solang Valley activities']],
    [/bungee|बंजी/, '/adventure/bungee-jumping-in-himachal/', ['बंजी जंपिंग', 'Bungee jumping']],
    [/zip ?line|ज़िपलाइन|जिपलाइन/, '/adventure/zipline-in-manali/', ['मनाली ज़िपलाइन', 'Zipline in Manali']],
    [/trout|fishing|मछली पकड़/, '/adventure/trout-fishing-in-himachal/', ['ट्राउट फ़िशिंग', 'Trout fishing']],
    [/ropeway|cable car|रोपवे/, '/adventure/ropeways-in-himachal/', ['हिमाचल के रोपवे', 'Ropeways in Himachal']],
    [/water sports|jet ski|gobind sagar|गोबिंद सागर/, '/adventure/gobind-sagar-water-sports/', ['गोबिंद सागर water sports', 'Gobind Sagar water sports']],
    [/(?:trek|ट्रेक).*(?:manali|मनाली)|(?:manali|मनाली).*(?:trek|ट्रेक)/, '/adventure/trekking-in-manali/', ['मनाली के ट्रेक', 'Treks in Manali']],
    [/(?:trek|ट्रेक).*(?:dalhousie|डलहौजी|डलहौज़ी)|(?:dalhousie|डलहौजी|डलहौज़ी).*(?:trek|ट्रेक)/, '/adventure/treks-near-dalhousie/', ['डलहौजी के पास ट्रेक', 'Treks near Dalhousie']],
    [/(?:trek|ट्रेक).*(?:himachal|हिमाचल)|(?:himachal|हिमाचल).*(?:trek|ट्रेक)/, '/adventure/trekking-in-himachal/', ['हिमाचल में ट्रेकिंग', 'Trekking in Himachal']],
    [/treks? (?:near|around|from|in) (?:kasol|कसोल)|(?:kasol|कसोल) (?:ke )?(?:paas |near |around )?(?:ke )?treks?\b|कसोल के (?:पास )?ट्रेक/, '/adventure/treks-near-kasol/', ['कसोल के पास ट्रेक', 'Treks near Kasol']],
    [/treks? (?:near|around|from|in) (?:mcleod|mcleodganj|dharamshala|dharamsala|धर्मशाला)|(?:mcleod\S*|dharamshala|dharamsala|धर्मशाला) (?:ke )?(?:paas |near |around )?(?:ke )?treks?\b/, '/adventure/treks-near-mcleodganj/', ['मैक्लोडगंज के पास ट्रेक', 'Treks near McLeodganj']],
    [/treks? (?:near|around|from|in) (?:shimla|शिमला)|(?:shimla|शिमला) (?:ke )?(?:paas |near |around )?(?:ke )?treks?\b/, '/adventure/treks-near-shimla/', ['शिमला के पास ट्रेक', 'Treks near Shimla']],
    [/camping.*kasol|kasol.*camp/, '/adventure/camping-in-kasol/', ['कसोल कैंपिंग', 'Camping in Kasol']],
    [/camping|\bcamps?\b|कैंपिंग|टेंट/, '/adventure/camping-in-himachal/', ['हिमाचल कैंपिंग', 'Camping in Himachal']],
    [/kufri|कुफरी/, '/adventure/kufri-adventure-activities/', ['कुफरी activities', 'Kufri activities']],
    [/(?:adventure|activities|things to do|एडवेंचर).*(?:shimla|शिमला)|(?:shimla|शिमला).*(?:adventure|activities|things to do|एडवेंचर)/, '/adventure/adventure-activities-in-shimla/', ['शिमला एडवेंचर', 'Adventure in Shimla']],
    [/(?:adventure|activities|things to do|एडवेंचर).*(?:manali|मनाली)|(?:manali|मनाली).*(?:adventure|activities|things to do|एडवेंचर)/, '/adventure/adventure-activities-in-manali/', ['मनाली एडवेंचर', 'Adventure in Manali']],
    [/(?:snow activit|snow games|स्नो एक्टिविटी)/, '/adventure/snow-activities-manali/', ['मनाली snow activities', 'Snow activities, Manali']],
    [/\btreks?\b|trekking|ट्रेक|ट्रेकिंग|adventure|एडवेंचर/, '/adventure/', ['हिमाचल एडवेंचर गाइड', 'Himachal adventure guide']],
    [/(?:char ?dham|चार ?धाम).*(?:nri|abroad|foreigner|usa|uk|canada)|(?:nri|abroad|foreigner).*(?:char ?dham|yatra)/, '/char-dham-yatra-for-nri/', ['NRI के लिए चार धाम', 'Char Dham Yatra for NRIs']],
    [/kedarnath|केदारनाथ/, '/pilgrimage-tours/kedarnath/', ['केदारनाथ यात्रा गाइड', 'Kedarnath yatra guide']],
    [/badrinath|बद्रीनाथ/, '/pilgrimage-tours/badrinath/', ['बद्रीनाथ यात्रा गाइड', 'Badrinath yatra guide']],
    [/char ?dham|चार ?धाम|चारधाम/, '/pilgrimage-tours/char-dham-yatra/', ['चार धाम यात्रा गाइड', 'Char Dham Yatra guide']],
    [/kashi vishwanath|काशी विश्वनाथ/, '/pilgrimage-tours/12-jyotirlinga/kashi-vishwanath/', ['काशी विश्वनाथ', 'Kashi Vishwanath']],
    [/mahakal|महाकाल|ujjain|उज्जैन/, '/pilgrimage-tours/12-jyotirlinga/mahakaleshwar/', ['महाकालेश्वर, उज्जैन', 'Mahakaleshwar, Ujjain']],
    [/omkareshwar|ओंकारेश्वर/, '/pilgrimage-tours/12-jyotirlinga/omkareshwar/', ['ओंकारेश्वर', 'Omkareshwar']],
    [/somnath|सोमनाथ/, '/pilgrimage-tours/12-jyotirlinga/somnath/', ['सोमनाथ', 'Somnath']],
    [/jyotirling|ज्योतिर्लिंग/, '/pilgrimage-tours/12-jyotirlinga/', ['12 ज्योतिर्लिंग', '12 Jyotirlinga']],
    [/nau devi|navdevi|नौ देवी|नव देवी/, '/pilgrimage-tours/nau-devi-yatra/', ['नौ देवी यात्रा', 'Nau Devi Yatra']],
    [/naina devi|नैना देवी/, '/pilgrimage-tours/naina-devi/', ['नैना देवी', 'Naina Devi']],
    [/jwala ?ji|jwalamukhi|ज्वाला ?जी|ज्वालामुखी/, '/pilgrimage-tours/jwala-ji/', ['ज्वाला जी', 'Jwala Ji']],
    [/chintpurni|चिंतपूर्णी/, '/pilgrimage-tours/chintpurni/', ['चिंतपूर्णी', 'Chintpurni']],
    [/chamunda|चामुंडा/, '/pilgrimage-tours/chamunda-devi/', ['चामुंडा देवी', 'Chamunda Devi']],
    [/shakti ?peeth|शक्तिपीठ|शक्ति पीठ|mata (?:ke )?mandir|devi darshan|माता के मंदिर/, '/pilgrimage-tours/shakti-peeth-himachal/', ['हिमाचल के शक्तिपीठ', 'Shakti Peeths of Himachal']],
    /* v1.19: things to do / places with no own trip (lowest priority) */
    [/(?:(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)).*(?:kullu|कुल्लू)|(?:kullu|कुल्लू).*(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)/, '/adventure/things-to-do-in-kullu/', ['कुल्लू में क्या करें', 'Things to do in Kullu']],
    [/(?:(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)).*(?:kasol|कसोल)|(?:kasol|कसोल).*(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)/, '/adventure/things-to-do-in-kasol/', ['कसोल में क्या करें', 'Things to do in Kasol']],
    [/(?:(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)).*(?:dharamshala|dharamsala|mcleod|धर्मशाला)|(?:dharamshala|dharamsala|mcleod|धर्मशाला).*(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)/, '/adventure/things-to-do-in-dharamshala/', ['धर्मशाला में क्या करें', 'Things to do in Dharamshala']],
    [/(?:(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)).*(?:dalhousie|डलहौजी|डलहौज़ी)|(?:dalhousie|डलहौजी|डलहौज़ी).*(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)/, '/adventure/things-to-do-in-dalhousie/', ['डलहौजी में क्या करें', 'Things to do in Dalhousie']],
    [/khajjiar|खज्जियार/, '/adventure/things-to-do-in-khajjiar/', ['खज्जियार में क्या करें', 'Things to do in Khajjiar']],
    [/palampur|पालमपुर/, '/adventure/things-to-do-in-palampur/', ['पालमपुर में क्या करें', 'Things to do in Palampur']],
    [/kasauli|कसौली/, '/adventure/things-to-do-in-kasauli/', ['कसौली में क्या करें', 'Things to do in Kasauli']],
    [/solan|सोलन|barog|बड़ोग|dagshai/, '/adventure/things-to-do-in-solan/', ['सोलन में क्या करें', 'Things to do in Solan']],
    [/\bbir\b|बीर|billing/, '/adventure/things-to-do-in-bir-billing/', ['बीर बिलिंग में क्या करें', 'Things to do in Bir Billing']],
    [/chamba|चंबा|bharmour|भरमौर/, '/chamba-tourist-places/', ['चंबा घूमने की जगहें', 'Places to visit in Chamba']]];
  /* abroad: live country pages (verified 200 on 23 Oct 2026) — no prices quoted here */
  var ABROAD = [[/dubai|दुबई|\buae\b/, 'dubai', ['दुबई', 'Dubai']], [/\bbali\b|बाली/, 'bali', ['बाली', 'Bali']], [/vietnam|वियतनाम/, 'vietnam', ['वियतनाम', 'Vietnam']],
    [/singapore|सिंगापुर/, 'singapore', ['सिंगापुर', 'Singapore']], [/thailand|थाईलैंड|bangkok|बैंकॉक|phuket|pattaya|पटाया/, 'thailand', ['थाईलैंड', 'Thailand']], [/maldives|मालदीव/, 'maldives', ['मालदीव', 'Maldives']],
    [/sri ?lanka|श्रीलंका/, 'sri-lanka', ['श्रीलंका', 'Sri Lanka']], [/bhutan|भूटान/, 'bhutan', ['भूटान', 'Bhutan']], [/nepal|नेपाल|kathmandu|pokhara|काठमांडू|पोखरा/, 'nepal', ['नेपाल', 'Nepal']],
    [/switzerland|स्विट्ज़रलैंड|स्विट्जरलैंड/, 'switzerland', ['स्विट्ज़रलैंड', 'Switzerland']],
    [/malaysia|मलेशिया|kuala lumpur|langkawi/, 'malaysia', ['मलेशिया', 'Malaysia']], [/mauritius|मॉरीशस/, 'mauritius', ['मॉरीशस', 'Mauritius']], [/seychelles|सेशेल्स/, 'seychelles', ['सेशेल्स', 'Seychelles']], [/turkey|türkiye|istanbul|cappadocia|तुर्की/, 'turkey', ['तुर्की', 'Turkey']],
    [/georgia|tbilisi|जॉर्जिया/, 'georgia', ['जॉर्जिया', 'Georgia']], [/azerbaijan|\bbaku\b|अज़रबैजान/, 'azerbaijan', ['अज़रबैजान', 'Azerbaijan']], [/armenia|आर्मेनिया/, 'armenia', ['आर्मेनिया', 'Armenia']], [/kazakhstan|almaty|कज़ाकिस्तान/, 'kazakhstan', ['कज़ाकिस्तान', 'Kazakhstan']], [/uzbekistan|tashkent|samarkand|उज़्बेकिस्तान/, 'uzbekistan', ['उज़्बेकिस्तान', 'Uzbekistan']],
    [/japan|tokyo|जापान/, 'japan', ['जापान', 'Japan']], [/korea|\bseoul\b|कोरिया/, 'south-korea', ['साउथ कोरिया', 'South Korea']], [/hong ?kong|macau|हांगकांग/, 'hong-kong', ['हांगकांग', 'Hong Kong']], [/\bchina\b|beijing|shanghai|चीन /, 'china', ['चीन', 'China']], [/cambodia|angkor|कंबोडिया/, 'cambodia', ['कंबोडिया', 'Cambodia']], [/philippines|फिलीपींस/, 'philippines', ['फिलीपींस', 'Philippines']],
    [/australia|sydney|melbourne|ऑस्ट्रेलिया/, 'australia', ['ऑस्ट्रेलिया', 'Australia']], [/new ?zealand|न्यूज़ीलैंड/, 'new-zealand', ['न्यूज़ीलैंड', 'New Zealand']], [/egypt|cairo|मिस्र/, 'egypt', ['मिस्र', 'Egypt']], [/kenya|masai mara|केन्या/, 'kenya', ['केन्या', 'Kenya']], [/tanzania|zanzibar|serengeti|तंजानिया/, 'tanzania', ['तंज़ानिया', 'Tanzania']], [/south africa|cape town|साउथ अफ्रीका/, 'south-africa', ['साउथ अफ्रीका', 'South Africa']],
    [/\boman\b|muscat|ओमान/, 'oman', ['ओमान', 'Oman']], [/russia|moscow|रूस /, 'russia', ['रूस', 'Russia']], [/norway|नॉर्वे/, 'norway', ['नॉर्वे', 'Norway']], [/iceland|आइसलैंड/, 'iceland', ['आइसलैंड', 'Iceland']], [/\buk\b|london|england|scotland|लंदन|इंग्लैंड/, 'uk', ['UK / लंदन', 'UK & London']],
    [/europe|यूरोप|paris|पेरिस/, 'europe', ['यूरोप', 'Europe']], [/international trip|international tour|foreign trip|विदेश/, 'international', ['विदेश', 'International']]];
  /* India places we have no listed trip for: answer honestly instead of showing unrelated cards */
  var NOTRIP = /khatu ?shyam|खाटू ?श्याम|salasar|सालासर|mehandipur|menhdipur|mehndipur|मेहंदीपुर|nathdwara|shrinath ?ji|नाथद्वारा|sanwaliya|sawariya|सांवलिया|hemkund|हेमकुंड|adi ?kailash|आदि ?कैलाश|mansarovar|मानसरोवर|kailash (?:yatra|parvat)|mount kailash|shirdi|शिरडी|sai ?baba|साईं ?बाबा|shingnapur|शिंगणापुर|siddhivinayak|सिद्धिविनायक|trimbak|त्र्यंबक|bhimashankar|भीमाशंकर|gh?rishneshwar|घृष्णेश्वर|mallikarjun|srisailam|nageshwar|नागेश्वर|baidyanath|vaidyanath|deoghar|देवघर|kolhapur|कोल्हापुर|sabarimala|sabrimala|ayyappa|सबरीमाला|meenakshi|मीनाक्षी|srirangam|chidambaram|thanjavur|tanjore|arunachaleswar|tiruvannamalai|kalahasti|kanaka ?durga|vijayawada|simhachalam|chilkur|mookambika|kollur|udupi|उडुपी|murudeshwar|kukke|dharmasthala|kalighat|कालीघाट|dakshineswar|belur ?math|tarapith|ambaji|अंबाजी|sammed ?shikharji|shikharji|शिखरजी|palitana|पालीताणा|girnar|गिरनार|mathura|मथुरा|vrindavan|vrindaban|वृंदावन|वृन्दावन|meghalaya|मेघालय|shillong|शिलांग|north ?east|नॉर्थ ईस्ट|assam|असम|arunachal|tawang|\booty\b|ऊटी|kodaikanal|coorg|कूर्ग|mysore|मैसूर|hampi|pondicherry|puducherry|पांडिचेरी|tirupati|तिरुपति|rameshwaram|रामेश्वरम|madurai|kanyakumari|odisha|ओडिशा|jagannath|जगन्नाथ|gujarat|गुजरात|\bkutch\b|कच्छ|dwarka|द्वारका|mumbai|मुंबई|lonavala|mahabalipuram/;
  /* Christmas / New Year 2026-27 guides (live, 8 Dec 2026) */
  var XNY = /new ?year|\bnye\b|\b31st\b|31 ?dec|christmas|xmas|न्यू ?ईयर|नया साल|नए साल|नये साल|क्रिसमस/;
  var XNYP = [[/manali|मनाली|solang|सोलंग/, '/christmas-new-year-manali-packages/', ['मनाली न्यू ईयर / क्रिसमस', 'Manali Christmas & New Year']],
    [/kasol|कसोल/, '/new-year-in-kasol/', ['कसोल न्यू ईयर', 'New Year in Kasol']],
    [/dharamshala|dharamsala|mcleod|धर्मशाला/, '/new-year-in-dharamshala/', ['धर्मशाला न्यू ईयर', 'New Year in Dharamshala']],
    [/mussoorie|मसूरी/, '/new-year-in-mussoorie/', ['मसूरी न्यू ईयर', 'New Year in Mussoorie']],
    [/nainital|नैनीताल/, '/new-year-in-nainital/', ['नैनीताल न्यू ईयर', 'New Year in Nainital']],
    [/rishikesh|ऋषिकेश/, '/new-year-in-rishikesh/', ['ऋषिकेश न्यू ईयर', 'New Year in Rishikesh']],
    [/jaipur|जयपुर/, '/new-year-in-jaipur/', ['जयपुर न्यू ईयर', 'New Year in Jaipur']],
    [/udaipur|उदयपुर/, '/new-year-in-udaipur/', ['उदयपुर न्यू ईयर', 'New Year in Udaipur']],
    [/jaisalmer|जैसलमेर/, '/new-year-in-jaisalmer/', ['जैसलमेर न्यू ईयर', 'New Year in Jaisalmer']],
    [/pondicherry|puducherry|पांडिचेरी/, '/new-year-in-pondicherry/', ['पांडिचेरी न्यू ईयर', 'New Year in Pondicherry']],
    [/road ?trip|रोड ?ट्रिप/, '/new-year-road-trips-delhi-chandigarh-himachal/', ['न्यू ईयर रोड ट्रिप (Delhi/Chandigarh से)', 'New Year road trips from Delhi & Chandigarh']]];
  var XMASP = [[/shimla|शिमला|kufri|कुफरी/, '/christmas-in-shimla/', '/new-year-in-shimla/', ['शिमला क्रिसमस', 'Christmas in Shimla'], ['शिमला न्यू ईयर', 'New Year in Shimla']],
    [/goa|गोवा/, '/christmas-in-goa/', '/new-year-in-goa/', ['गोवा क्रिसमस', 'Christmas in Goa'], ['गोवा न्यू ईयर पार्टी', 'New Year party in Goa']],
    [/kerala|केरल|kochi|cochin/, '/christmas-in-kerala/', '/christmas-in-kerala/', ['केरल क्रिसमस', 'Christmas in Kerala'], ['केरल क्रिसमस', 'Christmas in Kerala']]];
  function xnyMatch(t) {
    if (!XNY.test(t)) return null;
    var xm = /christmas|xmas|क्रिसमस/.test(t) && !/new ?year|\bnye\b|31|न्यू ?ईयर|नया साल|नए साल|नये साल/.test(t), i;
    for (i = 0; i < XMASP.length; i++) if (XMASP[i][0].test(t)) return xm ? { url: XMASP[i][1], name: XMASP[i][3] } : { url: XMASP[i][2], name: XMASP[i][4] };
    for (i = 0; i < XNYP.length; i++) if (XNYP[i][0].test(t)) {
      if (i === 0 && lang === 'hi' && !xm) return { url: '/manali-mein-new-year/', name: ['मनाली में न्यू ईयर', 'New Year in Manali'] };
      return { url: XNYP[i][1], name: XNYP[i][2] };
    }
    return { url: '/india-tours/christmas-and-new-year-in-india/', name: ['क्रिसमस और न्यू ईयर कहाँ मनाएँ', 'Where to spend Christmas & New Year in India'] };
  }
  function guideMatch(raw) {
    var t = norm(raw), xg = xnyMatch(t);
    if (xg) return xg;
    for (var i = 0; i < GUIDE.length; i++) { var g = GUIDE[i];
      if (g.length === 5) { if (g[0].test(t)) return { url: g[1].test(t) ? g[2] : g[3], name: g[4] }; }
      else if (g[0].test(t)) return { url: g[1], name: g[2] }; }
    return null;
  }
  /* India tours that have their own live page (custom quote) but no card on the homepage */
  var TOURS = [[/golden triangle|गोल्डन ट्रा[यए]ंगल|\bagra\b|आगरा|taj ?mahal|ताज ?महल/, '/golden-triangle-tour/', ['Golden Triangle (दिल्ली–आगरा–जयपुर)', 'Golden Triangle (Delhi–Agra–Jaipur)']],
    [/sikkim|सिक्किम|gangtok|गंगटोक/, '/sikkim-tour-package/', ['सिक्किम', 'Sikkim']], [/darjeeling|दार्जिलिंग/, '/darjeeling-tour-package/', ['दार्जिलिंग', 'Darjeeling']],
    [/andaman|अंडमान|port blair|havelock/, '/andaman-tour-package/', ['अंडमान', 'Andaman']], [/lakshadweep|लक्षद्वीप/, '/lakshadweep-tour-package/', ['लक्षद्वीप', 'Lakshadweep']], [/sundarban|सुंदरबन/, '/sundarbans-tour-package/', ['सुंदरबन', 'Sundarbans']],
    [/\bindia (?:tour|trip|package|holiday|vacation)|visit india|tour of india/, '/india-tour-packages/', ['भारत', 'India']]];
  function tourMatch(raw) {
    var t = norm(raw), i, rg = parse(raw).region;
    for (i = 0; i < TOURS.length; i++) if (TOURS[i][0].test(t)) { if (rg && !(i === 0 && (/golden|गोल्डन/.test(t) || rg === 'rajasthan'))) return null; return { url: TOURS[i][1], name: TOURS[i][2], home: 1 }; }
    return null;
  }
  function abroadMatch(raw) { /* "from UK" / "dubai se" is where the guest starts, not where they go */
    var t = norm(raw).replace(/ from (?:the )?\S+(?= )/g, ' ').replace(/ \S+ (?:se|से)(?= )/g, ' '); for (var i = 0; i < ABROAD.length; i++) if (ABROAD[i][0].test(t)) return { url: '/' + ABROAD[i][1] + '-tour-packages/', name: ABROAD[i][2] }; return null; }
  function noTrip(raw) { var m = norm(raw).match(NOTRIP); return m ? m[0].trim() : ''; }

  /* ---------- trip matching ---------- */
  function score(tp, s) {
    var sc = 0;
    if (s.region) sc += tp.region === s.region ? 6 : -6;
    if (s.place) { var hay = (tp.title + ' ' + (tp.route || []).join(' ') + ' ' + tp.slug).toLowerCase(); if (hay.indexOf(s.place) > -1) sc += 6; if (s.near && hay.indexOf(s.near) > -1) sc += 5; }
    if (s.who) { var th = THEME[s.who] || []; if (th.some(function (x) { return (tp.themes || []).indexOf(x) > -1; })) sc += 3; }
    if (s.month && tp.months) sc += tp.months.indexOf(s.month) > -1 ? 2 : -3;
    else if (s.season && tp.months) sc += SEAS[s.season][2].some(function (m) { return tp.months.indexOf(m) > -1; }) ? 2 : -2;
    if (s.days) sc -= Math.abs((tp.days || 0) - s.days) * 0.6;
    if (s.bud) { if (tp.price) sc += tp.price <= s.bud ? 2 : -3; else sc -= 0.5; }
    if (s.senior && (tp.themes || []).some(function (x) { return x === 'adventure' || x === 'biking'; }) && (tp.themes || []).indexOf('family') < 0) sc -= 4;
    if (tp.price) sc += 0.3;
    return sc;
  }
  var SEAS = { winter: ['सर्दी', 'Winter', [12, 1, 2]], summer: ['गर्मी', 'Summer', [4, 5, 6]], monsoon: ['मानसून', 'Monsoon', [7, 8, 9]] };
  function best(s) { return TRIPS.map(function (tp) { return [score(tp, s), tp]; }).sort(function (a, b) { return b[0] - a[0]; }).slice(0, 3).map(function (x) { return x[1]; }); }

  /* ---------- state ---------- */
  var S = {}, shown = [], said = [], asked = {}, leadSent = false, engaged = false, autoHi = false, prev = [], cabReq = '', lastCab = false, cabCar = '', cabDay = '', cabRoute = '', carryM = 0, asks = [], guidesShown = {};
  var root, log, input, micBtn, panel, launch, bub;

  /* ---------- UI build ---------- */
  function build() {
    var st = el('style'); st.id = 'sz-sa-css'; st.textContent = css; D.head.appendChild(st);
    root = el('div'); root.id = 'sz-sa'; D.body.appendChild(root);
    launch = el('button', 'sa-launch', '<span class="sa-av"><span class="sa-ring"></span>' + AV + '<span class="sa-dot">' + ICO.spark + '</span></span><span class="sa-lt"><b>' + T('नमस्ते, मैं Suzu हूँ', "Hi, I'm Suzu") + '</b><small>' + T('🎙 बोलकर trip ढूँढें', '🎙 Speak or chat your trip') + '</small></span>');
    launch.type = 'button'; launch.setAttribute('aria-haspopup', 'dialog'); launch.setAttribute('aria-label', T('Suzu से बात करें: बोलकर या लिखकर trip ढूँढें', 'Talk to Suzu: find a trip by voice or chat'));
    root.appendChild(launch);
    bub = el('div', 'sa-bub', '<b>' + T('नमस्ते! 👋 मैं Suzu हूँ', "Hi there! 👋 I'm Suzu") + '</b>' + T('बोलकर बताइए कहाँ घूमना है — मैं 30 सेकंड में 3 सही trips दिखा दूँगी।', 'Tell me where you want to go — I’ll show 3 trips that fit in 30 seconds.') + '<button class="x" type="button" aria-label="Close">×</button>');
    bub.setAttribute('role', 'status'); root.appendChild(bub);
    panel = el('div', 'sa-panel');
    panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Suzu trip assistant'); panel.setAttribute('aria-modal', 'false'); panel.hidden = true;
    panel.innerHTML = '<div class="sa-hd"><span class="sa-av">' + AV + '</span><div class="sa-ht"><b>Suzu · ' + T('ट्रिप असिस्टेंट', 'Trip assistant') + '</b><small><i></i>' + T('तुरंत जवाब', 'Replies instantly') + '</small></div>' +
      '<div class="sa-lg" role="group" aria-label="Language"><button type="button" data-l="hi" class="dv">हिं</button><button type="button" data-l="en">EN</button></div><button class="sa-x" type="button" aria-label="Close">×</button></div>' +
      '<div class="sa-log" aria-live="polite"></div>' +
      '<form class="sa-in" autocomplete="off"><input type="text" enterkeyhint="send" aria-label="Message" maxlength="300"><button type="button" class="sa-mic" aria-pressed="false" aria-label="Speak">' + ICO.mic + '</button><button type="submit" class="sa-send" aria-label="Send">' + ICO.send + '</button></form>' +
      '<div class="sa-ft">' + T('बोलने पर आपका ब्राउज़र आवाज़ को text में बदलता है · Suzu ऑडियो नहीं रखता', 'Your browser turns speech into text · Suzu never stores audio') + '</div>';
    root.appendChild(panel);
    log = panel.querySelector('.sa-log'); input = panel.querySelector('.sa-in input'); micBtn = panel.querySelector('.sa-mic');
    if (!SR) micBtn.hidden = true;
    setLangButtons(); input.placeholder = T('जैसे: दिसंबर में मनाली, 5 दिन, फैमिली', 'e.g. Manali in December, 5 days, family');

    launch.addEventListener('click', function () { open(); });
    bub.addEventListener('click', function (e) { if (e.target.closest('.x')) { hideBub(); try { sessionStorage.setItem('suzuSaBub', '1'); } catch (x) {} return; } open(); });
    panel.querySelector('.sa-x').addEventListener('click', close);
    panel.querySelector('.sa-lg').addEventListener('click', function (e) { var b = e.target.closest('[data-l]'); if (!b || b.dataset.l === lang) return; lang = b.dataset.l; try { localStorage.setItem('suzuSaLang', lang); } catch (x) {} setLangButtons(); input.placeholder = T('जैसे: दिसंबर में मनाली, 5 दिन, फैमिली', 'e.g. Manali in December, 5 days, family'); bot(T('ठीक है, अब मैं हिंदी में बात करूँगी।', 'Sure — I’ll reply in English now.')); });
    panel.querySelector('.sa-in').addEventListener('submit', function (e) { e.preventDefault(); var v = input.value.trim(); if (!v) return; input.value = ''; handle(v); });
    micBtn.addEventListener('click', function () { recBusy ? stopRec() : startRec(); });
    D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel.classList.contains('on')) close(); });
    log.addEventListener('click', onLogClick);

    /* the legacy "Plan Your Trip" popup auto-opens ~7 s after scrolling; don't let it cover an active chat */
    var pop = D.getElementById('hero-search'), lastQuoteClick = 0;
    D.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('a[href="#hero-search"],a.btn-call,a.td-book-btn')) lastQuoteClick = Date.now(); }, true);
    if (pop && 'MutationObserver' in W) new MutationObserver(function () {
      if (pop.classList.contains('active')) { hideBub(); if (panel.classList.contains('on') && engaged && Date.now() - lastQuoteClick > 800) pop.classList.remove('active'); }
    }).observe(pop, { attributes: true, attributeFilter: ['class'] });
    /* hide the launcher while the compare tray is up (same corner on phones) */
    var cmp = D.querySelector('.nz-cmpbar');
    if (cmp && 'MutationObserver' in W) { var chk = function () { launch.classList.toggle('hide', !cmp.classList.contains('off') && getComputedStyle(cmp).display !== 'none'); }; new MutationObserver(chk).observe(cmp, { attributes: true, attributeFilter: ['class', 'style'] }); }

    if (W.matchMedia('(max-width:768px)').matches) W.addEventListener('scroll', function () { launch.classList.toggle('mini', W.scrollY > 900); }, { passive: true });
    var seen = false; try { seen = sessionStorage.getItem('suzuSaBub') === '1'; } catch (e) {}
    if (!seen) setTimeout(function () { if (!panel.classList.contains('on') && !(pop && pop.classList.contains('active'))) { bub.classList.add('on'); try { sessionStorage.setItem('suzuSaBub', '1'); } catch (e) {} setTimeout(hideBub, 14000); } }, 4500);
  }
  function setLangButtons() { [].forEach.call(panel.querySelectorAll('.sa-lg [data-l]'), function (b) { b.setAttribute('aria-pressed', b.dataset.l === lang ? 'true' : 'false'); }); }
  function hideBub() { bub.classList.remove('on'); }

  var started = false;
  function open() {
    hideBub(); panel.hidden = false; launch.classList.add('hide');
    requestAnimationFrame(function () { panel.classList.add('on'); });
    if (!started) { started = true; greet(); }
    setTimeout(function () { if (W.matchMedia('(min-width:769px)').matches) input.focus(); }, 260);
    ev('suzu_assistant', { step: 'open' });
  }
  function close() { panel.classList.remove('on'); launch.classList.remove('hide'); stopRec(); setTimeout(function () { if (!panel.classList.contains('on')) panel.hidden = true; }, 260); launch.focus(); }

  /* ---------- messages ---------- */
  function scroll() { log.scrollTop = log.scrollHeight; }
  function add(node) { log.appendChild(node); scroll(); return node; }
  function me(text) { var m = el('div', 'sa-m u'); m.textContent = text; add(m); }
  var q = Promise.resolve();
  function bot(html, extra) {
    q = q.then(function () {
      return new Promise(function (res) {
        var ty = add(el('div', 'sa-typing', '<i></i><i></i><i></i>'));
        setTimeout(function () { ty.remove(); add(el('div', 'sa-m b', html)); if (extra) extra(); res(); }, Math.min(900, 280 + html.length * 4));
      });
    });
    return q;
  }
  function chips(list) {
    q = q.then(function () {
      var c = el('div', 'sa-chips');
      list.forEach(function (x) {
        var b;
        if (x.href) { b = el('a', x.cls || '', x.t); b.href = x.href; if (/^https?:/.test(x.href)) { b.target = '_blank'; b.rel = 'noopener'; } }
        else { b = el('button', x.cls || '', x.t); b.type = 'button'; b.dataset.say = x.say || ''; if (x.act) b.dataset.act = x.act; if (x.car) b.dataset.car = x.car; if (x.cdate) b.dataset.cdate = x.cdate; }
        c.appendChild(b);
      });
      add(c);
    });
  }

  function greet() {
    bot(T('<b>नमस्ते! मैं Suzu हूँ</b> — Suzu Travels की ट्रिप असिस्टेंट। 🙏<br>बताइए कहाँ घूमना है, कब और कितने दिन — <b>बोलकर 🎙 या लिखकर</b>।', '<b>Hi, I’m Suzu</b> — Suzu Travels’ trip assistant. 🙏<br>Tell me where, when and for how many days — <b>speak 🎙 or type</b>.'));
    bot(T('जैसे: <i>“दिसंबर में मनाली, 5 दिन, फैमिली, 25 हज़ार तक”</i>', 'For example: <i>“Kashmir in May, 6 days, couple, under 30k”</i>'));
    chips([
      { t: '🏔 ' + T('हिमाचल', 'Himachal'), say: T('हिमाचल ट्रिप', 'Himachal trip') },
      { t: '❄️ ' + T('स्नो ट्रिप', 'Snow trip'), say: T('बर्फ वाली ट्रिप', 'snow trip') },
      { t: '💑 ' + T('हनीमून', 'Honeymoon'), say: 'honeymoon' },
      { t: '🛕 ' + T('तीर्थ यात्रा', 'Pilgrimage'), say: T('तीर्थ यात्रा', 'pilgrimage yatra') },
      { t: '🚕 ' + T('सिर्फ़ टैक्सी', 'Cab only'), say: 'taxi' },
      { t: '📞 ' + T('टीम से बात', 'Talk to team'), say: T('टीम से बात करनी है', 'talk to a person') }
    ]);
  }

  function onLogClick(e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.dataset.trip) { var slug = b.dataset.trip; ev('suzu_assistant', { step: 'view_trip', slug: slug }); close(); setTimeout(function () { if (location.hash === '#trip-' + slug) location.hash = ''; location.hash = 'trip-' + slug; }, 280); return; }
    if (b.dataset.pick) { pickTrip(b.dataset.pick); return; }
    if (b.dataset.act === 'lead') { leadForm(); return; }
    if (b.dataset.act === 'more') { moreTrips(); return; }
    if (b.dataset.act === 'trips') { me(b.textContent.replace(/^\S+ /, '')); tripReply(); return; }
    if (b.dataset.act === 'radar') { jump('nz-snow', T('Snow Radar पर ले चलती हूँ।', 'Taking you to the Snow Radar.')); return; }
    if (b.dataset.car) { said.push(b.dataset.car); me(b.textContent); cabNote(b.dataset.car, ''); return; }
    if (b.dataset.cdate) { said.push(b.dataset.cdate); me(b.textContent); cabNote('', relDay(b.dataset.cdate)); return; }
    if (b.dataset.say) { handle(b.dataset.say, b.textContent.replace(/^[^\wऀ-ॿ]+/, '')); }
  }

  /* ---------- dialogue ---------- */
  function summaryTags() {
    var t = [];
    if (S.region) t.push(RNAME[S.region] ? T(RNAME[S.region][0], RNAME[S.region][1]) : S.region);
    if (S.who) t.push(T(WHOL[S.who][0], WHOL[S.who][1]));
    if (S.senior) t.push(T('बुज़ुर्ग साथ', 'With seniors'));
    if (S.month) t.push((S.date ? S.date + ' ' : '') + T(MNH[S.month - 1], MN[S.month - 1]));
    else if (S.season) t.push(T(SEAS[S.season][0], SEAS[S.season][1]));
    if (S.days) t.push(S.days + ' ' + T('दिन', 'days'));
    if (S.bud) t.push(T('बजट ', 'Budget ') + inr(S.bud) + T(' तक', ''));
    if (S.pax) t.push(S.pax + ' ' + T('लोग', 'people'));
    return t;
  }
  function handle(text, shownAs) {
    engaged = true; me(shownAs || text); said.push(text); if (said.length > 14) said.shift();
    if (/[ऀ-ॿ]/.test(text) && lang !== 'hi') { /* typed Hindi: answer in Hindi */ lang = 'hi'; autoHi = true; setLangButtons(); input.placeholder = T('जैसे: दिसंबर में मनाली, 5 दिन, फैमिली', 'e.g. Manali in December, 5 days, family'); }
    else if (autoHi && !/[ऀ-ॿ]/.test(text) && (/\b(?:i|we|want|need|the|is|are|for|with|please|my|our|how|what|which|under|trip to)\b/i.test(text) || /^[a-z]+(?:[\s,.!?]+[a-z0-9]+)+[\s.!?]*$/i.test(text.trim())) && !/\b(?:hai|hain|ho|hoga|karein|karna|karo|kaise|chahiye|mein|me|kitne|kitna|kya|nahi|jana|jaana|batao|dikhao|wala|wali|din|se|ka|ki|ke|ko|aur|bhi|ji|hum|mujhe|humein|hamein|chalo|ghumna|yatra|bhai|acha|accha|theek|haan|nahin)\b/i.test(text)) { lang = 'en'; autoHi = false; setLangButtons(); input.placeholder = T('जैसे: दिसंबर में मनाली, 5 दिन, फैमिली', 'e.g. Manali in December, 5 days, family'); }
    var pn = phoneIn(text);
    if (pn) { gotPhone(pn, text); return; }
    if (lastCab && cabReq && !cabMatch(text).from && !parse(text).region) { var cw = carWord(text), dw = dayWord(text); if ((cw || dw) && norm(text).trim().split(' ').length <= 6) { cabNote(cw, dw); return; } }
    if (HELP.test(norm(text))) { help(); return; }
    var it = intent(text);
    if (it !== 'cab' && info(text, it)) return;
    if (it === 'cab') { lastCab = true; helpQ = false; ev('suzu_assistant', { step: 'message', intent: 'cab' }); cab(cabMatch(text), 0, text); return; }
    if (it !== 'human' && it !== 'pay' && it !== 'trust' && it !== 'contact') {
      var tr = tourMatch(text), ab = tr || abroadMatch(text);
      if (ab && (tr || !parse(text).region)) { ev('suzu_assistant', { step: 'message', intent: 'abroad' }); abroad(ab, text); return; }
      var nt = noTrip(text);
      if (nt && !parse(text).region) { ev('suzu_assistant', { step: 'message', intent: 'notrip' }); notListed(nt, text); return; }
    }
    var gd = (it === '' || it === 'price') ? guideMatch(text) : null;
    var p = parse(text), got = 0;
    /* /adventure/ guides are Himachal pages: don't show them for another state (e.g. Rishikesh rafting); a Himachal-only spot (Hampta, Triund…) sets Himachal */
    if (gd && gd.url === '/new-year-road-trips-delhi-chandigarh-himachal/' && !p.region) p.region = 'himachal';
    if (gd && /^\/adventure\//.test(gd.url)) { if (p.region && p.region !== 'himachal') gd = null; else if (!p.region && gd.url !== '/adventure/') p.region = 'himachal'; }
    /* a new destination starts a fresh trip: drop the old place, theme, days and budget (keep month, people, family/couple) */
    if (gd && gd.url === '/himachal-trip-with-parents-and-senior-citizens/') { if (p.region && p.region !== 'himachal') gd = { url: '/india-for-seniors/', name: ['बुज़ुर्गों के साथ भारत यात्रा', 'India trips with seniors'] }; else if (!S.region) p.region = 'himachal'; }
    if (gd && !p.region && /long-weekends|holi-festival|republic-day/.test(gd.url)) { absorb(p); event(gd); return; }
    if (p.who === 'pilgrimage' && !p.region && /^(?:goa|kerala|ladakh)$/.test(S.region || '')) { if (summaryTags().length) prev.push(summaryTags().join(', ')); delete S.region; delete S.place; delete S.near; delete S.days; delete S.bud; shown = []; } /* v1.20 */
    got = absorb(p);
    if (p.date) got = got || 1;
    spotQ = (gd && /^\/(?:tirthan-valley|jalori-pass|shoja|jibhi|barot-valley|landour)\/$/.test(gd.url)) ? T({ '/tirthan-valley/': 'तीर्थन वैली', '/jalori-pass/': 'जलोड़ी पास', '/shoja/': 'शोजा', '/jibhi/': 'जीभी', '/barot-valley/': 'बरोट वैली', '/landour/': 'लंढौर' }[gd.url], { '/tirthan-valley/': 'Tirthan Valley', '/jalori-pass/': 'Jalori Pass', '/shoja/': 'Shoja', '/jibhi/': 'Jibhi', '/barot-valley/': 'Barot Valley', '/landour/': 'Landour' }[gd.url]) : (gd && /^\/adventure\/.*(?:trek|paragliding|rafting|camping|bungee|zipline|trout|igloo|expedition|waterfall|fort|koksar|haripurdhar|meadow|dome|heli|springs|skyway|ropeway|sadhupul|naddi|fairy|kund|pong|kol-dam|jispa|baralacha|sach-pass|zorbing|van-vihar)/.test(gd.url) || gd && /^\/pilgrimage-tours\/(?:baba-balak-nath|baglamukhi|baijnath|kangra-devi|hidimba-devi|manimahesh-yatra|shrikhand-mahadev-yatra|kainchi-dham|panch-kedar|mansa-devi|haridwar-kumbh-2027)\/$/.test(gd.url)) ? T(gd.name[0], gd.name[1]) : '';
    if (!spotQ) { var ukt = norm(text).match(UKTREK); if (ukt) { for (var uk in UKTN) if (ukt[0].indexOf(uk) > -1 || UKTN[uk][2].test(ukt[0])) { spotQ = T(UKTN[uk][0], UKTN[uk][1]); break; } } }
    ev('suzu_assistant', { step: 'message', intent: it || (got ? 'trip' : 'unknown') });
    if (it === 'hello' && !got) { bot(T('नमस्ते! 😊 बताइए कहाँ जाने का प्लान है? — जगह, महीना, दिन या बजट, जो भी पता हो।', 'Hello! 😊 Where would you like to go? Tell me a place, month, days or budget, whatever you know.')); chips([{ t: '🏔 ' + T('हिमाचल', 'Himachal'), say: 'Himachal' }, { t: T('कश्मीर', 'Kashmir'), say: 'Kashmir' }, { t: T('चार धाम', 'Char Dham'), say: 'char dham' }, { t: '🚕 ' + T('टैक्सी', 'Taxi'), say: 'taxi' }, { t: '📞 ' + T('टीम से बात', 'Talk to team'), say: 'talk to team' }]); return; }
    if (it === 'thanks' && !got) { bot(T('आपका धन्यवाद! 🙏 कभी भी पूछिए — या कॉल कीजिए ' + PHONE + '.', 'Thank you! 🙏 Ask me anytime — or call us on ' + PHONE + '.')); chips([{ t: 'WhatsApp', href: waLink(), cls: 'wa' }]); return; }
    if (it === 'human') { human(); return; }
    if (it === 'contact' && !got) { contact(); return; }
    var tn = norm(text);
    if (OTHER.test(tn)) { if (asks.indexOf('Asked about: hotel/flight/visa') < 0) asks.push('Asked about: hotel/flight/visa'); if (!got) { other(); return; } }
    if (GROUP.test(tn)) { if (asks.indexOf('Group trip') < 0) asks.push('Group trip'); if (S.who === 'couple' && !p.who) delete S.who; if (!S.region || !got) { group(); return; } bot(T('Group' + (S.pax > 9 ? ' (' + S.pax + ' लोग)' : '') + ' का rate उसके size, गाड़ी और होटल से बनता है, इसलिए टीम custom quote देती है। गाइड: ', 'For a group' + (S.pax > 9 ? ' of ' + S.pax : '') + ', the rate depends on size, vehicle and hotel, so our team sends a custom quote. Guide: ') + '<a href="/manali-group-trip/">' + T('10–40 लोगों की group trip', 'group trips for 10–40 people') + '</a>.'); }
    if (CHEAP.test(tn) && !p.bud) { cheapQ = true; if (!got) { tripReply(); return; } }
    if (it === 'pay') { pay(); return; }
    if (it === 'trust') { trust(); return; }
    if (it === 'price' && !got && !shown.length) { bot(T('हमारी trips पर जो <b>“शुरुआत ₹”</b> लिखा है वो published starting price है; पक्का rate तारीख़, होटल और गाड़ी से तय होता है। बताइए कहाँ और कितने दिन — मैं trips और उनके rate दिखाती हूँ।', 'The <b>“from ₹”</b> on our trips is the published starting price; the final rate depends on dates, hotel and vehicle. Tell me where and for how many days and I’ll show trips with their prices.')); chips([{ t: '🏔 ' + T('हिमाचल', 'Himachal'), say: 'Himachal' }, { t: T('कश्मीर', 'Kashmir'), say: 'Kashmir' }, { t: T('गोवा', 'Goa'), say: 'Goa' }, { t: T('Rate WhatsApp पर', 'Rate on WhatsApp'), act: 'lead', cls: 'p' }]); return; }
    if (it === 'price' && !got) { leadAsk(); return; }
    if (it === 'weather') { jump('himachal-weather', T('Himachal का live मौसम (Shimla, Manali, Lahaul, Dharamshala, Dalhousie) यहीं homepage पर है — मैं वहाँ ले चलती हूँ।', 'Live Himachal weather (Shimla, Manali, Lahaul, Dharamshala, Dalhousie) is right here on the page — taking you there.')); return; }
    if (it === 'snownow') { jump('nz-snow', T('अगले 7 दिन में कहाँ बर्फ़ गिर सकती है — हमारा <b>Snow Radar</b> देखिए, वहाँ WhatsApp snow alert भी ले सकते हैं।', 'See where fresh snow is forecast in the next 7 days on our <b>Snow Radar</b> — you can also get a WhatsApp snow alert there.')); return; }
    if (gd) showGuide(gd, got);
    if (!got && gd) return;
    if (!got) { unknown(); return; }
    priceQ = it === 'price';
    tripReply();
  }
  /* problem with a trip already booked: no sales talk, straight to a person */
  var HELP = /complain|शिकायत|shikayat|\bmy (?:booking|driver)\b|(?:meri|mera|mere|मेरी|मेरा|मेरे) (?:booking|बुकिंग|driver|ड्राइवर)|booked (?:a trip |a cab )?with (?:you|suzu)|(?:driver|cab|taxi|gaadi|hotel|room|ड्राइवर|गाड़ी|होटल|कमरा) .{0,20}(?:did ?n.?t|did not|has not|not come|nahi a|nahin a|\blate\b|problem|issue|dirty|ganda|kharab|नहीं आ|ख़?राब|गंदा)|booking (?:id|ref|number|status)|refund (?:status|nahi|not)|stranded|we are stuck|फँस गए|फंस गए|emergency|इमरजेंसी/;
  function help() {
    if (asks.indexOf('EXISTING BOOKING / HELP') < 0) asks.push('EXISTING BOOKING / HELP'); helpQ = true;
    ev('suzu_assistant', { step: 'message', intent: 'help' });
    var can = /cancel|कैंसल|रद्द|refund|रिफंड/.test(norm(said[said.length - 1]));
    bot(T('आपकी booking में मदद हमारी टीम करेगी 🙏 सबसे जल्दी <b>कॉल</b> से होगा: ' + PHONE + ' (24 घंटे, ट्रिप के दौरान भी)। नाम, तारीख़ और booking details तैयार रखिए।', 'Our team will help with your booking 🙏 The fastest way is to <b>call</b> ' + PHONE + ' (lines open 24 hours, also during your trip). Keep your name, travel date and booking details ready.') + (can ? '<br>' + T('नियम: advance non-refundable है, पर 6 महीने में एक बार तारीख़ बदल सकते हैं — ', 'The rule: the advance is non-refundable, but you can change the date once within 6 months — ') + '<a href="/cancellation-and-refund-policy/">' + T('Cancellation policy', 'Cancellation policy') + '</a>.' : ''));
    chips([{ t: '📞 ' + T('अभी कॉल करें', 'Call now'), href: TEL, cls: 'p' }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }, { t: T('मुझे कॉल करें', 'Call me back'), act: 'lead' }]);
  }
  /* the guest typed a phone number: that is the lead. Keep any trip details from the same message. */
  function gotPhone(pn, text) {
    var dg = pn.ph.replace(/\D/g, ''), t = norm(pn.rest);
    if (WA.slice(-10) === dg || PHONE.replace(/\D/g, '').slice(-10) === dg) { contact(); return; }
    if (intent(pn.rest) === 'cab') { var cm = cabMatch(pn.rest); if (cm.from || (!cabReq && cm.url !== '/cabs/')) { lastCab = true; helpQ = false; cab(cm, 1); } else if (!cabReq) { lastCab = true; cabReq = 'route not given (/cabs/)'; } }
    if (lastCab && cabReq && carWord(pn.rest)) cabCar = carWord(pn.rest);
    var dw = (lastCab && cabReq) ? dayWord(pn.rest) : ''; if (dw) cabDay = dw; else absorb(parse(pn.rest));
    if (HELP.test(t)) { helpQ = true; if (asks.indexOf('EXISTING BOOKING / HELP') < 0) asks.push('EXISTING BOOKING / HELP'); }
    var nm = /(?:my name is|name is|name|this is|i am|i'm|mera naam|मेरा नाम|naam|नाम)[ :-]+([a-zऀ-ॿ]+(?: [a-zऀ-ॿ]+)?)/i.exec(pn.rest.replace(/[,.|]/g, ' , ')), n = nm ? nm[1] : '';
    if (!n) { var w = pn.rest.replace(/[^A-Za-zऀ-ॿ ]/g, ' ').trim().split(/\s+/); if (w[0] && w.length < 3 && !NOTNAME.test(norm(pn.rest)) && !intent(pn.rest) && !Object.keys(parse(pn.rest)).length) n = w.join(' '); }
    n = n.split(' '); if (NOTNAME.test(' ' + n[0].toLowerCase() + ' ')) n = []; else if (n[1] && NOTNAME.test(' ' + n[1].toLowerCase() + ' ')) n.length = 1;
    n = n.join(' ').slice(0, 60); if (n && (cabMatch(n).from || parse(n).region)) n = '';
    ev('suzu_assistant', { step: 'message', intent: 'phone' });
    if (leadSent) { leadAsk(); return; }
    thanksLead(n, sendLead(n, pn.ph), pn.ph);
    if (!S.region && !lastCab && !helpQ) { bot(T('टीम सही plan भेज सके, इसके लिए बताइए — कहाँ, कब और कितने दिन? फिर हरे बटन से WhatsApp पर भेज दीजिए।', 'To help the team plan it right — where, when and for how many days? Then send it with the green WhatsApp button.')); chips([{ t: '🏔 ' + T('हिमाचल', 'Himachal'), say: 'Himachal' }, { t: T('कश्मीर', 'Kashmir'), say: 'Kashmir' }, { t: T('गोवा', 'Goa'), say: 'Goa' }]); }
  }
  var helpQ = false, NOTNAME = / (?:my|mera|meri|mobile|phone|number|no|num|contact|whatsapp|call|me|on|at|is|hai|h|ye|yeh|this|it|here|se|par|pe|pls|please|karo|kare|karna|kijiye|and|or|aur|from|ok|okay|yes|haan|ha|hi|hello|sir|madam|ji|after|before|pm|am|the|for|नंबर|फ़ोन|फोन|कॉल|मेरा|है|पर|करें|करो|और|व्हाट्सएप|हाँ|जी|this|interested|want|need|looking|going|planning|in|to|of|a|an|not|very|coming|traveling|travelling|new|just|also|only|मैं|में|से|को|का|की) /;
  function thanksLead(nm, ref, ph) {
    var hi = nm ? ' ' + esc(nm.split(' ')[0]) : '';
    bot(helpQ ? T('धन्यवाद' + hi + '! 🙏 नंबर मिल गया: <b>' + esc(ph) + '</b> (Ref <b>' + ref + '</b>). टीम आपसे संपर्क करेगी; जल्दी हो तो सीधे कॉल कीजिए।', 'Thank you' + hi + '! 🙏 We have your number: <b>' + esc(ph) + '</b> (Ref <b>' + ref + '</b>). Our team will contact you; if it is urgent, please call now.')
      : T('धन्यवाद' + hi + '! 🙏 आपकी request मिल गई: <b>' + esc(ph) + '</b> (Ref <b>' + ref + '</b>). हमारी टीम जल्द ही WhatsApp पर ' + (lastCab ? 'fare' : 'itinerary और rate') + ' भेजेगी।', 'Thank you' + hi + '! 🙏 Request received: <b>' + esc(ph) + '</b> (Ref <b>' + ref + '</b>). Our team will WhatsApp you the ' + (lastCab ? 'fare' : 'itinerary and rate') + ' shortly.'));
    chips([{ t: T('अभी WhatsApp पर बात करें', 'Chat on WhatsApp now'), href: waLink(), cls: 'wa' }, { t: '📞 ' + T('कॉल करें', 'Call us'), href: TEL }]);
  }
  function absorb(p) {
    var got = 0;
    if (p.region && S.region && p.region !== S.region) {
      if (summaryTags().length) prev.push(summaryTags().join(', '));
      carryM = (S.month && !p.month && !p.season) ? S.month : 0;
      delete S.place; delete S.days; delete S.bud; if (S.who && S.who !== 'family' && S.who !== 'couple') delete S.who;
      asked.days = asked.who = 0;
    }
    if (p.region && !p.place && p.region === S.region && S.place) { delete S.place; delete S.near; }
    if ((p.place && !p.near) || (p.region && S.region && p.region !== S.region)) delete S.near;
    if (p.region) { lastCab = false; helpQ = false; }
    if (p.month && !p.date) delete S.date;
    if (p.who && p.who !== 'family' && !p.senior) delete S.senior;
    Object.keys(p).forEach(function (k) { S[k] = p[k]; got++; });
    if (p.month) { carryM = 0; delete S.season; }
    if (p.season) { delete S.month; delete S.date; carryM = 0; }
    return got;
  }
  /* ---------- questions: short honest answer + the live page (v1.15) ---------- */
  /* [words, names, weather page, best-time page, snowfall page] */
  var KB = '/india-tours/best-time-to-visit-kashmir/', HB = '/india-tours/best-time-to-visit-himachal/', HS = '/himachal-snowfall-winter-2026-27/', US = '/uttarakhand-snowfall/';
  var PI = [[/gulmarg|गुलमर्ग/, ['गुलमर्ग', 'Gulmarg'], '/weather/gulmarg/', '/best-time-to-visit-gulmarg/', '/gulmarg-snowfall/'], [/pahalgam|पहलगाम/, ['पहलगाम', 'Pahalgam'], '/weather/pahalgam/', KB, '/pahalgam-snowfall/'], [/sonmarg|sonamarg|सोनमर्ग/, ['सोनमर्ग', 'Sonmarg'], '/weather/sonmarg/', KB, '/sonmarg-snowfall/'],
    [/vaishno|वैष्णो|katra|कटरा/, ['वैष्णो देवी', 'Vaishno Devi'], '/vaishno-devi-weather/', '', ''], [/srinagar|श्रीनगर/, ['श्रीनगर', 'Srinagar'], '/weather/srinagar/', KB, '/kashmir-snowfall/'], [/kashmir|कश्मीर/, ['कश्मीर', 'Kashmir'], '/weather/kashmir/', KB, '/kashmir-snowfall/'],
    [/spiti|स्पीति|kaza|काज़ा/, ['स्पीति', 'Spiti'], '/weather/kaza/', '/best-time-to-visit-spiti-valley/', HS], [/kufri|कुफरी/, ['कुफरी', 'Kufri'], '/weather/kufri/', '/best-time-to-visit-shimla/', '/kufri-snowfall/'], [/kasol|कसोल/, ['कसोल', 'Kasol'], '/weather/kasol/', HB, HS], [/kasauli|कसौली/, ['कसौली', 'Kasauli'], '/weather/himachal/', HB, '/kasauli-snowfall/'],
    [/manali|मनाली|solang|सोलंग/, ['मनाली', 'Manali'], '/weather/manali/', '/best-time-to-visit-manali/', '/manali-snowfall-prediction/'], [/shimla|शिमला/, ['शिमला', 'Shimla'], '/weather/shimla/', '/best-time-to-visit-shimla/', '/shimla-snowfall/'], [/dharamshala|dharamsala|धर्मशाला|mcleod|मैक्लोड/, ['धर्मशाला', 'Dharamshala'], '/weather/dharamshala/', '/best-time-to-visit-dharamshala/', '/dharamshala-snowfall/'],
    [/dalhousie|डलहौजी|डलहौज़ी|khajjiar|खज्जियार/, ['डलहौजी', 'Dalhousie'], '/weather/dalhousie/', HB, '/dalhousie-snowfall/'], [/himachal|हिमाचल/, ['हिमाचल', 'Himachal'], '/weather/himachal/', HB, HS], [/ladakh|लद्दाख|\bleh\b|लेह|pangong|nubra/, ['लद्दाख', 'Ladakh'], '/weather/leh/', '/best-time-to-visit-ladakh/', ''],
    [/\bauli\b|औली/, ['औली', 'Auli'], '/weather/auli/', '', '/auli-snowfall/'], [/mussoorie|मसूरी/, ['मसूरी', 'Mussoorie'], '/mussoorie-weather/', '', '/mussoorie-snowfall/'], [/nainital|नैनीताल/, ['नैनीताल', 'Nainital'], '/nainital-weather/', '', US], [/rishikesh|ऋषिकेश/, ['ऋषिकेश', 'Rishikesh'], '/rishikesh-weather/', '', ''], [/haridwar|हरिद्वार/, ['हरिद्वार', 'Haridwar'], '/haridwar-weather/', '', ''],
    [/kedarnath|केदारनाथ/, ['केदारनाथ', 'Kedarnath'], '/kedarnath-weather/', '', ''], [/badrinath|बद्रीनाथ/, ['बद्रीनाथ', 'Badrinath'], '/badrinath-weather/', '', ''], [/uttarakhand|उत्तराखंड/, ['उत्तराखंड', 'Uttarakhand'], '/uttarakhand-weather/', '', US]]
    .concat([[/\bgoa\b|गोवा/, ['गोवा', 'Goa'], 'goa'], [/kerala|केरल|munnar|alleppey/, ['केरल', 'Kerala'], 'kerala'], [/jaisalmer|जैसलमेर/, ['जैसलमेर', 'Jaisalmer'], 'jaisalmer'], [/udaipur|उदयपुर/, ['उदयपुर', 'Udaipur'], 'udaipur'], [/golden triangle|\bagra\b|आगरा/, ['Golden Triangle', 'Golden Triangle'], 'golden-triangle'], [/jaipur|जयपुर/, ['जयपुर', 'Jaipur'], 'jaipur'], [/rajasthan|राजस्थान/, ['राजस्थान', 'Rajasthan'], 'rajasthan'], [/varanasi|वाराणसी|kashi|काशी|banaras|बनारस/, ['वाराणसी', 'Varanasi'], 'varanasi'], [/amritsar|अमृतसर/, ['अमृतसर', 'Amritsar'], 'amritsar'], [/andaman|अंडमान/, ['अंडमान', 'Andaman'], 'andaman'], [/darjeeling|दार्जिलिंग/, ['दार्जिलिंग', 'Darjeeling'], 'darjeeling']].map(function (x) { var u = '/best-time-to-visit-' + x[2] + '/'; return [x[0], x[1], u, u, '']; }));
  function lk(u, hi, en) { return '<a href="' + u + '">' + T(hi, en) + '</a>'; }
  /* answer + chips; keeps the place/month the guest mentioned so "Show trips" works */
  function tell(text, topic, url, html, opt) {
    opt = opt || {}; var p = opt.keep ? {} : parse(text); absorb(p);
    ev('suzu_assistant', { step: 'message', intent: 'info', topic: topic });
    var a = 'Question: ' + topic + (url ? ' (' + url + ')' : ''); if (asks.indexOf(a) < 0) asks.push(a);
    bot(html, opt.after);
    if (p.region && (p.days || p.bud)) { tripReply(); return true; } /* a question inside a full trip ask: answer it and still show trips */
    var c = []; if (url) c.push({ t: '📖 ' + T('पूरा पेज खोलें', 'Open the page'), href: url });
    if (S.region) c.push({ t: '🧳 ' + T(RNAME[S.region][0] + ' की trips', RNAME[S.region][1] + ' trips'), act: 'trips' }); else if (!opt.nochips) c.push({ t: '🏔 ' + T('हिमाचल', 'Himachal'), say: 'Himachal' }, { t: T('कश्मीर', 'Kashmir'), say: 'Kashmir' });
    chips((opt.chips || []).concat(c, [{ t: T('टीम से पूछें', 'Ask the team'), act: 'lead', cls: 'p' }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }]));
    return true;
  }
  function info(text, it) {
    var t = norm(text), x = null, i, u, n, p = parse(text);
    for (i = 0; i < PI.length; i++) if (PI[i][0].test(t)) { x = PI[i]; break; }
    n = x ? T(x[1][0], x[1][1]) : '';
    if (/robot|रोबोट|\bbot\b|चैटबॉट|are you (?:a |an )?(?:human|real|ai|person|machine)|who are you|(?:tum|aap|ap) (?:kaun|insaan)|कौन हो|इंसान हो|insaan ho/.test(t)) return tell(text, 'who is Suzu', '', T('मैं <b>Suzu</b> हूँ — Suzu Travels की website की automatic assistant, इंसान नहीं। 🙂 Trips, टैक्सी, मौसम और booking के सवालों में मदद करती हूँ; rate और booking हमारी असली टीम करती है: ' + PHONE + '.', 'I’m <b>Suzu</b>, the automated assistant on the Suzu Travels website — not a human. 🙂 I help with trips, taxis, weather and booking questions; rates and bookings are handled by our real team: ' + PHONE + '.'), { keep: 1 });
    if (it === 'contact' || it === 'human' || it === 'trust') return false;
    if (/\bemi\b|ईएमआई|inst?all?ment|\bkisht|किस्त|pay later/.test(t)) return tell(text, 'EMI', '/payment/', T('EMI का option हमारी website पर नहीं लिखा है, इसलिए मैं वादा नहीं कर सकती — टीम से पक्का पूछ लीजिए। अभी तरीका ये है: छोटा token advance देकर rate lock, बाकी रकम ट्रिप से पहले; Razorpay, bank या UPI से — ', 'EMI isn’t listed as an option on our website, so I can’t promise it — please check with our team. Today it works like this: a small token advance locks your rate and the balance is paid before the trip, by Razorpay, bank or UPI — ') + lk('/payment/', 'Payment page', 'Payment page') + '.', { keep: 1 });
    if (/discount|डिस्काउंट|छूट|coupon|कूपन|\boffers\b|any offer|koi offer|offer (?:hai|chal)|ऑफर|negotiab|(?:rate|price|paise|daam) (?:thod[ai] )?kam/.test(t)) return tell(text, 'discount', '', T('मैं chat में discount का वादा नहीं करती 🙏 — trips पर लिखा <b>“शुरुआत ₹”</b> published starting price है, और पक्का rate तारीख़, होटल और गाड़ी से तय होता है। तारीख़ और लोगों की गिनती बताइए, टीम आपकी dates का best rate WhatsApp कर देगी।', 'I can’t promise a discount in chat 🙏 — the <b>“from ₹”</b> on our trips is the published starting price, and the final rate depends on dates, hotel and vehicle. Share your dates and group size and our team will WhatsApp the best rate for them.'), { chips: [{ t: '💰 ' + T('सबसे कम rate वाली trips', 'Lowest-priced trips'), say: T('सबसे सस्ती trips', 'cheapest trips') }], nochips: 1 });
    if (/permit|परमिट|\bilp\b|\belp\b/.test(t)) {
      u = /rohtang|रोहतांग/.test(t) ? ['/rohtang-pass-permit-himachal-road-status/', 'रोहतांग', 'Rohtang'] : /ladakh|लद्दाख|\bleh\b|लेह|pangong|nubra/.test(t) ? ['/ladakh-permit/', 'लद्दाख', 'Ladakh'] : /sikkim|सिक्किम|nathu|gangtok/.test(t) ? ['/sikkim-permit/', 'सिक्किम', 'Sikkim'] : /arunachal|अरुणाचल|tawang/.test(t) ? ['/arunachal-inner-line-permit/', 'अरुणाचल', 'Arunachal'] : /lakshadweep|लक्षद्वीप/.test(t) ? ['/lakshadweep-permit/', 'लक्षद्वीप', 'Lakshadweep'] : null;
      if (u) return tell(text, u[2] + ' permit', u[0], T(u[1] + ' permit — किसे चाहिए, fee और apply कैसे करें, सब यहाँ: ', u[2] + ' permit — who needs it, the fee and how to apply: ') + lk(u[0], u[1] + ' permit गाइड', u[2] + ' permit guide') + '.');
    }
    if (/rohtang|रोहतांग/.test(t) && /open|khul|close|band\b|status|\bkab\b|खुल|बंद|कब/.test(t)) { u = '/rohtang-pass-permit-himachal-road-status/'; return tell(text, 'Rohtang status', u, T('रोहतांग पास सर्दियों में बर्फ़ की वजह से बंद रहता है। आज की road status, खुलने का समय और permit के नियम: ', 'Rohtang Pass stays closed by snow in winter. Latest road status, usual opening time and permit rules: ') + lk(u, 'रोहतांग status', 'Rohtang status') + T('। सर्दी में बर्फ़ के लिए ', '. For snow in winter, see ') + lk('/adventure/atal-tunnel-sissu-snow-trip/', 'अटल टनल – सिस्सू', 'Atal Tunnel – Sissu') + T(' देखिए।', '.')); }
    if (/(?:kedarnath|badrinath|gangotri|yamunotri|char ?dham|केदारनाथ|बद्रीनाथ|चार ?धाम|गंगोत्री|यमुनोत्री)/.test(t) && /khul|\bopen|closing|\bdates?\b|खुल|बंद|कपाट|kapat/.test(t)) { u = '/pilgrimage-tours/char-dham-yatra/'; return tell(text, 'Char Dham opening dates', u, T('कपाट खुलने की तारीख़ हर साल मंदिर समिति घोषित करती है (आम तौर पर अप्रैल–मई)। ताज़ा घोषित तारीख़ें और registration यहाँ: ', 'The temple committees announce the opening dates each year (usually April–May). The latest announced dates and registration are here: ') + lk(u, 'चार धाम यात्रा गाइड', 'Char Dham Yatra guide') + '.'); }
    if (/volvo|वोल्वो|\bbus\b|\bबस (?:से|टिकट|में)/.test(t) && p.region === 'himachal') { u = '/manali-volvo-package/'; return tell(text, 'Volvo / bus', u, T('हमारे fixed packages private car से चलते हैं, Volvo से नहीं। Volvo से आना हो तो हम customised plan बनाते हैं — होटल और local cab आपकी bus के हिसाब से। पूरी जानकारी: ', 'Our fixed packages use a private car, not the Volvo. If you come by Volvo we make a customised plan — hotel and local cab around your bus. Details: ') + lk(u, 'मनाली Volvo package', 'Manali Volvo package') + '.'); }
    if (/what to (?:pack|wear|carry|bring)|packing|which clothes|kapd[ea]|कपड़े|क्या पहन|kya pehn|kya le(?:kar)? ja/.test(t)) { u = p.region === 'ladakh' ? '/complete-ladakh-packing-list-essential-gear-for-a-safe-high-altitude-trip/' : /himachal|kashmir|uttarakhand/.test(p.region || S.region || '') && !(p.month > 3 && p.month < 11) ? '/what-to-wear-in-manali-in-winter/' : '/india-packing-list/'; return tell(text, 'packing', u, T('क्या पहनें और क्या पैक करें, पूरी list यहाँ: ', 'What to wear and pack, full list here: ') + (/manali/.test(u) ? lk(u, 'पहाड़ों की सर्दी के कपड़े (मनाली, दिसंबर–फ़रवरी)', 'Mountain winter clothes (Manali, Dec–Feb)') : /ladakh/.test(u) ? lk(u, 'लद्दाख packing list', 'Ladakh packing list') : lk(u, 'मौसम और region के हिसाब से packing list', 'Packing list by season and region')) + '.'); }
    if (/\bgst\b|जीएसटी|\binvoice\b|इनवॉइस|\bbill\b/.test(t)) return tell(text, 'GST invoice', '/payment/', T('हाँ, GST invoice मिल जाता है — booking के समय बता दीजिए। Suzu Travels GST-registered है, और GST उतना ही लगता है जितना आपकी quotation में लिखा हो। ', 'Yes, a GST invoice is available on request — just tell us when you book. Suzu Travels is GST-registered, and GST is charged as shown in your quotation. ') + lk('/terms-and-conditions/', 'Terms', 'Terms') + ' · ' + lk('/certificates/', 'certificates', 'certificates') + '.', { keep: 1 });
    if (/pickup|pick up|पिकअप/.test(t) && it !== 'cab') return tell(text, 'pickup point', '', T('Pickup हर trip में अलग है: trip card पर लिखा होता है कि वो कहाँ से शुरू होती है (जैसे Delhi या Chandigarh)। किसी और शहर से आना हो तो बताइए — टीम उसी हिसाब से plan और rate देगी।', 'Pickup differs by trip: each trip card shows where it starts (for example Delhi or Chandigarh). Coming from another city? Tell me, and our team will plan and quote for it.'));
    if (/(?:kitne|कितने) (?:din|दिन)|how many days|how long (?:is|do|should)/.test(t) && !p.days && p.region) { u = { himachal: '/india-tours/himachal-10-day-itinerary/', kashmir: '/india-tours/kashmir-7-day-itinerary/', rajasthan: '/rajasthan-itinerary-7-days/', goa: '/goa-itinerary-3-days/' }[p.region]; var ct = {}, dm = 0, dr = TRIPS.filter(function (k) { return k.region === p.region && k.days; }).map(function (k) { return k.days; }).sort(function (a, b) { return a - b; });
      dr.forEach(function (k) { ct[k] = (ct[k] || 0) + 1; if (!dm || ct[k] > ct[dm]) dm = k; });
      if (dr.length) return tell(text, 'how many days', u || '', T('<b>' + RNAME[p.region][0] + '</b> की हमारी trips ' + dr[0] + ' से ' + dr[dr.length - 1] + ' दिन की हैं; सबसे आम trip ' + dm + ' दिन की है। अपने दिन चुनिए, मैं सही trips दिखाती हूँ।', 'Our <b>' + RNAME[p.region][1] + '</b> trips run from ' + dr[0] + ' to ' + dr[dr.length - 1] + ' days, most often ' + dm + ' days. Pick your days and I’ll show the trips that fit.') + (u ? ' ' + T('दिन-वार उदाहरण: ', 'A day-by-day example: ') + lk(u, 'itinerary देखें', 'see the itinerary') + '.' : ''), { chips: [{ t: '3–4 ' + T('दिन', 'days'), say: '4 days' }, { t: '5–6 ' + T('दिन', 'days'), say: '6 days' }, { t: '7–9 ' + T('दिन', 'days'), say: '8 days' }] }); }
    if (/\bsafe\b|safety|सुरक्षित|surakshit/.test(t)) {
      if (/suzu|company|payment|advance|booking/.test(t)) { trust(); return true; }
      var fem = /female|women|woman|girl|lad(?:y|ies)|महिला|लड़की|solo|akeli|अकेली/.test(t), wt = fem && TRIPS.filter(function (k) { return k.slug === 'women-kashmir'; });
      u = fem ? '/india-tours/is-india-safe-for-solo-female-travellers/' : p.region === 'kashmir' ? '/is-kashmir-safe-to-visit/' : '/is-india-safe-for-tourists/';
      return tell(text, 'safety', u, (fem ? T('अच्छा सवाल। Solo / महिला travellers के लिए हमारी ईमानदार गाइड: ', 'Good question. Our honest guide for solo and women travellers: ') : T('अच्छा सवाल। मौजूदा हालात और सावधानियाँ हमारी ईमानदार गाइड में: ', 'Good question. Current situation and precautions, in our honest guide: ')) + lk(u, 'safety गाइड', 'safety guide') + '. ' + T('हमारी टीम का फ़ोन ट्रिप के दौरान भी 24 घंटे चालू रहता है।', 'Our phone line is open 24 hours, also during your trip.') + (wt && wt.length ? ' ' + T('हमारी एक women-only trip भी है:', 'We also have a women-only trip:') : ''), { after: wt && wt.length ? function () { add(cards(wt)); } : null });
    }
    if (/\bjain\b|जैन/.test(t)) { u = '/jain-tour-packages/'; return tell(text, 'Jain food', u, T('हाँ, हम Jain food के साथ trips plan करते हैं: ', 'Yes, we plan trips with Jain food: ') + lk(u, 'Jain tour packages', 'Jain tour packages') + '.'); }
    if (/\bveg\b|vegetarian|\bfood\b|\bmeals?\b|khana\b|breakfast|\bdinner\b|nashta|खाना|भोजन|नाश्ता|शाकाहारी/.test(t)) return tell(text, 'meals', '', T('खाना हर trip में अलग है: कौन से meals शामिल हैं ये trip के page और आपकी लिखित confirmation में साफ़ लिखा होता है। Pure veg चाहिए तो टीम को पहले बता दीजिए, वो उसी हिसाब से होटल देखेगी।', 'Meals differ by trip: the trip page and your written confirmation say exactly which ones are included. If you need pure veg, tell our team before booking so they can choose hotels for it.') + (/himachali|local|हिमाचली/.test(t) ? ' ' + lk('/himachali-food/', 'हिमाचली खाना गाइड', 'Himachali food guide') + '.' : ''));
    if (/what(?:'s| is| all is)? (?:all )?included|inclusions?|exclusions?|\bincludes?\b|\bincluded\b|all inclusive|kya kya (?:milega|included|shamil)|(?:package|पैकेज) (?:me|mein|में) (?:kya|क्या)|क्या[- ]क्या (?:मिलेगा|शामिल)|शामिल (?:है|हैं)|included (?:hai|h|he)\b/.test(t) && !OTHER.test(t)) return tell(text, 'inclusions', '', T('हर Suzu package में <b>verified होटल, पूरे रूट के लिए गाड़ी (transport), itinerary के हिसाब से sightseeing और एक dedicated tour manager</b> शामिल हैं। खाना और बाकी चीज़ें हर trip में अलग हैं — trip के page और आपकी लिखित quotation में साफ़ लिखा होता है कि क्या शामिल है और क्या नहीं।', 'Every Suzu package includes <b>verified hotels, transport for the whole route, sightseeing as per the itinerary and a dedicated tour manager</b>. Meals and other extras differ by trip — the trip page and your written quotation list exactly what is and isn’t included.'), { keep: 1 });
    if (/\bhotels?\b|होटल|\bstay\b|\brooms?\b|kamra|कमरा|resort|रिसॉर्ट|homestay|होमस्टे|\d ?star|स्टार/.test(t) && /kaisa|kaise|kaisi|kaun|which|what|category|type|quality|star|stand[ae]rd|deluxe|luxury|budget|level|good|ach+h?a|अच्छ|कैसा|कैसे|कैसी|कौन|डीलक्स|लग्ज़?री/.test(t) && (!OTHER.test(t) || /deluxe|luxury|\d ?star|resort|homestay|डीलक्स/.test(t))) { var hc = /luxury|लग्ज़?री|5 ?star|resort|रिसॉर्ट/.test(t) ? 'Luxury' : /super ?deluxe|4 ?star/.test(t) ? 'Super Deluxe' : /deluxe|डीलक्स|3 ?star/.test(t) ? 'Deluxe' : /homestay|होमस्टे|camp/.test(t) ? 'Homestay / camp' : /budget|sasta|सस्ता|2 ?star/.test(t) ? 'Budget' : '';
      return tell(text, 'hotel category' + (hc ? ': ' + hc : ''), '', T('होटल हमारी टीम के verified होते हैं, और level आप चुनते हैं: <b>Budget</b> (साफ़ 2★/3★), <b>Deluxe</b> (अच्छा 3★), <b>Super Deluxe</b> (4★), <b>Luxury</b> (5★ / resorts) या <b>homestay और camps</b>। Trip पर लिखा “शुरुआत ₹” starting price है; होटल का level बदलने से rate बदलता है, और quotation में होटलों के नाम लिखे होते हैं।', 'Our hotels are verified by our team, and you choose the level: <b>Budget</b> (clean 2★/3★), <b>Deluxe</b> (good 3★), <b>Super Deluxe</b> (4★), <b>Luxury</b> (5★ / resorts) or <b>homestays & camps</b>. The “from ₹” on a trip is its starting price; a different hotel level changes the rate, and your quotation names the hotels.') + (hc ? T(' नोट किया: <b>' + hc + '</b>।', ' Noted: <b>' + hc + '</b>.') : '')); }
    if (/tour manager|टूर मैनेजर|tour leader|(?:provide|give|have|get|with|local|personal|tour|sightseeing|english|hindi|any|koi|a)\s(?:\S+\s)?guides?\b(?!\s?(?:page|book))|\bguides?\s?(?:provide|milega|milta|hoga|chahiye|available|included|charges?|cost|saath|sath|ke saath|with us)|गाइड (?:मिलेगा|मिलता|होगा|चाहिए|साथ|देते)/.test(t) && !/travel guide|ट्रैवल गाइड/.test(t)) return tell(text, 'guide / tour manager', '', T('हर Suzu trip के साथ एक <b>dedicated tour manager</b> होता है — booking से वापसी तक आपका contact, और ट्रिप के दौरान हमारा फ़ोन 24 घंटे चालू रहता है। किसी खास जगह (किला, मंदिर, ट्रेक) पर local guide चाहिए तो टीम को बताइए — वो बता देंगे कि जुड़ सकता है या नहीं और उसका खर्च।', 'Every Suzu trip comes with a <b>dedicated tour manager</b> — your contact from booking until you are back, and our phone line is open 24 hours during the trip. Want a local guide at a particular place (a fort, temple or trek)? Tell our team — they’ll confirm whether it can be added and what it costs.'));
    if (it === 'weather' && x && (p.month || !/^\/weather\/(?:manali|shimla|dharamshala|dalhousie|himachal)\//.test(x[2]))) return tell(text, x[1][1] + ' weather', x[2], T('<b>' + n + '</b> का मौसम: ', '<b>' + n + '</b> weather: ') + lk(x[2], n + ' — मौसम और तापमान', n + ' weather and temperature') + '.');
    if (/best (?:time|month|season)|right time|which month|sahi (?:samay|time)|सही समय|kab jana|kab jaa?(?:ye|en|aye)|कब जाना|कब जाएँ|कब जाएं|कौन ?सा महीना|kaun ?sa (?:month|mahina)/.test(t)) { u = (x && x[3]) || (p.region === 'himachal' ? HB : '/india-tours/best-time-to-visit-india/'); if (!x || !x[3]) n = p.region === 'himachal' ? T('हिमाचल', 'Himachal') : T('भारत', 'India'); return tell(text, 'best time ' + (x ? x[1][1] : ''), u, T('<b>' + n + '</b> कब जाएँ — मौसम और भीड़, महीने के हिसाब से: ', 'When to visit <b>' + n + '</b> — weather and crowds, month by month: ') + lk(u, n + ' का सही समय', 'Best time to visit ' + n) + '.'); }
    if (x && x[4] && /snow|\bba?ra?f\b|baraf|बर्फ/.test(t) && /\bkya\b|\bkab\b|is there|will |\bnow\b|\babhi\b|today|\baaj\b|when|chance|forecast|predict|mil(?:eg|ti|ta)|क्या|कब|अभी|आज|मिलेग/.test(t)) return tell(text, x[1][1] + ' snowfall', x[4], T('<b>' + n + '</b> में बर्फ़ — कब गिरती है और ताज़ा हाल: ', 'Snow in <b>' + n + '</b> — when it falls and the latest picture: ') + lk(x[4], n + ' snowfall गाइड', n + ' snowfall guide') + T('। बर्फ़ की गारंटी कोई नहीं दे सकता, इसलिए जाने से पहले forecast देख लीजिए।', '. Nobody can guarantee snow, so check the forecast before you travel.'), p.region === 'himachal' ? { chips: [{ t: '❄️ Snow Radar', act: 'radar' }] } : {});
    if (!p.region && !p.days && !p.month && !tourMatch(text) && !abroadMatch(text) && !noTrip(text) && /itinerary|\bpdf\b|brochure|quotation|\bquote\b|day ?wise|इटिनरेरी|(?:plan|details?|प्लान|डिटेल) (?:bhej|send|भेज)|send (?:me )?(?:the |a )?(?:plan|details)/.test(t)) {
      if (S.region || picked) { if (leadSent) { leadAsk(); return true; } bot(T('ज़रूर 👍 नाम और WhatsApp नंबर दीजिए — टीम दिन-वार itinerary और rate भेज देगी।', 'Sure 👍 Share your name and WhatsApp number — our team will send the day-wise itinerary and rate.')); leadForm(); return true; }
      return tell(text, 'itinerary', '', T('ज़रूर 👍 टीम दिन-वार itinerary WhatsApp पर भेजती है। पहले बताइए — कहाँ, कब और कितने दिन?', 'Sure 👍 Our team sends the day-wise itinerary on WhatsApp. First tell me — where, when and how many days?'));
    }
    return false;
  }
  function event(g) {
    delete guidesShown[g.url]; showGuide(g, 1);
    bot(T('इस छुट्टी में कहाँ जाना चाहेंगे? जगह चुनिए, मैं trips दिखाती हूँ।', 'Where would you like to go for it? Pick a place and I’ll show trips.'));
    chips([{ t: '🏔 ' + T('हिमाचल', 'Himachal'), say: 'Himachal' }, { t: T('कश्मीर', 'Kashmir'), say: 'Kashmir' }, { t: T('राजस्थान', 'Rajasthan'), say: 'Rajasthan' }, { t: T('गोवा', 'Goa'), say: 'Goa' }, { t: T('टीम से पूछें', 'Ask the team'), act: 'lead', cls: 'p' }]);
  }
  var priceQ = false, spotQ = '', cheapQ = false;
  var UKTREK = /kedarkantha|केदारकांठा|केदारकंठा|har ?ki ?dun|हर की दून|valley of flowers|फूलों की घाटी|tungnath|तुंगनाथ|brahmatal|ब्रह्मताल|dayara|दयारा/;
  var UKTN = { kedarkantha: ['केदारकांठा ट्रेक', 'Kedarkantha trek', /केदारकां?ठा/], har: ['हर की दून ट्रेक', 'Har ki Dun trek', /हर की दून/], valley: ['फूलों की घाटी (Valley of Flowers) ट्रेक', 'Valley of Flowers trek', /फूलों की घाटी/], tungnath: ['तुंगनाथ ट्रेक', 'Tungnath trek', /तुंगनाथ/], brahmatal: ['ब्रह्मताल ट्रेक', 'Brahmatal trek', /ब्रह्मताल/], dayara: ['दयारा बुग्याल ट्रेक', 'Dayara Bugyal trek', /दयारा/] };
  function tripReply() {
    var tags = summaryTags();
    bot(T('समझ गई 👍', 'Got it 👍') + '<div class="sa-tags">' + tags.map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</div>');
    if (!TRIPS.length) { leadAsk(); return; }
    var list = best(S).filter(function (tp) { return !S.region || tp.region === S.region; });
    if (!list.length) list = best(S);
    /* "sasta / cheap package": the 3 lowest published “from ₹” prices (region if known) */
    if (cheapQ) { var cl = TRIPS.filter(function (tp) { return tp.price && (!S.region || tp.region === S.region); }).sort(function (a, b) { return a.price - b.price; }).slice(0, 3); if (cl.length) list = cl; }
    var same = shown.length && list.map(function (x) { return x.slug; }).join() === shown.slice(0, list.length).map(function (x) { return x.slug; }).join();
    shown = list;
    var extra = '';
    if (S.month && list[0] && list[0].months && list[0].months.indexOf(S.month) < 0) extra = T(' (इस महीने के लिए हमारी टीम सही रूट बताएगी)', ' (our team will suggest the right route for that month)');
    if (spotQ) extra += T(' — ' + spotQ + ' हमारा fixed package नहीं है; ये trips उसके सबसे पास जाती हैं, टीम बता देगी कि इसे extra दिन में जोड़ा जा सकता है या नहीं', ' — ' + spotQ + ' is not a fixed package of ours; these trips go closest, and our team can tell you if it can be added as an extra day');
    spotQ = '';
    if (cheapQ) extra += T(' — सबसे कम published “शुरुआत ₹” वाली', ' — lowest published “from ₹” first');
    cheapQ = false;
    if (priceQ) extra += T(' — “शुरुआत ₹” published starting price है, पक्का rate तारीख़ और होटल से', ' — “from ₹” is the published starting price; the final rate depends on dates and hotel');
    if (same) bot(T('ऊपर वाली trips अब भी आपके लिए सबसे सही हैं।', 'The trips above still fit you best.'));
    else bot(T('आपके लिए ये ' + list.length + ' trips सबसे सही लगती हैं' + extra + ':', 'These ' + list.length + ' trips fit you best' + extra + ':'), function () { add(cards(list)); });
    /* ask the single most useful missing detail, once */
    priceQ = false;
    if (carryM && S.month === carryM) { var cm = carryM - 1; carryM = 0; bot(T('महीना पिछली बात से रखा है: <b>' + MNH[cm] + '</b> — अलग हो तो बदलिए:', 'I kept the month from before: <b>' + MN[cm] + '</b> — tap to change it:')); var nm2 = new Date().getMonth(), ms2 = [{ t: '✓ ' + T(MNH[cm], MN[cm]), say: MN[cm] }]; for (var j = 0; j < 4 && ms2.length < 4; j++) { var k2 = (nm2 + j) % 12; if (k2 !== cm) ms2.push({ t: T(MNH[k2], MN[k2]), say: MN[k2] }); } chips(ms2); return; }
    if (!S.month && !S.season && !asked.month) { asked.month = 1; bot(T('कब जाने का सोच रहे हैं?', 'When are you planning to go?')); var nm = new Date().getMonth(); var ms = []; for (var i = 0; i < 4; i++) { var k = (nm + i) % 12; ms.push({ t: T(MNH[k], MN[k]), say: MN[k] }); } chips(ms); return; }
    if (!S.days && !asked.days) { asked.days = 1; bot(T('कितने दिन का ट्रिप?', 'How many days?')); chips([{ t: '3–4 ' + T('दिन', 'days'), say: '4 days' }, { t: '5–6 ' + T('दिन', 'days'), say: '6 days' }, { t: '7–9 ' + T('दिन', 'days'), say: '8 days' }, { t: '10+ ' + T('दिन', 'days'), say: '11 days' }]); return; }
    if (!S.who && !asked.who) { asked.who = 1; bot(T('कौन-कौन जा रहा है?', 'Who is travelling?')); chips([{ t: T('फैमिली', 'Family'), say: 'family' }, { t: T('कपल', 'Couple'), say: 'couple' }, { t: T('दोस्त', 'Friends'), say: 'friends' }, { t: T('तीर्थ यात्रा', 'Pilgrimage'), say: 'yatra' }]); return; }
    leadAsk();
  }
  function cards(list) {
    var wrap = el('div', 'sa-cards');
    list.forEach(function (tp) {
      var price = tp.price ? '<span class="pr">' + T('शुरुआत ', 'from ') + inr(tp.price) + ' <small>/' + T('व्यक्ति', 'person') + '</small></span>' : '<span class="pr"><small>' + T('रेट WhatsApp पर, मिनटों में', 'Price on request') + '</small></span>';
      var c = el('div', 'sa-card', '<img src="' + esc(tp.img) + '" alt="' + esc(tp.alt || tp.title) + '" loading="lazy" decoding="async" width="230" height="110"><div class="cb"><b>' + esc(tp.title) + '</b><span class="mt">' + tp.days + 'D/' + tp.nights + 'N · ' + esc(tp.start ? T('से ', 'from ') + tp.start : (tp.regionName || '')) + '</span>' + price +
        '<div class="ab"><button type="button" data-trip="' + esc(tp.slug) + '">' + T('देखें', 'View') + '</button><button type="button" class="p" data-pick="' + esc(tp.slug) + '">' + T('यही चाहिए', 'I like this') + '</button></div></div>');
      wrap.appendChild(c);
    });
    return wrap;
  }
  function moreTrips() {
    var have = shown.map(function (t) { return t.slug; });
    var list = TRIPS.map(function (tp) { return [score(tp, S), tp]; }).sort(function (a, b) { return b[0] - a[0]; }).map(function (x) { return x[1]; }).filter(function (tp) { return have.indexOf(tp.slug) < 0; }).slice(0, 3);
    shown = shown.concat(list);
    bot(T('ये 3 और विकल्प:', '3 more options:'), function () { add(cards(list)); });
    leadAsk(true);
  }
  var picked = '';
  function pickTrip(slug) {
    lastCab = false; helpQ = false;
    var tp = TRIPS.filter(function (x) { return x.slug === slug; })[0]; if (!tp) return;
    picked = tp.title; engaged = true; me(T('मुझे ये पसंद है: ', 'I like: ') + tp.title);
    ev('suzu_assistant', { step: 'pick', slug: slug });
    bot(T('बढ़िया चुनाव! 👌 <b>' + esc(tp.title) + '</b> — आपकी तारीख़ पर होटल, कैब और आज का best rate हमारी टीम WhatsApp पर भेज देगी।', 'Great choice! 👌 <b>' + esc(tp.title) + '</b> — our team will WhatsApp you hotels, cab and today’s best rate for your dates.'));
    leadForm();
  }
  function leadAsk(soft) {
    if (leadSent) { bot(T('आपकी details हमारी टीम के पास हैं — वो जल्द WhatsApp करेंगे। 🙏 ये नई पसंद भी सीधे भेज दीजिए:', 'Our team already has your details — they’ll WhatsApp you shortly. 🙏 Send this new idea to them too:')); chips([{ t: T('WhatsApp पर भेजें', 'Send on WhatsApp'), href: waLink(), cls: 'wa' }]); return; }
    bot(T('क्या मैं आपकी <b>पूरी itinerary और आज का best rate</b> WhatsApp पर भिजवा दूँ? (फ्री, कोई बाध्यता नहीं)', 'Shall I get our team to send you the <b>full itinerary and today’s best rate</b> on WhatsApp? (free, no obligation)'));
    chips([{ t: '✅ ' + T('हाँ, भेजिए', 'Yes, send it'), act: 'lead', cls: 'p' }].concat(soft ? [] : [{ t: T('और विकल्प दिखाएँ', 'Show more options'), act: 'more' }]).concat([{ t: T('WhatsApp पर अभी बात', 'Chat on WhatsApp now'), href: waLink(), cls: 'wa' }]));
  }
  function waText() {
    var t = T('नमस्ते Suzu Travels, मुझे ट्रिप प्लान करनी है। ', 'Hi Suzu Travels, I want to plan a trip. ') + summaryTags().join(', ') + (cabReq ? ' | Cab: ' + cabReq.split(' (')[0] + (cabTag() ? ' · ' + cabTag() : '') : '') + (asks.length ? ' | ' + asks[asks.length - 1].split(' (')[0] : '');
    if (picked) t += ' | ' + picked; else if (shown[0]) t += ' | ' + shown.slice(0, 3).map(function (x) { return x.title; }).join(' / ');
    return t + ' (Suzu Assistant)';
  }
  function waLink() { return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(waText()); }
  function leadForm() {
    if (leadSent) { leadAsk(); return; }
    q = q.then(function () {
      var f = el('form', 'sa-form');
      f.innerHTML = '<label for="sa-nm">' + T('आपका नाम', 'Your name') + '</label><input id="sa-nm" autocomplete="name" maxlength="60">' +
        '<label for="sa-ph">' + T('WhatsApp नंबर', 'WhatsApp number') + '</label><input id="sa-ph" type="tel" inputmode="tel" autocomplete="tel" maxlength="20" placeholder="98xxxxxxxx" aria-describedby="sa-er">' +
        '<p class="er" id="sa-er" role="alert" hidden></p><button type="submit">' + T('Itinerary + best rate भेजें', 'Send me the itinerary + best rate') + '</button><small>' + T('हम सिर्फ़ इसी ट्रिप के लिए संपर्क करेंगे।', 'We only contact you about this trip.') + '</small>';
      f.addEventListener('submit', function (e) {
        e.preventDefault();
        var nm = f.querySelector('#sa-nm').value.trim(), raw = f.querySelector('#sa-ph').value, ph = raw.replace(/\D/g, ''), er = f.querySelector('.er');
        if (/^\s*(?:\+|00)(?!91)/.test(raw)) { ph = '+' + ph.replace(/^00/, ''); if (!/^\+[1-9]\d{7,14}$/.test(ph)) ph = ''; }
        else { if (ph.length === 12 && ph.indexOf('91') === 0) ph = ph.slice(2); if (ph.length === 11 && ph[0] === '0') ph = ph.slice(1); if (!/^[6-9]\d{9}$/.test(ph)) ph = ''; }
        if (!ph) { er.textContent = T('कृपया सही 10 अंकों का WhatsApp नंबर लिखें (विदेश का नंबर + और country code के साथ)।', 'Please enter a valid 10-digit WhatsApp number (outside India: start with + and your country code).'); er.hidden = false; f.querySelector('#sa-ph').setAttribute('aria-invalid', 'true'); f.querySelector('#sa-ph').focus(); return; }
        er.hidden = true; f.querySelector('button').disabled = true;
        var ref = sendLead(nm, ph);
        f.remove(); me((nm ? nm + ' · ' : '') + ph);
        thanksLead(nm, ref, ph);
      });
      add(f);
      setTimeout(function () { var i = f.querySelector('#sa-nm'); if (i && W.matchMedia('(min-width:769px)').matches) i.focus(); }, 50);
    });
  }
  function sendLead(name, phone) {
    var ref = 'SZ-' + String(Date.now()).slice(-6), src = srcTag();
    var dest = (helpQ ? 'BOOKING HELP' : '') || (lastCab && cabReq ? 'Cab ' + cabReq.split(' (')[0] + (cabTag() ? ' · ' + cabTag() : '') : '') || summaryTags().slice(0, 2).join(' / ') || (cabReq ? 'Cab ' + cabReq.split(' (')[0] : (asks.length ? asks[asks.length - 1].split(' (')[0] : T('ट्रिप', 'Trip')));
    var lines = ['Suzu Assistant (homepage chat) v' + VER];
    if (S.region) lines.push('Region: ' + S.region + (S.place ? ' (' + S.place + ')' : ''));
    if (S.who) lines.push('Trip type: ' + S.who);
    if (S.month) lines.push((S.date ? 'Travel date: ' + S.date + ' ' : 'Month: ') + MN[S.month - 1]); else if (S.season) lines.push('Season: ' + S.season);
    if (S.days) lines.push('Days: ' + S.days);
    if (S.bud) lines.push('Budget per person: ' + inr(S.bud));
    if (S.pax) lines.push('People: ' + S.pax + (S.kids ? ' (' + S.kids + ' children)' : '')); else if (S.kids) lines.push('Children: ' + S.kids);
    if (cabReq) lines.push('Cab route asked: ' + cabReq + (cabCar ? ' · car: ' + cabCar : '') + (cabDay ? ' · date: ' + cabDay : ''));
    if (asks.length) lines.push('Also asked: ' + asks.slice(-5).join(' | '));
    if (prev.length) lines.push('Earlier in chat: ' + prev.join(' || ').slice(0, 300));
    if (picked) lines.push('Liked: ' + picked);
    if (shown.length) lines.push('Shown: ' + shown.map(function (x) { return x.title; }).join(' | '));
    lines.push('Chat: ' + said.join(' | ').slice(0, 900));
    lines.push('Language: ' + lang);
    lines.push('Source: ' + src + ' | Page: ' + location.pathname + ' (Suzu Assistant) | Ref: ' + ref);
    try {
      var fd = new FormData();
      fd.append('action', 'suzu_submit_landing_form'); fd.append('name', name || 'Suzu chat'); fd.append('contact', phone); fd.append('email', '');
      fd.append('destination', 'SUZU ASSISTANT 🤖 ' + dest + '  •  Source: ' + src + '  •  Ref: ' + ref);
      fd.append('travel_date', (lastCab && cabDay) ? cabDay : (S.month ? (S.date ? S.date + ' ' : '') + MN[S.month - 1] : cabDay)); fd.append('message', lines.join('\n'));
      if (!(navigator.sendBeacon && navigator.sendBeacon('/wp-admin/admin-ajax.php', fd))) fetch('/wp-admin/admin-ajax.php', { method: 'POST', body: fd, keepalive: true }).catch(function () {});
      if (typeof gtag === 'function') gtag('event', 'conversion', { 'send_to': 'AW-17212172485/SPBwCPbf_9saEMXRs49A' });
    } catch (e) {}
    leadSent = true; ev('suzu_assistant', { step: 'lead' });
    [].forEach.call(log.querySelectorAll('.sa-form'), function (x) { x.remove(); }); /* no second send */
    return ref;
  }

  function human() {
    bot(T('ज़रूर! 🙂 हमारी टीम से सीधे बात कीजिए — या नंबर दीजिए, हम आपको कॉल / WhatsApp करेंगे।', 'Of course! 🙂 Talk to our team directly — or leave your number and we’ll call / WhatsApp you.'));
    chips([{ t: 'WhatsApp', href: waLink(), cls: 'wa' }, { t: '📞 ' + PHONE, href: TEL }, { t: T('मुझे कॉल करें', 'Call me back'), act: 'lead', cls: 'p' }]);
  }
  function contact() {
    bot(T('📞 फ़ोन: <b>' + PHONE + '</b> (24 घंटे, ट्रिप के दौरान भी) · WhatsApp: नीचे हरा बटन<br>🏢 Office: Suzu Travels, NH-103 Roadside, Ghumarwin, District Bilaspur, Himachal Pradesh 174021 — <a href="/contact/">Contact page</a>',
      '📞 Phone: <b>' + PHONE + '</b> (lines open 24 hours, also during your trip) · WhatsApp: tap the green button<br>🏢 Office: Suzu Travels, NH-103 Roadside, Ghumarwin, District Bilaspur, Himachal Pradesh 174021 — <a href="/contact/">Contact page</a>'));
    chips([{ t: 'WhatsApp', href: waLink(), cls: 'wa' }, { t: '📞 ' + T('कॉल करें', 'Call'), href: TEL }, { t: T('मुझे कॉल करें', 'Call me back'), act: 'lead', cls: 'p' }]);
  }
  function other() {
    bot(T('हम मुख्य रूप से पूरी trips (होटल + गाड़ी + घूमना) और outstation टैक्सी plan करते हैं। सिर्फ़ होटल, flight / train टिकट या visa के लिए हमारी टीम से सीधे पूछिए — वो साफ़ बता देंगे कि ये हो पाएगा या नहीं।',
      'We mainly plan complete trips (stay + cab + sightseeing) and outstation cabs. For hotel-only bookings, flight / train tickets or visas, please ask our team directly — they’ll tell you honestly whether they can arrange it.'));
    chips([{ t: T('टीम से पूछें', 'Ask the team'), act: 'lead', cls: 'p' }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }, { t: '🏔 ' + T('पूरी trip देखें', 'See full trips'), say: 'Himachal' }]);
  }
  function group() {
    bot(T('हाँ 👍 हम group trips भी plan करते हैं — दोस्तों, college / school groups, office teams या बड़े परिवार के लिए। Rate group के size, गाड़ी और होटल से तय होता है, इसलिए टीम custom quote भेजती है। पढ़ें: <a href="/manali-group-trip/">Manali group trip guide (10–40 लोग)</a>. कहाँ और कब जाना है?',
      'Yes 👍 we plan group trips too — friends, college / school groups, office teams or big families. The rate depends on group size, vehicle and hotel, so our team sends a custom quote. Read: <a href="/manali-group-trip/">Manali group trip guide (10–40 people)</a>. Where and when would you like to go?'));
    chips([{ t: '🏔 ' + T('हिमाचल', 'Himachal'), say: 'Himachal' }, { t: T('कश्मीर', 'Kashmir'), say: 'Kashmir' }, { t: T('उत्तराखंड', 'Uttarakhand'), say: 'Uttarakhand' }, { t: T('गोवा', 'Goa'), say: 'Goa' }, { t: T('Group quote लें', 'Get a group quote'), act: 'lead', cls: 'p' }]);
  }
  function pay() {
    bot(T('<b>बुकिंग कैसे होती है:</b><br>• एक छोटा token advance देकर आपका rate lock हो जाता है<br>• बाकी रकम ट्रिप से पहले<br>• advance non-refundable है, पर 6 महीने में एक बार तारीख़ बदल सकते हैं<br>• Online payment Razorpay से, या bank / UPI — <a href="/payment/">Payment page</a> · <a href="/cancellation-and-refund-policy/">Cancellation policy</a>',
      '<b>How booking works:</b><br>• a small token advance locks your rate<br>• the balance is paid before the trip<br>• the advance is non-refundable, but you can change the date once within 6 months<br>• pay online via Razorpay, or bank / UPI — <a href="/payment/">Payment page</a> · <a href="/cancellation-and-refund-policy/">Cancellation policy</a>'));
    chips([{ t: T('ट्रिप ढूँढें', 'Find a trip'), say: T('ट्रिप दिखाओ', 'show trips') }, { t: T('टीम से बात', 'Talk to team'), say: 'talk to team' }]);
  }
  function trust() {
    bot(T('Suzu Travels एक <b>HP Tourism registered travel agent</b> है · Reg. No. DTO-MND-11-243/2022 — <a href="/certificates/">certificate देखें</a>. 2019 से हिमाचल और पूरे भारत की trips।', 'Suzu Travels is an <b>HP Tourism registered travel agent</b> · Reg. No. DTO-MND-11-243/2022 — <a href="/certificates/">see the certificate</a>. Planning trips in Himachal and across India since 2019.'));
  }
  /* v1.10: car type + travel date for the cab route just asked (goes into the lead) */
  var CARS = [[/sedan|सेडान|dzire|डिजायर|etios|amaze|\bswift\b/, 'Sedan'], [/innova|इनोवा|crysta/, 'Innova Crysta'], [/ertiga|अर्टिगा/, 'Ertiga'], [/fortuner|फॉर्च्यूनर|फॉर्चूनर/, 'Toyota Fortuner'], [/urbania|अर्बनिया/, 'Force Urbania'], [/tempo|टेम्पो|traveller|ट्रैवलर|\d+ ?seater/, 'Tempo Traveller'], [/\bsuv\b|एसयूवी|scorpio|xuv/, 'SUV']];
  function carWord(raw) { var t = norm(raw); for (var i = 0; i < CARS.length; i++) if (CARS[i][0].test(t)) return CARS[i][1]; return ''; }
  function dayWord(raw) {
    var t = norm(raw), m = /\b(\d{1,2})(?:st|nd|rd|th)? ?(?:of )?(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b/.exec(t) || /\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* (\d{1,2})\b/.exec(t) || /(\d{1,2}) ?(जनवरी|फ़?फरवरी|फ़रवरी|मार्च|अप्रैल|मई|जून|जुलाई|अगस्त|सितंबर|अक्टूबर|अक्तूबर|नवंबर|दिसंबर)/.exec(t) || /\d{1,2}[\/-]\d{1,2}(?:[\/-]\d{2,4})?/.exec(t) || /\btomorrow\b|\bkal\b|कल(?![ऀ-ॿ])|\bparso\b|परसों|\btoday\b|\baaj\b|आज(?![ऀ-ॿ])|this weekend|weekend|वीकेंड|next week|agle hafte|अगले हफ़?्?ते/.exec(t);
    return m ? relDay(m[0].trim().slice(0, 24)) : '';
  }
  var WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  function relDay(w) {
    var t = w.toLowerCase(), n = -1, wk = 0, now = new Date(), d = now.getDay();
    if (/today|aaj|आज/.test(t)) n = 0; else if (/tomorrow|kal|कल/.test(t)) n = 1; else if (/parso|परसों/.test(t)) n = 2;
    else if (/weekend|वीकेंड/.test(t)) n = d === 0 ? 0 : 6 - d; else if (/next week|agle|अगले/.test(t)) { n = ((8 - d) % 7) || 7; wk = 1; }
    if (n < 0) return w;
    var x = new Date(now.getTime()); x.setDate(x.getDate() + n);
    return w + ' (' + (wk ? 'from ' : '') + WD[x.getDay()] + ' ' + x.getDate() + ' ' + MN[x.getMonth()].slice(0, 3) + ')';
  }
  function dateChips() { return [['today', 'आज', 'Today'], ['tomorrow', 'कल', 'Tomorrow'], ['weekend', 'इस वीकेंड', 'This weekend'], ['next week', 'अगले हफ़्ते', 'Next week']].map(function (c) { return { t: '📅 ' + T(c[1], c[2]), cdate: c[0] }; }); }
  function exd() { var x = new Date(Date.now() + 6048e5); return x.getDate() + ' ' + T(MNH[x.getMonth()], MN[x.getMonth()].slice(0, 3)); }
  function cabNote(car, day) {
    if (car) cabCar = car; if (day) cabDay = day;
    ev('suzu_assistant', { step: 'cab_detail', car: cabCar ? 1 : 0, date: cabDay ? 1 : 0 });
    var info = [cabRoute, cabRoute.toLowerCase().indexOf(cabCar.toLowerCase()) > -1 ? '' : cabCar, cabDay].filter(Boolean).map(esc).join(' · ');
    bot(T('नोट कर लिया 👍 <b>' + info + '</b>. ', 'Noted 👍 <b>' + info + '</b>. ') + (!cabDay ? T('किस तारीख़ को जाना है? (जैसे ' + exd() + ') — या नंबर दीजिए, टीम आज का fare WhatsApp कर देगी।', 'Which date do you travel? (e.g. ' + exd() + ') — or leave your number and our team will WhatsApp today’s fare.') : T('अपना नंबर दीजिए — टीम आज का fare WhatsApp कर देगी।', 'Leave your number and our team will WhatsApp today’s fare.')));
    if (!cabCar) chips(carChips()); else if (!cabDay) chips(dateChips());
    chips([{ t: T('Fare भिजवाएँ', 'Send me a fare'), act: 'lead', cls: 'p' }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }]);
  }
  function carChips() { return [['Sedan', 'Sedan'], ['SUV', 'SUV'], ['Innova Crysta', 'Innova'], ['Tempo Traveller', 'Tempo']].map(function (c) { return { t: '🚗 ' + c[1], car: c[0] }; }); }
  function cabTag() { return [cabCar && cabReq.toLowerCase().indexOf(cabCar.toLowerCase()) < 0 ? cabCar : '', cabDay].filter(Boolean).join(' · '); }
  function cab(m, quiet, said1) {
    m = m || {};
    if (m.from || m.url !== '/cabs/') {
      var nm = function (c) { return CNAME[c] ? T(CNAME[c][0], CNAME[c][1]) : c; };
      var route = (/one-way/.test(m.url) ? 'One-way ' : /taxi-package/.test(m.url) ? T('पैकेज · ', 'Package · ') : '') + (/tempo/.test(m.url) ? 'Tempo Traveller ' : /urbania/.test(m.url) ? 'Force Urbania ' : /ertiga/.test(m.url) ? 'Ertiga ' : /fortuner/.test(m.url) ? 'Toyota Fortuner ' : /innova/.test(m.url) ? 'Innova Crysta ' : '') + (m.from && m.to ? nm(m.from) + ' → ' + nm(m.to) : (m.from ? nm(m.from) + (/airport/.test(m.url) ? T(' एयरपोर्ट', ' Airport') : '') : ''));
      var nr = route.trim() || T('टैक्सी', 'Taxi'); if (nr !== cabRoute) { cabCar = ''; cabDay = ''; } cabRoute = nr; var vu = carWord(m.url.replace(/-/g, ' ')); if (vu) cabCar = vu;
      if (said1) { var c1 = carWord(said1), d1 = dayWord(said1); if (c1 && !vu) cabCar = c1; if (d1) cabDay = d1; }
      cabReq = (((/tempo-traveller-1\d-seater|tempo|urbania|ertiga|fortuner|innova|airport|one-way|taxi-package/.exec(m.url) || [''])[0].replace(/-/g, ' ') + ' ' + (m.from && m.to ? m.from + ' to ' + m.to : (m.from || ''))).trim() || 'cab') + ' (' + m.url + ')';
      if (quiet) return;
      var got1 = [vu ? '' : cabCar, cabDay].filter(Boolean).map(esc).join(' · ');
      bot('🚕 ' + (route ? '<b>' + esc(route) + '</b> ' : '') + T('टैक्सी — गाड़ियाँ, रूट और fare की पूरी जानकारी यहाँ: <a href="' + m.url + '">यह पेज देखें</a>. ', 'taxi — cars, route and fares are here: <a href="' + m.url + '">see this page</a>. ') + (got1 ? T('नोट कर लिया 👍 <b>' + got1 + '</b>. ', 'Noted 👍 <b>' + got1 + '</b>. ') : '') +
        (cabCar && cabDay ? T('अपना नंबर दीजिए — टीम आज का fare WhatsApp कर देगी।', 'Leave your number and our team will WhatsApp today’s fare.') : cabCar ? T('किस तारीख़ को जाना है? — या नंबर दीजिए, हमारी टीम आज का fare WhatsApp कर देगी।', 'Which date do you travel? — or leave your number and our team will WhatsApp today’s fare.') : cabDay ? T('कौन सी गाड़ी (Sedan / SUV / Innova / Tempo)? — या नंबर दीजिए, हमारी टीम आज का fare WhatsApp कर देगी।', 'Which car (sedan / SUV / Innova / Tempo)? — or leave your number and our team will WhatsApp today’s fare.') : T('तारीख़ और गाड़ी (Sedan / SUV / Innova / Tempo) बताइए — या नंबर दीजिए, हमारी टीम आज का fare WhatsApp कर देगी।', 'Tell me your date and car (sedan / SUV / Innova / Tempo) — or leave your number and our team will WhatsApp today’s fare.')));
      if (!cabCar) chips(carChips()); else if (!cabDay) chips(dateChips());
      chips([{ t: T('Fare भिजवाएँ', 'Send me a fare'), act: 'lead', cls: 'p' }, { t: T('Cab पेज खोलें', 'Open cab page'), href: m.url }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }]);
      return;
    }
    bot(T('🚕 हम पूरे North India में one-way और round-trip टैक्सी देते हैं (Delhi, Chandigarh → Shimla, Manali, Dharamshala, Char Dham…). Route और fare यहाँ: <a href="/cabs/">Cabs & taxi</a>. अपना route बताइए — या नंबर दीजिए, हम fare भेज देंगे।', '🚕 We run one-way and round-trip taxis across North India (Delhi, Chandigarh → Shimla, Manali, Dharamshala, Char Dham…). Routes & fares: <a href="/cabs/">Cabs & taxi</a>. Tell me your route — or leave your number for a fare.'));
    chips([{ t: T('Fare भिजवाएँ', 'Send me a fare'), act: 'lead', cls: 'p' }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }]);
  }
  function showGuide(g, got) {
    var nm = T(g.name[0], g.name[1]);
    if (asks.indexOf(g.name[1]) < 0) asks.push(g.name[1] + ' (' + g.url + ')');
    if (guidesShown[g.url]) { if (!got) leadAsk(); return; }
    guidesShown[g.url] = 1;
    bot('📖 ' + T('हमारी पूरी गाइड — <a href="' + g.url + '">' + esc(nm) + '</a> (season, timings, क्या उम्मीद करें)।', 'Our full guide — <a href="' + g.url + '">' + esc(nm) + '</a> (season, timings, what to expect).') + (got ? '' : ' ' + T('इसे अपनी ट्रिप में जोड़ना है? बताइए कब और कितने दिन — या नंबर दीजिए, टीम rate भेज देगी।', 'Want it in your trip? Tell me when and for how many days — or leave your number and our team will send the rate.')));
    if (!got) chips([{ t: T('गाइड खोलें', 'Open guide'), href: g.url }, { t: T('Rate भिजवाएँ', 'Send me the rate'), act: 'lead', cls: 'p' }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }]);
  }
  function abroad(a, text) {
    var nm = T(a.name[0], a.name[1]);
    if (S.region) { if (summaryTags().length) prev.push(summaryTags().join(', ')); }
    S = { month: S.month, pax: S.pax, who: (S.who === 'family' || S.who === 'couple') ? S.who : undefined }; var p = parse(text); if (p.month) S.month = p.month; if (p.days) S.days = p.days; if (p.who) S.who = p.who; if (p.bud) S.bud = p.bud; if (p.pax) S.pax = p.pax;
    Object.keys(S).forEach(function (k) { if (S[k] === undefined) delete S[k]; });
    shown = []; asks.push(a.name[1] + ' (' + a.url + ')');
    bot((a.home ? '🧭 ' : '🌏 ') + T('हाँ, हम <b>' + esc(nm) + '</b> की trips भी plan करते हैं — <a href="' + a.url + '">' + esc(nm) + ' पेज देखें</a>. Rate तारीख़, होटल और ' + (a.home ? 'गाड़ी' : 'flights') + ' से तय होता है, इसलिए हमारी टीम आपकी itinerary बनाकर WhatsApp पर भेजेगी।', 'Yes, we plan <b>' + esc(nm) + '</b> trips too — <a href="' + a.url + '">see our ' + esc(nm) + ' page</a>. The rate depends on dates, hotels and ' + (a.home ? 'transport' : 'flights') + ', so our team will build your itinerary and WhatsApp it to you.'));
    if (!S.month) { bot(T('कब जाने का सोच रहे हैं, और कितने लोग?', 'When are you planning to go, and how many people?')); }
    chips([{ t: T('Itinerary + rate भिजवाएँ', 'Send itinerary + rate'), act: 'lead', cls: 'p' }, { t: T(nm + ' पेज', nm + ' page'), href: a.url }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }]);
  }
  function notListed(place, text) {
    if (S.region && summaryTags().length) prev.push(summaryTags().join(', '));
    delete S.region; delete S.place; delete S.days; delete S.bud; shown = [];
    var p = parse(text); ['month', 'days', 'who', 'bud', 'pax'].forEach(function (k) { if (p[k]) S[k] = p[k]; });
    asks.push('Asked about: ' + place);
    var g = guideMatch(text), gl = g ? '<a href="' + g.url + '">' + esc(T(g.name[0], g.name[1])) + '</a>' : '';
    if (g) { guidesShown[g.url] = 1; asks.push(g.name[1] + ' (' + g.url + ')'); }
    bot(T('<b>' + esc(place) + '</b> की कोई तैयार trip अभी हमारी list में नहीं है 🙏 — पर हमारी टीम custom plan बनाकर बता सकती है कि हम इसे कर सकते हैं या नहीं। नंबर दीजिए, टीम WhatsApp पर जवाब देगी।', 'We don’t have a ready-made <b>' + esc(place) + '</b> trip listed yet 🙏 — but our team can check and suggest a custom plan. Leave your number and they’ll reply on WhatsApp.') + (g ? ' ' + T('तब तक हमारी गाइड पढ़िए: 📖 ' + gl + '।', 'Meanwhile, read our guide: 📖 ' + gl + '.') : ''));
    chips([{ t: T('टीम से पूछें', 'Ask the team'), act: 'lead', cls: 'p' }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }].concat(g ? [{ t: '📖 ' + T('गाइड खोलें', 'Open guide'), href: g.url }] : []).concat([{ t: '🏔 ' + T('हिमाचल', 'Himachal'), say: 'Himachal' }, { t: T('कश्मीर', 'Kashmir'), say: 'Kashmir' }]));
  }
  function jump(id, html) {
    bot(html, function () { setTimeout(function () { var t = D.getElementById(id); if (t) { close(); t.scrollIntoView({ behavior: 'smooth', block: 'start' }); } }, 900); });
  }
  function unknown() {
    bot(T('माफ़ कीजिए, ये मैं ठीक से समझ नहीं पाई। 🙏 जगह, महीना, दिन या बजट बताइए — या हमारी टीम से सीधे बात कीजिए।', 'Sorry, I didn’t quite get that. 🙏 Tell me a place, month, days or budget — or talk to our team directly.'));
    chips([{ t: '🏔 ' + T('हिमाचल', 'Himachal'), say: 'Himachal' }, { t: T('कश्मीर', 'Kashmir'), say: 'Kashmir' }, { t: T('गोवा', 'Goa'), say: 'Goa' }, { t: T('चार धाम', 'Char Dham'), say: 'char dham' }, { t: '📞 ' + T('टीम से बात', 'Talk to team'), say: 'talk to team' }]);
  }

  /* ---------- voice ---------- */
  var rec = null, recBusy = false;
  function stopRec() { recBusy = false; if (micBtn) micBtn.setAttribute('aria-pressed', 'false'); if (input) input.placeholder = T('जैसे: दिसंबर में मनाली, 5 दिन, फैमिली', 'e.g. Manali in December, 5 days, family'); try { rec && rec.stop(); } catch (e) {} }
  function startRec() {
    if (!SR) return;
    try { rec = new SR(); } catch (e) { return; }
    rec.lang = lang === 'hi' ? 'hi-IN' : 'en-IN'; rec.interimResults = true; rec.maxAlternatives = 1; rec.continuous = false;
    var fin = '';
    rec.onresult = function (e) { var txt = ''; for (var i = e.resultIndex; i < e.results.length; i++) { txt += e.results[i][0].transcript; if (e.results[i].isFinal) fin += e.results[i][0].transcript; } input.value = txt; };
    rec.onerror = function (e) { stopRec(); if (e && (e.error === 'not-allowed' || e.error === 'service-not-allowed')) bot(T('माइक की अनुमति नहीं मिली — ब्राउज़र के address bar में माइक allow करें, या लिखकर बताइए।', 'Microphone is blocked — allow it in the address bar, or just type.')); else if (e && e.error === 'no-speech') bot(T('कुछ सुनाई नहीं दिया — माइक दबाकर फिर बोलिए।', 'Didn’t hear anything — tap the mic and speak again.')); };
    rec.onend = function () { var was = recBusy; stopRec(); var v = (fin || input.value).trim(); if (was && v) { input.value = ''; handle(v); } };
    try { rec.start(); recBusy = true; micBtn.setAttribute('aria-pressed', 'true'); input.value = ''; input.placeholder = T('सुन रही हूँ… बोलिए', 'Listening… speak now'); } catch (e) { stopRec(); }
  }

  /* test hooks */
  W.SuzuAssistant = { open: open, close: close, say: handle, parse: parse, best: best, intent: intent, phone: phoneIn, cab: cabMatch, guide: guideMatch, abroad: abroadMatch, version: VER };

  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', build); else build();
})();
