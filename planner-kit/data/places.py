# -*- coding: utf-8 -*-
"""Suzu Trip Planner — master place list (v0.1, 15 Oct 2026).

Each place: id, name, hi (Hindi name), lat, lon, region, kind, cls (hotel class), stay (can overnight),
months (open months, None = all year), sights [(name, extra_km_round_trip, note[, open_months])], tip.

kind:  hub   = arrival / departure city (airport / railhead)
       stay  = overnight destination
       temple= shrine town (pilgrim circuits)
cls (hotel class, see rates.json):  metro, hill_premium, hill, remote, pilgrim, pilgrim_city, kashmir, kashmir_resort, ladakh, rajasthan, kerala, houseboat, goa, kerala_beach, kodai (Kodaikanal / Ooty), mysuru, coorg, mp_heritage (Maheshwar), gujarat (Dwarka / Somnath), gir (Sasan Gir), mumbai, shirdi, nashik, aurangabad, pune, bhimashankar, gokarna, chennai, tirupati, mahabalipuram, bhubaneswar, puri, pondicherry
"""

P = []
def add(id, name, hi, lat, lon, region, kind, cls, sights=(), months=None, tip="", stay=True, local_km=60):
    P.append(dict(id=id, name=name, hi=hi, lat=lat, lon=lon, region=region, kind=kind, cls=cls,
                  stay=stay, months=months, local_km=local_km,
                  sights=[dict(n=s[0], km=s[1], note=(s[2] if len(s) > 2 else ""), **({"m": s[3]} if len(s) > 3 else {})) for s in sights], tip=tip))

SUMMER = [6, 7, 8, 9, 10]           # high passes (Kunzum, Baralacha, Chandratal, Manali-Leh road)
ROHTANG = [5, 6, 7, 8, 9, 10, 11]   # Rohtang Pass usually open mid-May to mid-Nov (snow closes it in winter)
DHAM = [5, 6, 7, 8, 9, 10]          # Char Dham portals (opening late Apr/May, closing Oct/Nov)

# ---------- arrival hubs ----------
add("delhi", "Delhi", "दिल्ली", 28.6139, 77.2090, "hub", "hub", "metro",
    [("India Gate & Kartavya Path", 20), ("Akshardham", 25), ("Qutub Minar", 30)], tip="IGI Airport / NDLS railway station pickup")
add("chandigarh", "Chandigarh", "चंडीगढ़", 30.7333, 76.7794, "hub", "hub", "metro",
    [("Rock Garden", 10), ("Sukhna Lake", 10), ("Mansa Devi Temple, Panchkula", 25)], tip="Airport / railway station / ISBT pickup")
add("amritsar", "Amritsar", "अमृतसर", 31.6200, 74.8765, "punjab", "hub", "metro",
    [("Golden Temple", 10), ("Wagah Border ceremony", 60), ("Jallianwala Bagh", 5)])
add("pathankot", "Pathankot", "पठानकोट", 32.2733, 75.6522, "hub", "hub", "metro", tip="Railway station pickup")
add("jammu", "Jammu", "जम्मू", 32.7266, 74.8570, "kashmir", "hub", "metro", [("Raghunath Temple", 10)])
add("dehradun", "Dehradun", "देहरादून", 30.3165, 78.0322, "uttarakhand", "hub", "metro",
    [("Robber's Cave", 20), ("Sahastradhara", 30)], tip="Jolly Grant airport pickup")

# ---------- Himachal ----------
add("kasauli", "Kasauli", "कसौली", 30.9010, 76.9650, "himachal", "stay", "hill_premium",
    [("Monkey Point", 10), ("Mall Road & Christ Church", 5), ("Sunset Point", 5)])
add("chail", "Chail", "चायल", 30.9640, 77.1990, "himachal", "stay", "hill",
    [("Chail Palace", 5), ("World's highest cricket ground", 5), ("Kali Ka Tibba", 10)])
add("shimla", "Shimla", "शिमला", 31.1048, 77.1734, "himachal", "stay", "hill_premium",
    [("Kufri & Fagu snow point", 45), ("Mall Road, Ridge & Christ Church", 5), ("Jakhu Temple", 10),
     ("Viceregal Lodge", 10), ("Mashobra & Naldehra", 50)], local_km=70)
add("narkanda", "Narkanda", "नारकंडा", 31.2600, 77.4600, "himachal", "stay", "hill",
    [("Hatu Peak & temple", 16), ("Apple orchards of Thanedhar", 20)], months=None)
add("sarahan", "Sarahan", "सराहन", 31.5110, 77.7950, "himachal", "stay", "hill",
    [("Bhimakali Temple", 3)])
add("sangla", "Sangla", "सांगला", 31.4260, 78.2640, "himachal", "stay", "hill",
    [("Chitkul — last village", 50), ("Kamru Fort", 5), ("Baspa river walk", 5)])
add("chitkul", "Chitkul", "छितकुल", 31.3510, 78.4370, "himachal", "stay", "remote",
    [("Baspa riverside & Mathi temple", 5)], months=[3, 4, 5, 6, 7, 8, 9, 10, 11])
add("kalpa", "Kalpa", "कल्पा", 31.5376, 78.2550, "himachal", "stay", "hill",
    [("Kinner Kailash sunrise view", 5), ("Roghi village & Suicide Point", 15), ("Reckong Peo market", 15)])
add("nako", "Nako", "नाको", 31.8790, 78.6270, "himachal", "stay", "remote",
    [("Nako Lake & monastery", 3)])
add("tabo", "Tabo", "ताबो", 32.0940, 78.3830, "himachal", "stay", "remote",
    [("Tabo Monastery (996 AD)", 3), ("Dhankar Monastery & lake", 70)])
add("kaza", "Kaza", "काज़ा", 32.2260, 78.0720, "himachal", "stay", "remote",
    [("Key Monastery & Kibber", 40), ("Langza, Hikkim & Komic", 50), ("Pin Valley & Mud", 100), ("Dhankar Monastery", 70)],
    tip="SUV recommended. Altitude 3,800 m — take it slow on day 1", local_km=80)
add("chandratal", "Chandratal (camps)", "चंद्रताल", 32.4780, 77.6150, "himachal", "stay", "remote",
    [("Chandratal Lake walk", 10)], months=SUMMER, tip="Camps only, open about mid-June to mid-October")
add("manali", "Manali", "मनाली", 32.2432, 77.1892, "himachal", "stay", "hill_premium",
    [("Solang Valley", 30), ("Atal Tunnel & Sissu", 70), ("Hadimba Temple & Old Manali", 10),
     ("Vashisht hot springs", 8), ("Rohtang Pass (permit, May–Nov)", 110, "Online permit needed; closed in winter", ROHTANG), ("Naggar Castle", 45)], local_km=80)
add("sissu", "Sissu (Lahaul)", "सिस्सू", 32.4820, 77.1250, "himachal", "stay", "hill",
    [("Sissu waterfall & lake", 5), ("Keylong & Kardang Monastery", 60)])
add("jispa", "Jispa", "जिस्पा", 32.6410, 77.1890, "himachal", "stay", "remote",
    [("Bhaga riverside", 5)], months=SUMMER)
add("kullu", "Kullu", "कुल्लू", 31.9578, 77.1095, "himachal", "stay", "hill",
    [("River rafting at Babeli/Pirdi", 20), ("Bijli Mahadev", 40), ("Kullu shawl factories", 10)])
add("kasol", "Kasol", "कसोल", 32.0099, 77.3150, "himachal", "stay", "hill",
    [("Manikaran Sahib & hot springs", 10), ("Tosh & Kalga villages", 40), ("Chalal walk", 5)])
add("jibhi", "Jibhi", "जीभी", 31.5900, 77.3700, "himachal", "stay", "hill",
    [("Jibhi waterfall", 3), ("Jalori Pass & Serolsar Lake", 25), ("Chehni Kothi", 15)])
add("tirthan", "Tirthan Valley", "तीर्थन घाटी", 31.6400, 77.4400, "himachal", "stay", "hill",
    [("Great Himalayan National Park gate", 10), ("Trout farms & river walk", 5)])
add("mandi", "Mandi", "मंडी", 31.7080, 76.9318, "himachal", "stay", "hill",
    [("Bhootnath & Panchvaktra temples", 5), ("Rewalsar Lake", 50), ("Prashar Lake", 100)])
add("bir", "Bir Billing", "बीर बिलिंग", 32.0440, 76.7230, "himachal", "stay", "hill",
    [("Paragliding from Billing (Get Quote)", 30), ("Tibetan colony & monasteries", 5)])
add("palampur", "Palampur", "पालमपुर", 32.1100, 76.5363, "himachal", "stay", "hill",
    [("Tea gardens", 10), ("Baijnath Temple", 30), ("Andretta artists' village", 25)])
add("dharamshala", "Dharamshala / McLeodganj", "धर्मशाला / मैक्लोडगंज", 32.2190, 76.3234, "himachal", "stay", "hill_premium",
    [("Dalai Lama Temple, McLeodganj", 10), ("Bhagsu Nag & waterfall", 12), ("HPCA Stadium", 10),
     ("Naddi & Dal Lake", 15), ("Kangra Fort", 40), ("Triund trek (Get Quote)", 10)])
add("dalhousie", "Dalhousie", "डलहौज़ी", 32.5387, 75.9710, "himachal", "stay", "hill_premium",
    [("Khajjiar — Mini Switzerland", 50), ("Panchpula", 10), ("Dainkund Peak", 25), ("St John's Church", 5)])
add("chamba", "Chamba", "चंबा", 32.5534, 76.1258, "himachal", "stay", "hill",
    [("Chamunda & Lakshmi Narayan temples", 5), ("Bhuri Singh Museum", 3)])

# ---------- Mata / Shakti Peeth circuit (Himachal "Nau Devi") ----------
add("nainadevi", "Naina Devi", "नैना देवी", 31.3058, 76.5353, "pilgrim", "temple", "pilgrim",
    [("Shri Naina Devi Ji darshan (ropeway)", 5), ("Anandpur Sahib Gurudwara", 40), ("Gobind Sagar Lake view", 20)],
    tip="Ropeway or 1.5 km climb to the shrine")
add("chintpurni", "Chintpurni", "चिंतपूर्णी", 31.8200, 76.0000, "pilgrim", "temple", "pilgrim",
    [("Maa Chintpurni darshan", 3)], tip="Navratri brings 2–4 hour queues")
add("jwalaji", "Jwala Ji", "ज्वाला जी", 31.8760, 76.3250, "pilgrim", "temple", "pilgrim",
    [("Jwalamukhi Devi darshan (eternal flames)", 3), ("Gorakh Dibbi", 2)])
add("kangra", "Kangra (Brajeshwari Devi)", "कांगड़ा (बज्रेश्वरी देवी)", 32.1000, 76.2690, "pilgrim", "temple", "pilgrim",
    [("Maa Brajeshwari Devi darshan", 3), ("Kangra Fort", 6), ("Masroor rock-cut temples", 70)])
add("chamunda", "Chamunda Devi", "चामुंडा देवी", 32.1446, 76.4011, "pilgrim", "temple", "pilgrim",
    [("Chamunda Nandikeshwar Dham darshan", 3)])
add("katra", "Katra (Vaishno Devi)", "कटरा (वैष्णो देवी)", 32.9916, 74.9318, "kashmir", "temple", "pilgrim_city",
    [("Mata Vaishno Devi Bhawan (13 km trek / helicopter)", 0, "Yatra registration (RFID card) required"), ("Shiv Khori", 160)],
    tip="Keep a full day for the Bhawan trek")

# ---------- Kashmir ----------
add("srinagar", "Srinagar", "श्रीनगर", 34.0837, 74.7973, "kashmir", "stay", "kashmir",
    [("Dal Lake shikara ride", 10), ("Mughal Gardens — Nishat, Shalimar, Chashme Shahi", 30), ("Shankaracharya Temple", 15),
     ("Doodhpathri", 90), ("Yusmarg", 100)], tip="One night on a houseboat is a classic")
add("gulmarg", "Gulmarg", "गुलमर्ग", 34.0484, 74.3805, "kashmir", "stay", "kashmir_resort",
    [("Gulmarg Gondola (book online)", 5), ("Khilanmarg walk", 6), ("Strawberry valley", 10)])
add("pahalgam", "Pahalgam", "पहलगाम", 34.0161, 75.3150, "kashmir", "stay", "kashmir_resort",
    [("Aru, Betaab & Chandanwari valleys (local union taxi)", 50), ("Baisaran meadow (pony)", 10)])
add("sonamarg", "Sonamarg", "सोनमर्ग", 34.3030, 75.2930, "kashmir", "stay", "kashmir_resort",
    [("Thajiwas Glacier (pony)", 10), ("Zero Point, Zojila (local taxi)", 60)])
add("baltal", "Baltal (Amarnath base camp)", "बालटाल (अमरनाथ बेस कैंप)", 34.2540, 75.4100, "kashmir", "temple", "remote",
    [("Shri Amarnath cave darshan (trek, pony or palki on request)", 16, "start before dawn, back at camp by evening")],
    months=[7, 8], local_km=20,
    tip="Amarnath Yatra permit (route + date) and Compulsory Health Certificate needed; age 13–70")
add("chandanwari", "Chandanwari (Amarnath trek, Pahalgam route)", "चंदनवाड़ी (अमरनाथ पैदल यात्रा, पहलगाम रूट)", 34.0760, 75.4280, "kashmir", "temple", "remote",
    [("Trek Chandanwari → Pissu Top → Sheshnag camp", 0, "night in yatra tents"),
     ("Trek Sheshnag → Mahagunas Pass (4,276 m) → Panchtarni camp", 0, "night in yatra tents")],
    months=[7, 8], local_km=0,
    tip="Car drops you at the Chandanwari road-head; nights in yatra tents at Sheshnag and Panchtarni")

# ---------- Ladakh ----------
add("kargil", "Kargil", "कारगिल", 34.5539, 76.1349, "ladakh", "stay", "ladakh",
    [("Kargil War Memorial, Drass", 120)])
add("leh", "Leh", "लेह", 34.1526, 77.5771, "ladakh", "stay", "ladakh",
    [("Shanti Stupa & Leh Palace", 10), ("Hall of Fame & Magnetic Hill", 70), ("Thiksey, Shey & Hemis monasteries", 90),
     ("Sangam — Indus & Zanskar", 70)], tip="Rest day on arrival (3,500 m) is a must", local_km=70)
add("nubra", "Nubra Valley (Hunder)", "नुब्रा घाटी", 34.5800, 77.4700, "ladakh", "stay", "ladakh",
    [("Hunder sand dunes & Bactrian camels", 5), ("Diskit Monastery", 15), ("Turtuk village", 160)])
add("pangong", "Pangong Lake", "पैंगोंग झील", 33.9450, 78.4200, "ladakh", "stay", "ladakh",
    [("Pangong lakeside sunrise", 5)], tip="Camps/cottages, very cold nights")
add("sarchu", "Sarchu (camps)", "सरचू", 32.9100, 77.5800, "ladakh", "stay", "remote",
    [("Camp stay on the Manali–Leh highway", 0)], months=SUMMER)

# ---------- Uttarakhand ----------
add("haridwar", "Haridwar", "हरिद्वार", 29.9457, 78.1642, "uttarakhand", "temple", "pilgrim_city",
    [("Har Ki Pauri Ganga Aarti", 5), ("Mansa Devi & Chandi Devi (ropeway)", 10)])
add("rishikesh", "Rishikesh", "ऋषिकेश", 30.0869, 78.2676, "uttarakhand", "stay", "hill",
    [("Triveni Ghat aarti", 5), ("Ram Jhula, Laxman Jhula & Beatles Ashram", 10), ("River rafting at Shivpuri (Get Quote)", 40),
     ("Neelkanth Mahadev", 60)])
add("mussoorie", "Mussoorie", "मसूरी", 30.4598, 78.0644, "uttarakhand", "stay", "hill_premium",
    [("Kempty Falls", 30), ("Mall Road & Gun Hill", 5), ("Landour & Char Dukan", 10), ("Dhanaulti", 60)])
add("barkot", "Barkot", "बड़कोट", 30.8090, 78.2070, "uttarakhand", "temple", "pilgrim",
    [("Yamunotri Dham (6 km trek from Janki Chatti)", 90, "Char Dham registration required")], months=DHAM)
add("uttarkashi", "Uttarkashi", "उत्तरकाशी", 30.7268, 78.4354, "uttarakhand", "temple", "pilgrim",
    [("Gangotri Dham", 200, "Char Dham registration required"), ("Kashi Vishwanath, Uttarkashi", 5)], months=DHAM)
add("guptkashi", "Guptkashi / Sitapur", "गुप्तकाशी", 30.5240, 79.0800, "uttarakhand", "temple", "pilgrim",
    [("Kedarnath Dham (16 km trek from Gaurikund / helicopter)", 60, "Char Dham registration required")], months=DHAM,
    tip="Kedarnath needs 2 nights here: trek up, darshan, trek down")
add("joshimath", "Joshimath / Pipalkoti", "जोशीमठ", 30.5550, 79.5640, "uttarakhand", "stay", "pilgrim",
    [("Auli (ropeway / road)", 30)])
add("badrinath", "Badrinath", "बद्रीनाथ", 30.7433, 79.4938, "uttarakhand", "temple", "pilgrim",
    [("Badrinath Dham darshan & Tapt Kund", 3, "Char Dham registration required"), ("Mana — first Indian village", 6)], months=DHAM)
add("nainital", "Nainital", "नैनीताल", 29.3803, 79.4636, "uttarakhand", "stay", "hill_premium",
    [("Naini Lake boating & Mall Road", 5), ("Bhimtal, Sattal & Naukuchiatal", 50), ("Kainchi Dham (Neem Karoli Baba)", 40)])
add("corbett", "Jim Corbett (Ramnagar)", "जिम कॉर्बेट", 29.3940, 79.1260, "uttarakhand", "stay", "hill",
    [("Jungle safari — Bijrani / Jhirna / Dhikala (book online)", 40), ("Garjiya Devi Temple", 15)])

# ---------- v0.5 (16 Oct 2026): Agra & Mathura, Rajasthan, Kumaon & Garhwal extras, Himachal extras, J&K / Ladakh extras ----------
# ---- Uttar Pradesh: Agra & Braj ----
add("agra", "Agra", "आगरा", 27.1767, 78.0081, "up", "stay", "metro",
    [("Taj Mahal at sunrise (closed Fridays)", 10, "Buy tickets online; closed on Fridays"), ("Agra Fort", 8), ("Mehtab Bagh sunset view", 15),
     ("Fatehpur Sikri", 80), ("Itimad-ud-Daulah (Baby Taj)", 10)], tip="Agra Cantt railway / Yamuna Expressway from Delhi (~3.5 h)")
add("mathura", "Mathura – Vrindavan", "मथुरा – वृंदावन", 27.4924, 77.6737, "up", "temple", "pilgrim_city",
    [("Shri Krishna Janmabhoomi darshan", 5), ("Banke Bihari & Prem Mandir, Vrindavan", 25), ("ISKCON Vrindavan", 25),
     ("Govardhan parikrama (21 km, optional)", 50), ("Barsana & Nandgaon", 110)], tip="Keep phones/leather items out at Janmabhoomi; evening Prem Mandir lights")
# ---- Rajasthan ----
add("jaipur", "Jaipur", "जयपुर", 26.9124, 75.7873, "rajasthan", "hub", "rajasthan",
    [("Amber Fort & Jal Mahal", 30), ("Hawa Mahal, City Palace & Jantar Mantar", 10), ("Nahargarh sunset", 20),
     ("Chokhi Dhani evening", 40), ("Birla Mandir & Albert Hall", 10)], tip="Jaipur airport / railway station pickup", local_km=70)
add("pushkar", "Pushkar – Ajmer", "पुष्कर – अजमेर", 26.4897, 74.5511, "rajasthan", "temple", "pilgrim",
    [("Brahma Temple & Pushkar Lake ghats", 3), ("Ajmer Sharif Dargah", 30), ("Savitri Mata ropeway", 5)],
    tip="Camel fair in Kartik (Oct/Nov) — hotels fill up")
add("ranthambore", "Ranthambore (Sawai Madhopur)", "रणथंभौर", 26.0173, 76.5026, "rajasthan", "stay", "rajasthan",
    [("Jungle safari — morning / afternoon (book online, Get Quote)", 40), ("Ranthambore Fort & Trinetra Ganesh", 20)],
    months=[10, 11, 12, 1, 2, 3, 4, 5, 6], tip="Park closed July–September for monsoon; safaris book out 30+ days ahead")
add("bikaner", "Bikaner", "बीकानेर", 28.0229, 73.3119, "rajasthan", "stay", "rajasthan",
    [("Junagarh Fort", 5), ("Karni Mata Temple, Deshnok", 65), ("Camel Research Centre", 20)])
add("jaisalmer", "Jaisalmer", "जैसलमेर", 26.9157, 70.9083, "rajasthan", "stay", "rajasthan",
    [("Golden Fort & Patwon ki Haveli", 5), ("Sam sand dunes — camel ride & desert camp", 90), ("Gadisar Lake sunrise", 5),
     ("Kuldhara & Longewala war memorial", 250)], tip="Desert camp night at Sam is the highlight; very hot Apr–Jun", local_km=70)
add("jodhpur", "Jodhpur", "जोधपुर", 26.2389, 73.0243, "rajasthan", "stay", "rajasthan",
    [("Mehrangarh Fort & Jaswant Thada", 10), ("Blue City walk & Clock Tower market", 5), ("Umaid Bhawan Palace museum", 10),
     ("Osian temples", 130)])
add("kumbhalgarh", "Kumbhalgarh – Ranakpur", "कुंभलगढ़ – रणकपुर", 25.1528, 73.5872, "rajasthan", "stay", "remote",
    [("Kumbhalgarh Fort — 36 km wall", 5), ("Ranakpur Jain Temple", 70)])
add("udaipur", "Udaipur", "उदयपुर", 24.5854, 73.7125, "rajasthan", "stay", "rajasthan",
    [("City Palace & Lake Pichola boat ride", 8), ("Jagdish Temple & Bagore ki Haveli dance show", 5), ("Sajjangarh (Monsoon Palace) sunset", 20),
     ("Eklingji & Nathdwara (Shrinathji)", 100), ("Chittorgarh Fort", 240)], local_km=70)
add("mountabu", "Mount Abu", "माउंट आबू", 24.5926, 72.7156, "rajasthan", "stay", "hill",
    [("Dilwara Jain Temples", 5), ("Nakki Lake & Sunset Point", 5), ("Guru Shikhar", 30), ("Achalgarh", 20)])
# ---- Uttarakhand: Kumaon & Garhwal extras ----
add("kathgodam", "Kathgodam / Haldwani", "काठगोदाम", 29.2650, 79.5470, "uttarakhand", "hub", "metro", tip="Railhead for Nainital & Kumaon (Shatabdi / Ranikhet Express)")
add("kainchi", "Kainchi Dham", "कैंची धाम", 29.4150, 79.5136, "uttarakhand", "temple", "pilgrim",
    [("Neem Karoli Baba ashram darshan", 2, "No photography inside; big crowd on 15 June bhandara")], tip="Usually a stop on the way to Nainital / Almora; stays are limited")
add("bhimtal", "Bhimtal – Sattal", "भीमताल – सातताल", 29.3445, 79.5631, "uttarakhand", "stay", "hill",
    [("Bhimtal Lake & island aquarium", 3), ("Sattal birding & boating", 15), ("Naukuchiatal", 10)])
add("mukteshwar", "Mukteshwar", "मुक्तेश्वर", 29.4722, 79.6479, "uttarakhand", "stay", "hill",
    [("Mukteshwar Mahadev & Chauli ki Jali", 3), ("Himalayan sunrise view", 2), ("Fruit orchards & Bhalu Gaad waterfall", 15)])
add("almora", "Almora", "अल्मोड़ा", 29.5971, 79.6591, "uttarakhand", "stay", "hill",
    [("Kasar Devi Temple", 10), ("Jageshwar Dham (124 temples)", 70), ("Binsar Wildlife Sanctuary & Zero Point", 60), ("Chitai Golu Devta", 15)])
add("kausani", "Kausani", "कौसानी", 29.8425, 79.6027, "uttarakhand", "stay", "hill",
    [("300 km Himalayan panorama — Trishul, Nanda Devi", 2), ("Anasakti (Gandhi) Ashram", 2), ("Baijnath Temple, Garur", 40), ("Tea estate", 5)])
add("ranikhet", "Ranikhet", "रानीखेत", 29.6434, 79.4322, "uttarakhand", "stay", "hill",
    [("Jhula Devi Temple & Chaubatia Gardens", 15), ("Majkhali view point", 25), ("Golf course & KRC Museum", 5)])
add("lansdowne", "Lansdowne", "लैंसडाउन", 29.8377, 78.6871, "uttarakhand", "stay", "hill",
    [("Tip-n-Top & Bhulla Tal", 5), ("Tarkeshwar Mahadev", 70), ("St Mary's Church & War Memorial", 3)])
add("dhanaulti", "Dhanaulti – Kanatal", "धनोल्टी – कानाताल", 30.4267, 78.2413, "uttarakhand", "stay", "hill",
    [("Eco Park & Surkanda Devi (ropeway)", 15), ("Tehri Lake water sports (Get Quote)", 50), ("Camp evening", 0)])
add("chopta", "Chopta – Tungnath", "चोपता – तुंगनाथ", 30.4895, 79.1927, "uttarakhand", "stay", "remote",
    [("Tungnath Temple & Chandrashila trek (4 km, 3,680 m)", 5, "Trek starts at dawn; temple open ~May–Nov"), ("Deoria Tal", 25), ("Ukhimath Omkareshwar", 30)],
    months=[3, 4, 5, 6, 9, 10, 11, 12], tip="Camps and small lodges; heavy snow Jan–Feb, road often shut")
add("auli", "Auli", "औली", 30.5293, 79.5658, "uttarakhand", "stay", "remote",
    [("Auli ropeway & Gorson Bugyal", 5), ("Skiing / snow play Jan–Mar (Get Quote)", 0), ("Joshimath Narsingh Temple", 15), ("Badrinath day trip (May–Oct)", 90, "", DHAM)],
    tip="Via Joshimath; SUV advised. Snow Dec–Mar, meadows Apr–Jun")
# ---- Himachal extras ----
add("khajjiar", "Khajjiar", "खज्जियार", 32.5490, 76.0620, "himachal", "stay", "hill",
    [("Khajjiar meadow & lake — Mini Switzerland", 2), ("Kalatop Wildlife Sanctuary", 15), ("Zorbing & horse ride (Get Quote)", 0)],
    tip="Road from Dalhousie can close after heavy snow (Jan–Feb)")
add("barot", "Barot", "बरोट", 32.0330, 76.8450, "himachal", "stay", "remote",
    [("Uhl river & trout fishing", 3), ("Nargu Wildlife Sanctuary walk", 10), ("Lohardi & Rajgundha", 40)])
add("rewalsar", "Rewalsar", "रिवालसर", 31.6340, 76.8330, "himachal", "temple", "pilgrim",
    [("Rewalsar Lake — Padmasambhava statue, gurudwara & temples", 2), ("Naina Devi (Rewalsar) & seven lakes", 15)], stay=True)
add("baijnath", "Baijnath", "बैजनाथ", 32.0523, 76.6487, "himachal", "temple", "pilgrim",
    [("Baijnath Shiva Temple (1204 AD)", 2), ("Bir Tibetan colony", 15)], tip="Usually a 1-hour stop between Palampur and Bir/Mandi")
add("shoja", "Shoja", "शोजा", 31.5560, 77.3650, "himachal", "stay", "hill",
    [("Jalori Pass & Serolsar Lake (5 km walk)", 15), ("Raghupur Fort meadow", 15), ("Waterfall point", 5)],
    months=[3, 4, 5, 6, 7, 8, 9, 10, 11, 12], tip="Jalori Pass closes in heavy snow (Jan–Feb)")
# ---- Punjab ----
add("anandpur", "Anandpur Sahib", "आनंदपुर साहिब", 31.2390, 76.5020, "punjab", "temple", "pilgrim",
    [("Takht Sri Kesgarh Sahib", 2), ("Virasat-e-Khalsa museum (closed Mondays)", 3), ("Naina Devi (ropeway)", 20)])
# ---- Jammu & Kashmir / Ladakh extras ----
add("patnitop", "Patnitop", "पटनीटॉप", 33.0880, 75.3270, "kashmir", "stay", "hill",
    [("Nathatop & Sanasar meadow (paragliding, Get Quote)", 30), ("Patnitop skyview gondola", 10), ("Naag Mandir & pine walks", 3)],
    tip="2 h from Katra — a cool break after the Vaishno Devi trek")
add("lamayuru", "Lamayuru", "लामायुरू", 34.2830, 76.7730, "ladakh", "stay", "ladakh",
    [("Lamayuru Monastery & moonland", 3), ("Alchi Monastery", 60), ("Fotu La view", 15)])
add("tsomoriri", "Tso Moriri (Korzok)", "त्सो मोरीरी", 32.9630, 78.2640, "ladakh", "stay", "remote",
    [("Tso Moriri lakeside & Korzok Monastery", 3), ("Puga hot springs & Tso Kar", 60)],
    months=[5, 6, 7, 8, 9, 10], tip="4,500 m — only after 2+ nights in Leh; Inner Line Permit")

# ---------- v1.8 (29 Oct 2026): Kashi – Prayagraj – Ayodhya (UP pilgrim circuit; fly-in / rail-in at Varanasi) ----------
add("varanasi", "Varanasi (Kashi)", "वाराणसी (काशी)", 25.3176, 82.9739, "up", "hub", "pilgrim_city",
    [("Kashi Vishwanath darshan & corridor", 5, "Phones, bags and leather items not allowed inside — lockers near the gates"),
     ("Dashashwamedh Ghat Ganga Aarti", 5), ("Sunrise boat ride on the ghats", 5), ("Sarnath — Dhamek Stupa & Buddhist temples", 25),
     ("Kaal Bhairav & Sankat Mochan temples", 10)], tip="Varanasi airport (Babatpur) / Varanasi Jn & Banaras railway station pickup; old-city lanes are walk-only — the car drops you at the nearest gate")
add("prayagraj", "Prayagraj (Triveni Sangam)", "प्रयागराज (त्रिवेणी संगम)", 25.4358, 81.8463, "up", "temple", "metro",
    [("Triveni Sangam boat ride & snan", 10), ("Bade (Lete) Hanuman Mandir & Akshayavat", 8), ("Anand Bhawan (closed Mondays)", 8),
     ("Alopi Devi Shakti Peeth", 8)], tip="Magh Mela (Jan–Feb) brings huge crowds and road diversions near the Sangam — plan the boat ride early morning")
add("ayodhya", "Ayodhya", "अयोध्या", 26.7922, 82.1998, "up", "temple", "pilgrim_city",
    [("Shri Ram Janmabhoomi Mandir darshan", 5, "Phones, bags and electronics not allowed — free lockers at the entry"),
     ("Hanuman Garhi & Kanak Bhawan", 5), ("Saryu Aarti at Ram ki Paidi / Naya Ghat", 5), ("Guptar Ghat & Dashrath Mahal", 15)],
    tip="Ayodhya Dham Jn railway station / Maharishi Valmiki airport; Ram Navami and Deepotsav (Diwali) bring very large crowds")
# v3.5 (1 Dec 2026): Lucknow — the main fly-in airport (Chaudhary Charan Singh Intl) and railhead for Ayodhya, ~135 km
add("lucknow", "Lucknow", "लखनऊ", 26.8467, 80.9462, "up", "hub", "metro",
    [("Bara Imambara & Bhool Bhulaiya", 8), ("Rumi Darwaza & Clock Tower", 8), ("Hazratganj walk & Lucknowi food", 6),
     ("Ambedkar Memorial Park", 12)], tip="Lucknow airport (Amausi) / Charbagh railway station pickup; Ayodhya is about 2½–3 hours by road")
# v3.6 (2 Dec 2026): Bodh Gaya + Gaya (Bihar) — Buddhist circuit and Gaya-ji pind daan; Gaya airport is ~7 km away
add("bodhgaya", "Bodh Gaya & Gaya", "बोधगया और गया", 24.6961, 84.9870, "bihar", "hub", "pilgrim_city",
    [("Mahabodhi Temple & Bodhi Tree", 3, "Mobile phones not allowed inside the temple complex — deposit them at the counter near the gate"),
     ("Great Buddha Statue & monasteries (Thai, Japanese, Bhutanese)", 6), ("Vishnupad Temple & Phalgu river, Gaya (pind daan)", 30),
     ("Sujata Stupa & Dungeshwari caves", 30)],
    tip="Gaya airport (about 7 km) / Gaya Jn railway station pickup; Pitru Paksha (Sep–Oct) fills Gaya for pind daan — book early")

# v3.7 (3 Dec 2026): Rajgir & Nalanda (Bihar Buddhist / Jain circuit, ~75 km from Bodh Gaya) + Patna hub (Bihar's main airport)
add("rajgir", "Rajgir & Nalanda", "राजगीर और नालंदा", 25.0270, 85.4200, "bihar", "temple", "pilgrim_city",
    [("Vishwa Shanti Stupa ropeway & Griddhakuta (Vulture's Peak)", 8),
     ("Nalanda Mahavihara ruins (UNESCO) & site museum", 28),
     ("Brahmakund hot springs & Venu Van", 4), ("Xuanzang Memorial Hall, Nalanda", 30),
     ("Pawapuri Jal Mandir (Jain)", 76)],
    tip="Gaya airport is about 2 h away, Patna airport about 2½–3 h; Rajgir railway station pickup. Nalanda ruins are 12 km from Rajgir")

add("patna", "Patna", "पटना", 25.5941, 85.1376, "bihar", "hub", "metro",
    [("Takht Sri Harimandir Ji, Patna Sahib", 20, "Cover your head and remove shoes; langar open to all"),
     ("Bihar Museum (closed Mondays)", 10), ("Golghar & Gandhi Maidan", 8)],
    tip="Patna airport (Jay Prakash Narayan) / Patna Jn railway station pickup; Rajgir and Nalanda are about 2½–3 hours by road")

# v3.8 (4 Dec 2026): Adi Kailash – Om Parvat yatra (Pithoragarh, Kumaon) — Jageshwar Dham on the way, Dharchula (Inner Line Permit town), Gunji base
add("jageshwar", "Jageshwar Dham", "जागेश्वर धाम", 29.6380, 79.8540, "uttarakhand", "temple", "pilgrim",
    [("Jageshwar temple group (124 stone temples)", 2), ("Vridh Jageshwar", 14), ("Jageshwar archaeological museum", 2)],
    tip="About 35 km from Almora in a deodar forest; the Shravan month (Jul–Aug) brings big crowds for the Jyotirlinga darshan")

add("dharchula", "Dharchula", "धारचूला", 29.8466, 80.5369, "uttarakhand", "stay", "remote",
    [("Kali river walk & Nepal border bridge view", 4), ("Narayan Ashram", 90, "Rough mountain road — about 2 h each way")],
    tip="Inner Line Permit town for Adi Kailash and Om Parvat (Tehsil office, after the medical fitness check); last ATMs and good mobile network before Gunji")

add("gunji", "Gunji (Adi Kailash & Om Parvat base)", "गुंजी (आदि कैलाश और ॐ पर्वत बेस)", 30.1840, 80.8650, "uttarakhand", "stay", "remote",
    [("Adi Kailash darshan, Jolingkong & Parvati Kund", 75, "Full day: Shiva temple at Jolingkong (about 4,600 m) and Parvati Kund — start early"),
     ("Om Parvat view at Nabhidhang (via Kalapani)", 40, "Clouds often hide Om Parvat after noon — go early morning"),
     ("Kuti village & Gunji homestays", 10)], months=[5, 6, 7, 8, 9, 10, 11],
    tip="Gunji is about 3,200 m — homestays and simple camps only, no ATMs; carry cash, woollens and your Inner Line Permit")

# v3.9 (5 Dec 2026): Sikkim & Darjeeling — Siliguri hub (Bagdogra airport / NJP railway station), Gangtok, Pelling, Darjeeling
add("siliguri", "Siliguri – Bagdogra / NJP", "सिलीगुड़ी – बागडोगरा / NJP", 26.7271, 88.3953, "northeast", "hub", "metro",
    [("Mahananda riverside & Salugara Monastery", 12), ("Coronation Bridge (Sevoke) view", 40)],
    tip="Bagdogra airport, about 14 km / New Jalpaiguri NJP railway station pickup; Gangtok and Darjeeling are about 3½–4½ hours by road")

add("gangtok", "Gangtok", "गंगटोक", 27.3314, 88.6138, "northeast", "stay", "hill_premium",
    [("MG Marg & Enchey Monastery", 8), ("Tsomgo Lake & Baba Harbhajan Mandir", 80, "Protected area — permit through a registered agent with photo ID and 2 photos; snow can close the road for a day"),
     ("Nathu La Pass (closed Mondays & Tuesdays)", 40, "Usually done with Tsomgo Lake the same day; Indian nationals only; permit a day ahead through a registered agent"),
     ("Rumtek Monastery", 50), ("Banjhakri Falls & Tashi viewpoint", 18)],
    tip="Sikkim-registered taxis run local sightseeing and the permit areas Tsomgo and Nathu La; foreign nationals need a Sikkim Restricted Area Permit at Rangpo / Bagdogra")

add("pelling", "Pelling", "पेलिंग", 27.3008, 88.2366, "northeast", "stay", "hill",
    [("Pemayangtse Monastery & Rabdentse ruins", 10), ("Pelling Skywalk & Chenrezig statue", 6),
     ("Khecheopalri Lake", 55), ("Kanchenjunga Falls & Rimbi", 50)],
    tip="Clearest Kanchenjunga sunrise views October–December and March–April; West Sikkim roads are slow — about 30 km/h")

add("darjeeling", "Darjeeling", "दार्जिलिंग", 27.0410, 88.2663, "northeast", "stay", "hill_premium",
    [("Tiger Hill sunrise", 25, "Leave about 4 AM; sunrise over Kanchenjunga when the sky is clear"),
     ("Batasia Loop & Ghoom Monastery", 16), ("Darjeeling Himalayan Railway toy train joy ride (UNESCO)", 6, "Toy train tickets price on request — book early on IRCTC"),
     ("Padmaja Naidu Zoo & Himalayan Mountaineering Institute (closed Thursdays)", 6), ("Happy Valley Tea Estate & Peace Pagoda", 10)],
    tip="Mall Road (Chowrasta) is walking only; Darjeeling gets fog and cold nights from November to February — carry warm layers")

# v4.1 (7 Dec 2026): North Sikkim — Lachung base for Yumthang Valley & Zero Point (protected area: permit through a registered agent at Gangtok)
add("lachung", "Lachung (Yumthang Valley)", "लाचुंग (युमथांग घाटी)", 27.6891, 88.7434, "northeast", "stay", "remote",
    [("Yumthang Valley & hot spring", 48, "Rhododendrons bloom April–May; snow from December to March"),
     ("Zero Point (Yumesamdong)", 48, "About 4,700 m beyond Yumthang — snow can stop cars short in winter; extra local taxi fare on request"),
     ("Lachung Monastery", 4)],
    tip="Lachung is about 2,700 m — homestays and simple hotels, cash only; North Sikkim permit through a registered agent at Gangtok (photo ID + 2 photos)")

# v4.2 (8 Dec 2026): Kerala — Kochi hub (Cochin airport / Ernakulam Jn), Munnar, Thekkady (Periyar), Alleppey houseboat night
add("kochi", "Kochi (Cochin)", "कोच्चि (कोचीन)", 9.9658, 76.2421, "kerala", "hub", "metro",
    [("Fort Kochi Chinese fishing nets & St Francis Church", 12), ("Mattancherry Palace & Jew Town (closed Fridays)", 10, "Paradesi Synagogue is closed on Fridays and Saturdays"),
     ("Marine Drive walk", 8), ("Kathakali show in Fort Kochi", 12, "Evening show — tickets price on request")],
    tip="Cochin International Airport is about 40 km / 1½ hours from Fort Kochi; Ernakulam Junction railway station pickup")

add("munnar", "Munnar", "मुन्नार", 10.0889, 77.0595, "kerala", "stay", "kerala",
    [("Eravikulam National Park (Rajamalai)", 30, "Closed about February–March for the Nilgiri tahr calving season; park bus from the gate — go early", [4, 5, 6, 7, 8, 9, 10, 11, 12, 1]),
     ("Mattupetty Dam & Echo Point", 26), ("Tata Tea Museum (closed Mondays)", 4), ("Top Station viewpoint", 64), ("Attukad Falls & tea gardens", 18)],
    tip="Munnar is about 1,600 m — nights are cool from November to February; the Kochi–Munnar ghat road takes about 4 hours")

add("thekkady", "Thekkady (Periyar)", "थेक्कडी (पेरियार)", 9.6031, 77.1615, "kerala", "stay", "kerala",
    [("Periyar Lake boat ride", 8, "Forest department boats — tickets at the boat landing, morning slots fill fast"),
     ("Spice plantation walk", 10), ("Kathakali & Kalaripayattu show", 4, "Evening show — tickets price on request")],
    tip="Kumily town is the base; jungle walks and bamboo rafting inside Periyar Tiger Reserve are price on request")

add("alleppey", "Alleppey (Alappuzha) houseboat", "अलेप्पी (अलाप्पुझा) हाउसबोट", 9.4981, 76.3388, "kerala", "stay", "houseboat",
    [("Backwater houseboat cruise", 0, "Check-in about 12 noon, cruise till sunset, overnight anchored, check-out about 9 AM; lunch, dinner and breakfast on board"),
     ("Alappuzha beach & lighthouse", 6), ("Shikara canoe ride in village canals", 8, "Price on request")],
    tip="The houseboat night is a private 1-bedroom AC boat with all meals; boats stop cruising after sunset and anchor for the night")

# v4.3 (9 Dec 2026): Goa — North Goa base (Calangute / Candolim; Mopa & Dabolim airports, Thivim / Madgaon rail) + South Goa base (Colva / Benaulim)
add("goa", "North Goa (Calangute / Candolim)", "उत्तर गोवा (कलंगुट / कैंडोलिम)", 15.5439, 73.7553, "goa", "hub", "goa",
    [("Fort Aguada & Sinquerim beach", 14), ("Calangute, Baga & Anjuna beaches", 12), ("Chapora Fort & Vagator sunset", 22),
     ("Panjim Fontainhas walk & Mandovi river cruise", 34, "Evening cruise tickets price on request"),
     ("Old Goa churches — Basilica of Bom Jesus & Se Cathedral", 50, "Dress modestly — shoulders and knees covered"),
     ("Dudhsagar Falls jeep safari", 150, "Forest-department jeeps from Collem; closed in the monsoon (about June–September) — price on request", [10, 11, 12, 1, 2, 3, 4, 5])],
    tip="Mopa (GOX) and Dabolim (GOI) airports are each about 1 hour from Calangute; Thivim and Madgaon railway pickup", local_km=50)

add("southgoa", "South Goa (Colva / Benaulim)", "दक्षिण गोवा (कोलवा / बेनौलिम)", 15.2650, 73.9250, "goa", "stay", "goa",
    [("Colva & Benaulim beaches", 6), ("Palolem beach", 80), ("Cabo de Rama Fort", 50),
     ("Mangueshi & Shantadurga temples, Ponda", 60, "Dress modestly; temples close for a few hours in the afternoon"),
     ("Spice plantation, Ponda", 70, "Guided walk with Goan lunch — price on request")],
    tip="South Goa is quieter, with long clean beaches; Dabolim airport and Madgaon railway station are about 30 minutes away", local_km=50)

# v4.4 (10 Dec 2026): South Kerala — Thiruvananthapuram (Trivandrum) hub, Kovalam and Varkala beaches (Kerala Tourism timings in research/festivals.md)
add("trivandrum", "Thiruvananthapuram (Trivandrum)", "तिरुवनंतपुरम (त्रिवेंद्रम)", 8.5241, 76.9366, "kerala", "hub", "metro",
    [("Sree Padmanabhaswamy Temple", 6, "Only Hindus are allowed inside; men wear mundu or dhoti and no shirt, women a sari or set-mundu — dhotis on rent at the gate"),
     ("Napier Museum & Art Gallery (closed Mondays)", 6, "Open 10 AM to 4:45 PM; on Wednesdays it opens only at 1 PM"),
     ("Shanghumukham beach", 16)],
    tip="Trivandrum International Airport is about 6 km from the city and 15 km from Kovalam; Thiruvananthapuram Central railway station pickup", local_km=40)

add("kovalam", "Kovalam", "कोवलम", 8.3988, 76.9784, "kerala", "stay", "kerala_beach",
    [("Lighthouse beach & Vizhinjam lighthouse", 4), ("Hawa beach sunset", 4),
     ("Poovar backwater & estuary boat ride", 36, "Boat price on request"),
     ("Kanyakumari day trip — Vivekananda Rock & Thiruvalluvar statue", 176, "About 2½ hours each way; the ferry to Vivekananda Rock runs about 8 AM to 4 PM — leave early")],
    tip="Kovalam is a crescent of three beaches; swim only between the lifeguard flags — the sea is rough from June to September", local_km=40)

add("varkala", "Varkala", "वर्कला", 8.7379, 76.7163, "kerala", "stay", "kerala_beach",
    [("Varkala North Cliff & Papanasam beach", 4), ("Janardhana Swamy Temple", 4, "Traditional dress inside; non-Hindus may see the temple from outside"),
     ("Sivagiri Mutt (Sree Narayana Guru)", 8), ("Kappil beach & backwater", 18)],
    tip="Cliff-top cafés and Ayurveda centres; the cliff path has no railings in places — take care after dark", local_km=40)

# v4.5 (11 Dec 2026): Kanyakumari (Tamil Nadu, India's southern tip) and Kumarakom (Vembanad lake) — timings in research/festivals.md
add("kanyakumari", "Kanyakumari", "कन्याकुमारी", 8.0883, 77.5385, "tamilnadu", "stay", "pilgrim_city",
    [("Sunrise at Triveni Sangam, land's end", 2, "Three seas meet here; reach the shore by about 6 AM"),
     ("Vivekananda Rock Memorial & Thiruvalluvar statue", 4, "Ferry roughly 8 AM to 4 PM, longer in the busy season; a glass bridge joins the two rocks — reach the jetty by 3 PM"),
     ("Kumari Amman (Bhagavathy) Temple", 2, "Men remove shirts inside; traditional dress, no phones"),
     ("Padmanabhapuram Palace (closed Mondays)", 70, "Wooden palace of the Travancore kings, 35 km towards Trivandrum; open 9 AM to 1 PM and 2 to 4:30 PM"),
     ("Sunset point & Gandhi Mandapam", 6)],
    tip="Kanyakumari is in Tamil Nadu, about 90 km (2½ hours) from Trivandrum airport; one night lets you see both sunrise and sunset over the sea", local_km=40)

add("kumarakom", "Kumarakom", "कुमारकोम", 9.6175, 76.4301, "kerala", "stay", "kerala_beach",
    [("Vembanad lake sunset shikara ride", 4, "Boat price on request"),
     ("Kumarakom Bird Sanctuary walk", 6, "Best 6 to 8 AM; migratory birds November to February"),
     ("Pathiramanal island boat trip", 20, "Boat price on request")],
    tip="Lake-side resorts on Vembanad lake; Kottayam railway station is 16 km and Kochi airport about 2½ hours away", local_km=40)

# v4.6 (12 Dec 2026): Tamil Nadu temple circuit — Madurai hub + Rameswaram (Jyotirlinga); Kanyakumari moved to region tamilnadu. Sources research/festivals.md
add("madurai", "Madurai", "मदुरै", 9.9252, 78.1198, "tamilnadu", "hub", "metro",
    [("Meenakshi Amman Temple", 4, "Phones and cameras are not allowed inside — deposit counters at the gates; traditional dress; the temple closes for a few hours in the afternoon"),
     ("Thirumalai Nayakkar Mahal", 4, "Sound and light show in the evening"),
     ("Gandhi Memorial Museum", 8), ("Vandiyur Mariamman Teppakulam", 10)],
    tip="Madurai airport is about 12 km from the city; Madurai Junction railway station pickup", local_km=40)

add("rameswaram", "Rameswaram", "रामेश्वरम", 9.2881, 79.3174, "tamilnadu", "temple", "pilgrim_city",
    [("Sunrise holy dip at Agni Theertham", 2, "The sea beside the temple — devotees bathe here first; carry a change of clothes"),
     ("Ramanathaswamy Temple & 22 theertham bath", 2, "Jyotirlinga; open about 5 AM to 1 PM and 3 PM to 9 PM; the 22-well bath runs in the morning and afternoon (small ticket); traditional dress is expected"),
     ("Dhanushkodi & Arichal Munai", 40, "About 20 km each way along the sea; police stop entry when the sea is rough — go in the morning or early afternoon"),
     ("Pamban bridge viewpoint", 25, "The road bridge looks over the sea and the new vertical-lift rail bridge, opened in 2025"),
     ("Dr APJ Abdul Kalam National Memorial & House of Kalam", 12)],
    tip="Rameswaram is an island joined by the Pamban bridge, about 170 km (3½–4 hours) from Madurai; one full day lets you do the temple, the 22-well bath and Dhanushkodi", local_km=40)

# v4.7 (13 Dec 2026): Kodaikanal hill station (Palani hills, 2,133 m) from Madurai — sources research/festivals.md + rates-sources.md
add("kodaikanal", "Kodaikanal", "कोडाइकनाल", 10.2381, 77.4892, "tamilnadu", "stay", "kodai",
    [("Kodai Lake boating & cycle ride", 3, "Rowing, pedal and shikara boats on the star-shaped lake; cycles for hire on the 5 km lake road"),
     ("Coaker's Walk & Bryant Park", 3, "A 1 km paved walk on the cliff edge — the valley view is best on a clear morning"),
     ("Pillar Rocks, Guna Caves & Pine Forest", 20, "Forest-department viewpoints on the Moir Point road; Pillar Rocks open about 9 AM to 4 PM; the caves are fenced and seen from outside"),
     ("Dolphin's Nose & Vattakanal", 16, "Downhill walk of about 1 km each way from Vattakanal to the rock — wear good shoes"),
     ("Silver Cascade Falls", 16, "On the ghat road about 8 km below the town — seen on the way up from Madurai"),
     ("Kurinji Andavar Temple", 8)],
    tip="Outstation cars need a Tamil Nadu e-pass to enter Kodaikanal (epass.tnega.org) — we apply with the car details; plastic water bottles under 5 litres are banned, carry a refillable bottle. Nights are cold from November to February", local_km=50)

# v4.8 (14 Dec 2026): Coimbatore hub — gateway to Ooty / the Nilgiris. Sources research/festivals.md + rates-sources.md
add("coimbatore", "Coimbatore", "कोयंबटूर", 11.0168, 76.9558, "tamilnadu", "hub", "metro",
    [("Adiyogi Shiva statue & Isha Yoga Center", 60, "About 30 km west of the city at Velliangiri foothills; the evening light show runs on some days — dress modestly"),
     ("Marudamalai Murugan Temple", 30, "Hill temple 12 km from the city; road up to the top")],
    tip="Coimbatore airport is about 10 km from the city; Coimbatore Junction railway station pickup — Ooty is about 3 hours away", local_km=40)

# v4.8 (14 Dec 2026): Ooty (Udhagamandalam, Nilgiris, ~2,240 m) with Coonoor — sources research/festivals.md + rates-sources.md
add("ooty", "Ooty (Udhagamandalam)", "ऊटी", 11.4102, 76.6950, "tamilnadu", "stay", "kodai",
    [("Government Botanical Garden", 4, "Open about 7 AM to 6:30 PM; the flower show is held in May"),
     ("Ooty Lake boating", 4, "Rowing, pedal and motor boats at the Tamil Nadu Tourism boat house"),
     ("Doddabetta Peak & Tea Factory", 20, "Highest point of the Nilgiris at 2,637 m, 10 km from town; the tea factory and museum is on the same road — clear mornings are best"),
     ("Government Rose Garden", 4, "Terraced garden with thousands of rose varieties; best March to June"),
     ("Pykara Falls & Pykara Lake", 45, "About 20 km towards Mudumalai; boating on the lake with a small ticket"),
     ("Nilgiri Mountain Railway toy train to Coonoor", 6, "UNESCO heritage line; seats sell out early — tickets on IRCTC, price on request; our car meets you at Coonoor"),
     ("Coonoor — Sim's Park, Lamb's Rock & Dolphin's Nose", 60, "Coonoor is 19 km below Ooty; tea-garden viewpoints over the plains")],
    tip="Outstation cars need a Tamil Nadu e-pass to enter the Nilgiris (epass.tnega.org) — we apply with the car details; single-use plastic is banned in the Nilgiris, carry a refillable bottle. From Coimbatore the Mettupalayam–Coonoor ghat road takes about 3 hours", local_km=50)

# v4.9 (15 Dec 2026): Karnataka — Bengaluru hub, Mysuru, Coorg. Sources research/festivals.md + rates-sources.md
add("bengaluru", "Bengaluru (Bangalore)", "बेंगलुरु", 12.9716, 77.5946, "karnataka", "hub", "metro",
    [("Lalbagh Botanical Garden", 12), ("Bangalore Palace", 12),
     ("Cubbon Park & Vidhana Soudha", 8, "Vidhana Soudha is seen from outside")],
    tip="Kempegowda airport is about 35 km north of the city; city railway station pickup — start early to beat the office traffic", local_km=50)

add("mysuru", "Mysuru (Mysore)", "मैसूर", 12.3052, 76.6552, "karnataka", "stay", "mysuru",
    [("Mysuru Palace", 5, "Open about 10 AM to 5:30 PM; no photography inside the halls; the palace is lit up on Sunday and public-holiday evenings"),
     ("Chamundi Hill & Chamundeshwari Temple", 26, "Hilltop Devi temple with the big Nandi on the way; it closes for a while in the afternoon"),
     ("Srirangapatna — Ranganathaswamy Temple & Tipu Sultan's summer palace", 36, "Island town on the Kaveri, on the Bengaluru road"),
     ("Brindavan Gardens musical fountain", 40, "About 20 km from the city; the fountain show starts around 6:30 PM"),
     ("St Philomena's Cathedral", 6),
     ("Mysuru Zoo (closed Tuesdays)", 6, "Open about 8:30 AM to 5:30 PM")],
    tip="The Bandipur–Mudumalai forest road from Mysuru to Ooty is closed at night, from about 8:30 PM to 6 AM — leave Mysuru after breakfast", local_km=50)

add("coorg", "Coorg (Madikeri)", "कूर्ग", 12.4244, 75.7382, "karnataka", "stay", "coorg",
    [("Raja's Seat sunset garden", 3, "Valley-view garden in Madikeri town"),
     ("Abbey Falls", 16, "A short walk down through coffee estates; fullest just after the monsoon"),
     ("Namdroling Monastery Golden Temple, Bylakuppe", 70, "Large Tibetan monastery near Kushalnagar, on the Mysuru road; dress modestly"),
     ("Dubare Elephant Camp", 60, "Short boat ride across the Kaveri; the morning visit is about 9 to 11 AM; boats stop when the river is high", [10, 11, 12, 1, 2, 3, 4, 5]),
     ("Talakaveri & Bhagamandala", 90, "Source of the river Kaveri and the temple at the river confluence; dress modestly"),
     ("Madikeri Fort & Omkareshwara Temple", 4)],
    tip="Coorg has no railway station or airport — Mysuru is about 3 hours away and Bengaluru 5½ to 6 hours; June to September brings very heavy rain", local_km=50)

# v5.0 (16 Dec 2026): Madhya Pradesh — Indore hub, Ujjain Mahakal, Omkareshwar, Maheshwar. Sources research/festivals.md + rates-sources.md
add("indore", "Indore", "इंदौर", 22.7196, 75.8577, "mp", "hub", "metro",
    [("Rajwada Palace & Sarafa food street", 6, "Holkar palace in the old city; the Sarafa food stalls open late in the evening — we confirm the palace timings with you"),
     ("Khajrana Ganesh Temple", 12)],
    tip="Indore airport is about 10 km from the city; Indore Junction railway station pickup", local_km=40)

add("ujjain", "Ujjain (Mahakal)", "उज्जैन", 23.1828, 75.7682, "mp", "stay", "pilgrim_city",
    [("Mahakaleshwar Jyotirlinga darshan", 3, "One of the 12 Jyotirlingas; the early-morning Bhasma Aarti needs a pass booked in advance on the temple website with photo ID, and phones are not allowed inside the temple"),
     ("Mahakal Lok corridor", 2, "Sculpture corridor beside the temple; most beautiful when lit up in the evening"),
     ("Harsiddhi Mata Shakti Peeth", 2, "Devi temple close to Mahakal, known for its two tall lamp towers"),
     ("Ram Ghat Shipra evening aarti", 4, "Riverside aarti around sunset"),
     ("Kal Bhairav Temple", 12),
     ("Mangalnath Temple", 12, "Known for Mangal dosh puja; the puja is arranged at the temple"),
     ("Sandipani Ashram", 10, "Where Lord Krishna is believed to have studied")],
    tip="Mahakal is very crowded in Shravan, on Mondays and on Maha Shivratri — keep two nights if you want the Bhasma Aarti", local_km=25)

add("omkareshwar", "Omkareshwar", "ओंकारेश्वर", 22.2456, 76.1510, "mp", "stay", "pilgrim_city",
    [("Omkareshwar Jyotirlinga darshan", 3, "One of the 12 Jyotirlingas, on an island in the Narmada reached by footbridge or boat; the temple closes for short breaks in the day"),
     ("Mamleshwar Temple", 2, "On the south bank; pilgrims visit it together with Omkareshwar"),
     ("Omkar Parvat parikrama", 0, "About 7 km on foot around the island; start early in the morning"),
     ("Narmada ghats & boat ride", 2, "Boats are arranged locally; price on request")],
    tip="Cars stop before the bridge; the last part to the temple is on foot — tell us if elders need help", local_km=15)

add("maheshwar", "Maheshwar", "महेश्वर", 22.1760, 75.5870, "mp", "stay", "mp_heritage",
    [("Ahilya Fort & Rajwada", 2, "Fort and palace of Devi Ahilyabai Holkar; open about 9 AM to 6 PM"),
     ("Mandu — Jahaz Mahal & Roopmati Pavilion", 95, "Hilltop fort town about 1 to 1½ hours away; half a day"),
     ("Narmada ghats at sunset", 2, "Stone ghats below the fort; boat rides are arranged locally, price on request"),
     ("Maheshwari saree weavers", 3, "Handloom centres near the fort")],
    tip="Maheshwar is small and walkable; stay near the fort for the evening on the ghats", local_km=15)

# v5.1 (17 Dec 2026): Gujarat — Ahmedabad + Rajkot hubs, Dwarka, Somnath, Sasan Gir. Sources research/festivals.md + rates-sources.md
add("ahmedabad", "Ahmedabad", "अहमदाबाद", 23.0225, 72.5714, "gujarat", "hub", "metro",
    [("Sabarmati Ashram", 10, "Mahatma Gandhi's ashram on the river; we confirm the visiting hours with you"),
     ("Adalaj Stepwell", 38, "Five-storey carved stepwell north of the city")],
    tip="Ahmedabad airport is about 10 km from the city; pickup from the railway station too — start early on long drive days such as Dwarka or Somnath", local_km=40)

add("rajkot", "Rajkot", "राजकोट", 22.3039, 70.8022, "gujarat", "hub", "metro",
    [("Kaba Gandhi No Delo", 4, "Childhood home of Mahatma Gandhi, now a small museum; we confirm the visiting hours with you")],
    tip="Rajkot is the shortest start for Dwarka and Somnath; the new airport at Hirasar is about 30 km outside the city", local_km=30)

add("dwarka", "Dwarka", "द्वारका", 22.2442, 68.9685, "gujarat", "stay", "gujarat",
    [("Dwarkadhish Temple darshan", 2, "Char Dham of the west; darshan is about 6:30 AM to 1 PM and 5 to 9:30 PM, and phones and cameras stay outside"),
     ("Nageshwar Jyotirlinga darshan", 34, "One of the 12 Jyotirlingas, about 17 km from Dwarka; closed in the afternoon, so we go in the morning"),
     ("Beyt Dwarka via Sudarshan Setu", 68, "Island temple of Lord Krishna, now reached by car over the cable-stayed bridge from Okha"),
     ("Rukmini Devi Temple", 5),
     ("Gomti Ghat at sunset", 2, "Where the Gomti meets the sea, beside the temple"),
     ("Shivrajpur Beach", 26, "Clean sandy beach north of Dwarka")],
    tip="Temples in Dwarka close from about 1 to 5 PM — plan darshan for the morning or evening; Janmashtami is extremely crowded", local_km=30)

add("somnath", "Somnath", "सोमनाथ", 20.8880, 70.4012, "gujarat", "stay", "gujarat",
    [("Somnath Jyotirlinga darshan & evening aarti", 2, "First of the 12 Jyotirlingas, on the seashore; open about 6 AM to 10 PM with aarti at 7 AM, 12 noon and 7 PM; phones are deposited outside"),
     ("Triveni Sangam & Gita Mandir", 4),
     ("Bhalka Tirth", 10, "Where Lord Krishna is believed to have been struck by the arrow"),
     ("Somnath seaside promenade at sunset", 2, "Sea walk near the temple; the light and sound show runs after the evening aarti except in the monsoon")],
    tip="The sea at Somnath is rough — enjoy the view, do not swim; Shravan, Mondays and Maha Shivratri are very crowded", local_km=20)

add("gir", "Sasan Gir", "सासण गिर", 21.1689, 70.5960, "gujarat", "stay", "gir",
    [("Gir jungle safari for Asiatic lions", 10, "Forest department permit and registered gypsy, price on request; closed 16 June to 15 October every year; carry the original photo ID used for the booking", [10, 11, 12, 1, 2, 3, 4, 5, 6]),
     ("Devalia Safari Park (closed Wednesdays)", 24, "Fenced safari zone, also open in the monsoon; price on request"),
     ("Junagadh — Uparkot Fort & Girnar foothills", 115, "Half-day trip to the old fort town below Girnar hill")],
    tip="Safari permits open online about three months ahead and sell out on weekends and holidays — share ID details early; sightings depend on luck", local_km=25)

# v5.2 (18 Dec 2026): Maharashtra — Mumbai hub, Nashik (Trimbakeshwar), Shirdi, Aurangabad (Grishneshwar, Ellora). Sources research/festivals.md + rates-sources.md
add("mumbai", "Mumbai", "मुंबई", 19.0896, 72.8656, "maharashtra", "hub", "mumbai",
    [("Gateway of India & Marine Drive", 50, "Seafront drive in South Mumbai; best in the evening"),
     ("Siddhivinayak Temple", 24, "Famous Ganesh temple at Prabhadevi; Tuesdays are very crowded")],
    tip="Pickup from the airport, railway station or hotel — leave Mumbai early, the morning traffic is heavy", local_km=50)

add("nashik", "Nashik & Trimbakeshwar", "नासिक और त्र्यंबकेश्वर", 19.9975, 73.7898, "maharashtra", "stay", "nashik",
    [("Panchavati, Ramkund & Kalaram Temple", 10, "Godavari ghats and the temples of the Ramayana story in old Nashik"),
     ("Trimbakeshwar Jyotirlinga darshan", 60, "One of the 12 Jyotirlingas, about 30 km from Nashik; reach early, the queue is long on Mondays and in Shravan"),
     ("Pandav Leni caves", 18, "Old rock-cut Buddhist caves on a hill, about 20 minutes of steps"),
     ("Nashik vineyard visit", 30, "Vineyard and winery stop outside the city; tours are priced on request")],
    tip="Trimbakeshwar is about 1 hour from Nashik city; Kumbh works are going on in both towns, so keep extra time", local_km=30)

add("shirdi", "Shirdi", "शिरडी", 19.7645, 74.4762, "maharashtra", "stay", "shirdi",
    [("Sai Baba Samadhi Mandir & Dwarkamai darshan", 3, "Aartis at dawn, 12 noon, sunset and 10 PM; phones are not allowed inside"),
     ("Shani Shingnapur Temple", 145, "Open-air Shani temple about 72 km from Shirdi; Saturdays and Amavasya are very crowded")],
    tip="Thursdays, weekends and festival days bring the longest queues in Shirdi — book the darshan pass on the Sansthan website with photo ID", local_km=15)

add("aurangabad", "Aurangabad (Chhatrapati Sambhajinagar)", "औरंगाबाद (छत्रपति संभाजीनगर)", 19.8762, 75.3433, "maharashtra", "stay", "aurangabad",
    [("Bibi Ka Maqbara", 10, "Mughal tomb that looks like a smaller Taj Mahal"),
     ("Grishneshwar Jyotirlinga darshan", 62, "One of the 12 Jyotirlingas, close to the Ellora caves; men are asked to remove their shirts before the inner sanctum"),
     ("Ellora Caves & Kailasa Temple (closed Tuesdays)", 5, "World Heritage caves with a temple cut from a single rock"),
     ("Daulatabad Fort", 8, "Hill fort on the Ellora road; a steep climb to the top"),
     ("Ajanta Caves (closed Mondays)", 205, "World Heritage painted caves; a full day from the city")],
    tip="Ellora is closed on Tuesdays and Ajanta on Mondays — choose your dates around them", local_km=30)

# v6.2 (28 Dec 2026): Pune hub + Bhimashankar Jyotirlinga (reopened 15 Jun 2026 after the Kumbh renovation closure). Sources research/festivals.md (freepressjournal 31 May 2026, curlytales 1 Jun 2026) + rates-sources.md
add("pune", "Pune", "पुणे", 18.5204, 73.8567, "maharashtra", "hub", "pune",
    [("Shaniwar Wada & Dagdusheth Halwai Ganpati", 12, "Old Peshwa fort walls and Pune's most loved Ganesh temple, a short walk apart in the old city"),
     ("Aga Khan Palace & Kasturba samadhi", 16, "Palace where Mahatma Gandhi and Kasturba were held in 1942–44; her samadhi is in the garden")],
    tip="Pickup from Pune airport, railway station or hotel; Bhimashankar is about 3 hours (110 km) away on a hill road", local_km=40)

add("bhimashankar", "Bhimashankar Jyotirlinga", "भीमाशंकर ज्योतिर्लिंग", 19.0730, 73.5360, "maharashtra", "temple", "bhimashankar",
    [("Bhimashankar Jyotirlinga darshan", 2, "One of the 12 Jyotirlingas, deep in the Sahyadri forest; the temple reopened on 15 June 2026 after renovation works, online darshan registration with a daily limit was announced, so register before the trip and carry photo ID — works continue in phases"),
     ("Gupt Bhimashankar forest walk", 4, "Short forest trail to the hidden source of the Bhima river inside the wildlife sanctuary, home of the giant Malabar squirrel; slippery in the rains"),
     ("Nagphani viewpoint", 6, "Cliff-edge point looking down on the Konkan plains; often lost in mist from June to September")],
    tip="Bhimashankar is about 3 hours (110 km) from Pune on a narrow ghat road and has only simple lodges and jungle resorts. Mondays, Shravan and Maha Shivratri are very crowded; in the monsoon thick fog closes in after dark, so finish the drive by sunset", local_km=15)

# v5.3 (19 Dec 2026): Tirupati Balaji — Chennai hub, Mahabalipuram, Kanchipuram, Tirupati, Srikalahasti. Sources research/festivals.md + rates-sources.md
add("chennai", "Chennai", "चेन्नई", 13.0827, 80.2707, "tamilnadu", "hub", "chennai",
    [("Marina Beach & Kapaleeshwarar Temple", 16, "Long city beach and the old Shiva temple of Mylapore; best in the evening")],
    tip="Pickup from the airport, railway station or hotel — leave Chennai early, the morning traffic is heavy", local_km=40)

add("mahabalipuram", "Mahabalipuram (Mamallapuram)", "महाबलीपुरम (मामल्लपुरम)", 12.6208, 80.1945, "tamilnadu", "stay", "mahabalipuram",
    [("Shore Temple & Five Rathas", 6, "World Heritage stone temples by the sea; open about 6 AM to 6 PM"),
     ("Arjuna's Penance & Krishna's Butterball", 3, "Giant rock carving and the famous balancing boulder, a short walk apart"),
     ("Mahabalipuram beach at sunrise", 3)],
    tip="The sea at Mahabalipuram is rough — enjoy the beach, do not swim; start the monuments early, there is little shade", local_km=20)

add("kanchipuram", "Kanchipuram", "कांचीपुरम", 12.8342, 79.7036, "tamilnadu", "temple", "pilgrim_city",
    [("Kamakshi Amman & Ekambareswarar temples", 6, "Two great temples of the old temple city; they close in the afternoon, so we go in the morning"),
     ("Varadharaja Perumal Temple", 10, "Large Vishnu temple with a carved pillared hall"),
     ("Kanchipuram silk weavers", 4, "Silk saree weaving town; shopping is optional")],
    tip="Kanchipuram temples close for a few hours from about noon — reach before 11 AM", local_km=20)

add("tirupati", "Tirupati (Tirumala Balaji)", "तिरुपति (तिरुमला बालाजी)", 13.6288, 79.4192, "andhra", "stay", "tirupati",
    [("Padmavathi Temple, Tiruchanur", 10, "Temple of Goddess Padmavathi, about 5 km from Tirupati; many families visit her along with Balaji"),
     ("Tirumala Balaji (Sri Venkateswara) darshan", 50, "Darshan tickets are booked in advance on the TTD website with photo ID and are not part of this estimate; free darshan can take many hours, so the day is kept for it"),
     ("Kapila Theertham", 6, "Shiva temple and waterfall at the foot of the Tirumala hills"),
     ("Govindaraja Swamy Temple", 3)],
    tip="Book Tirumala darshan first and then fix the trip dates — TTD releases tickets online about two to three months ahead", local_km=30)

add("srikalahasti", "Srikalahasti", "श्रीकालहस्ती", 13.7498, 79.6984, "andhra", "temple", "pilgrim",
    [("Srikalahasti Temple darshan", 4, "Famous Shiva temple about 36 km from Tirupati; Rahu-Ketu puja runs about 6 AM to 6 PM with tokens at the temple counter")],
    tip="Srikalahasti is usually visited after Tirumala, on the way back to Chennai", local_km=15)

# v5.4 (20 Dec 2026): Odisha — Bhubaneswar hub, Konark, Puri (Jagannath, Chilika). Sources research/festivals.md + rates-sources.md
add("bhubaneswar", "Bhubaneswar", "भुवनेश्वर", 20.2700, 85.8333, "odisha", "hub", "bhubaneswar",
    [("Lingaraj Temple", 8, "The great Shiva temple of the old city; it closes for a few hours in the afternoon and only Hindus may go inside"),
     ("Udayagiri & Khandagiri Caves", 16, "Ancient Jain rock-cut caves on two small hills; open about 9 AM to 5 PM"),
     ("Mukteswara & Rajarani temples", 6, "Two small, finely carved old temples close to each other"),
     ("Dhauli Shanti Stupa", 18, "White peace pagoda by the Daya river, where Ashoka's rock edicts stand"),
     ("Nandankanan Zoo (closed Mondays)", 40, "Large forest zoo north of the city; keep half a day")],
    tip="Pickup from the airport, railway station or hotel — Puri is about 1½ hours away", local_km=40)

add("konark", "Konark", "कोणार्क", 19.8876, 86.0945, "odisha", "stay", "pilgrim",
    [("Konark Sun Temple", 4, "World Heritage temple shaped like the chariot of the Sun God; entry ticket is separate"),
     ("Chandrabhaga Beach", 7, "Quiet beach close to the Sun Temple")],
    tip="Konark is visited on the way between Bhubaneswar and Puri by the sea road; start early, there is little shade", local_km=15)

add("puri", "Puri (Jagannath Dham)", "पुरी (जगन्नाथ धाम)", 19.8050, 85.8245, "odisha", "stay", "puri",
    [("Puri beach at sunset", 4, "Wide sea beach near the hotels; the sea is rough, so bathe only with a lifeguard near you"),
     ("Jagannath Temple darshan", 5, "One of the four Dhams; darshan is through the public queue and can take a few hours on busy days"),
     ("Gundicha Temple", 6, "Garden temple where the deities stay during Rath Yatra"),
     ("Chilika Lake boat ride, Satapada", 100, "About 50 km from Puri; dolphins are often seen but not assured, and the boat is paid at the jetty")],
    tip="Go for Jagannath darshan early in the morning, and try the Mahaprasad at Ananda Bazar inside the temple", local_km=25)

# v5.5 (21 Dec 2026): Pondicherry & Tiruvannamalai (Tamil Nadu, from the Chennai hub). Sources research/festivals.md + rates-sources.md
add("pondicherry", "Pondicherry (Puducherry)", "पांडिचेरी (पुदुच्चेरी)", 11.9340, 79.8300, "tamilnadu", "stay", "pondicherry",
    [("Promenade Beach & French Quarter walk", 4, "Seafront promenade and the yellow colonial streets of White Town; best in the early morning or evening"),
     ("Sri Aurobindo Ashram", 3, "Quiet ashram with the Samadhi in the old town; visitors keep silence, and it closes for a few hours at midday"),
     ("Auroville & Matrimandir viewing point", 25, "The golden Matrimandir is seen from the viewing point near the visitor centre; going inside needs a booking on the Auroville website a few days ahead, it is closed to visitors on Sundays and Tuesdays, and children under 10 are not allowed inside"),
     ("Manakula Vinayagar Temple", 3, "Old Ganesh temple in the French Quarter"),
     ("Paradise Beach by boat, Chunnambar", 18, "Sandy beach reached by a short boat ride from Chunnambar; the boat is paid at the jetty and does not run in rough weather")],
    tip="Pondicherry gets its heavy rain from October to December — keep a spare half day; the sea at the Promenade is rocky, so do not go into the water there", local_km=25)

add("tiruvannamalai", "Tiruvannamalai (Arunachala)", "तिरुवन्नामलई (अरुणाचल)", 12.2253, 79.0747, "tamilnadu", "stay", "pilgrim_city",
    [("Arunachaleswarar Temple darshan", 3, "One of the five great Shiva temples of the elements, the temple of fire; open from early morning till night, quietest early in the morning"),
     ("Sri Ramana Ashram", 4, "Ashram of Ramana Maharshi at the foot of the hill; visitors sit in silence in the old hall"),
     ("Girivalam — 14 km round of Arunachala hill", 14, "Pilgrims walk the 14 km path round the hill barefoot, mostly at night on full-moon days; we can also drive the road round the hill"),
     ("Skandashram & Virupaksha Cave walk", 4, "Steep walk of about 30–45 minutes up the hill to the caves where Ramana Maharshi stayed; go early, before the heat")],
    tip="Full-moon days and Karthigai Deepam (November–December) bring lakhs of pilgrims for Girivalam — rooms fill up and the roads close to cars; plan on another day if you want a calm visit", local_km=20)

# v5.6 (22 Dec 2026): Chola temple country — Trichy (Srirangam) hub and Thanjavur. Sources research/festivals.md + rates-sources.md
add("trichy", "Trichy (Tiruchirappalli)", "त्रिची (तिरुचिरापल्ली)", 10.7905, 78.7047, "tamilnadu", "hub", "pilgrim_city",
    [("Srirangam Sri Ranganathaswamy Temple", 14, "Huge Vishnu temple on an island in the Kaveri with seven walls and towering gopurams; open from about 6 AM to 9 PM with short breaks at midday and in the evening — keep two to three hours"),
     ("Jambukeswarar Temple, Thiruvanaikaval", 12, "Shiva temple of the element water, close to Srirangam"),
     ("Rockfort Ucchi Pillayar Temple", 6, "Ganesh temple on top of the rock; about 400 steps, partly cut inside the rock — go in the late afternoon for the view at sunset")],
    tip="Trichy airport and Tiruchirappalli Junction pickup; Thanjavur is about 1½ hours away", local_km=40)

add("thanjavur", "Thanjavur (Tanjore)", "तंजावुर (तंजौर)", 10.7870, 79.1378, "tamilnadu", "stay", "pilgrim_city",
    [("Brihadeeswarar Temple — the Big Temple", 4, "World Heritage Chola temple with its 66 m tower, open about 6 AM to 12:30 PM and 4 PM to 8:30 PM; the evening light on the tower is the best time"),
     ("Airavatesvara Temple, Darasuram & Kumbakonam temples", 72, "Finely carved World Heritage Chola temple near Kumbakonam; most Kumbakonam temples close from about noon to 4 PM"),
     ("Thanjavur Palace & Saraswathi Mahal Library (closed Wednesdays)", 4, "Maratha palace with the old palm-leaf manuscript library and the Chola bronze gallery; the library opens 10 AM to 5:30 PM"),
     ("Gangaikonda Cholapuram", 140, "Third great Chola temple, about 70 km from Thanjavur; keep most of a day for it")],
    tip="Temples in Thanjavur and Kumbakonam close from about noon to 4 PM — we see them in the morning and evening and rest in the afternoon", local_km=30)

# v5.7 (23 Dec 2026): Chidambaram (Nataraja, on the Pondicherry–Thanjavur road) and Vellore (Sripuram Golden Temple, on the Tirupati–Tiruvannamalai road). Sources research/festivals.md
add("chidambaram", "Chidambaram (Nataraja)", "चिदंबरम (नटराज)", 11.3993, 79.6936, "tamilnadu", "stay", "pilgrim_city",
    [("Thillai Nataraja Temple darshan", 3, "Shiva as the cosmic dancer, the temple of the element sky; open about 6 AM to 12 noon and 5 PM to 10 PM, closed in the afternoon — men in dhoti or trousers, no shorts or sleeveless tops"),
     ("Pichavaram mangrove boat ride", 32, "Rowing boats through the mangrove channels about 16 km away; the boat is paid at the jetty")],
    tip="Chidambaram is usually seen on the way between Pondicherry and Thanjavur; reach before noon, as the temple closes from about 12 noon to 5 PM", local_km=20)

add("vellore", "Vellore (Golden Temple)", "वेल्लोर (स्वर्ण मंदिर)", 12.9165, 79.1325, "tamilnadu", "stay", "pilgrim_city",
    [("Sripuram Golden Temple (Sri Lakshmi Narayani)", 16, "Mahalakshmi temple covered in gold, reached by a star-shaped garden path of about 1.8 km; open about 8 AM to 8 PM — modest dress, and phones are deposited before going in"),
     ("Vellore Fort & Jalakandeswarar Temple", 4, "16th-century moat fort with the carved Jalakandeswarar Shiva temple inside")],
    tip="Vellore is about 2½ hours from Chennai and 2 hours from Tirupati — the Golden Temple fits on the way; it looks best after dark when the gold is lit", local_km=25)

# v5.8 (24 Dec 2026): Hampi (Vijayanagara ruins) and Badami (Chalukya caves, Aihole, Pattadakal) — Karnataka heritage. Sources research/festivals.md + rates-sources.md
add("hampi", "Hampi (Vijayanagara)", "हम्पी (विजयनगर)", 15.3350, 76.4600, "karnataka", "stay", "hampi",
    [("Virupaksha Temple & Hampi Bazaar", 3, "Living Shiva temple, open sunrise to sunset; the old stone bazaar street runs east from its gopuram"),
     ("Vittala Temple — stone chariot & musical pillars", 12, "Open about 6 AM to 6 PM; battery carts run the last stretch from the parking; the musical pillars may not be touched"),
     ("Lotus Mahal, Zenana Enclosure & Elephant Stables", 10, "Royal centre near Kamalapura, open about 6 AM to 6 PM; one ASI ticket also covers the Vittala Temple"),
     ("Hazara Rama Temple, Queen's Bath & Mahanavami Dibba", 12, "Carved Ramayana panels and the royal platform, all on the royal-centre road"),
     ("Hemakuta Hill sunset", 3, "Easy rock walk above the Virupaksha Temple — a gentle sunset point"),
     ("Matanga Hill sunrise", 4, "Steep rock-cut steps of about 30 minutes; go only with a local guide and good shoes"),
     ("Anjanadri Hill (Hanuman birthplace) & Anegundi", 30, "About 575 white steps to the hilltop Hanuman temple across the Tungabhadra; coracle rides near Anegundi are paid on the spot"),
     ("Archaeological Museum, Kamalapura (closed Fridays)", 10, "Open about 10 AM to 5 PM"),
     ("Tungabhadra Dam & garden", 34, "Near Hosapete; the dam is lit on some evenings")],
    tip="Hampi has no airport of its own — Hosapete (Hospet) railway station is 13 km away and Bengaluru about 6 hours by road; March to May is very hot, so walk the ruins early morning and late afternoon. Hampi is a vegetarian, no-alcohol village around the temple", local_km=40)

add("badami", "Badami (Aihole & Pattadakal)", "बादामी (ऐहोले और पट्टदकल)", 15.9186, 75.6761, "karnataka", "stay", "hampi",
    [("Badami cave temples & Agastya lake", 3, "Four rock-cut cave temples of the 6th century; open about 9 AM to 5:30 PM, with steps between the caves and monkeys around"),
     ("Pattadakal temple group (UNESCO)", 46, "About 22 km away; open about 8 AM to 6 PM — Chalukya temples in both north and south Indian styles"),
     ("Aihole — Durga Temple & 'cradle of temple architecture'", 70, "About 35 km away; open about 6 AM to 6 PM — usually seen together with Pattadakal in one half day"),
     ("Bhutanatha temples & Badami Fort", 4, "Lake-side temples below the north fort; the fort climb is short but steep"),
     ("Archaeological Museum, Badami (closed Fridays)", 3, "Open about 9 AM to 5 PM")],
    tip="Badami is about 3 hours from Hampi; Aihole and Pattadakal are seen in one day from Badami. Bengaluru is about 8 hours away — the return day is long, so start right after breakfast", local_km=40)

# v6.3 (29 Dec 2026): Hubballi hub (airport/rail for North Karnataka) + Gokarna (Mahabaleshwar Atmalinga temple + beaches). Sources research/festivals.md (karnatakatourism.org Mahabaleshwar temple + Gokarna pages, reviewed 14 Dec 2026) + rates-sources.md
add("hubballi", "Hubballi (Hubli)", "हुबली (हुब्बल्ली)", 15.3647, 75.1240, "karnataka", "hub", "metro",
    [("Unkal Lake & Siddharoodha Math", 12, "Lake garden on the Dharwad road and the old monastery of Siddharoodha Swami in the city")],
    tip="Hubballi airport and railway station pickup; Gokarna is about 3 to 3½ hours, Badami about 2½ hours and Hampi about 3½ hours away", local_km=30)

add("gokarna", "Gokarna (Mahabaleshwar & beaches)", "गोकर्ण (महाबलेश्वर और समुद्र तट)", 14.5479, 74.3188, "karnataka", "stay", "gokarna",
    [("Mahabaleshwar Temple (Atmalinga) & Maha Ganapati", 2, "Temple of the Atmalinga, open about 6 AM to 12:30 PM and 5 to 8 PM, closed in the afternoon; traditional dress only — men in dhoti, usually bare-chested in the inner sanctum, women in sari or salwar suit, no jeans or shorts; non-Hindus may be kept out of the inner sanctum; no photos inside"),
     ("Kudle beach", 4, "Long quiet beach about 10 minutes' walk south of the town; good for a sunset walk"),
     ("Om beach", 12, "Om-shaped bay about 6 km from the town; the curve of the bay gives calmer water near the shore"),
     ("Half Moon & Paradise beaches by boat or coastal trek", 14, "Reached only by a boat from the Om bay, paid on the spot, or by a cliffside trek of 2 to 4 hours — good shoes and water; avoid it in the rains"),
     ("Murudeshwar Shiva statue & temple", 160, "Giant seaside Shiva statue and temple tower about 80 km south; the temple closes in the afternoon like Gokarna"),
     ("Yana rocks", 104, "Two huge black limestone rock towers in the forest about 52 km inland, with a short walk from the parking; slippery in the monsoon"),
     ("Mirjan Fort", 50, "Laterite fort with moats near Kumta, about 25 km away")],
    tip="Gokarna is about 3 to 3½ hours from Hubballi and about 3 hours from Goa. Strong currents make the main town beach unsafe for swimming, and from June to September the beaches are closed for swimming and the beach treks are risky — October to February is the best time. Gokarna is a temple town: dress modestly in the town", local_km=30)

# v6.4 (30 Dec 2026): Chikmagalur (Chikkamagaluru) coffee hills, Karnataka, class coorg. Sources research/festivals.md (karnatakatourism.org Chennakeshava temple page, reviewed 14 Dec 2026; Deccan Herald 30 Aug 2025 + PTI/ThePrint 16 Jul 2025 on the Mullayanagiri online car booking) + rates-sources.md
add("chikmagalur", "Chikmagalur (coffee hills)", "चिकमगलूर (कॉफ़ी की पहाड़ियाँ)", 13.3161, 75.7720, "karnataka", "stay", "coorg",
    [("Mullayanagiri peak", 40, "Karnataka's highest peak, about 1,930 m, about 20 km from the town, with a short climb of steps to the small temple at the top. Cars go up the Mullayanagiri – Baba Budangiri hill road only with an online booking on the Chikkamagaluru district website, in two slots, about 6 AM to 12 noon and 1 to 6 PM; the road is shut on red-alert weather days"),
     ("Baba Budangiri & Manikyadhara falls", 70, "Hill shrine of Sri Guru Dattatreya Bababudan Swamy about 35 km away on the same booked hill road, with the small Manikyadhara falls close by"),
     ("Belur Chennakeshava temple", 50, "12th-century Hoysala temple, part of the UNESCO Sacred Ensembles of the Hoysalas, about 25 km away; open about 7:30 AM to 7:30 PM"),
     ("Halebidu Hoysaleswara temple", 64, "Twin Hoysala temple with very fine stone carving, about 30 km away; usually seen together with Belur in one half day"),
     ("Coffee estate walk & Hirekolale lake", 20, "Guided walk on a coffee estate, booked through your homestay or resort, and a quiet lake with the hills behind it about 10 km from the town"),
     ("Hebbe falls, Kemmangundi", 110, "Waterfall about 55 km away; the last stretch is by a local jeep through an estate, paid on the spot, and it may be shut by the forest department after heavy rain")],
    tip="Chikmagalur is about 5 hours, 245 km, from Bengaluru and about 40 minutes from Belur. Weekend traffic on the Mullayanagiri hill road is heavy — book the car slot online early and take the morning slot for clear views. October to March is the best time; June to September brings heavy rain and leeches on the trails", local_km=40)

# v6.5 (31 Dec 2026): Murudeshwar (Shiva statue & temple, Raja Gopura lift, Netrani island) + Kollur Mookambika as a day trip, Karnataka coast, class gokarna. Sources research/festivals.md (karnatakatourism.org Murudeshwara page + Sri Mookambika page reviewed 14 Dec 2026; Deccan Herald/PTI 23 Jun 2025 dress code) + rates-sources.md
add("murudeshwar", "Murudeshwar (Shiva statue & temple)", "मुरुडेश्वर (शिव प्रतिमा और मंदिर)", 14.0942, 74.4848, "karnataka", "stay", "gokarna",
    [("Murudeshwar Temple & giant Shiva statue", 2, "Seaside Shiva temple on Kanduka hill with the 123-foot Shiva statue; darshan about 6 AM to 1 PM and 3 to 8:30 PM, entry free; traditional dress for the temple — men in dhoti or full trousers, women in sari or salwar suit, no shorts or sleeveless tops"),
     ("Raja Gopura lift & sea view", 1, "The 20-storey temple tower, about 249 feet high, has a lift to the top for a small ticket paid at the counter — wide views of the statue and the sea"),
     ("Murudeshwar beach sunset", 2, "Long beach right below the temple hill; swim only where the lifeguards allow"),
     ("Netrani island snorkelling or scuba (price on request)", 4, "Small coral island reached by boat from Murudeshwar; snorkelling and scuba trips run with licensed dive operators in fair weather, roughly October to May, and stop in the monsoon"),
     ("Kollur Mookambika Devi temple", 130, "Famous Shakti temple of Mookambika Devi below Kodachadri hill, about 65 km south; open about 5 AM to 9 PM with short breaks for pujas around midday; men in dhoti or formal trousers, women in sari or other traditional dress, no shoes inside"),
     ("Idagunji Maha Ganapati temple", 50, "Old Ganapati temple about 25 km north near Honnavar, often seen on the way to or from Gokarna")],
    tip="Murudeshwar is about 1½ to 2 hours south of Gokarna and about 3½ to 4 hours from Mangaluru; Bhatkal railway station is about 15 km away. October to March is the best time; from June to September the sea is rough, swimming and island boats stop. The temple has a strict traditional dress rule, so carry a dhoti or sari for the darshan", local_km=30)

# v6.6 (1 Jan 2027): Mangaluru hub (airport/rail for coastal Karnataka) + Udupi (Sri Krishna Matha, Malpe, St Mary's Island), class udupi. Sources research/festivals.md (karnatakatourism.org Udupi Sri Krishna temple page + Udupi page, last updated 14 Dec 2026) + rates-sources.md (SlickTrip 15 Jan 2027)
add("mangaluru", "Mangaluru (Mangalore)", "मंगलुरु (मैंगलोर)", 12.9141, 74.8560, "karnataka", "hub", "udupi",
    [("Kadri Manjunatha temple & Mangaladevi temple", 10, "Two old temples of the city — Kadri Manjunatha on a hill with its sacred water tanks, and Mangaladevi, the goddess the city is named after"),
     ("Panambur beach sunset", 24, "Wide city beach about 12 km north; swim only where the lifeguards allow")],
    tip="Mangaluru airport and railway station pickup; Udupi is about 1½ hours, Murudeshwar about 3½ to 4 hours and Chikmagalur about 4 hours away. The coast is hot and humid — October to March is the best time, and June to September brings very heavy rain", local_km=30)

add("udupi", "Udupi (Sri Krishna Matha & Malpe)", "उडुपी (श्री कृष्ण मठ और मालपे)", 13.3409, 74.7421, "karnataka", "stay", "udupi",
    [("Udupi Sri Krishna Matha & Kanakana Kindi", 2, "Krishna is seen only through the nine-holed silver window, the Kanakana Kindi; the temple is open from early morning, about 5 AM, to about 9 PM, and the queue stops for short breaks during the pujas; dress modestly — men may be asked to take off their shirts for the inner shrine, women in full-length clothes; shoes stay outside, no photos in the main shrine; the free meal, anna prasada, is served every day"),
     ("Malpe beach", 12, "Busy beach about 6 km from the temple, with the fishing harbour and the boats for St Mary's Island"),
     ("St Mary's Island — basalt columns", 20, "Small island of six-sided basalt rock columns, a National Geological Monument, reached by boat from Malpe; the boats run in fair weather and stop in the monsoon, roughly June to September"),
     ("Kapu beach & lighthouse", 32, "Quiet beach about 16 km south with an old lighthouse of 1901; good in the late afternoon"),
     ("Hasta Shilpa Heritage Village, Manipal", 12, "Old coastal houses and temples rebuilt as a heritage village about 5 km away; entry by ticket, best booked ahead"),
     ("Kollur Mookambika Devi temple", 150, "Famous Shakti temple of Mookambika Devi below Kodachadri hill, about 75 km north-east; open about 5 AM to 9 PM with short breaks for pujas around midday; men in dhoti or formal trousers, women in sari or other traditional dress, no shoes inside")],
    tip="Udupi is about 1½ hours from Mangaluru airport and about 2½ hours from Murudeshwar. October to March is the best time; from June to September the sea is rough and the island boats stop. Udupi is a vegetarian temple town, famous for its Udupi food", local_km=30)

# v6.7 (2 Jan 2027): Dharmasthala (Sri Manjunatha Swamy) + Kukke Subramanya — Mangaluru temple circuit, class udupi. Sources research/festivals.md (karnatakatourism.org Dharmasthala page updated 14 Dec 2026, Kukke page updated 22 Oct 2026; kukkedevasthanam.org.in guide 15 Oct 2026) + rates-sources.md (SlickTrip 15 Jan 2027)
add("dharmasthala", "Dharmasthala (Sri Manjunatha Swamy)", "धर्मस्थल (श्री मंजुनाथ स्वामी)", 12.9499, 75.3811, "karnataka", "stay", "udupi",
    [("Sri Manjunatha Swamy Temple darshan", 2, "Shiva temple on the Nethravathi river, looked after by a Jain family of Heggades and served by Madhva priests; darshan from early morning to about 8:30 PM with a break in the afternoon — timings change on festival days, so check on the day; dress modestly, men may be asked to take off their shirts; the free meal, annadana, is served to every pilgrim"),
     ("Bahubali statue on Ratnagiri hill", 4, "Monolithic 39-ft statue of the Jain saint Bahubali on the hill near the temple, lovely at sunset"),
     ("Manjusha museum & vintage car museum", 3, "Old temple treasures, palm-leaf manuscripts and lamps in the Manjusha museum, and dozens of vintage cars in the car museum next to it; entry by small ticket"),
     ("Nethravathi river snana ghat", 4, "Bathing ghat on the Nethravathi where pilgrims take a holy dip before the darshan")],
    tip="Dharmasthala is about 2 hours (75 km) from Mangaluru and about 1½ hours (55 km) from Kukke Subramanya. It is a vegetarian temple town; the queue is longest on weekends, holidays and during Laksha Deepotsava in November–December — go early in the morning", local_km=25)

add("kukke", "Kukke Subramanya", "कुक्के सुब्रमण्य", 12.6654, 75.6144, "karnataka", "stay", "udupi",
    [("Kukke Sri Subrahmanya Temple darshan", 2, "Temple of Subrahmanya, lord of the serpents, at the foot of the Kumara Parvatha hills; open from early morning to about 8:30 PM with a break in the afternoon; men take off their shirts and vests before entering, women should avoid sleeveless tops, shorts and short skirts; no photos inside"),
     ("Sarpa Samskara or Ashlesha Bali puja (booking needed)", 0, "Sarpa dosha pujas done only at Kukke: the Ashlesha Bali is held in morning and evening shifts, and the Sarpa Samskara takes two days with an early-morning start — book in advance on the official Karnataka temples portal and keep the right days free"),
     ("Kumaradhara river snana ghat & Adi Subrahmanya", 4, "Holy dip at the Kumaradhara river ghat before the darshan, and the Adi Subrahmanya shrine close to the main temple"),
     ("Bisle ghat view point", 45, "Forest view point about 20 km away looking over the Western Ghats peaks; the road is narrow and best in dry weather")],
    tip="Kukke Subramanya is about 2½ to 3 hours (105 km) from Mangaluru airport and about 1½ hours from Dharmasthala; Subramanya Road railway station is about 12 km away. October to March is the best time; from June to September the ghats get very heavy rain. Carry a dhoti or simple traditional dress for the darshan and pujas", local_km=25)

# v5.9 (25 Dec 2026): Statue of Unity, Ekta Nagar (Kevadia), Gujarat. Monday closure: incredibleindia.gov.in/en/gujarat/vadodara/statue-of-unity + theunitytourism.com (research/festivals.md); hotels SlickTrip 15 Jan 2027 (rates-sources.md)
add("ektanagar", "Statue of Unity (Ekta Nagar)", "स्टैच्यू ऑफ़ यूनिटी (एकता नगर)", 21.8380, 73.7191, "gujarat", "stay", "sou",
    [("Statue of Unity & viewing gallery (closed Mondays)", 4, "The world's tallest statue of Sardar Vallabhbhai Patel, 182 m high; the viewing gallery at about 153 m looks over the Sardar Sarovar Dam; open about 8 AM to 6 PM — book the gallery ticket online in advance, weekend slots sell out"),
     ("Valley of Flowers (Bharat Van) & Sardar Sarovar Dam view point", 8, "Riverside flower park of about 24 acres below the statue, with the dam view point on the same road"),
     ("Jungle Safari (Sardar Patel Zoological Park) & Cactus Garden", 10, "Large zoo park with birds and animals from many countries, and a 25-acre cactus garden nearby; entry tickets are paid at the gate or online"),
     ("Narmada Maha Aarti & evening laser show", 5, "The projection-mapping show on the statue starts after sunset, at about 7:15 PM, and the aarti at Narmada Ghat about 8 PM — timings change by season, so check on the day"),
     ("Panchmuli Lake boat ride & Dino Trail", 12, "Boat ride on the lake behind the dam; the boat ticket is paid at the counter")],
    tip="Ekta Nagar (Kevadia) is about 2 hours from Vadodara and 4 hours from Ahmedabad. The statue and most Ekta Nagar parks are closed on Mondays — keep your statue day on Tuesday to Sunday. Private cars stop at the parking area; the site's own buses run to the statue", local_km=45)

# v6.0 (26 Dec 2026): Vadodara hub + Pavagadh (Mahakali Mata Shaktipeeth, Champaner UNESCO). Sources research/festivals.md (incredibleindia.gov.in Mahakali Temple / Champaner-Pavagarh / Laxmi Vilas Palace pages, Pavagadh ropeway)
add("vadodara", "Vadodara (Baroda)", "वडोदरा (बड़ौदा)", 22.3072, 73.1812, "gujarat", "hub", "metro",
    [("Laxmi Vilas Palace (closed Mondays)", 6, "Grand palace of the Gaekwad royal family, still their home; open about 10 AM to 5 PM, ticket paid at the gate"),
     ("Sayaji Baug & Baroda Museum", 6, "Large old city garden with the Baroda Museum & Picture Gallery inside"),
     ("Sursagar Lake & Shiva statue", 4, "Lake in the old city with a tall golden Shiva statue, lit up in the evening")],
    tip="Vadodara airport and railway station pickup; the Statue of Unity is about 2 hours away and Pavagadh about 1¼ hours", local_km=30)

add("pavagadh", "Pavagadh (Mahakali Mata)", "पावागढ़ (महाकाली माता)", 22.4840, 73.5180, "gujarat", "stay", "pilgrim",
    [("Mahakali (Kalika) Mata Temple by ropeway", 8, "Shaktipeeth on top of Pavagadh hill, about 800 m high; we drive to Machi, then the ropeway takes about 6 minutes (about 6 AM to 6:45 PM, ticket paid at the counter) and about 250 steps more lead to the temple; darshan about 5 AM to 7 PM — the walking path from Machi has about 2,000 steps"),
     ("Champaner-Pavagadh Archaeological Park — Jama Masjid", 8, "World Heritage site at the foot of the hill: the carved 15th-century Jama Masjid, Sahar ki Masjid and Kevada Masjid; open sunrise to sunset")],
    tip="Pavagadh is about 1¼ hours (50 km) from Vadodara; keep 3 to 4 hours for the Mahakali Mata darshan with the ropeway. Navratri, Sundays and full-moon days bring very long queues — go early in the morning", local_km=20)

# v6.1 (27 Dec 2026): Ambaji (Arasuri Ambaji Shaktipeeth, Gabbar) + Modhera Sun Temple & Patan Rani ki Vav (visit on the way). Sources research/festivals.md (deshgujarat.com 14 Jul 2026 darshan timings + 2 Dec 2026 ropeway suspension, ambajitemple.in, india-guide.in timings)
add("modhera", "Modhera Sun Temple & Patan", "मोढेरा सूर्य मंदिर और पाटन", 23.5835, 72.1330, "gujarat", "stay", "pilgrim",
    [("Modhera Sun Temple & Surya Kund", 3, "Carved Solanki-era Sun temple of 1026 with the great stepped tank Surya Kund in front; open about 7 AM to 6 PM, entry ticket paid at the gate"),
     ("Rani ki Vav stepwell, Patan (UNESCO)", 70, "World Heritage stepwell about 64 m long and seven storeys deep, about 35 km from Modhera; open about 8 AM to 6 PM — Patola silk weavers' houses are close by")],
    tip="Modhera is about 2 hours (100 km) from Ahmedabad and is seen on the way to Ambaji; with Rani ki Vav at Patan the day is long, so start early", local_km=15)

add("ambaji", "Ambaji (Arasuri Ambaji Mata)", "अंबाजी (आरासुरी अंबाजी माता)", 24.3355, 72.8500, "gujarat", "stay", "pilgrim",
    [("Arasuri Ambaji Mata Temple darshan", 3, "Shaktipeeth where the Visa Yantra is worshipped, not an idol; morning aarti about 7 AM, darshan about 8 to 11:30 AM and 12:30 to 4:30 PM, evening aarti about 7 PM and darshan till 9 PM — timings change on festival days"),
     ("Gabbar Hill (original seat of Mata)", 8, "About 999 steps up to the hilltop jyot about 4 km from the temple; the old Gabbar ropeway is shut from 1 January 2027 for the new Shakti Corridor ropeway works, so plan for the steps and check on the day"),
     ("Kumbhariya Jain temples", 5, "Five carved white-marble Jain temples of the 11th century, about 2 km from Ambaji"),
     ("Koteshwar Mahadev & source of the Saraswati river", 16, "Old Shiva temple in the forest about 8 km away, where the Saraswati river is said to begin")],
    tip="Ambaji is about 3½ to 4 hours (180 km) from Ahmedabad and about 1 hour from Mount Abu. Navratri, the Bhadarvi Poonam fair (September full moon) and Sundays bring very large crowds — go early in the morning", local_km=25)

# Weekly closed days (JS getDay: 0 = Sunday, 1 = Monday ...) — official sources in research/festivals.md (26 Oct 2026).
# The day planner never schedules these on their closed day; if every day at that place is a closed day it warns.
CLOSED_DAYS = {
    "Nandankanan Zoo (closed Mondays)": [1],           # research/festivals.md, 20 Dec 2026
    "Thanjavur Palace & Saraswathi Mahal Library (closed Wednesdays)": [3],   # thanjavur.nic.in/tourist-place/saraswathi-mahal-library: "Closed on Wednesdays and Govt.Holidays"
    "Akshardham": [1],                                 # akshardham.com visitor info: closed every Monday
    "Viceregal Lodge": [1],                            # iias.ac.in/for-tourists: closed Mondays & national holidays
    "Bhuri Singh Museum": [1],                         # bhurisinghmuseumchamba.in/visit: closed Mondays & gazetted holidays
    "Virasat-e-Khalsa museum (closed Mondays)": [1],   # already noted in the name
    "Anand Bhawan (closed Mondays)": [1],              # incredibleindia.gov.in/en/uttar-pradesh/prayagraj/anand-bhawan: Tue–Sun
    "Bihar Museum (closed Mondays)": [1],              # biharmuseum.org/visit: Tue–Sun, closed Mondays
    "Nathu La Pass (closed Mondays & Tuesdays)": [1, 2],   # Sikkim Tourism / East Sikkim permits: Nathu La open Wed–Sun for Indian nationals
    "Padmaja Naidu Zoo & Himalayan Mountaineering Institute (closed Thursdays)": [4],  # pnhzp.gov.in: zoo + HMI closed on Thursdays
    "Mattancherry Palace & Jew Town (closed Fridays)": [5],   # ASI Mattancherry Palace museum closed Fridays (research/festivals.md, 8 Dec 2026)
    "Tata Tea Museum (closed Mondays)": [1],           # KDHP Tea Museum, Nallathanni: closed Mondays
    "Napier Museum & Art Gallery (closed Mondays)": [1],
    "Mysuru Zoo (closed Tuesdays)": [2],               # mysuruzoo.info/visit: "Every Tuesday Holiday"
    "Devalia Safari Park (closed Wednesdays)": [3],   # girlion.gujarat.gov.in/TermsConditions.aspx: closed every Wednesday
    "Ellora Caves & Kailasa Temple (closed Tuesdays)": [2],   # research/festivals.md, 18 Dec 2026
    "Ajanta Caves (closed Mondays)": [1],              # incredibleindia.gov.in ajanta-caves: closed on Mondays
    "Archaeological Museum, Kamalapura (closed Fridays)": [5],   # hampi.in/hampi-monument-timings: "10am to 5pm Closed on Friday" (24 Dec 2026)
    "Archaeological Museum, Badami (closed Fridays)": [5],
    "Statue of Unity & viewing gallery (closed Mondays)": [1],   # incredibleindia.gov.in/en/gujarat/vadodara/statue-of-unity: "Closed on Mondays"; theunitytourism.com (25 Dec 2026)
    "Laxmi Vilas Palace (closed Mondays)": [1],        # incredibleindia.gov.in/en/gujarat/vadodara/laxmi-vilas-palace: "10:00 AM - 05:00 PM (Mondays closed)" (26 Dec 2026)
    "Padmanabhapuram Palace (closed Mondays)": [1],    # keralatourism.org / Kerala Archaeology: palace closed on Mondays  # keralatourism.org/destination/napier-museum-thiruvananthapuram/327: Monday holiday; Wed opens 1 PM
}
for _p in P:
    for _s in _p["sights"]:
        if _s["n"] in CLOSED_DAYS:
            _s["cl"] = CLOSED_DAYS[_s["n"]]
            if not _s["note"] and "closed" not in _s["n"]:
                _s["note"] = "closed Mondays"
assert sum(1 for _p in P for _s in _p["sights"] if "cl" in _s) == len(CLOSED_DAYS)

# v5.2 dated closures [from, to] (ISO, inclusive): the day planner leaves the sight out on these dates and shows a red note.
# Remove / update an entry when the official date changes (sources research/festivals.md).
DATED_CLOSED = {
    "Jagannath Temple darshan": ["2027-06-19", "2027-07-16"],   # Anasara after Snana Purnima (18 Jun) + Rath Yatra (5 Jul) until the deities return; almanac dates, add 2028
    "Trimbakeshwar Jyotirlinga darshan": ["2026-12-05", "2027-01-31"],   # Nashik collector's order, 2 Dec 2026 (Kumbh works); daily puja continues
}
for _p in P:
    for _s in _p["sights"]:
        if _s["n"] in DATED_CLOSED:
            _s["sx"] = DATED_CLOSED[_s["n"]]
assert sum(1 for _p in P for _s in _p["sights"] if "sx" in _s) == len(DATED_CLOSED)

PLACES = P
