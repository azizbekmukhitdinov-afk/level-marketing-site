# -*- coding: utf-8 -*-
"""Landing pages for commercial queries: one page = one service or one industry with its own offer, numbers and cases.
The texts are in offers/<id>.json; here is what connects them with the site.
kind: "service" lives under the services hub, "niche" under the industries hub.
cases / articles: keys of the posts shown on the page; cpl: row of tools.CPL_BY_NICHE; review: id of a client video;
match: the articles whose Russian slug fits get a link to the page."""
import json
from pathlib import Path

_DIR = Path(__file__).parent / "offers"

OFFERS = [
    # ---- services ----
    {"id": "instagram", "kind": "service", "uz": "instagram-reklama", "ru": "prodvizhenie-v-instagram", "en": "instagram-marketing",
     "cases": ["keys-itops", "keys-autorobot", "keys-icomfort"], "cpl": None, "review": "autorobot", "match": r"prodvi\w+-(v-)?instagram|instagram\w*-(prodazh|profil|biznes|dlya-biznes|podpischik|reklam|akkaunt)|(prodazh|podpischik|klient|biznes)\w*(-\w+)?-(v|cherez|iz)-instagram|shapka-profilya"},
    {"id": "targetolog", "kind": "service", "uz": "targetolog", "ru": "targetolog", "en": "paid-social-specialist",
     "cases": ["keys-teh", "keys-klinika", "keys-icomfort"], "cpl": None, "review": "akmal", "match": r"targetolog|mediabay"},
    {"id": "google", "kind": "service", "uz": "google-reklama", "ru": "reklama-v-google", "en": "google-ads",
     "cases": [], "cpl": None, "review": None, "match": r"google-ads|kontekstn\w*-reklam|poiskov\w*-reklam|reklam\w*-(v-)?google|yandeks-direkt|kachestva-google"},
    {"id": "tiktok", "kind": "service", "uz": "tiktok-reklama", "ru": "reklama-v-tiktok", "en": "tiktok-ads",
     "cases": ["keys-itops"], "cpl": None, "review": "itops", "match": r"tiktok|tik-tok"},
    {"id": "telegram", "kind": "service", "uz": "telegram-reklama", "ru": "reklama-v-telegram", "en": "telegram-ads",
     "cases": ["keys-onlayn-kurslar"], "cpl": None, "review": None, "match": r"telegram-(ads|kanal|reklam|podpischik|marketing|bot)|reklam\w*-(v-)?telegram|podpischik\w*-(v-)?telegram|(kanal|grupp)\w*-(v-)?telegram"},
    {"id": "leads", "kind": "service", "uz": "lid-generatsiya", "ru": "lidogeneraciya", "en": "lead-generation",
     "cases": ["keys-klinika", "keys-teh", "keys-uchebnyy-tsentr"], "cpl": None, "review": "akmal", "match": r"(^|-)lid(y|ov|a|ogen\w*|-magnit)(-|$)|zayavk"},
    {"id": "turnkey", "kind": "service", "uz": "kompleks-marketing", "ru": "marketing-pod-klyuch", "en": "full-service-marketing",
     "cases": ["keys-teh", "keys-icomfort", "keys-otkrytie-shkoly"], "cpl": None, "review": "express", "match": r"(?<!tur)(?<!ivent-)(?<!kadrovogo-)(?<!smm-)agentstv(?!\w*-nedvizhimosti)|otdel\w*-marketinga|autsors\w*-marketing|marketolog"},
    {"id": "strategy", "kind": "service", "uz": "brending-va-strategiya", "ru": "brending-i-strategiya", "en": "branding-and-strategy",
     "cases": ["keys-chorsu-gold", "keys-matrasy"], "cpl": None, "review": None, "match": r"brending|rebrending|brendbuk|marketingov\w*-strategi|(^|-)utp(-|$)|pozicionirovan|pozitsionirovan|logotip|firmenn\w*-stil"},
    {"id": "crm", "kind": "service", "uz": "crm-va-analitika", "ru": "crm-i-analitika", "en": "crm-and-analytics",
     "cases": [], "cpl": None, "review": "yusuf", "match": r"(^|-)crm(-|$)|skvozn\w*-analitik|piksel|meta-pixel|(^|-)utm(-|$)|konversi"},
    # ---- industries ----
    {"id": "clinic", "kind": "niche", "uz": "klinikalar", "ru": "kliniki", "en": "clinics", "article": "klinika-uchun-marketing-agentligi",
     "cases": ["keys-klinika", "keys-vrach"], "cpl": "clinic", "review": None, "match": r"klinik|medicin|medtsentr|vrach"},
    {"id": "dent", "kind": "niche", "uz": "stomatologiya", "ru": "stomatologii", "en": "dentistry", "article": None,
     "cases": ["keys-vrach", "keys-klinika"], "cpl": "dent", "review": None, "match": r"stomatolog"},
    {"id": "edu", "kind": "niche", "uz": "oquv-markazlari", "ru": "uchebnye-centry", "en": "learning-centres", "article": "oquv-markazi-uchun-marketing-agentligi",
     "cases": ["keys-uchebnyy-tsentr", "keys-yazykovye-shkoly"], "cpl": "edu", "review": None, "match": r"uchebn|repetitor|yazykov"},
    {"id": "school", "kind": "niche", "uz": "xususiy-maktablar", "ru": "chastnye-shkoly", "en": "private-schools", "article": None,
     "cases": ["keys-mezhdunarodnaya-shkola", "keys-otkrytie-shkoly"], "cpl": None, "review": None, "match": r"chastn\w*-shkol"},
    {"id": "driving", "kind": "niche", "uz": "avtomaktablar", "ru": "avtoshkoly", "en": "driving-schools", "article": "avtomaktab-uchun-marketing-agentligi",
     "cases": ["keys-express-school"], "cpl": None, "review": "express", "match": r"avtoshkol"},
    {"id": "courses", "kind": "niche", "uz": "onlayn-kurslar", "ru": "onlayn-kursy", "en": "online-courses", "article": "onlayn-kurslar-uchun-marketing-agentligi",
     "cases": ["keys-onlayn-kurslar", "keys-shaxsiy-brend"], "cpl": None, "review": None, "match": r"onlayn-kurs|vebinar|infobiznes"},
    {"id": "electronics", "kind": "niche", "uz": "texnika-dokonlari", "ru": "magaziny-tehniki", "en": "electronics-stores", "article": "telefon-va-texnika-dokoni-uchun-agentlik",
     "cases": ["keys-icomfort", "keys-itops", "keys-bytovaya-tehnika"], "cpl": "shop", "review": "itops", "match": r"magazin\w*-(telefon|tehnik|tekhnik|elektronik|bytovoy)|bytovoy-te(h|kh)nik"},
    {"id": "tools", "kind": "niche", "uz": "asbob-va-qurilish-mollari", "ru": "instrumenty-i-stroymaterialy", "en": "tools-and-building-materials", "article": "asbob-va-qurilish-mollari-dokoni-uchun-agentlik",
     "cases": ["keys-teh"], "cpl": "shop", "review": None, "match": r"elektroinstrument|magazin\w*-instrument|stroymaterial|stroitelnyh-material"},
    {"id": "b2b", "kind": "niche", "uz": "b2b-va-ishlab-chiqarish", "ru": "b2b-i-proizvodstvo", "en": "b2b-and-manufacturing", "article": "ishlab-chiqarish-va-b2b-uchun-marketing-agentligi",
     "cases": ["keys-beki-kitchen", "keys-teh"], "cpl": "b2b", "review": None, "match": r"b2b|proizvodstv(?!\w*-poryadok)|optov"},
    {"id": "furniture", "kind": "niche", "uz": "mebel-va-interyer", "ru": "mebel-i-interer", "en": "furniture-and-interiors", "article": "mebel-kompaniyasi-uchun-marketing-agentligi",
     "cases": ["keys-matrasy", "keys-dizayn-interyera"], "cpl": "home", "review": None, "match": r"mebel|matras|kuhon|(^|-)shtor|interer"},
    {"id": "realty", "kind": "niche", "uz": "kochmas-mulk", "ru": "nedvizhimost", "en": "real-estate", "article": "quruvchi-kompaniya-uchun-marketing-agentligi",
     "cases": ["keys-global-avenue"], "cpl": "realty", "review": None, "match": r"nedvizhimost|zastroyshch|novostroy|(^|-)zhk(-|$)|rieltor"},
    {"id": "auto", "kind": "niche", "uz": "avtoservislar", "ru": "avtoservisy", "en": "car-services", "article": "avtoservis-va-deteyling-uchun-agentlik",
     "cases": ["keys-autorobot"], "cpl": None, "review": "autorobot", "match": r"avtoservis|deteyling|avtomoyk|shinomontazh|avtosalon|avtozapchast"},
    {"id": "jewel", "kind": "niche", "uz": "zargarlik-dokonlari", "ru": "yuvelirnye-magaziny", "en": "jewellery-stores", "article": "zargarlik-dokoni-uchun-marketing-agentligi",
     "cases": ["keys-chorsu-gold"], "cpl": None, "review": None, "match": r"yuvelir"},
    {"id": "pharma", "kind": "niche", "uz": "farmatsevtika", "ru": "farmacevtika", "en": "pharma", "article": "farmatsevtika-kompaniyasi-uchun-agentlik",
     "cases": ["keys-farmatsevtika"], "cpl": None, "review": None, "match": r"(^|-)farm|aptek"},
    {"id": "food", "kind": "niche", "uz": "restoran-va-kafelar", "ru": "restorany-i-kafe", "en": "restaurants-and-cafes", "article": None,
     "cases": [], "cpl": None, "review": "yusuf", "match": r"restoran|(^|-)kafe|kofeyn|fastfud|konditer"},
    {"id": "home", "kind": "niche", "uz": "maishiy-xizmatlar", "ru": "bytovye-uslugi", "en": "home-services", "article": None,
     "cases": ["keys-stirka-kovrov"], "cpl": None, "review": None, "match": r"klining|himchist|stirk\w*-kovr|remont-(kvartir|tehnik)|uborka-(kvartir|ofis)"},
]

BASE = {"service": {"uz": "/xizmatlar/", "ru": "/uslugi/", "en": "/services/"},
        "niche": {"uz": "/sohalar/", "ru": "/nishi/", "en": "/industries/"}}

for _o in OFFERS:
    _f = _DIR / (_o["id"] + ".json")
    _o["slug"] = {l: _o[l] for l in ("uz", "ru", "en")}
    _text = json.loads(_f.read_text(encoding="utf-8")) if _f.exists() else {}
    for l in ("uz", "ru", "en"):
        _o[l] = dict(_text.get(l) or {}, path=BASE[_o["kind"]][l] + _o["slug"][l] + "/")
    _o["ready"] = bool(_text)

BY_ID = {x["id"]: x for x in OFFERS}
