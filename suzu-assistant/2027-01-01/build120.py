#!/usr/bin/env python3
"""Suzu Assistant v1.19 -> v1.20 (1 Jan 2027). usage: python3 build120.py live-v1.19.js out.js"""
import sys, hashlib
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
assert hashlib.sha256(s.encode('utf8')).hexdigest().startswith('564d35aa6d094571'), 'base is not live v1.19'

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:80])
    s = s.replace(old, new)

PT = '/pilgrimage-tours/'
NODD = r'^(?!.*(?:char|do|चार|दो) ?dham)(?!.*चारधाम).*'
# [regex, url, hindi name, english name]  -- top of GUIDE, specific names first
A = [
 # pilgrimage pages (live sitemap, 1 Jan 2027)
 (r'(?:51|52|इक्यावन) ?(?:shakti|शक्ति)', PT + '51-shakti-peeth/', '51 शक्तिपीठ गाइड', '51 Shakti Peeth guide'),
 (r'khatu ?shyam|खाटू ?श्याम', PT + 'khatu-shyam/', 'खाटू श्याम जी', 'Khatu Shyam Ji'),
 (r'salasar|सालासर', PT + 'salasar-balaji/', 'सालासर बालाजी', 'Salasar Balaji'),
 (r'mehandipur|menhdipur|mehndipur|मेहंदीपुर', PT + 'mehandipur-balaji/', 'मेहंदीपुर बालाजी', 'Mehandipur Balaji'),
 (r'nathdwara|shrinath ?ji|नाथद्वारा|श्रीनाथ ?जी', PT + 'nathdwara/', 'नाथद्वारा (श्रीनाथजी)', 'Nathdwara (Shrinathji)'),
 (r'sanwaliya|sawariya|saanwariya|सांवलिया|साँवलिया', PT + 'sanwaliya-seth/', 'सांवलिया सेठ', 'Sanwaliya Seth'),
 (r'brahma (?:temple|mandir)|ब्रह्मा मंदिर', PT + 'pushkar-brahma-temple/', 'पुष्कर ब्रह्मा मंदिर', 'Pushkar Brahma Temple'),
 (r'kainchi|kenchi|कैंची|neem ?karoli|नीम ?करोली', PT + 'kainchi-dham/', 'कैंची धाम', 'Kainchi Dham'),
 (r'hemkund|हेमकुंड', PT + 'hemkund-sahib/', 'हेमकुंड साहिब', 'Hemkund Sahib'),
 (NODD + r'(?:gangotri|गंगोत्री)', PT + 'gangotri/', 'गंगोत्री धाम', 'Gangotri Dham'),
 (NODD + r'(?:yamunotri|यमुनोत्री)', PT + 'yamunotri/', 'यमुनोत्री धाम', 'Yamunotri Dham'),
 (r'panch ?kedar|पंच ?केदार', PT + 'panch-kedar/', 'पंच केदार', 'Panch Kedar'),
 (r'mansa ?devi|मनसा ?देवी', PT + 'mansa-devi/', 'मनसा देवी', 'Mansa Devi'),
 (r'^(?!.*prayag|.*प्रयाग|.*allahabad).*(?:kumbh(?!al)|कुंभ(?!ल)|कुम्भ(?!ल))', PT + 'haridwar-kumbh-2027/', 'हरिद्वार कुंभ 2027', 'Haridwar Kumbh 2027'),
 (r'adi ?kailash|आदि ?कैलाश|om parvat|ॐ पर्वत', PT + 'adi-kailash-yatra/', 'आदि कैलाश यात्रा', 'Adi Kailash Yatra'),
 (r'mansarovar|मानसरोवर|kailash (?:yatra|parvat)|mount kailash|कैलाश (?:यात्रा|पर्वत)', PT + 'kailash-mansarovar-yatra/', 'कैलाश मानसरोवर यात्रा', 'Kailash Mansarovar Yatra'),
 (r'balak ?nath|बालक ?नाथ|deotsidh', PT + 'baba-balak-nath/', 'बाबा बालक नाथ', 'Baba Balak Nath'),
 (r'baglamukhi|बगलामुखी', PT + 'baglamukhi/', 'बगलामुखी मंदिर', 'Baglamukhi temple'),
 (r'baijnath|बैजनाथ', PT + 'baijnath/', 'बैजनाथ मंदिर', 'Baijnath temple'),
 (r'hidimba|hadimba|हिडिंबा|हिडिम्बा', PT + 'hidimba-devi/', 'हिडिंबा देवी मंदिर', 'Hidimba Devi temple'),
 (r'jakhu (?:temple|mandir)|जाखू (?:मंदिर|हनुमान)|(?:jakhu|जाखू).*hanuman|hanuman.*jakhu', PT + 'jakhu-temple/', 'जाखू मंदिर, शिमला', 'Jakhu Temple, Shimla'),
 (r'kangra (?:devi|mata)|brajeshwari|bajreshwari|vajreshwari|ब्रजेश्वरी|बज्रेश्वरी|कांगड़ा (?:देवी|माता)', PT + 'kangra-devi/', 'कांगड़ा देवी (ब्रजेश्वरी)', 'Kangra Devi (Brajeshwari)'),
 (r'manimahesh|मणिमहेश', PT + 'manimahesh-yatra/', 'मणिमहेश यात्रा', 'Manimahesh Yatra'),
 (r'shrikhand|srikhand|श्रीखंड', PT + 'shrikhand-mahadev-yatra/', 'श्रीखंड महादेव यात्रा', 'Shrikhand Mahadev Yatra'),
 (r'ayodhya|अयोध्या|ram ?mandir|राम ?मंदिर', PT + 'ayodhya-ram-mandir/', 'अयोध्या राम मंदिर', 'Ayodhya Ram Mandir'),
 (r'banke ?bihari|बांके ?बिहारी|बाँके ?बिहारी', PT + 'banke-bihari/', 'बांके बिहारी मंदिर', 'Banke Bihari temple'),
 (r'prem ?mandir|प्रेम ?मंदिर', PT + 'prem-mandir/', 'प्रेम मंदिर, वृंदावन', 'Prem Mandir, Vrindavan'),
 (r'shirdi|शिरडी|sai ?baba|साईं ?बाबा|साई ?बाबा', PT + 'shirdi-sai-baba/', 'शिरडी साईं बाबा', 'Shirdi Sai Baba'),
 (r'shingnapur|shani shingnapur|शिंगणापुर|शिंगनापुर', PT + 'shani-shingnapur/', 'शनि शिंगणापुर', 'Shani Shingnapur'),
 (r'siddhivinayak|सिद्धिविनायक', PT + 'siddhivinayak/', 'सिद्धिविनायक मंदिर', 'Siddhivinayak temple'),
 (r'trimbak|त्र्यंबक|त्रयंबक', PT + '12-jyotirlinga/trimbakeshwar/', 'त्र्यंबकेश्वर ज्योतिर्लिंग', 'Trimbakeshwar Jyotirlinga'),
 (r'bhimashankar|भीमाशंकर', PT + '12-jyotirlinga/bhimashankar/', 'भीमाशंकर ज्योतिर्लिंग', 'Bhimashankar Jyotirlinga'),
 (r'gh?rishneshwar|घृष्णेश्वर', PT + '12-jyotirlinga/grishneshwar/', 'घृष्णेश्वर ज्योतिर्लिंग', 'Grishneshwar Jyotirlinga'),
 (r'mallikarjun|srisailam|मल्लिकार्जुन|श्रीशैलम', PT + '12-jyotirlinga/mallikarjuna/', 'मल्लिकार्जुन ज्योतिर्लिंग', 'Mallikarjuna Jyotirlinga'),
 (r'nageshwar|नागेश्वर', PT + '12-jyotirlinga/nageshwar/', 'नागेश्वर ज्योतिर्लिंग', 'Nageshwar Jyotirlinga'),
 (r'baidyanath|vaidyanath|deoghar|बैद्यनाथ|वैद्यनाथ|देवघर', PT + '12-jyotirlinga/baidyanath/', 'बैद्यनाथ धाम, देवघर', 'Baidyanath Dham, Deoghar'),
 (r'kolhapur|कोल्हापुर', PT + 'mahalaxmi-kolhapur/', 'महालक्ष्मी, कोल्हापुर', 'Mahalaxmi, Kolhapur'),
 (r'sabarimala|sabrimala|ayyappa|सबरीमाला|अयप्पा', PT + 'sabarimala/', 'सबरीमाला', 'Sabarimala'),
 (r'guruva?yo?o?r|गुरुवायूर', PT + 'guruvayur/', 'गुरुवायूर मंदिर', 'Guruvayur temple'),
 (r'padmanabha|पद्मनाभ', PT + 'padmanabhaswamy/', 'पद्मनाभस्वामी मंदिर', 'Padmanabhaswamy temple'),
 (r'meenakshi|मीनाक्षी', PT + 'meenakshi-temple/', 'मीनाक्षी मंदिर, मदुरै', 'Meenakshi Temple, Madurai'),
 (r'srirangam|श्रीरंगम', PT + 'srirangam/', 'श्रीरंगम', 'Srirangam'),
 (r'chidambaram|चिदंबरम', PT + 'chidambaram/', 'चिदंबरम', 'Chidambaram'),
 (r'brihadeesh?warar?|brihadishwar|thanjavur|tanjore|बृहदेश्वर|तंजावुर', PT + 'brihadeeswarar-temple/', 'बृहदेश्वर मंदिर, तंजावुर', 'Brihadeeswarar Temple, Thanjavur'),
 (r'arunachaleswar|tiruvannamalai|अरुणाचलेश्वर|तिरुवन्नामलाई', PT + 'arunachaleswarar-temple/', 'अरुणाचलेश्वर मंदिर', 'Arunachaleswarar Temple'),
 (r'kalahasti|कालहस्ती', PT + 'srikalahasti/', 'श्रीकालहस्ती', 'Srikalahasti'),
 (r'kanaka ?durga|vijayawada|कनक ?दुर्गा', PT + 'kanaka-durga-temple/', 'कनक दुर्गा मंदिर', 'Kanaka Durga Temple'),
 (r'simhachalam|सिंहाचलम', PT + 'simhachalam/', 'सिंहाचलम', 'Simhachalam'),
 (r'chilkur|चिलकुर', PT + 'chilkur-balaji/', 'चिलकुर बालाजी', 'Chilkur Balaji'),
 (r'mookambika|kollur|मूकाम्बिका', PT + 'mookambika/', 'मूकाम्बिका मंदिर', 'Mookambika temple'),
 (r'udupi|उडुपी', PT + 'udupi-krishna-temple/', 'उडुपी कृष्ण मंदिर', 'Udupi Krishna Temple'),
 (r'murudeshwar|मुरुडेश्वर', PT + 'murudeshwar/', 'मुरुडेश्वर', 'Murudeshwar'),
 (r'kukke|subramanya|कुक्के', PT + 'kukke-subramanya/', 'कुक्के सुब्रमण्य', 'Kukke Subramanya'),
 (r'dharmasthala|धर्मस्थल', PT + 'dharmasthala/', 'धर्मस्थल', 'Dharmasthala'),
 (r'kalighat|कालीघाट', PT + 'kalighat/', 'कालीघाट, कोलकाता', 'Kalighat, Kolkata'),
 (r'dakshineswar|दक्षिणेश्वर', PT + 'dakshineswar/', 'दक्षिणेश्वर काली मंदिर', 'Dakshineswar Kali Temple'),
 (r'belur ?math|बेलूर ?मठ', PT + 'belur-math/', 'बेलूर मठ', 'Belur Math'),
 (r'tarapith|tarapeeth|तारापीठ', PT + 'tarapith/', 'तारापीठ', 'Tarapith'),
 (r'ambaji|अंबाजी', PT + 'ambaji/', 'अंबाजी मंदिर', 'Ambaji temple'),
 (r'sammed|shikharji|शिखरजी|सम्मेद', '/jain-tour-packages/sammed-shikharji-yatra/', 'सम्मेद शिखरजी यात्रा', 'Sammed Shikharji Yatra'),
 (r'palitana|girnar|पालीताणा|पालिताना|गिरनार', '/jain-tour-packages/palitana-girnar-yatra/', 'पालीताणा–गिरनार यात्रा', 'Palitana–Girnar Yatra'),
 # adventure pages (live sitemap, 1 Jan 2027)
 (r'winter treks?|snow treks?|(?:december|january|february|दिसंबर|जनवरी|फरवरी|सर्दी|sardi) (?:me |में |mein )?treks?\b|treks? (?:in |for )?(?:winter|december|january|february)', '/adventure/winter-treks-in-himachal/', 'हिमाचल के winter treks', 'Winter treks in Himachal'),
 (r'jispa|जिस्पा', '/adventure/jispa-lahaul/', 'जिस्पा (लाहौल)', 'Jispa, Lahaul'),
 (r'baralacha|बारालाचा|suraj ?tal|सूरज ?ताल', '/adventure/baralacha-la-suraj-tal/', 'बारालाचा ला और सूरज ताल', 'Baralacha La & Suraj Tal'),
 (r'sach ?pass|साच ?पास|pangi|पांगी|killar|किलाड़', '/adventure/sach-pass-pangi-valley/', 'साच पास और पांगी वैली', 'Sach Pass & Pangi Valley'),
 (r'vash?isht|वशिष्ठ|वशिष्ट', '/adventure/vashisht-hot-springs-manali/', 'वशिष्ठ गर्म पानी के कुंड, मनाली', 'Vashisht hot springs, Manali'),
 (r'zorbing|ज़ॉर्बिंग|जॉर्बिंग|\batv\b|quad bike', '/adventure/zorbing-and-atv-in-manali/', 'मनाली में zorbing और ATV', 'Zorbing & ATV in Manali'),
 (r'van ?vihar|वन ?विहार|manali club ?house|club ?house manali', '/adventure/van-vihar-and-club-house-manali/', 'वन विहार और क्लब हाउस, मनाली', 'Van Vihar & Club House, Manali'),
 (r'waichin|वाइचिन', '/adventure/waichin-valley-trek/', 'वाइचिन वैली ट्रेक', 'Waichin Valley trek'),
 (r'yulla|युल्ला', '/adventure/yulla-kanda-trek/', 'युल्ला कांडा ट्रेक', 'Yulla Kanda trek'),
]
B = [  # before the generic camping / trek lines (after the named treks)
 (r'treks? (?:near|around|from|in) (?:kasol|कसोल)|(?:kasol|कसोल) (?:ke )?(?:paas |near |around )?(?:ke )?treks?\b|कसोल के (?:पास )?ट्रेक', '/adventure/treks-near-kasol/', 'कसोल के पास ट्रेक', 'Treks near Kasol'),
 (r'treks? (?:near|around|from|in) (?:mcleod|mcleodganj|dharamshala|dharamsala|धर्मशाला)|(?:mcleod\S*|dharamshala|dharamsala|धर्मशाला) (?:ke )?(?:paas |near |around )?(?:ke )?treks?\b', '/adventure/treks-near-mcleodganj/', 'मैक्लोडगंज के पास ट्रेक', 'Treks near McLeodganj'),
 (r'treks? (?:near|around|from|in) (?:shimla|शिमला)|(?:shimla|शिमला) (?:ke )?(?:paas |near |around )?(?:ke )?treks?\b', '/adventure/treks-near-shimla/', 'शिमला के पास ट्रेक', 'Treks near Shimla'),
]
def js(lst):
    return ''.join("    [/%s/, '%s', ['%s', '%s']],\n" % (r, u, h, e) for r, u, h, e in lst)
URLS = [u for _, u, _, _ in A + B]
open('new-urls.txt', 'w').write('\n'.join(URLS) + '\n')

# 1. version
rep("VER = '1.19'", "VER = '1.20'")
rep('/*! Suzu Assistant v1.19 — 29 Dec 2026 (v1.18 25 Dec)', '/*! Suzu Assistant v1.20 — 1 Jan 2027 (v1.19 29 Dec)')
# 2. GUIDE blocks
rep("  var GUIDE = [\n", "  var GUIDE = [\n    /* 1 Jan 2027 (v1.20): 60 temple / yatra pages + 8 Himachal spot pages (live sitemap, all 200) */\n" + js(A))
rep("    [/camping.*kasol|kasol.*camp/", js(B) + "    [/camping.*kasol|kasol.*camp/")
# 3. NOTRIP: temples with no ready-made trip -> honest "custom plan" reply + the guide (also clears an old Goa/Kerala place)
NT = ('khatu ?shyam|खाटू ?श्याम|salasar|सालासर|mehandipur|menhdipur|mehndipur|मेहंदीपुर|nathdwara|shrinath ?ji|नाथद्वारा|sanwaliya|sawariya|सांवलिया|'
      'hemkund|हेमकुंड|adi ?kailash|आदि ?कैलाश|mansarovar|मानसरोवर|kailash (?:yatra|parvat)|mount kailash|'
      'shirdi|शिरडी|sai ?baba|साईं ?बाबा|shingnapur|शिंगणापुर|siddhivinayak|सिद्धिविनायक|trimbak|त्र्यंबक|bhimashankar|भीमाशंकर|gh?rishneshwar|घृष्णेश्वर|'
      'mallikarjun|srisailam|nageshwar|नागेश्वर|baidyanath|vaidyanath|deoghar|देवघर|kolhapur|कोल्हापुर|sabarimala|sabrimala|ayyappa|सबरीमाला|meenakshi|मीनाक्षी|'
      'srirangam|chidambaram|thanjavur|tanjore|arunachaleswar|tiruvannamalai|kalahasti|kanaka ?durga|vijayawada|simhachalam|chilkur|mookambika|kollur|udupi|उडुपी|'
      'murudeshwar|kukke|dharmasthala|kalighat|कालीघाट|dakshineswar|belur ?math|tarapith|ambaji|अंबाजी|sammed ?shikharji|shikharji|शिखरजी|palitana|पालीताणा|girnar|गिरनार|')
rep("  var NOTRIP = /mathura|", "  var NOTRIP = /" + NT + "mathura|")
# 4. PLACES: Himachal temples -> Himachal (pilgrimage trips rank first); Kainchi -> Nainital; Uttarakhand dhams / Kumbh; Prayagraj -> Varanasi trip; Lahaul & Pangi spots
rep("    [/himachal|हिमाचल/, 'himachal', ''], ",
    "    [/himachal|हिमाचल/, 'himachal', ''], [/balak ?nath|बालक ?नाथ|deotsidh|baglamukhi|बगलामुखी|baijnath|बैजनाथ|kangra (?:devi|mata)|brajeshwari|bajreshwari|ब्रजेश्वरी|manimahesh|मणिमहेश|shrikhand|srikhand|श्रीखंड/, 'himachal', ''], ")
rep("naggar|नग्गर/, 'himachal', 'manali']", "naggar|नग्गर|hidimba|hadimba|हिडिंबा|हिडिम्बा|vash?isht|वशिष्ठ|zorbing|van ?vihar/, 'himachal', 'manali']")
rep("kala ?top|panch ?pula/, 'himachal', 'dalhousie']", "kala ?top|panch ?pula|sach ?pass|pangi|पांगी|killar/, 'himachal', 'dalhousie']")
rep("[/kinnaur|किन्नौर|sangla|", "[/kinnaur|किन्नौर|yulla|युल्ला|kinn?er ?kailash|किन्नर ?कैलाश|sangla|")
# 4b. temple names count as a pilgrimage (so Shakti Peeth / Char Dham trips rank first)
rep("|शक्तिपीठ|shakti|jyotirling|ज्योतिर्लिंग/]", "|शक्तिपीठ|shakti|jyotirling|ज्योतिर्लिंग|balak ?nath|बालक ?नाथ|baglamukhi|बगलामुखी|baijnath|बैजनाथ|brajeshwari|bajreshwari|manimahesh|मणिमहेश|shrikhand|श्रीखंड|kainchi|कैंची|neem ?karoli|hemkund|हेमकुंड|gangotri|गंगोत्री|yamunotri|यमुनोत्री|kumbh(?!al)|कुंभ(?!ल)|कुम्भ(?!ल)/]")
rep("[/nainital|नैनीताल|bhimtal/, 'uttarakhand', 'nainital']", "[/nainital|नैनीताल|bhimtal|kainchi|kenchi|कैंची|neem ?karoli|नीम ?करोली/, 'uttarakhand', 'nainital']")
rep("    [/char ?dham|चारधाम|चार धाम|do ?dham/, 'uttarakhand', 'dham']",
    "    [/prayag|प्रयाग|allahabad/, 'spiritual', 'prayagraj'], [/char ?dham|चारधाम|चार धाम|do ?dham|gangotri|गंगोत्री|yamunotri|यमुनोत्री/, 'uttarakhand', 'dham']")
rep("|ranikhet|kausani|munsiyari/, 'uttarakhand', '']", "|ranikhet|kausani|munsiyari|panch ?kedar|पंच ?केदार|mansa ?devi|मनसा ?देवी|kumbh(?!al)|कुंभ(?!ल)|कुम्भ(?!ल)/, 'uttarakhand', '']")
# 5. honest "not a fixed package; nearest trips" note for the new spot + temple pages
rep("|pong|kol-dam)/.test(gd.url))", "|pong|kol-dam|jispa|baralacha|sach-pass|zorbing|van-vihar)/.test(gd.url) || gd && /^\\/pilgrimage-tours\\/(?:baba-balak-nath|baglamukhi|baijnath|kangra-devi|hidimba-devi|manimahesh-yatra|shrikhand-mahadev-yatra|kainchi-dham|panch-kedar|mansa-devi|haridwar-kumbh-2027)\\/$/.test(gd.url))")
# 6. bug: a temple/yatra ask after a Goa / Kerala / Ladakh chat no longer becomes "Goa Pilgrimage"
rep("    got = absorb(p);\n    if (p.date) got = got || 1;",
    "    if (p.who === 'pilgrimage' && !p.region && /^(?:goa|kerala|ladakh)$/.test(S.region || '')) { if (summaryTags().length) prev.push(summaryTags().join(', ')); delete S.region; delete S.place; delete S.near; delete S.days; delete S.bud; shown = []; } /* v1.20 */\n    got = absorb(p);\n    if (p.date) got = got || 1;")
# 7. cabs: 7 new sitemap pages (exact page, no longer the reverse / generic one)
rep("  var CABR = ' ", "  var CABR = ' amritsar-chandigarh katra-srinagar leh-manali mussoorie-dehradun rishikesh-mussoorie srinagar-jammu ")
rep("  var CABC = ' jammu ", "  var CABC = ' kasauli jammu ")
rep("96 pages, the 6 newest verified 200 on 25 Dec 2026", "103 pages, the 7 newest verified 200 on 1 Jan 2027")
open(out, 'w', encoding='utf8').write(s)
print('ok', len(s.encode('utf8')), hashlib.sha256(s.encode('utf8')).hexdigest())
