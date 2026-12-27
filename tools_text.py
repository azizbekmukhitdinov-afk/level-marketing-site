"""Texts and numbers of the useful pages: the ad calculator, the glossary, groups of cases."""

# Average cost per lead, $: the table of the article lid-narxi-sohalar-boyicha. Change them together.
# (id, average, from, to, names)
CPL_BY_NICHE = [
    ("shop", 0.39, None, None, {"uz": "Elektronika va asbob-uskuna do‘koni", "ru": "Магазин электроники и инструментов", "en": "Electronics and tools shop"}),
    ("clinic", 0.49, 0.15, 3.0, {"uz": "Klinika va tibbiyot", "ru": "Клиника и медицина", "en": "Clinics and healthcare"}),
    ("edu", 1.59, 0.4, 3.8, {"uz": "Ta’lim va kurslar", "ru": "Образование и курсы", "en": "Education and courses"}),
    ("dent", 1.71, None, None, {"uz": "Stomatologiya", "ru": "Стоматология", "en": "Dentistry"}),
    ("b2b", 1.89, 1.05, 4.5, {"uz": "B2B va ishlab chiqarish", "ru": "B2B и производство", "en": "B2B and manufacturing"}),
    ("realty", 2.02, None, None, {"uz": "Ko‘chmas mulk", "ru": "Недвижимость", "en": "Real estate"}),
    ("home", 4.39, 1.0, 7.2, {"uz": "Mebel va interyer", "ru": "Мебель и интерьер", "en": "Furniture and interiors"}),
]
CPL_KEY = "lid-narxi-sohalar-boyicha"
CALC_BUDGETS = (300, 500, 1000, 2000)

CALC = {
    "uz": {
        "path": "/reklama-kalkulyatori/", "nav": "Reklama kalkulyatori",
        "title": "Reklama kalkulyatori: byudjet qancha lid beradi — Level Marketing",
        "desc": "Sohani va byudjetni tanlang: Instagram va Facebook reklamasi O‘zbekistonda oyiga qancha lid va sotuv berishi mumkinligini hisoblang. Narxlar mijozlarimiz kabinetlaridan.",
        "h1": "Reklama kalkulyatori: byudjet qancha lid beradi",
        "p": "Sohani va oylik byudjetni kiriting. Hisob mijozlarimizning Instagram va Facebook reklama kabinetlaridagi o‘rtacha narxlarga tayanadi.",
        "niche": "Soha", "own": "O‘z lid narximni bilaman", "own_cpl": "Bitta lid narxi, $", "budget": "Oylik reklama byudjeti, $",
        "conv": "100 ta liddan nechtasi sotib oladi", "check": "O‘rtacha chek, $ (ixtiyoriy)",
        "leads": "Oyiga lidlar", "sales": "Sotuvlar", "cac": "Bitta sotuvga reklama xarajati", "rev": "Tushum", "back": "Har 1 $ reklamaga tushum",
        "range": "{a} tadan {b} tagacha", "range_h": "Sohadagi narx farqi bo‘yicha",
        "table_h": "Byudjet qancha lid beradi: jadval", "table_p": "O‘rtacha lid narxi bo‘yicha, oyiga taxminan.",
        "th_niche": "Soha", "th_cpl": "Lid narxi",
        "how_h": "Hisob qanday qilinadi",
        "how": ["Lidlar soni = byudjet ÷ lid narxi. Sotuvlar = lidlar × sotuvga konversiya. 100 ta liddan 5 ta sotuv — misol uchun, bu bizning statistikamiz emas: CRM’dagi o‘z raqamingizni qo‘ying.",
                "Lid narxi — forma to‘ldirgan bitta odam uchun platformaga to‘langan pul. Agentlik ishi va suratga olish bu hisobga kirmaydi.",
                "Bu mijozlarimizning taxminan uch yillik, 2026-yil noyabrgacha bo‘lgan o‘rtacha raqamlari. Bu va’da emas: natija taklif, video, hudud va javob tezligiga bog‘liq.",
                "Stomatologiya bo‘yicha tanlanma kichik. Batafsil jadval va izohlar: {link}."],
        "link": "lid narxi sohalar bo‘yicha", "tip": "Byudjetim uchun lidlarni hisoblash",
    },
    "ru": {
        "path": "/kalkulyator-reklamy/", "nav": "Калькулятор рекламы",
        "title": "Калькулятор рекламы: сколько заявок даст бюджет — Level Marketing",
        "desc": "Выберите нишу и бюджет и посчитайте, сколько заявок и продаж может дать реклама в Instagram и Facebook в Узбекистане. Цены — из кабинетов наших клиентов.",
        "h1": "Калькулятор рекламы: сколько заявок даст бюджет",
        "p": "Укажите нишу и месячный бюджет. Расчёт опирается на средние цены из рекламных кабинетов наших клиентов в Instagram и Facebook.",
        "niche": "Ниша", "own": "Знаю свою цену заявки", "own_cpl": "Цена одной заявки, $", "budget": "Рекламный бюджет в месяц, $",
        "conv": "Сколько из 100 заявок становятся продажами", "check": "Средний чек, $ (необязательно)",
        "leads": "Заявок в месяц", "sales": "Продаж", "cac": "Расход на рекламу на одну продажу", "rev": "Выручка", "back": "Выручка на 1 $ рекламы",
        "range": "от {a} до {b}", "range_h": "С учётом разброса цен в нише",
        "table_h": "Сколько заявок даёт бюджет: таблица", "table_p": "По средней цене заявки, примерно за месяц.",
        "th_niche": "Ниша", "th_cpl": "Цена заявки",
        "how_h": "Как считаем",
        "how": ["Заявки = бюджет ÷ цена заявки. Продажи = заявки × конверсия в продажу. 5 продаж из 100 заявок стоят для примера, это не наша статистика: поставьте свою цифру из CRM.",
                "Цена заявки — сколько заплатили платформе за одного человека, который заполнил форму. Работа агентства и съёмка сюда не входят.",
                "Это средние цифры наших клиентов примерно за три года, по ноябрь 2026-го. Это не обещание: результат зависит от предложения, видео, региона и скорости ответа.",
                "По стоматологии выборка маленькая. Подробная таблица с пояснениями: {link}."],
        "link": "стоимость лида по нишам", "tip": "Посчитать заявки под мой бюджет",
    },
    "en": {
        "path": "/ad-budget-calculator/", "nav": "Ad calculator",
        "title": "Ad budget calculator: how many leads you can get — Level Marketing",
        "desc": "Pick your niche and budget to see how many leads and sales Instagram and Facebook ads can bring in Uzbekistan. Prices come from our clients’ ad accounts.",
        "h1": "Ad budget calculator: how many leads you can get",
        "p": "Enter your niche and monthly budget. The estimate uses average prices from our clients’ Instagram and Facebook ad accounts.",
        "niche": "Niche", "own": "I know my cost per lead", "own_cpl": "Cost per lead, $", "budget": "Monthly ad budget, $",
        "conv": "Leads out of 100 that buy", "check": "Average order value, $ (optional)",
        "leads": "Leads per month", "sales": "Sales", "cac": "Ad cost per sale", "rev": "Revenue", "back": "Revenue per $1 of ads",
        "range": "{a} to {b}", "range_h": "With the usual price range in this niche",
        "table_h": "How many leads a budget brings: table", "table_p": "At the average cost per lead, roughly per month.",
        "th_niche": "Niche", "th_cpl": "Cost per lead",
        "how_h": "How it is calculated",
        "how": ["Leads = budget ÷ cost per lead. Sales = leads × conversion to sale. The 5 sales per 100 leads are only an example, not our statistics: enter your own figure from your CRM.",
                "Cost per lead is what was paid to the platform for one person who filled in a form. Agency work and filming are not included.",
                "These are averages of our clients over about three years, up to November 2026. They are not a promise: the result depends on the offer, the video, the region and how fast you reply.",
                "The dentistry sample is small. The full table with notes: {link}."],
        "link": "cost per lead by industry", "tip": "Estimate leads for my budget",
    },
}

GLOSSARY = {
    "uz": {"path": "/lugat/", "nav": "Atamalar lug‘ati", "title": "Marketing va biznes atamalari lug‘ati — Level Marketing",
           "h1": "Marketing va biznes atamalari", "desc": "Marketing, savdo, moliya va huquq atamalari hamda ish dasturlari oddiy tilda, misollar bilan. Atamani bosing — izohli maqola ochiladi.", "count": "Atamalar: {n}"},
    "ru": {"path": "/slovar/", "nav": "Словарь терминов", "title": "Словарь маркетинга и бизнеса: термины простыми словами — Level Marketing",
           "h1": "Словарь маркетинга и бизнеса", "desc": "Термины маркетинга, продаж, финансов и права, а также рабочие программы — простыми словами, с примерами. Нажмите на термин — откроется статья с объяснением.", "count": "Терминов: {n}"},
    "en": {"path": "/glossary/", "nav": "Glossary", "title": "Marketing and business glossary in plain words — Level Marketing",
           "h1": "Marketing and business glossary", "desc": "Marketing, sales, finance and legal terms, plus work apps, in plain words and with examples. Click a term to open the article that explains it.", "count": "Terms: {n}"},
}
# Apps, AI services, professions and security are not terms of the trade
GLOSSARY_SKIP = {"tools", "ai", "careers", "security"}

CASE_GROUPS = [
    ("edu", {"uz": "Ta’lim", "ru": "Образование", "en": "Education"},
     ["keys-mezhdunarodnaya-shkola", "keys-uchebnyy-tsentr", "keys-yazykovye-shkoly", "keys-otkrytie-shkoly", "keys-express-school", "keys-onlayn-kurslar"]),
    ("shop", {"uz": "Savdo", "ru": "Торговля", "en": "Retail"},
     ["keys-bytovaya-tehnika", "keys-matrasy", "keys-teh", "keys-icomfort", "keys-itops", "keys-chorsu-gold"]),
    ("med", {"uz": "Tibbiyot", "ru": "Медицина", "en": "Healthcare"}, ["keys-klinika", "keys-vrach", "keys-farmatsevtika"]),
    ("service", {"uz": "B2B va xizmatlar", "ru": "B2B и услуги", "en": "B2B and services"}, ["keys-beki-kitchen", "keys-stirka-kovrov", "keys-autorobot"]),
    ("home", {"uz": "Ko‘chmas mulk va interyer", "ru": "Недвижимость и интерьер", "en": "Real estate and interiors"}, ["keys-global-avenue", "keys-dizayn-interyera"]),
    ("brand", {"uz": "Shaxsiy brend", "ru": "Личный бренд", "en": "Personal brand"}, ["keys-shaxsiy-brend"]),
]
