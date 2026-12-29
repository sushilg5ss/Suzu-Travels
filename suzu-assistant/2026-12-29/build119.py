#!/usr/bin/env python3
"""Suzu Assistant v1.18 -> v1.19 (29 Dec 2026). usage: python3 build119.py live-v1.18.js out.js"""
import sys, hashlib
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
assert hashlib.sha256(s.encode('utf8')).hexdigest().startswith('4609920bdbbc885b'), 'base is not live v1.18'

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:80])
    s = s.replace(old, new)

TD = r"(?:things to do|places to visit|tourist places|sightseeing|ghumne|घूमने|kya dekh|क्या देख)"
def td(place):
    return '(?:%s).*(?:%s)|(?:%s).*%s' % (TD, place, place, TD)

# [regex, url, hindi name, english name]
A = [  # top of GUIDE: unique spot names (first match wins)
 (r'solo.*(?:female|woman|women|girl|lady)|(?:female|woman|girl|lady).*solo|akeli|अकेली', '/india-tours/is-india-safe-for-solo-female-travellers/', 'Solo महिला travellers के लिए गाइड', 'Solo female travel guide'),
 (r'\bsolo\b|सोलो|akele|अकेले', '/india-tours/india-solo-travel/', 'Solo travel गाइड', 'Solo travel in India'),
 (r'keylong|केलांग|केलोंग', '/keylong-lahaul/', 'केलांग (लाहौल) गाइड', 'Keylong, Lahaul guide'),
 (r'koksar|कोकसर', '/adventure/koksar-lahaul/', 'कोकसर (लाहौल)', 'Koksar, Lahaul'),
 (r'lahaul|लाहौल|jispa|जिस्पा|darcha|दारचा|baralacha|बारालाचा|suraj ?tal|सूरज ताल', '/lahaul-valley/', 'लाहौल वैली गाइड', 'Lahaul Valley guide'),
 (r'haripur ?dhar|हरिपुरधार', '/adventure/haripurdhar-sirmaur/', 'हरिपुरधार (सिरमौर)', 'Haripurdhar, Sirmaur'),
 (r'churdhar|चूड़धार|चूड़धार', '/adventure/churdhar-trek/', 'चूड़धार ट्रेक', 'Churdhar trek'),
 (r'renuka|रेणुका', '/renuka-lake/', 'रेणुका झील', 'Renuka Lake'),
 (r'\bnahan\b|नाहन', '/nahan/', 'नाहन गाइड', 'Nahan guide'),
 (r'kamru ?nag|कमरुनाग|कमरूनाग', '/adventure/kamrunag-trek/', 'कमरुनाग ट्रेक', 'Kamrunag trek'),
 (r'kamru|कामरू', '/adventure/kamru-fort-sangla/', 'कामरू किला, सांगला', 'Kamru Fort, Sangla'),
 (r'bangoru', '/adventure/bangoru-waterfall-bir/', 'बंगोरू झरना, बीर', 'Bangoru waterfall, Bir'),
 (r'jibhi.*(?:waterfall|fall|झरना)|(?:waterfall|झरना).*jibhi', '/adventure/jibhi-waterfall/', 'जीभी झरना', 'Jibhi waterfall'),
 (td(r'jibhi|जीभी|जिभी'), '/adventure/things-to-do-in-jibhi/', 'जीभी में क्या करें', 'Things to do in Jibhi'),
 (r'anjani ?mahadev|अंजनी महादेव', '/adventure/anjani-mahadev-trek/', 'अंजनी महादेव ट्रेक', 'Anjani Mahadev trek'),
 (r'bijli ?mahadev|बिजली महादेव', '/adventure/bijli-mahadev-trek/', 'बिजली महादेव ट्रेक', 'Bijli Mahadev trek'),
 (r'bahadurpur', '/adventure/bahadurpur-fort-trek/', 'बहादुरपुर किला ट्रेक', 'Bahadurpur Fort trek'),
 (r'raghupur', '/adventure/raghupur-fort-trek/', 'रघुपुर किला ट्रेक', 'Raghupur Fort trek'),
 (r'beas ?kund|ब्यास ?कुंड', '/adventure/beas-kund-trek/', 'ब्यास कुंड ट्रेक', 'Beas Kund trek'),
 (r'bhrigu|भृगु', '/adventure/bhrigu-lake-trek/', 'भृगु झील ट्रेक', 'Bhrigu Lake trek'),
 (r'buran ?ghati|बुरान', '/adventure/buran-ghati-trek/', 'बुरान घाटी ट्रेक', 'Buran Ghati trek'),
 (r'chadwick', '/adventure/chadwick-falls-shimla/', 'चैडविक फॉल्स, शिमला', 'Chadwick Falls, Shimla'),
 (r'chamera|चमेरा', '/adventure/chamera-lake-boating/', 'चमेरा झील boating', 'Chamera Lake boating'),
 (r'chandrakhani', '/adventure/chandrakhani-pass-trek/', 'चंद्रखनी पास ट्रेक', 'Chandrakhani Pass trek'),
 (r'chandra ?tal|चंद्रताल|चन्द्रताल', '/adventure/chandratal-lake-trek-and-camps/', 'चंद्रताल झील: ट्रेक और कैंप', 'Chandratal Lake: trek and camps'),
 (r'chanshal', '/adventure/chanshal-pass/', 'चांशल पास', 'Chanshal Pass'),
 (r'dain ?kund|dayan ?kund|डैनकुंड', '/adventure/dainkund-peak-trek/', 'डैनकुंड पीक ट्रेक', 'Dainkund Peak trek'),
 (r'skyway|(?:dharamshala|dharamsala|mcleod|धर्मशाला).*(?:ropeway|cable car|रोपवे)|(?:ropeway|cable car|रोपवे).*(?:dharamshala|dharamsala|mcleod|धर्मशाला)', '/adventure/dharamshala-skyway/', 'धर्मशाला स्काईवे', 'Dharamshala Skyway'),
 (r'(?:solang|सोलंग).*(?:ropeway|cable|रोपवे)|(?:ropeway|cable car|रोपवे).*(?:solang|सोलंग)', '/adventure/solang-ropeway/', 'सोलंग रोपवे', 'Solang ropeway'),
 (r'jakhu|जाखू', '/adventure/jakhu-ropeway-shimla/', 'जाखू रोपवे, शिमला', 'Jakhu ropeway, Shimla'),
 (r'(?:naina devi|नैना देवी).*(?:ropeway|cable|रोपवे)|(?:ropeway|cable car|रोपवे).*(?:naina devi|नैना देवी)', '/adventure/naina-devi-ropeway/', 'नैना देवी रोपवे', 'Naina Devi ropeway'),
 (r'dome ?(?:stay|tent)|डोम', '/adventure/dome-stay-in-manali/', 'मनाली में dome stay', 'Dome stay in Manali'),
 (r'heli ?ski', '/adventure/heli-skiing-in-manali/', 'मनाली heli-skiing', 'Heli-skiing in Manali'),
 (r'(?:narkanda|नारकंडा).*(?:ski|snow|बर्फ|स्की)|(?:ski|snow|बर्फ|स्की).*(?:narkanda|नारकंडा)', '/adventure/snow-and-skiing-in-narkanda/', 'नारकंडा में बर्फ़ और skiing', 'Snow and skiing in Narkanda'),
 (r'gilbert', '/adventure/gilbert-trail-kasauli/', 'गिल्बर्ट ट्रेल, कसौली', 'Gilbert Trail, Kasauli'),
 (r'monkey point', '/adventure/monkey-point-kasauli/', 'मंकी पॉइंट, कसौली', 'Monkey Point, Kasauli'),
 (r'grahan', '/adventure/grahan-village-trek/', 'ग्रहण गाँव ट्रेक', 'Grahan village trek'),
 (r'great himalayan|\bghnp\b', '/adventure/great-himalayan-national-park-trek/', 'Great Himalayan National Park ट्रेक', 'Great Himalayan National Park trek'),
 (r'shangarh|शांघड़|sainj|सैंज', '/adventure/shangarh-meadow-sainj-valley/', 'शांघड़ (सैंज वैली)', 'Shangarh meadow, Sainj Valley'),
 (r'^(?!.*raft).*(?:tatt?apani|तत्तापानी)', '/adventure/tattapani-hot-springs-shimla/', 'तत्तापानी गर्म पानी के चश्मे', 'Tattapani hot springs'),
 (r'hot ?springs?', '/adventure/hot-springs-in-himachal/', 'हिमाचल के गर्म पानी के चश्मे', 'Hot springs in Himachal'),
 (r'indrahar|इंद्रहार', '/adventure/indrahar-pass-trek/', 'इंद्रहार पास ट्रेक', 'Indrahar Pass trek'),
 (r'\bjana\b.*(?:fall|waterfall)|जाना झरना', '/adventure/jana-waterfall-naggar/', 'जाना झरना, नग्गर', 'Jana waterfall, Naggar'),
 (r'jogini|जोगिनी', '/adventure/jogini-waterfall-trek/', 'जोगिनी झरना ट्रेक', 'Jogini waterfall trek'),
 (r'kala ?top|कालाटोप', '/adventure/kalatop-khajjiar-sanctuary-trek/', 'कालाटोप–खज्जियार ट्रेक', 'Kalatop–Khajjiar trek'),
 (r'karol ?(?:ka )?tibba', '/adventure/karol-tibba-trek/', 'करोल टिब्बा ट्रेक', 'Karol Tibba trek'),
 (r'kol ?dam|कोल ?डैम', '/adventure/kol-dam-water-sports/', 'कोल डैम water sports', 'Kol Dam water sports'),
 (r'kuppar', '/adventure/kuppar-bugyal-trek/', 'कुप्पड़ बुग्याल ट्रेक', 'Kuppar Bugyal trek'),
 (r'lama ?dugh', '/adventure/lamadugh-trek/', 'लामाडुग ट्रेक', 'Lamadugh trek'),
 (r'naddi|नड्डी', '/adventure/naddi-view-point-dal-lake/', 'नड्डी व्यू पॉइंट', 'Naddi view point'),
 (r'(?:naldehra|नालदेहरा).*golf|golf.*(?:naldehra|नालदेहरा|shimla)', '/adventure/naldehra-golf-course/', 'नालदेहरा गोल्फ कोर्स', 'Naldehra golf course'),
 (r'nehru kund|नेहरू कुंड', '/adventure/nehru-kund-manali/', 'नेहरू कुंड, मनाली', 'Nehru Kund, Manali'),
 (r'(?:palampur|पालमपुर).*(?:tea|chai|चाय)|(?:tea|chai|चाय).*(?:palampur|पालमपुर)', '/adventure/palampur-tea-garden-walk/', 'पालमपुर चाय बागान', 'Palampur tea garden walk'),
 (r'saurabh van', '/adventure/saurabh-van-vihar-palampur/', 'सौरभ वन विहार', 'Saurabh Van Vihar'),
 (r'panch ?pula|पंचपुला', '/adventure/panchpula-waterfall-dalhousie/', 'पंचपुला झरना, डलहौजी', 'Panchpula waterfall, Dalhousie'),
 (r'(?:paragliding|para gliding|पैराग्लाइडिंग).*(?:shimla|शिमला|junga)|(?:shimla|शिमला).*(?:paragliding|पैराग्लाइडिंग)', '/adventure/paragliding-in-shimla/', 'शिमला पैराग्लाइडिंग', 'Paragliding in Shimla'),
 (r'patalsu', '/adventure/patalsu-peak-trek/', 'पतालसू पीक ट्रेक', 'Patalsu Peak trek'),
 (r'pin ?bhaba|bhaba pass', '/adventure/pin-bhaba-pass-trek/', 'पिन भाबा पास ट्रेक', 'Pin Bhaba Pass trek'),
 (r'pin ?parvati', '/adventure/pin-parvati-pass-trek/', 'पिन पार्वती पास ट्रेक', 'Pin Parvati Pass trek'),
 (r'pong ?dam|पौंग|maharana pratap sagar', '/adventure/pong-dam-bird-watching-water-sports/', 'पौंग डैम: पक्षी और water sports', 'Pong Dam: birds and water sports'),
 (r'pulga|kalga|fairy forest', '/adventure/pulga-kalga-fairy-forest/', 'पुलगा–कलगा fairy forest', 'Pulga–Kalga fairy forest'),
 (r'rahala|rahla|राहला', '/adventure/rahala-waterfall/', 'राहला झरना', 'Rahala waterfall'),
 (r'rajgundha', '/adventure/rajgundha-valley-trek/', 'राजगुंधा वैली ट्रेक', 'Rajgundha Valley trek'),
 (r'sadhu ?pul|साधुपुल', '/adventure/sadhupul-chail/', 'साधुपुल, चायल', 'Sadhupul, Chail'),
 (r'sar pass|सार पास', '/adventure/sar-pass-trek/', 'सार पास ट्रेक', 'Sar Pass trek'),
 (r'serolsar|सरोलसर', '/adventure/serolsar-lake-trek/', 'सरोलसर झील ट्रेक', 'Serolsar Lake trek'),
 (r'sethan|सेथन', '/adventure/sethan-valley-manali/', 'सेथन वैली, मनाली', 'Sethan Valley, Manali'),
 (r'shali ?tibba', '/adventure/shali-tibba-trek/', 'शाली टिब्बा ट्रेक', 'Shali Tibba trek'),
 (r'shikari ?devi|शिकारी देवी', '/adventure/shikari-devi-trek/', 'शिकारी देवी ट्रेक', 'Shikari Devi trek'),
 (r'thatharana', '/adventure/thatharana-trek/', 'थथराणा ट्रेक', 'Thatharana trek'),
 (r'(?:camp|कैंप).*(?:shimla|kasauli|शिमला|कसौली)|(?:shimla|kasauli|शिमला|कसौली).*(?:camp|कैंप)', '/adventure/camping-near-shimla-kasauli/', 'शिमला–कसौली के पास कैंपिंग', 'Camping near Shimla & Kasauli'),
 (r'(?:camp|कैंप).*(?:\bbir\b|billing|बीर)|(?:\bbir\b|billing|बीर).*(?:camp|कैंप)', '/adventure/camping-in-bir-billing/', 'बीर बिलिंग कैंपिंग', 'Camping in Bir Billing'),
 (r'(?:camp|कैंप).*(?:dharamshala|dharamsala|mcleod|धर्मशाला)|(?:dharamshala|dharamsala|mcleod|धर्मशाला).*(?:camp|कैंप)', '/adventure/camping-in-dharamshala/', 'धर्मशाला कैंपिंग', 'Camping in Dharamshala'),
 (r'(?:camp|कैंप).*(?:manali|मनाली)|(?:manali|मनाली).*(?:camp|कैंप)', '/adventure/camping-in-manali/', 'मनाली कैंपिंग', 'Camping in Manali'),
]
B = [  # before the generic camping / trek lines (after the named treks)
 (r'(?:trek|ट्रेक).*(?:manali|मनाली)|(?:manali|मनाली).*(?:trek|ट्रेक)', '/adventure/trekking-in-manali/', 'मनाली के ट्रेक', 'Treks in Manali'),
 (r'(?:trek|ट्रेक).*(?:dalhousie|डलहौजी|डलहौज़ी)|(?:dalhousie|डलहौजी|डलहौज़ी).*(?:trek|ट्रेक)', '/adventure/treks-near-dalhousie/', 'डलहौजी के पास ट्रेक', 'Treks near Dalhousie'),
 (r'(?:trek|ट्रेक).*(?:himachal|हिमाचल)|(?:himachal|हिमाचल).*(?:trek|ट्रेक)', '/adventure/trekking-in-himachal/', 'हिमाचल में ट्रेकिंग', 'Trekking in Himachal'),
]
C = [  # end of GUIDE: "things to do in X" and bare place names with no own trip
 (td(r'kullu|कुल्लू'), '/adventure/things-to-do-in-kullu/', 'कुल्लू में क्या करें', 'Things to do in Kullu'),
 (td(r'kasol|कसोल'), '/adventure/things-to-do-in-kasol/', 'कसोल में क्या करें', 'Things to do in Kasol'),
 (td(r'dharamshala|dharamsala|mcleod|धर्मशाला'), '/adventure/things-to-do-in-dharamshala/', 'धर्मशाला में क्या करें', 'Things to do in Dharamshala'),
 (td(r'dalhousie|डलहौजी|डलहौज़ी'), '/adventure/things-to-do-in-dalhousie/', 'डलहौजी में क्या करें', 'Things to do in Dalhousie'),
 (r'khajjiar|खज्जियार', '/adventure/things-to-do-in-khajjiar/', 'खज्जियार में क्या करें', 'Things to do in Khajjiar'),
 (r'palampur|पालमपुर', '/adventure/things-to-do-in-palampur/', 'पालमपुर में क्या करें', 'Things to do in Palampur'),
 (r'kasauli|कसौली', '/adventure/things-to-do-in-kasauli/', 'कसौली में क्या करें', 'Things to do in Kasauli'),
 (r'solan|सोलन|barog|बड़ोग|dagshai', '/adventure/things-to-do-in-solan/', 'सोलन में क्या करें', 'Things to do in Solan'),
 (r'\bbir\b|बीर|billing', '/adventure/things-to-do-in-bir-billing/', 'बीर बिलिंग में क्या करें', 'Things to do in Bir Billing'),
 (r'chamba|चंबा|bharmour|भरमौर', '/chamba-tourist-places/', 'चंबा घूमने की जगहें', 'Places to visit in Chamba'),
]
def js(lst):
    return ''.join("    [/%s/, '%s', ['%s', '%s']],\n" % (r, u, h, e) for r, u, h, e in lst)
URLS = [u for _, u, _, _ in A + B + C] + ['/india-for-seniors/']
open('new-urls.txt', 'w').write('\n'.join(URLS) + '\n')

# 1. version
rep("VER = '1.18'", "VER = '1.19'")
rep('/*! Suzu Assistant v1.18 — 25 Dec 2026 (v1.17 22 Dec)', '/*! Suzu Assistant v1.19 — 29 Dec 2026 (v1.18 25 Dec)')
# 2. GUIDE blocks
rep("  var GUIDE = [\n", "  var GUIDE = [\n    /* 29 Dec 2026 (v1.19): live sitemap pages — spots, Lahaul, Sirmaur, solo travel (all 200) */\n" + js(A))
rep("    [/camping.*kasol|kasol.*camp/", js(B) + "    [/camping.*kasol|kasol.*camp/")
i = s.index("'/pilgrimage-tours/shakti-peeth-himachal/'"); j = s.index(']]];', i)
s = s[:j] + ']],\n    /* v1.19: things to do / places with no own trip (lowest priority) */\n' + js(C).rstrip(',\n') + '];' + s[j + 4:]
# 3. WHO: female / senior words
rep("['women', /women|\\bladies\\b|girls|महिला|लड़कियों/]", "['women', /women|\\bladies\\b|girls|महिला|लड़कियों|female|\\blady\\b|akeli\\b|अकेली/]")
rep("|parents|माता|मम्मी|पापा/]", "|parents|माता|मम्मी|पापा|senior citizens?|\\bseniors?\\b|elderly|buzu?rg|बुज़ुर्ग|बुजुर्ग|grand ?parents|दादा[- ]दादी/]")
# 4. PLACES: Lahaul -> Manali trips; Sirmaur/Solan -> Shimla trips; Chamba -> Dalhousie trips
rep("hampta|हम्पटा|beas ?kund|bhrigu|jogini|sethan/, 'himachal', 'manali']", "hampta|हम्पटा|beas ?kund|bhrigu|jogini|sethan|lahaul|लाहौल|keylong|केलांग|jispa|जिस्पा|koksar|कोकसर|darcha|baralacha|बारालाचा|suraj ?tal|सूरज ताल|naggar|नग्गर/, 'himachal', 'manali']")
rep("naldehra|mashobra|नालदेहरा|मशोबरा/, 'himachal', 'shimla']", "naldehra|mashobra|नालदेहरा|मशोबरा|solan|सोलन|barog|dagshai|haripur ?dhar|हरिपुरधार|churdhar|चूड़धार|renuka|रेणुका|\\bnahan\\b|नाहन|sirmaur|सिरमौर|tatt?apani|तत्तापानी|chadwick|sadhu ?pul|jakhu|जाखू/, 'himachal', 'shimla']")
rep("dainkund|chamera/, 'himachal', 'dalhousie']", "dainkund|chamera|chamba|चंबा|bharmour|भरमौर|kala ?top|panch ?pula/, 'himachal', 'dalhousie']")
# 5. parse: a fort in the hills is not "beach & heritage"; seniors flag
rep("if (PLACES[j][3]) r.near = PLACES[j][3]; break; }\n",
    "if (PLACES[j][3]) r.near = PLACES[j][3]; break; }\n    if (r.who === 'beach' && /^(?:himachal|kashmir|ladakh|uttarakhand)$/.test(r.region || '') && !/beach|बीच|heritage|हेरिटेज/.test(t)) delete r.who; /* v1.19: Kamru Fort etc. */\n    if (/senior|elderly|buzu?rg|बुज़ुर्ग|बुजुर्ग|grand ?parents|दादा[- ]दादी/.test(t)) r.senior = 1;\n")
# 6. score: seniors get no rafting / biking trips first
rep("    if (tp.price) sc += 0.3;\n    return sc;",
    "    if (s.senior && (tp.themes || []).some(function (x) { return x === 'adventure' || x === 'biking'; }) && (tp.themes || []).indexOf('family') < 0) sc -= 4;\n    if (tp.price) sc += 0.3;\n    return sc;")
# 7. summary tag (goes into the lead)
rep("    if (S.who) t.push(T(WHOL[S.who][0], WHOL[S.who][1]));\n", "    if (S.who) t.push(T(WHOL[S.who][0], WHOL[S.who][1]));\n    if (S.senior) t.push(T('बुज़ुर्ग साथ', 'With seniors'));\n")
# 8. senior guide outside Himachal -> India-for-seniors guide
rep("if (gd && gd.url === '/himachal-trip-with-parents-and-senior-citizens/') { if (p.region && p.region !== 'himachal') gd = null;",
    "if (gd && gd.url === '/himachal-trip-with-parents-and-senior-citizens/') { if (p.region && p.region !== 'himachal') gd = { url: '/india-for-seniors/', name: ['बुज़ुर्गों के साथ भारत यात्रा', 'India trips with seniors'] };")
# 9. honest "not a fixed package" note for the new spot pages
rep("(?:trek|paragliding|rafting|camping|bungee|zipline|trout|igloo|expedition)/.test(gd.url)",
    "(?:trek|paragliding|rafting|camping|bungee|zipline|trout|igloo|expedition|waterfall|fort|koksar|haripurdhar|meadow|dome|heli|springs|skyway|ropeway|sadhupul|naddi|fairy|kund|pong|kol-dam)/.test(gd.url)")
open(out, 'w', encoding='utf8').write(s)
print('ok', len(s.encode('utf8')), hashlib.sha256(s.encode('utf8')).hexdigest())
# 10. a different traveller type (solo / couple / friends…) clears the seniors tag
s = open(out, encoding='utf8').read()
old = "    if (p.month && !p.date) delete S.date;\n"
assert s.count(old) == 1
s = s.replace(old, old + "    if (p.who && p.who !== 'family' && !p.senior) delete S.senior;\n")
open(out, 'w', encoding='utf8').write(s)
print('final', len(s.encode('utf8')), hashlib.sha256(s.encode('utf8')).hexdigest())
