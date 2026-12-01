# Rebuild v1.11 from live v1.10 (409b1f40...). Usage: python3 build111.py live.js out.js
import sys, hashlib
src = open(sys.argv[1], encoding='utf-8').read()
assert hashlib.sha256(src.encode()).hexdigest().startswith('409b1f40'), 'base is not v1.10'
def rep(a, b, n=1):
    global src
    c = src.count(a); assert c == n, (a[:60], c); src = src.replace(a, b)
rep("VER = '1.10'", "VER = '1.11'")
# 1) cab sync: 3 new sitemap pages (verified 200 on 1 Dec 2026)
rep("69 pages verified 200 on 28 Nov 2026", "72 pages verified 200 on 1 Dec 2026")
rep("amritsar-dharamshala chandigarh-delhi '", "amritsar-dharamshala chandigarh-delhi chandigarh-kasol haridwar-rishikesh '")
rep("dalhousie haldwani katra leh '", "dalhousie haldwani katra leh kalka '")
# 2) relative dates -> real date for the lead ("kal" -> "kal (Wed 2 Dec)")
rep("    return m ? m[0].trim().slice(0, 24) : '';\n  }",
    "    return m ? relDay(m[0].trim().slice(0, 24)) : '';\n  }\n"
    "  var WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];\n"
    "  function relDay(w) {\n"
    "    var t = w.toLowerCase(), n = -1, wk = 0, now = new Date(), d = now.getDay();\n"
    "    if (/today|aaj|आज/.test(t)) n = 0; else if (/tomorrow|kal|कल/.test(t)) n = 1; else if (/parso|परसों/.test(t)) n = 2;\n"
    "    else if (/weekend|वीकेंड/.test(t)) n = d === 0 ? 0 : 6 - d; else if (/next week|agle|अगले/.test(t)) { n = ((8 - d) % 7) || 7; wk = 1; }\n"
    "    if (n < 0) return w;\n"
    "    var x = new Date(now.getTime()); x.setDate(x.getDate() + n);\n"
    "    return w + ' (' + (wk ? 'from ' : '') + WD[x.getDay()] + ' ' + x.getDate() + ' ' + MN[x.getMonth()].slice(0, 3) + ')';\n"
    "  }\n"
    "  function dateChips() { return [['today', 'आज', 'Today'], ['tomorrow', 'कल', 'Tomorrow'], ['weekend', 'इस वीकेंड', 'This weekend'], ['next week', 'अगले हफ़्ते', 'Next week']].map(function (c) { return { t: '📅 ' + T(c[1], c[2]), cdate: c[0] }; }); }")
# 3) date chips: after car is known and date is missing (cab note + vehicle pages)
rep("    chips((cabCar ? [] : carChips()).concat([{ t: T('Fare भिजवाएँ', 'Send me a fare'), act: 'lead', cls: 'p' }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }]));",
    "    if (!cabCar) chips(carChips()); else if (!cabDay) chips(dateChips());\n"
    "    chips([{ t: T('Fare भिजवाएँ', 'Send me a fare'), act: 'lead', cls: 'p' }, { t: 'WhatsApp', href: waLink(), cls: 'wa' }]);")
rep("      if (!cabCar) chips(carChips());\n", "      if (!cabCar) chips(carChips()); else if (!cabDay) chips(dateChips());\n")
rep("if (x.car) b.dataset.car = x.car; }", "if (x.car) b.dataset.car = x.car; if (x.cdate) b.dataset.cdate = x.cdate; }")
rep("    if (b.dataset.car) { said.push(b.dataset.car); me(b.textContent); cabNote(b.dataset.car, ''); return; }",
    "    if (b.dataset.car) { said.push(b.dataset.car); me(b.textContent); cabNote(b.dataset.car, ''); return; }\n"
    "    if (b.dataset.cdate) { said.push(b.dataset.cdate); me(b.textContent); cabNote('', relDay(b.dataset.cdate)); return; }")
open(sys.argv[2], 'w', encoding='utf-8').write(src)
print(hashlib.sha256(src.encode()).hexdigest(), len(src.encode()))
