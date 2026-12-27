"""Photo covers: which photograph an article gets.

static/p/photos.json holds the pool: {"id": {"t": [themes], "uz": alt, "ru": alt, "en": alt}}; files are static/p/<id>.jpg (1280×720),
<id>-m.webp (800×450) and <id>-s.webp (400×225). All photos are CC0 (Wikimedia Commons, the Unsplash CC0 collection).
An article may name its photo itself: `photo: <id>` in the front matter. Otherwise the words of its Russian title and tags pick
the themes, and the least used photo of these themes is taken, in the order articles were published: a new article never
changes the photo of an old one."""
import json
import re
from collections import defaultdict
from pathlib import Path

from topics import START

POOL = json.loads((Path(__file__).parent / "static" / "p" / "photos.json").read_text(encoding="utf-8")) \
    if (Path(__file__).parent / "static" / "p" / "photos.json").exists() else {}
_STATIC = Path(__file__).parent / "static"
LOST = [k for k, v in POOL.items() if not all((_STATIC / f).exists() for f in ([v["src"].lstrip("/")] if v.get("src") else [f"p/{k}.jpg", f"p/{k}-m.webp", f"p/{k}-s.webp"]))]
for _k in LOST:         # a photo without its files is not used; build.py names it in a warning
    POOL.pop(_k)

# theme -> words of the Russian title or tags. Order matters only for equal scores: the more concrete theme stands higher.
THEMES = [
    ("dentist-health", r"стоматолог|зуб|клиник|врач|медицин|здоровь|\bлор\b|лаборатор|анализ\w* крови|оптик[аиу]\b|очк[иа]\b|санатор|массаж"),
    ("pharmacy", r"аптек|фарм|лекарств|бад\b|витамин"),
    ("fitness", r"фитнес|тренаж|спорт|\bйога|\bйоги|пилатес|(?<!бизнес-)(?<!ии-)тренер|футбол|бассейн"),
    ("hair-barber", r"барбер|парикмахер|стрижк|салон\w* красот|волос"),
    ("beauty", r"космети|макияж|визажист|маникюр|ногт|бьюти|парфюм|духи|косметолог|ресниц|бров|\bспа\b"),
    ("jewelry", r"ювелир|украшен|золот(?!\w+ сечен)|кольц|наручн\w+ час|магазин час|бижутер"),
    ("clothes", r"одежд|мода\b|моды\b|плать|костюм|бренд одежды|стилист|свадебн\w+ плать|хиджаб|гардероб|трикотаж|джинс"),
    ("shoes", r"обув|кроссовк|сумк|кожан"),
    ("sewing", r"швейн|пошив|ткан|ателье|текстил|шёлк|шелк|атлас|хлопок|хлопк|штор|ковёр|ковр|вышивк|портн"),
    ("bakery", r"пекарн|хлеб|торт|кондитер|выпечк|сладост|шоколад|десерт|мороженое|мороженог"),
    ("coffee", r"кофе|кафе\b|чай\b|чайн|бариста"),
    ("restaurant", r"ресторан|общепит|кейтеринг|официант|меню\b|чайхан|шашлыч|фастфуд|пицц|бургер|плов|столов|суши|кухн\w+ бренд|horeca|dark kitchen|фуд"),
    ("food-cook", r"\bеда\b|\bеды\b|блюд|повар|рецепт|мясо|мяса|молоч|молок|сыр\b|питани|продукт\w* питания|полуфабрикат|консерв|мёд\b|мед\b.*пчел|специ[яй]|специи"),
    ("market-fruit", r"базар|рынок\b.*(прод|фрукт)|фрукт|овощ|продуктов|супермаркет|минимаркет|бакале|сухофрукт|орех|сок\b|соки|урожай"),
    ("flowers", r"цветы|цветоч|(доставка|магазин|салон|букет|продажа) цветов|букет|флорист"),
    ("wedding-event", r"свад|тойхан|праздник|мероприят|ивент|event|банкет|день рождения|концерт|юбиле|кешью"),
    ("ramadan-hayit", r"рамадан|рамазан|хайит|ифтар|мечет"),
    ("new-year", r"(?<!китайский )новый год|новому .*году|новогодн"),
    ("gift-holiday", r"подар|наврўз|навруз|8 марта|14 феврал|чёрная пятница|черная пятница|11\.11|распродаж|праздничн|сезонн"),
    ("kids", r"детск|детей\b|дети\b|ребён|ребен|садик|детсад|игрушк|родител|нян[яь]"),
    ("school-study", r"школ|учебн|ученик|студент|учител|репетитор|экзамен|ielts|курсы?\b|обучен|университет|образован|урок|английск|язык|emaktab|kundalik|duolingo|coursera|научн|реферат|диплом"),
    ("books", r"книг|книжн|чтени|библиотек|словар|литератур|статей|стать[яи](?! \w+(ом|ем|ей)\b)|глоссар|термин(?!ал)"),
    ("hotel", r"отел|гостиниц|хостел|booking|airbnb|agoda|бронирован|гостев"),
    ("travel", r"туриз|турист|турагент|путешеств|\bтур\b|туры\b|виз[аы]\b|паломнич|умра|зона отдыха|tripadvisor"),
    ("plane", r"авиа|командировк|самол[её]т|аэропорт|перел[её]т|авиабилет"),
    ("car-service", r"автосервис|\bсто\b|шиномонтаж|автомойк|автозапчаст|запчаст|детейлинг|ремонт авто"),
    ("cars", r"автосалон|авто\b|автомобил|машин[аыу]\b|автошкол|водител|такси|прокат авто|электромобил|каршеринг|права\b.*вод"),
    ("truck-road", r"грузов|фур[аы]|логист|перевоз|доставк|курьер|автопарк|транспорт|express24|cdek|\bтрасс"),
    ("port-container", r"импорт|экспорт|таможн|растамож|контейнер|карго|инкотермс|внешнеторг|\bвэд\b|из китая|alibaba|1688|декларац\w+ товар|порт\b"),
    ("warehouse-box", r"склад|посылк|упаков|фулфил|fulfil|отгруз|запас|остатк|инвентар|маркировк|штрих|wildberries|ozon|uzum|маркетплейс|pinduoduo|temu|aliexpress|taobao|fifo"),
    ("shop", r"магазин|торгов|розниц|витрин|мерчандайз|продавец|кассир|касс[аы]|покупател|ассортимент|полк[аеи]|бутик|товар|опт(ов|ом)|точк[аи] продаж"),
    ("factory", r"завод|фабрик|производств|цех|станок|оборудован|промышленн|птицефабрик|литьё|конвейер|бережлив|\b5s\b|кайдзен"),
    ("workshop-tools", r"мастерск|ремонт|электроинструмент|(магазин|прокат|строительн\w+|ручн\w+) инструмент|столяр|слесар|сварк|сантехник|электрик|мастер на|ключ(ей|и)\b|ремесл|керамик|гончар"),
    ("construction", r"строит|строй|стройк|бетон|кирпич|кровл|окн[ао]|отделк|смет[аы]|подрядчик"),
    ("real-estate", r"недвижим|застройщик|квартир|риелтор|риэлтор|аренд|жиль|новостройк|ипотек|помещени|дом\b|коттедж"),
    ("furniture", r"мебел|интерьер|матрас|кухн[ия]\b|дизайн интерьер|декор|люстр|освещен|сантехнич|бытов\w+ техник"),
    ("farm", r"выращив|клубник|ягод|гриб|разведени|ферм[аы]|фермер|сельск|агро|урожайн|хлопков|зерн|посев|трактор|рыбоводств|пчел"),
    ("plants-green", r"теплиц|растени|рассад|саженц|озеленен|ландшафт|эколог|устойчив|зел[её]н"),
    ("animals", r"животн|ветеринар|ветклиник|зоомагазин|груминг|собак|кошк|скот|корм\b|птиц"),
    ("cleaning", r"клининг|уборк|химчистк|прачеч|мойк|дезинсек|чистк"),
    ("energy", r"солнечн|энерг|электростанц|зарядн\w+ станц|батаре|аккумул"),
    ("robot-ai", r"\bии\b|\bии-|нейросет|искусственн|chatgpt|\bgpt|gemini|claude|deepseek|copilot|\bai\b|промпт|промт|\bllm\b|\brag\b|\bnlp\b|машинн\w+ обучен|робот|автоматизац|чат-бот|ии-агент|perplexity|grok|qwen|openai"),
    ("code-screen", r"код\b|программист|разработ|\bapi\b|github|python|\bsql\b|mysql|\bit\b|вебхук|open source|cursor|codex|flutter|no-code|тестировщик|devops|\bhtml|javascript|replit|vs code"),
    ("server-net", r"сервер|хостинг|домен|облак|облачн|\bvps\b|\bcdn\b|cloudflare|\baws\b|интернет\b|wi-?fi|\bdns\b|база данных|firebase|supabase|5g|мобильн\w+ связ|ucell|beeline|mobiuz|uztelecom"),
    ("lock-security", r"безопасн|парол|взлом|мошен|фишинг|вирус|двухфактор|vpn|защит|конфиденц|утечк|заблокир|блокировк|персональн\w+ данн|угон|nda\b|тайна"),
    ("podcast-audio", r"подкаст|микрофон|озвучк|голос|аудио|музык|звук|песн|suno|udio|elevenlabs|spotify|диктор|транскрипц"),
    ("camera-video", r"видео|reels|рилс|съ[её]мк|youtube|ютуб|shorts|монтаж|камер|оператор|видеограф|блогер|capcut|premiere|after effects|davinci|субтитр|стрим|\bobs\b|сценарий|tiktok|тик-?ток|кадр\b|раскадров|кино|фильм"),
    ("photo-shoot", r"\bфото|фотограф|фотосесс|фотостуд|снимок|снимк|lightroom|vsco|pexels|photoroom|ретуш|селфи"),
    ("design-art", r"дизайн|логотип|figma|canva|photoshop|illustrator|палитр|цвет\w* (бренд|в )|шрифт|айдентик|фирменн|макет|иллюстрац|рису|график[аи]\b|midjourney|\bflux\b|картин|арт-директор|adobe|coolors|пантон|баннер|мокап|скетч|3d"),
    ("print-sign", r"вывеск|наружн\w+ реклам|полиграф|печат[ьи]|типограф|билборд|листовк|флаер|визитк|каталог\b|буклет|неон|постер|афиш|стикер|наклейк"),
    ("newspaper", r"\bсми\b|пресс|новост|журнал\b|\bpr\b|медиа\b|публикац|газет|редактор|копирайт|рассылк"),
    ("mail-letter", r"письм|email|e-mail|gmail|outlook|почт[аы]|конверт|mailchimp|telegraph|unisender"),
    ("phone-social", r"instagram|инстаграм|telegram|телеграм|соцсет|социальн\w+ сет|\bsmm\b|\bсмм\b|stories|сторис|facebook|фейсбук|whatsapp|ватсап|threads|linkedin|pinterest|snapchat|discord|viber|шапк\w+ профил|хештег|подписчик|\bvk\b|карусел|контент"),
    ("phone-hand", r"приложени|скачать|телефон\w*|смартфон|iphone|android|мобильн|\bapp\b|вход\b|play market|app store|icloud|ussd|sms|смс|qr"),
    ("call-headset", r"звон|колл-центр|телефони|оператор\w* колл|поддержк|скрипт|onlinepbx|zadarma|сервис\w* обращ|холодн\w+ звон|обслуживан"),
    ("handshake", r"перегово|партн[её]р|сделк|договор[её]нн|b2b|коммерческ\w+ предлож|возражен|spin|продаж|клиент|лояльн|win-win|совместн|тендер|франшиз"),
    ("interview-hr", r"собеседован|ваканс|резюме|найм|нанять|\bhr\b|подбор персонал|кадр(ы|ов|ов\w+)\b|рекрутинг|hh\.uz|indeed|увольнен|онбординг|адаптаци"),
    ("team", r"команд(?!ир)|коллектив|корпоратив|тимбилдинг|лидер|сотрудник|персонал|культур\w* компан|мотивац|маслоу|делегир|наставник"),
    ("meeting", r"совещан|планёрк|планерк|встреч|переговорн|zoom|meet\b|teams\b|конференц|созвон|управлен|менеджмент|руководител|директор|собственник|стили управ|менеджер"),
    ("presentation", r"презентац|powerpoint|доклад|выступлен|тренинг|вебинар|мастер-класс|питч|спикер|pitch"),
    ("sticky-plan", r"стратег|план\b|планирован|scrum|kanban|канбан|agile|\bokr\b|спринт|дорожн\w+ карт|swot|гипотез|customer journey|карта пути|мозгов|бизнес-модел|canvas|\b4p\b|\b7p\b|\bjtbd\b|исикав|smart\b|чек-лист|регламент|trello|asana|notion|miro|задач"),
    ("calendar-time", r"календар|график\b|расписан|тайм-?менедж|врем[яе]н(?!н)|срок|дедлайн|табел|отпуск|ежедневник|понедельник|утро|смен[аы]\b|стаж"),
    ("notebook-write", r"текст|написать|заголов|копирайтинг|слоган|нейминг|название|блог\b|статья|статьи|редактур|заметк|word\b|google docs|контент-план|идеи"),
    ("charts", r"аналитик|отч[её]т|показател|\bkpi\b|метрик|дашборд|статист|конверси|воронк|\bctr\b|\bcpm\b|\bcpc\b|\bcpa\b|\bcpl\b|\bcpv\b|\broas\b|\broi\b|\bltv\b|\babc\b|\brfm\b|когорт|исследован|опрос|\bga4\b|google analytics|power bi|data studio|график роста|прогноз|эффективност|трафик|a/b"),
    ("excel-laptop", r"excel|google таблиц|таблиц|sheets|формул[аы]\b.*excel|сводн|\bвпр\b|power query"),
    ("calculator-tax", r"налог|\bндс\b|soliq|бухгалт|расч[её]т|себестоим|марж|прибыл|рентабельн|баланс\b|амортизац|\bebitda|\broe\b|\bp&l\b|убыт|наценк|учёт|учет|безубыточ|зарплат|оклад|точк\w+ безубыточ"),
    ("money", r"деньг|денежн|инвест|кредит|займ|валют|курс |капитал|банк(?!ет)|вклад|дивиденд|облигац|биткоин|крипт|\bввп\b|инфляц|финанс|бюджет|экономик|доход|заработ|цена|цен[ыу]\b|стоит|скидк|кешб|стоимост"),
    ("cards-payment", r"(?:банковск|дебетов|кредитн|виртуальн|корпоративн|плат[её]жн)\w+ карт|карт[аыу]\b(?=.*(?:humo|uzcard|visa|банк|оплат|перевод))|оплат|плат[её]ж|payme|click\b|humo|uzcard|visa|mastercard|paypal|payoneer|stripe|эквайринг|рассрочк|терминал|wise\b|комисси"),
    ("documents-sign", r"договор|документ|приказ|образец|закон(?!ч)|кодекс|лиценз|регистрац|устав|доверенност|расписк|\bэцп\b|e-imzo|\bинн\b|разрешен|сертифик|штраф|акт\b|претензи|юрид|юрист|суд|нотари|заявлени|справк|устава|my\.gov|\bооо\b|\bип\b|\bмчж\b|правил(?!ьн)|требован|госзакуп|didox|архив"),
    ("idea-bulb", r"иде[яи]|креатив|инновац|стартап|мышлен|творч|вдохновен"),
    ("chess-target", r"конкурент|позициониров|цел[ьи]\b|целев\w+|таргет|аудитори|сегмент|\bутп\b|преимущество|оффер|ретаргет|lookalike|реклам|маркетинг|кампани|продвижен|google ads|яндекс|директ\b"),
    ("growth-stairs", r"рост\b|масштаб|развити|карьер|профессион|кто такой|успех|этап|ступен|жизненн\w+ цикл|(?<!финансовая )пирамид"),
    ("startup-open", r"открыть (?!файл|чат|профил)|открытие|начать бизнес|с нуля|малый бизнес|предприним|самозанят|бизнес-план|бизнес-иде|бизнес на|фриланс|на дому|удал[её]нн"),
    ("seo-search", r"\bseo\b|поиск|ключев\w+ слов|ключевые слова|google\b|сайт|лендинг|браузер|chrome|wordpress|tilda|webflow|search console|sitemap|ссылк"),
    ("map-location", r"карт[аы] (google|яндекс)|google карт|яндекс карт|2gis|локац|адрес\b|регион|самарканд|бухар|андижан|наманган|фергана|маргилан|хорезм|термез|нукус|карши|навои|джизак|город"),
    ("strategy-old-tech", r"истори[яи]|эволюци"),
    ("game", r"игр[аыу]\b|геймиф|киберспорт|steam|playstation|roblox"),
]
_RX = [(t, re.compile(START + rx + ")", re.I)) for t, rx in THEMES]
# When nothing fits, or the fitting themes hold too few photos, the topic of the article gives the rest.
DEFAULT = {
    "ai": ["robot-ai", "code-screen", "laptop", "excel-laptop", "phone-hand", "notebook-write", "idea-bulb", "server-net"],
    "meta-ads": ["phone-social", "chess-target", "laptop", "charts", "phone-hand", "notebook-write"],
    "search": ["seo-search", "laptop", "code-screen", "excel-laptop", "server-net"], "agency": ["handshake", "meeting", "chess-target", "team", "presentation", "documents-sign"],
    "leads": ["charts", "phone-hand", "laptop", "call-headset"], "instagram": ["phone-social", "phone-hand", "photo-shoot", "laptop"],
    "telegram": ["phone-social", "phone-hand", "laptop", "mail-letter"], "smm": ["phone-social", "photo-shoot", "notebook-write", "phone-hand", "calendar-time"],
    "video": ["camera-video", "photo-shoot", "podcast-audio"], "brand": ["design-art", "print-sign", "idea-bulb", "notebook-write"],
    "sales": ["handshake", "shop", "meeting", "call-headset", "cards-payment", "phone-hand", "gift-holiday"], "crm": ["charts", "laptop", "excel-laptop", "meeting"],
    "start": ["startup-open", "shop", "idea-bulb", "workshop-tools", "notebook-write"], "finance": ["money", "calculator-tax", "charts", "excel-laptop", "notebook-write"],
    "law": ["documents-sign", "calculator-tax", "books", "notebook-write", "excel-laptop"], "team": ["team", "meeting", "sticky-plan", "excel-laptop", "calendar-time"],
    "trade": ["shop", "warehouse-box", "port-container", "truck-road"], "careers": ["school-study", "growth-stairs", "laptop", "books", "notebook-write"],
    "tools": ["laptop", "phone-hand", "excel-laptop", "notebook-write", "calendar-time", "code-screen"],
    "security": ["lock-security", "phone-hand", "laptop", "code-screen"], "niches": ["shop", "chess-target", "phone-social", "startup-open"], "case": ["chess-target"],
}
# A photo of flowers must not stand on an article about carpets: these themes show one kind of goods or place,
# so a photo that carries such themes goes only to articles about one of them. The general themes stand lower when the article has its own goods.
GOODS = {"flowers", "bakery", "market-fruit", "clothes", "shoes", "restaurant", "coffee", "furniture", "jewelry", "beauty", "hair-barber", "food-cook", "sewing", "pharmacy",
         "dentist-health", "fitness", "kids", "books", "hotel", "animals", "farm", "wedding-event", "new-year", "gift-holiday", "car-service", "cars", "cleaning"}
GENERAL = {"shop", "chess-target", "phone-social", "workshop-tools", "startup-open"}
# Photos chosen by hand: article key -> photo
PHOTO_OF = {"xususiy-klinikaga-korporativ-tibbiy-korik-shartnomalari": "52402383", "stomatologiyada-bemorni-qayta-qabulga-qaytarish": "62051209",
            "yukni-sugurtalash-kerakmi-va-narxi": "logistika-marketing-1", "youtubeda-telefondan-jonli-efir-boshlash-shartlari": "telefonda-reels-suratga-olish-1",
            "valyuta-kursi-nimaga-qarab-ozgaradi": "79084986", "uyda-va-sexda-kartoshka-chipsi-ishlab-chiqarish-biznesi": "61663423"}
VOCAB = sorted({t for t, _ in THEMES} | {x for v in DEFAULT.values() for x in v})


def themes_for(title, tags, topic):
    """Themes of an article, best first, and the themes of its topic for the case when these are not enough."""
    head = re.split(r"[:—?]", title)[0]
    tagl = [x.strip() for x in tags.split(",") if x.strip()][:5]
    score = {}
    for i, (t, rx) in enumerate(_RX):
        s = (4 if rx.search(head) else 0) + (2 if rx.search(title) else 0)
        for j, x in enumerate(tagl):
            if rx.search(x):
                s += 2.5 if j == 0 else 1
        if s:
            score[t] = s - i * 0.012
    if GOODS & set(score):
        for t in GENERAL & set(score):
            score[t] = max(0.1, score[t] - 3)
    if re.search(r"(магазин\w*|ремонт\w*|продаж\w*) телефонов", title, re.I):
        score["phone-hand"] = score.get("phone-hand", 0) + 6
    ranked = sorted(score, key=lambda t: -score[t])
    top = [t for t in ranked if score[t] >= score[ranked[0]] * 0.5] if ranked else []
    return top[:4], [t for t in DEFAULT.get(topic, []) if t not in top[:4]]


def assign(posts):
    """posts, oldest first: [(key, title, tags, topic, photo id from the front matter, own picture)] -> {key: [cover id, second id for the text]}
    An article with its own picture gets nothing, but the picture counts as shown, so that a neighbour does not repeat it."""
    ours = {p["src"]: pid for pid, p in POOL.items() if p.get("src")}
    if not POOL:
        return {}
    by_theme = defaultdict(list)
    for pid in sorted(POOL):
        for rank, t in enumerate(POOL[pid]["t"]):
            by_theme[t].append((rank, pid))
    used, recent, shelf, out = defaultdict(int), [], defaultdict(list), {}
    for key, title, tags, topic, own, drawn in posts:
        if drawn:
            if drawn in ours:
                used[ours[drawn]] += 1
                recent.append(ours[drawn])
                shelf[topic].append(ours[drawn])
            continue
        own, cands, (top, spare) = own or PHOTO_OF.get(key, ""), {}, themes_for(title, tags, topic)
        for depth, t in enumerate(top + spare):
            for rank, pid in by_theme.get(t, ()):
                cands.setdefault(pid, depth * 3.0 + rank * 1.2)
        mine = set(top) if GOODS & set(top) else set(top + spare)
        fit = {p: c for p, c in cands.items() if not GOODS & set(POOL[p]["t"]) or GOODS & set(POOL[p]["t"]) & mine}
        if len(fit) > 1:
            cands = fit
        late = set(recent[-60:]) | set(shelf[topic][-30:])      # no repeats side by side: new articles and one page of a topic
        order = sorted(cands, key=lambda p: (cands[p] + used[p] * 0.9 + (25 if p in late else 0), p))
        if own and own in POOL:
            order = [own] + [p for p in order if p != own]
        pick = order[:2] or [min(POOL, key=lambda p: (used[p], p))]
        used[pick[0]] += 1
        if len(pick) > 1:
            used[pick[1]] += 0.5
        recent.append(pick[0])
        shelf[topic].append(pick[0])
        out[key] = pick
    return out
