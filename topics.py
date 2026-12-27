"""Blog topics: the 21 themes readers browse by. Every article gets one topic from its Russian title and tags
(`topic: <id>` in the front matter overrides the guess), so new articles land in the right place by themselves."""
import re

# id, parent rubric, address per language, name per language, pattern for the Russian title and tags
TOPICS = [
    ("ai", "biznes", {"uz": "suniy-intellekt", "ru": "nejroseti", "en": "ai"},
     {"uz": "Sun’iy intellekt", "ru": "ИИ и нейросети", "en": "AI tools"},
     r"\bии\b|\bии-|нейросет|искусственн\w+ интеллект|chatgpt|\bgpt|gemini|claude|deepseek|midjourney|copilot|\bai\b|промпт|промт|perplexity|\bllm\b|\brag\b|\bnlp\b|машинн\w+ обучен|suno|\bsora\b|\bveo\b|kling|runway|heygen|elevenlabs|grok|gigachat|qwen|\bflux\b|stable diffusion|ideogram|cursor|lovable|replit|чат-бот|\bagent|ии-агент|dall|krea|pika|luma|udio|mistral|hugging|openai|notebooklm|antigravity|windsurf|replika|character\.?ai|poe\b|manus|ollama|kimi\b|minimax|шедеврум|kandinsky|кандинск|алиса\b|pixverse|higgsfield|nano banana|gamma\b|codex|kiro\b|seedance|recraft|civitai|tensor art|vizard|murf|speechify|descript\b|d-id\b|invideo|le chat|firefly|doubao|imagefx|google flow|base44|playground ai|groq\b|mubert"),
    ("meta-ads", "target", {"uz": "target-reklama", "ru": "targetirovannaya-reklama", "en": "social-ads"},
     {"uz": "Instagram va Facebook reklamasi", "ru": "Реклама в Instagram и Facebook", "en": "Instagram and Facebook ads"},
     r"таргет|meta ads|ads manager|рекламн\w+ кабинет|креатив|lookalike|пиксел|pixel\b|рекламн\w+ кампани|advantage|аудитори|показ\w* реклам|частот|реклам\w+ в (instagram|инстаграм|facebook|tiktok)|tiktok ads|a/b|рекламн\w+ текст|реклама|рекламн\w+ бюджет|ретаргет"),
    ("agency", "target", {"uz": "marketing-agentligi", "ru": "marketingovoe-agentstvo", "en": "marketing-agency"},
     {"uz": "Marketing agentligini tanlash", "ru": "Выбор маркетингового агентства", "en": "Choosing a marketing agency"},
     r"маркетингов\w+ агентств|рекламн\w+ агентств|smm-агентств|digital-агентств"),
    ("search", "target", {"uz": "google-va-seo", "ru": "google-i-seo", "en": "google-and-seo"},
     {"uz": "Google, SEO va saytlar", "ru": "Google, SEO и сайты", "en": "Google, SEO and websites"},
     r"\bseo\b|google ads|контекстн|яндекс\W?директ|поисков|ключев\w+ (слов|запрос)|ключевые слова|search console|\bga4\b|google analytics|метрик[аи]\b|лендинг|\bсайт|домен|хостинг|\burl\b|sitemap|robots|вёрстк|верстк|wordpress|tilda|\bcms\b|интернет-реклам|google карт|бизнес-профил|sitemap|конструктор сайт|core web"),
    ("leads", "target", {"uz": "arizalar-va-lidlar", "ru": "zayavki-i-lidy", "en": "leads"},
     {"uz": "Ariza va lidlar", "ru": "Заявки и цена лида", "en": "Leads and cost per lead"},
     r"\bлид\w*|заявк|\bcpl\b|\bcpa\b|\bcpm\b|\bctr\b|\bcpc\b|\broas\b|конверси|воронк|трафик|лид-форм|стоимость привлечен|\bcac\b"),
    ("instagram", "smm", {"uz": "instagram", "ru": "instagram", "en": "instagram"},
     {"uz": "Instagram", "ru": "Instagram", "en": "Instagram"},
     r"instagram|инстаграм|stories|сторис|шапк\w+ профил|хештег|хэштег|подписчик|direct|директ\b(?!-)|карусел|актуальн\w+|threads"),
    ("telegram", "smm", {"uz": "telegram", "ru": "telegram", "en": "telegram"},
     {"uz": "Telegram", "ru": "Telegram", "en": "Telegram"},
     r"telegram|телеграм|телеграмм"),
    ("smm", "smm", {"uz": "smm-va-kontent", "ru": "smm-i-kontent", "en": "smm-and-content"},
     {"uz": "SMM va kontent", "ru": "SMM и контент", "en": "SMM and content"},
     r"\bsmm\b|контент|соцсет|социальн\w+ сет|facebook|фейсбук|linkedin|pinterest|пинтерест|whatsapp|\bvk\b|вконтакте|snapchat|discord|блогер|инфлюенсер|комьюнити|рубрик|\bпост\b|\bпосты\b|публикаци"),
    ("video", "video", {"uz": "video-va-reels", "ru": "video-i-reels", "en": "video-and-reels"},
     {"uz": "Video, Reels va YouTube", "ru": "Видео, Reels и YouTube", "en": "Video, Reels and YouTube"},
     r"видео|reels|рилс|youtube|ютуб|tiktok|тик-?ток|shorts|монтаж|съ[её]мк|capcut|premiere|after effects|davinci|субтитр|подкаст|сценарий ролик|раскадровк|\bobs\b|стрим|камер|озвучк"),
    ("brand", "brend", {"uz": "brend-va-dizayn", "ru": "brend-i-dizajn", "en": "brand-and-design"},
     {"uz": "Brend va dizayn", "ru": "Бренд и дизайн", "en": "Brand and design"},
     r"бренд|логотип|айдентик|дизайн|нейминг|слоган|позиционирован|фирменн\w+ стил|figma|canva|photoshop|illustrator|шрифт|цвет|упаковк|\bфото|репутац|презентаци|визитк|инфографик|миссия|\bpr\b|баннер|постер|афиш"),
    ("sales", "sotuv", {"uz": "sotuv", "ru": "prodazhi", "en": "sales"},
     {"uz": "Sotuv va mijozlar", "ru": "Продажи и клиенты", "en": "Sales and customers"},
     r"продаж|продавец|продавц|скрипт|возражен|перегово|клиент|лояльност|скидк|акци[ия]\b|апсейл|допродаж|кросс-?селл|звон|кассир|отзыв|\bnps\b|сервис\w* обслуживан|чек\b(?![- ]лист)|ценност|коммерческ\w+ предложени|промокод|кешб|кэшб|программа лояльн"),
    ("crm", "sotuv", {"uz": "crm-va-raqamlar", "ru": "crm-i-analitika", "en": "crm-and-analytics"},
     {"uz": "CRM, KPI va analitika", "ru": "CRM, KPI и аналитика", "en": "CRM, KPI and analytics"},
     r"\bcrm\b|\bkpi\b|amocrm|kommo|bitrix|битрикс|hubspot|pipedrive|аналитик|дашборд|отч[её]т\b|показател|\babc\b|\brfm\b|\bltv\b|юнит-эконом|статистик|когорт|power bi|data studio|looker|метрики|опрос|исследован"),
    ("start", "biznes", {"uz": "biznes-ochish", "ru": "otkryt-biznes", "en": "start-a-business"},
     {"uz": "Biznes ochish", "ru": "Открыть своё дело", "en": "Start a business"},
     r"бизнес-иде|иде[ия] (для )?бизнес|^выращиван|^разведени|открыть|открытие|бизнес-план|начать бизнес|бизнес с нуля|бизнес на\b|франшиз|стартап|расч[её]т бизнеса|окупаемост|малый бизнес|предпринимател|самозанят|бизнес на дому|мини-|цех\b|производств|ферм[аы]|теплиц|оборудован|станок|печь"),
    ("finance", "biznes", {"uz": "moliya", "ru": "finansy", "en": "finance"},
     {"uz": "Moliya va hisob-kitob", "ru": "Финансы и расчёты", "en": "Finance"},
     r"финанс|прибыл|марж|себестоимост|рентабельн|бухгалт|баланс\b|денежн|\bp&l\b|кредит|займ|инвестиц|курс валют|валют|наценк|ценообраз|убыт|амортиз|\bebitda|\broi\b|\broe\b|дивиденд|акции\b|облигац|банк(?!етн)|(?:банковск|дебетов|кредитн|виртуальн|плат[её]жн)\w+ карт|оплат|плат[её]ж|click\b|payme|payoneer|paypal|комисси|инфляц|\bввп\b|экономик|деньг|бюджет\b|капитал|активы\b|пассив|лизинг|факторинг|страхован|visa|humo|uzcard|окуп|fifo|\bкасс"),
    ("law", "biznes", {"uz": "soliq-va-hujjatlar", "ru": "nalogi-i-dokumenty", "en": "tax-and-law"},
     {"uz": "Soliq, qonun va hujjatlar", "ru": "Налоги, законы и документы", "en": "Tax, law and documents"},
     r"налог|\bндс\b|soliq|закон|кодекс|договор|(?:договор|приказ|акт|письмо|заявлени|справка|протокол|соглашени|расписк|доверенност|записка|соглас)[а-яё -]*:? образец|приказ|лиценз|регистрац\w+ (ип|ооо|бизнес|юр|товарн|контракт|предприяти)|\bип\b|\bооо\b|\bмчж\b|устав|доверенност|расписк|\bэцп\b|e-imzo|\bинн\b|стир|разрешен|сертификат (?:соответств|происхожд|халяль)|штраф|проверк\w+ бизнес|my\.gov|госуслуг|тендер|госзакуп|акт\b|акт выполн|счёт-фактур|счет-фактур|\bэсф\b|didox|персональн\w+ данн|авторск\w+ прав|товарн\w+ знак|ответственност|юридическ|нотари|суд\b|претензи|устав|справк|заявлени[ея]|cудебн|правов"),
    ("team", "biznes", {"uz": "jamoa-va-boshqaruv", "ru": "komanda-i-upravlenie", "en": "team-and-management"},
     {"uz": "Jamoa va boshqaruv", "ru": "Команда и управление", "en": "Team and management"},
     r"сотрудник|персонал|найм|нанять|подбор|кадр|\bhr\b|управлен|менеджмент|руководител|мотивац|зарплат|оклад|отпуск|трудов|должностн|совещан|планёрк|делегир|лидер|команд[аы]|онбординг|адаптаци|собеседован|резюме|ваканси|увольнен|бизнес-процесс|регламент|\bscrum|kanban|канбан|agile|\bokr\b|\bsmart\b(?! ?(?:home|city))|тайм-?менеджмент|планирован|стратеги|swot|\b5s\b|кайдзен|оргструктур|корпоративн\w+ культур|проект\w* менеджер|цифров\w+ трансформац|график работ|табел"),
    ("trade", "biznes", {"uz": "savdo-va-import", "ru": "torgovlya-i-import", "en": "trade-and-import"},
     {"uz": "Savdo, import va marketpleyslar", "ru": "Торговля, импорт и маркетплейсы", "en": "Trade, import and marketplaces"},
     r"маркетплейс|uzum|wildberries|\bozon|amazon|alibaba|1688|taobao|pinduoduo|temu|aliexpress|импорт|экспорт|таможен|растамож|посылк|карго|логистик|доставк|склад|магазин|розниц|\bопт|дропшип|ассортимент|поставщик|товар|мерчандайз|штрих-?код|маркировк|asaxiy|olx|\bebay|etsy|из китая|fulfil|фулфил|интернет-магазин|e-commerce|полк[аеи]\b|остатк"),
    ("careers", "biznes", {"uz": "kasblar-va-talim", "ru": "professii-i-obuchenie", "en": "careers-and-learning"},
     {"uz": "Kasblar va ta’lim", "ru": "Профессии и обучение", "en": "Careers and learning"},
     r"професси|кто такой|кто это|фриланс|обучен|курсы?\b|учёб|учеб|студент|школ|университет|экзамен|ielts|upwork|fiverr|kwork|coursera|udemy|duolingo|работа для|удал[её]нн\w+ работ|заработ(?!н)|подработк|карьер|(?<!бизнес-)портфолио|\bhh\b|hh\.uz|английск|emaktab|kundalik|репетитор"),
    ("tools", "biznes", {"uz": "servislar-va-ilovalar", "ru": "servisy-i-prilozheniya", "en": "apps-and-services"},
     {"uz": "Servis va ilovalar", "ru": "Сервисы и приложения", "en": "Apps and services"},
     r"приложени|скачать|вход\b|как пользоваться|программ|сервис\b|сервисы|подписк|тариф|установить|google (docs|drive|forms|sheets|meet|chrome|диск|таблиц|форм|переводчик|календар)|excel|word\b|powerpoint|notion|trello|zoom|slack|asana|miro|windows|\bmac\b|iphone|android|браузер|облак|облачн|\bapi\b|интеграц|вебхук|zapier|\bmake\b|n8n|автоматизац|no-code|сервер|\bit\b|gmail|outlook|teams|skype|переводчик|ucell|beeline|mobiuz|uztelecom|ussd|icloud|разработк|open source|flutter|github|код\b|qr"),
    ("security", "biznes", {"uz": "xavfsizlik-va-akkaunt", "ru": "bezopasnost-i-akkaunty", "en": "security-and-accounts"},
     {"uz": "Xavfsizlik va akkauntlar", "ru": "Безопасность и аккаунты", "en": "Security and accounts"},
     r"безопасн|кибербезопасн|парол|взлом|мошен|фишинг|вирус(?!н)|антивирус|двухфактор(?!н\w+ теори)|\b2fa\b|vpn|удалить аккаунт|восстанов(?!лени\w+ сервис)|заблокир|блокировк|не работает|конфиденциальн|утечк|резервн\w+ копи|приватност|деактивац|украл|защит"),
    ("niches", "target", {"uz": "sohalar-boyicha", "ru": "marketing-po-nisham", "en": "marketing-by-industry"},
     {"uz": "Sohalar bo‘yicha marketing", "ru": "Маркетинг по нишам", "en": "Marketing by industry"},
     r"маркетинг (для )?\w+(ы|и|а|ов|ей|й)\b|реклама (для )?(ресторан|кафе|клиник|стоматолог|салон|школ|учебн|автосалон|мебел|отел|гостиниц|фитнес|магазин|строй|застройщик|аптек|юрист|турагент|автосервис|цветочн|кондитер|детск|бьюти|косметолог|ювелир|свадеб|шашлыч|кофейн|тойхан|барбер|клининг)|ресторан|кафе\b|клиник|стоматолог|салон красот|автошкол|учебн\w+ центр|автосалон|мебел|отел[ьяе]|гостиниц|фитнес|недвижимост|застройщик|турагент|автосервис|кондитерск|косметолог|барбершоп|психолог|фотограф|ювелир|тойхан|хлебозавод|птицефабрик|типографи"),
]
# What a client reads before choosing an agency. The rule stands before the scores: the words «цена», «договор», «красные флаги»
# in these titles would send the articles to finance, law and other topics.
_AGENCY = re.compile(r"(?<!тур)(?<!ивент-)агентств(?!\w* недвижимост)|аудит\w* маркетинг|маркетингов\w+ аудит|консультаци\w+ маркетолог|маркетинг под ключ|нанять маркетолог", re.I)
_NOT_AGENCY = re.compile(r"^(как открыть|маркетинг (ивент|кадров)|crm для|сайт для|название для|контент-план для|шапка профиля|таргет для|скрипт|смм для|(маркетинговое )?агентство для|маркетинговое агентство для)", re.I)
# Series of titles that belong together
_SERIES = [(re.compile(r"^название для ", re.I), "brand"), (re.compile(r"^сайт для ", re.I), "search"), (re.compile(r"^(смм|smm) для ", re.I), "smm")]
# Articles whose title says one thing and the text another
TOPIC_OF = {"youtube-kanalda-obunachilar-sonini-yashirish-yoki-korsatish": "video", "yopiq-hamjamiyatda-azolar-faolligini-saqlash-usullari": "smm",
            "gertsberg-ikki-omilli-motivatsiya-nazariyasi": "team", "brak-mahsulot-nima": "trade", "nonvoyxona-mahsulotlarini-reklama-qilish": "niches"}
# «Start here» on a topic page: these keys first, then the articles other articles lead to most often
MAIN_KEYS = {
    "instagram": ["instagram-biznesni-noldan-yuritish", "instagram-qanday-ishlatiladi", "instagram-sahifani-bezash-xizmati", "instagram-qamrovi-tushib-ketdi", "instagram-hashteg-toplami-biznes-uchun"],
    "telegram": ["telegram-kanal-ochish", "telegram-guruh-yoki-kanal", "telegram-bot-turlari", "telegram-kanal-yuritish-xizmati"],
    "leads": ["lid-narxi-sohalar-boyicha", "marketing-voronkasi-nima"],
}
BY_ID = {t[0]: t for t in TOPICS}
# A word of a pattern matches only from the beginning of a word: «зуб» must not be found in «безубыточность».
START = r"(?<![а-яёa-z0-9])(?:"
_RX = [(t[0], t[1], re.compile(START + t[4] + ")", re.I)) for t in TOPICS]


# «Маркетинг <чего-то>», «Маркетинговое агентство для <кого-то>»: an article about one industry, whatever its tags say.
_NICHE = re.compile(r"^маркетинг(овое агентство для|ов\w+ агентств\w+ для| для| (?!и |или |в |с |на |без |это|202|— |что|как |план|стратег|микс|бренда |по |от |из |до ))|^реклама (?!в |и |на |или |для бизнеса|202|— |что|это|без |с |по |от |из )\w+(ы|и|а|ов|ей|ия|ии|ого [а-я]+)\b", re.I)


def guess(title, tags, rubric):
    """Topic id for an article: every match in the title counts 3, in a tag 2 (first tag 3); the article's own rubric adds 2."""
    if _AGENCY.search(title) and not _NOT_AGENCY.search(title):
        return "agency"
    for rx, tid in _SERIES:
        if rx.search(title):
            return tid
    tagl = [x.strip() for x in tags.split(",") if x.strip()]
    head = re.split(r"[:—?]", title)[0]
    best, top = "tools" if rubric == "biznes" else rubric, 0
    for tid, parent, rx in _RX:
        s = 0
        if rx.search(title):
            s += 3
        if rx.search(head):
            s += 2
        for i, x in enumerate(tagl[:5]):
            if rx.search(x):
                s += 3 if i == 0 else 1.5
        if tid == "niches" and _NICHE.search(title):
            s += 12
        if s and parent == rubric:
            s += 2.5
        if s > top:
            best, top = tid, s
    return {"target": "meta-ads", "brend": "brand", "sotuv": "sales"}.get(best, best)
