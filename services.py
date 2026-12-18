"""Service pages (commercial search queries). Texts use only the agency facts already published on the site.

In `body` (Markdown): {a:<post key>} = blog post URL in this language, {svc:<id>} = service page URL, {lead} = lead page URL.
"""

HUB = {
    "ru": {
        "path": "/uslugi/",
        "title": "Маркетинговые услуги в Ташкенте: таргет, SMM, видео — Level Marketing",
        "desc": "Услуги маркетингового агентства Level Marketing в Ташкенте: таргетированная реклама, SMM, съёмка Reels и личный бренд. Одна команда 25+ специалистов, отчёт каждый месяц.",
        "kicker": "Услуги · Ташкент",
        "h1": "Маркетинговые услуги для бизнеса в Ташкенте",
        "lead": "Таргет, SMM, видео и личный бренд — в одной команде. Можно заказать одну услугу или весь цикл: от стратегии до ежемесячного отчёта.",
        "list_h": "Что мы делаем",
        "more": "Подробнее",
        "all": "Все услуги",
        "crumb": "Услуги",
        "cases_h": "Кейсы",
        "articles_h": "Полезно прочитать до заказа",
        "faq_h": "Вопросы и ответы",
    },
    "uz": {
        "path": "/xizmatlar/",
        "title": "Toshkentda marketing xizmatlari: target, SMM, video — Level Marketing",
        "desc": "Level Marketing agentligining Toshkentdagi xizmatlari: target reklama, SMM, Reels suratga olish va shaxsiy brend. 25+ mutaxassisdan iborat bitta jamoa, har oy hisobot.",
        "kicker": "Xizmatlar · Toshkent",
        "h1": "Toshkentda biznes uchun marketing xizmatlari",
        "lead": "Target, SMM, video va shaxsiy brend — bitta jamoada. Bitta xizmatni yoki butun siklni buyurtma qilish mumkin: strategiyadan har oylik hisobotgacha.",
        "list_h": "Nima qilamiz",
        "more": "Batafsil",
        "all": "Barcha xizmatlar",
        "crumb": "Xizmatlar",
        "cases_h": "Keyslar",
        "articles_h": "Buyurtmadan oldin o‘qish foydali",
        "faq_h": "Savol-javob",
    },
    "en": {
        "path": "/services/",
        "title": "Marketing services in Tashkent: paid ads, SMM, video — Level Marketing",
        "desc": "Services of Level Marketing, a marketing agency in Tashkent, Uzbekistan: paid social ads, SMM, Reels production and personal branding. One team of 25+, a report every month.",
        "kicker": "Services · Tashkent",
        "h1": "Marketing services for businesses in Tashkent",
        "lead": "Paid ads, SMM, video and personal branding in one team. Order a single service or the full cycle, from strategy to the monthly report.",
        "list_h": "What we do",
        "more": "Learn more",
        "all": "All services",
        "crumb": "Services",
        "cases_h": "Case studies",
        "articles_h": "Worth reading before you order",
        "faq_h": "Questions and answers",
    },
}

# index of the home-page service card (i18n T[lang]['services']) that each page expands
HOME_CARD = {"target": 0, "smm": 1, "brand": 2, "video": 3}

SERVICES = [
    {
        "id": "target",
        "cases": ["keys-teh", "keys-icomfort", "keys-express-school"],
        "articles": ["target-reklama-narxi-ozbekistonda", "lid-narxi-sohalar-boyicha", "target-reklama-kalit-topshirish-toshkent"],
        "ru": {
            "path": "/uslugi/target/",
            "title": "Таргетированная реклама в Ташкенте: услуги таргета — Level Marketing",
            "desc": "Таргет под ключ в Ташкенте: стратегия, креативы, запуск в Instagram, Facebook, Google и TikTok, ежедневный контроль цены заявки и отчёт с продажами каждый месяц.",
            "name": "Таргетированная реклама",
            "card": "Реклама в Instagram, Facebook, Google и TikTok с контролем цены заявки.",
            "kicker": "Таргет · Ташкент",
            "h1": "Таргетированная реклама в Ташкенте",
            "lead": "Настраиваем и ведём рекламу в Instagram, Facebook, Google и TikTok. Считаем не охваты, а заявки, цену заявки и продажи — и каждый месяц показываем это у вас в офисе.",
            "ticks": ["Более $600 000 рекламного бюджета под управлением", "Креативы снимает наша же команда: Reels за 48 часов", "Цену заявки контролируем каждый день", "Бонус специалиста зависит от того, продлеваете ли вы работу с нами"],
            "incl_h": "Что входит в услугу",
            "incl": [
                ["Бриф и точка А", "Разбираем бизнес, текущие продажи, аудиторию и цели, чтобы результат было с чем сравнить."],
                ["Стратегия и оффер", "Площадки, предложение, бюджет и план на месяц с ожидаемыми заявками и ценой заявки."],
                ["Креативы", "Видеографы и дизайнеры готовят ролики и баннеры под рекламу — не нужно искать подрядчика на съёмку."],
                ["Запуск и тесты", "Несколько креативов и аудиторий одновременно, чтобы было с чем сравнивать."],
                ["Оптимизация", "По итогам A/B-тестов переносим бюджет туда, где заявка дешевле и качественнее."],
                ["Отчёт с продажами", "Раз в месяц: расход, заявки, цена заявки и продажи. Что сработало, что нет и план дальше."],
            ],
            "body": """## Сколько стоит заявка: цифры наших кабинетов

Средняя цена заявки по рекламным кабинетам наших клиентов (лид-формы Meta). Это показатели рекламы, а не продаж, и внутри ниши разброс бывает большим.

| Ниша | Средняя цена заявки |
|---|---|
| Магазины электроники и инструментов | около $0,39 |
| Клиники и медицина | около $0,48 |
| B2B и производство | около $1,89 |
| Образование | около $1,90 |
| Недвижимость | около $2,02 |
| Мебель и интерьер | около $5,26 |

Полная таблица с пояснениями — в статье [стоимость лида по нишам]({a:lid-narxi-sohalar-boyicha}).

## Сколько стоит таргет

Сумма складывается из трёх строк: рекламный бюджет (идёт напрямую платформе), услуги команды и контент. Точную сумму считаем после брифа — она зависит от ниши, города и цели. Как устроен расчёт и где граница, когда вести рекламу самому выгоднее, — в статье [сколько стоит таргет в Узбекистане]({a:target-reklama-narxi-ozbekistonda}).

Что остаётся на вашей стороне: рекламный бюджет и быстрый ответ на заявки. Продажи считаем вместе с вами — без этого дешёвая заявка остаётся просто красивой цифрой.""",
            "faq": [
                ["Какой нужен рекламный бюджет?", "Зависит от ниши, города и цели. После брифа посчитаем сумму и ожидаемую цену заявки. Ориентир по нишам есть в таблице выше."],
                ["Когда придут первые заявки?", "Обычно в первые дни после запуска. Стабильная цена заявки появляется после тестов и оптимизации, как правило со 2–3-го месяца."],
                ["На каких площадках вы запускаете рекламу?", "Meta (Instagram, Facebook), Google Ads и TikTok Ads. Какая площадка подходит вашему бизнесу, определяем на этапе стратегии."],
                ["Ролики для рекламы тоже делаете вы?", "Да. В команде есть видеографы, монтажёры и дизайнеры. Готовые Reels отдаём за 48 часов."],
                ["Вы гарантируете результат?", "Конкретную цифру честно гарантировать нельзя: она зависит от предложения, цены и работы отдела продаж. Мы даём план на месяц, сравниваем с ним факт и показываем отчёт лично."],
            ],
        },
        "uz": {
            "path": "/xizmatlar/target-reklama/",
            "title": "Toshkentda target reklama xizmati — Level Marketing agentligi",
            "desc": "Toshkentda «kalit topshirish» target reklama: strategiya, kreativlar, Instagram, Facebook, Google va TikTok’da ishga tushirish, ariza narxi nazorati va har oy hisobot.",
            "name": "Target reklama",
            "card": "Instagram, Facebook, Google va TikTok’da reklama, ariza narxi nazorati bilan.",
            "kicker": "Target reklama · Toshkent",
            "h1": "Toshkentda target reklama xizmati",
            "lead": "Instagram, Facebook, Google va TikTok’da reklamani sozlaymiz va yuritamiz. Qamrovni emas, arizalar, ariza narxi va sotuvlarni hisoblaymiz — har oy ofisingizda ko‘rsatamiz.",
            "ticks": ["$600 000 dan ortiq reklama byudjeti boshqaruvimizda bo‘lgan", "Kreativlarni o‘z jamoamiz suratga oladi: Reels 48 soatda", "Ariza narxini har kuni nazorat qilamiz", "Mutaxassis bonusi hamkorlikni davom ettirishingizga bog‘liq"],
            "incl_h": "Xizmatga nimalar kiradi",
            "incl": [
                ["Brif va A nuqta", "Biznes, hozirgi sotuvlar, auditoriya va maqsadlarni aniqlaymiz — natijani solishtirish uchun."],
                ["Strategiya va taklif", "Platformalar, taklif, byudjet va kutilayotgan arizalar hamda ariza narxi yozilgan oylik reja."],
                ["Kreativlar", "Videograf va dizaynerlarimiz reklama uchun rolik va bannerlar tayyorlaydi — alohida pudratchi izlash shart emas."],
                ["Ishga tushirish va testlar", "Bir vaqtda bir nechta kreativ va auditoriya — solishtirish uchun."],
                ["Optimallashtirish", "A/B testlar natijasiga qarab byudjetni ariza arzon va sifatli kelayotgan joyga o‘tkazamiz."],
                ["Sotuvlar bilan hisobot", "Oyiga bir marta: xarajat, arizalar, ariza narxi va sotuvlar. Nima ishladi, nima ishlamadi va keyingi reja."],
            ],
            "body": """## Ariza qancha turadi: kabinetlarimiz raqamlari

Mijozlarimiz reklama kabinetlari bo‘yicha o‘rtacha ariza narxi (Meta lid-formalari). Bu reklama ko‘rsatkichlari, sotuv emas; bitta soha ichida ham farq katta bo‘lishi mumkin.

| Soha | O‘rtacha ariza narxi |
|---|---|
| Elektronika va asbob do‘konlari | taxminan $0,39 |
| Klinikalar va tibbiyot | taxminan $0,48 |
| B2B va ishlab chiqarish | taxminan $1,89 |
| Ta’lim | taxminan $1,90 |
| Ko‘chmas mulk | taxminan $2,02 |
| Mebel va interyer | taxminan $5,26 |

To‘liq jadval va izohlar — [sohalar bo‘yicha lid narxi]({a:lid-narxi-sohalar-boyicha}) maqolasida.

## Target reklama narxi

Summa uch qatordan iborat: reklama byudjeti (to‘g‘ridan to‘g‘ri platformaga ketadi), jamoa xizmati va kontent. Aniq summani brifdan keyin hisoblaymiz — u soha, shahar va maqsadga bog‘liq. Hisob qanday tuzilishi [O‘zbekistonda target reklama narxi]({a:target-reklama-narxi-ozbekistonda}) maqolasida ko‘rsatilgan.

Sizning tomoningizda qoladigani: reklama byudjeti va arizalarga tez javob. Sotuvlarni siz bilan birga hisoblaymiz — busiz arzon ariza shunchaki chiroyli raqam bo‘lib qoladi.""",
            "faq": [
                ["Reklama uchun qancha byudjet kerak?", "Bu soha, shahar va maqsadga bog‘liq. Brifdan keyin summa va kutilayotgan ariza narxini hisoblab beramiz. Sohalar bo‘yicha mo‘ljal yuqoridagi jadvalda."],
                ["Birinchi arizalar qachon keladi?", "Odatda ishga tushgan dastlabki kunlarda. Barqaror ariza narxi test va optimallashtirishdan keyin, odatda 2–3-oydan ko‘rinadi."],
                ["Qaysi platformalarda reklama berasiz?", "Meta (Instagram, Facebook), Google Ads va TikTok Ads. Biznesingizga qaysi biri mos kelishini strategiya bosqichida aniqlaymiz."],
                ["Reklama roliklarini ham o‘zingiz tayyorlaysizmi?", "Ha. Jamoamizda videograf, montajchi va dizaynerlar bor. Tayyor Reels 48 soat ichida beriladi."],
                ["Natijaga kafolat berasizmi?", "Aniq raqamni halol kafolatlab bo‘lmaydi: u taklif, narx va sotuv bo‘limi ishiga bog‘liq. Biz oylik reja beramiz, faktni u bilan solishtiramiz va hisobotni yuzma-yuz ko‘rsatamiz."],
            ],
        },
        "en": {
            "path": "/services/paid-social-ads/",
            "title": "Paid social ads in Tashkent, Uzbekistan — Level Marketing",
            "desc": "Turnkey paid ads in Tashkent: strategy, creatives, launch on Instagram, Facebook, Google and TikTok, daily cost-per-lead control and a monthly report that includes sales.",
            "name": "Paid social ads",
            "card": "Ads on Instagram, Facebook, Google and TikTok with cost per lead under control.",
            "kicker": "Paid ads · Tashkent",
            "h1": "Paid social ads in Tashkent",
            "lead": "We set up and run ads on Instagram, Facebook, Google and TikTok. We count leads, cost per lead and sales rather than reach, and present the numbers in your office every month.",
            "ticks": ["More than $600,000 in ad budgets managed", "Creatives come from our own team: Reels in 48 hours", "Cost per lead is checked every day", "Our specialist's bonus depends on you renewing"],
            "incl_h": "What the service includes",
            "incl": [
                ["Brief and point A", "We map your business, current sales, audience and goals, so results have a baseline."],
                ["Strategy and offer", "Channels, offer, budget and a monthly plan with expected leads and cost per lead."],
                ["Creatives", "Our videographers and designers produce the ad videos and banners. No separate contractor needed."],
                ["Launch and tests", "Several creatives and audiences at once, so there is something to compare."],
                ["Optimisation", "A/B test results tell us where to move the budget for cheaper, better leads."],
                ["A report with sales", "Once a month: spend, leads, cost per lead and sales. What worked, what did not, and the next plan."],
            ],
            "body": """## What a lead costs: numbers from our ad accounts

Average cost per lead across our clients' ad accounts (Meta lead forms). These are ad metrics, not sales, and the spread inside one industry can be wide.

| Industry | Average cost per lead |
|---|---|
| Electronics and tools stores | about $0.39 |
| Clinics and healthcare | about $0.48 |
| B2B and manufacturing | about $1.89 |
| Education | about $1.90 |
| Real estate | about $2.02 |
| Furniture and interiors | about $5.26 |

The full table with notes is in [cost per lead by industry]({a:lid-narxi-sohalar-boyicha}).

## What paid ads cost

The total has three lines: the ad budget (paid straight to the platform), the team's fee and content. We calculate the exact amount after the brief, because it depends on your industry, city and goal. The logic is explained in [how much paid ads cost in Uzbekistan]({a:target-reklama-narxi-ozbekistonda}).

Two things stay on your side: the ad budget and fast replies to leads. We count sales together with you, because without that a cheap lead is only a nice number.""",
            "faq": [
                ["How much ad budget do I need?", "It depends on your industry, city and goal. After the brief we calculate the amount and the expected cost per lead. The table above gives a benchmark by industry."],
                ["When will the first leads come in?", "Usually in the first days after launch. A stable cost per lead comes after testing and optimisation, typically from month two or three."],
                ["Which platforms do you run ads on?", "Meta (Instagram, Facebook), Google Ads and TikTok Ads. We choose the right mix during strategy."],
                ["Do you make the ad videos too?", "Yes. Our team includes videographers, editors and designers. Finished Reels are delivered within 48 hours."],
                ["Do you guarantee results?", "A specific number cannot be honestly guaranteed: it depends on your offer, price and sales team. We give a monthly plan, compare actuals against it and present the report in person."],
            ],
        },
    },
    {
        "id": "smm",
        "cases": ["keys-autorobot", "keys-itops", "keys-onlayn-kurslar"],
        "articles": ["smm-xizmati-narxi", "smm-sotmaydi", "instagram-kontent-reja"],
        "ru": {
            "path": "/uslugi/smm/",
            "title": "SMM-агентство в Ташкенте: услуги SMM — Level Marketing",
            "desc": "Услуги SMM в Ташкенте: ведение Instagram, Telegram и YouTube. Контент-план, съёмка Reels, дизайн, Stories и отчёт каждый месяц. Своя продакшн-команда.",
            "name": "SMM",
            "card": "Ведение Instagram, Telegram и YouTube: контент-план, Reels, дизайн и Stories.",
            "kicker": "SMM · Ташкент",
            "h1": "SMM-агентство в Ташкенте: ведение Instagram, Telegram и YouTube",
            "lead": "Берём на себя соцсети бизнеса: стратегию, контент-план, съёмку, дизайн и публикации. Цель — профиль, которому доверяют и в который пишут, а не лента ради ленты.",
            "ticks": ["Съёмка, монтаж и дизайн — в нашей команде", "Готовые Reels за 48 часов", "Контент-план и план на месяц согласуем заранее", "Отчёт каждый месяц у вас в офисе"],
            "incl_h": "Что входит в услугу",
            "incl": [
                ["Стратегия и позиционирование", "Кому и что говорим, чем вы отличаетесь, какие рубрики ведём."],
                ["Контент-план на месяц", "Темы Reels, каруселей и Stories под три задачи: охват, доверие и продажи."],
                ["Съёмка и монтаж Reels", "Сценарий, съёмочный день у вас и монтаж силами нашей команды."],
                ["Дизайн", "Посты, карусели и оформление профиля в едином стиле."],
                ["Публикации и Stories", "Регулярный выход контента по плану."],
                ["Отчёт", "Раз в месяц: что вышло, охват, обращения и план на следующий месяц."],
            ],
            "body": """## Что SMM даёт бизнесу

Реклама приводит человека в профиль, а решает он уже там. Поэтому мы начинаем со страницы: лицо, отзывы, открытая цена, понятные ответы на главные вопросы. Примеры из наших опубликованных кейсов:

| Проект | Что делали | Результат на странице кейса |
|---|---|---|
| AutoRobot, детейлинг | Контент-матрица и видео «до / после» | 11 000 подписчиков с нуля за 8 месяцев без таргета |
| iTOPS, гаджеты Apple | Живые видео с лицом в кадре | 6 млн и 4 млн органических просмотров у лучших Reels |
| Онлайн-курсы | Аудитория в Telegram до старта продаж | 35 000 и 25 000 подписчиков с нуля |

Это лучшие результаты, а не обещание: цифра зависит от ниши, продукта и регулярности.

## SMM и таргет: когда нужно вместе

Органика редко даёт заявки сама по себе. Обычно сильные ролики из ленты мы усиливаем рекламой — подробнее на странице [таргетированная реклама]({svc:target}). Почему соцсети могут «не продавать» и что с этим делать, разобрали в статье [почему SMM не продаёт]({a:smm-sotmaydi}).

## Сколько стоит SMM

Стоимость зависит от числа площадок, объёма съёмки и количества публикаций. Считаем после брифа. Из чего складывается цена на рынке — в статье [сколько стоит SMM]({a:smm-xizmati-narxi}).""",
            "faq": [
                ["Какие соцсети вы ведёте?", "Instagram, Telegram и YouTube. Набор площадок определяем на этапе стратегии."],
                ["Съёмка проходит у нас?", "Да. Съёмочный день проходит у вас: нужны время, место и продукт. Сценарии готовим заранее."],
                ["Сколько Reels будет в месяц?", "Зависит от цели и бюджета. Практический ориентир для органики — около 12 Reels в месяц; точное число фиксируем в плане."],
                ["Можно заказать только SMM без рекламы?", "Можно. Но для заявок контент обычно усиливают таргетом — это обсудим на брифе."],
                ["Как вы отчитываетесь?", "Каждый месяц специалист приезжает к вам и показывает результаты и план на следующий месяц."],
            ],
        },
        "uz": {
            "path": "/xizmatlar/smm/",
            "title": "Toshkentda SMM xizmati: SMM agentligi — Level Marketing",
            "desc": "Toshkentda SMM xizmati: Instagram, Telegram va YouTube’ni yuritish. Kontent-reja, Reels suratga olish, dizayn, Stories va har oy hisobot. O‘z prodakshn jamoamiz.",
            "name": "SMM",
            "card": "Instagram, Telegram va YouTube’ni yuritish: kontent-reja, Reels, dizayn va Stories.",
            "kicker": "SMM · Toshkent",
            "h1": "Toshkentda SMM xizmati: Instagram, Telegram va YouTube’ni yuritamiz",
            "lead": "Biznesingiz ijtimoiy tarmoqlarini to‘liq o‘z zimmamizga olamiz: strategiya, kontent-reja, suratga olish, dizayn va joylash. Maqsad — ishonch uyg‘otadigan va yozishadigan sahifa.",
            "ticks": ["Suratga olish, montaj va dizayn — o‘z jamoamizda", "Tayyor Reels 48 soatda", "Kontent-reja va oylik reja oldindan kelishiladi", "Har oy ofisingizda hisobot"],
            "incl_h": "Xizmatga nimalar kiradi",
            "incl": [
                ["Strategiya va pozitsiya", "Kimga nima deymiz, farqingiz nimada, qaysi rubrikalar bo‘ladi."],
                ["Oylik kontent-reja", "Reels, karusel va Stories mavzulari uch vazifa uchun: qamrov, ishonch va sotuv."],
                ["Reels suratga olish va montaj", "Ssenariy, sizning joyingizda suratga olish kuni va jamoamiz montaji."],
                ["Dizayn", "Postlar, karusellar va profil bezagi yagona uslubda."],
                ["Joylash va Stories", "Kontent reja bo‘yicha muntazam chiqadi."],
                ["Hisobot", "Oyiga bir marta: nima chiqdi, qamrov, murojaatlar va keyingi oy rejasi."],
            ],
            "body": """## SMM biznesga nima beradi

Reklama odamni profilga olib keladi, qarorni esa u o‘sha yerda qabul qiladi. Shuning uchun sahifadan boshlaymiz: yuz, sharhlar, ochiq narx, asosiy savollarga tushunarli javob. E’lon qilingan keyslarimizdan misollar:

| Loyiha | Nima qildik | Keys sahifasidagi natija |
|---|---|---|
| AutoRobot, deteyling | Kontent-matritsa va «oldin / keyin» videolar | 8 oyda noldan 11 000 obunachi, targetsiz |
| iTOPS, Apple gadjetlari | Kadrda yuz bilan jonli videolar | Eng yaxshi Reels’larda 6 mln va 4 mln organik ko‘rish |
| Onlayn kurslar | Sotuvdan oldin Telegram’da auditoriya | Noldan 35 000 va 25 000 obunachi |

Bular eng yaxshi natijalar, va’da emas: raqam soha, mahsulot va muntazamlikka bog‘liq.

## SMM va target: qachon birga kerak

Organik kontent o‘zi kamdan-kam ariza beradi. Odatda lentadagi kuchli roliklarni reklama bilan kuchaytiramiz — batafsil [target reklama]({svc:target}) sahifasida. Nega ijtimoiy tarmoq «sotmasligi» mumkinligi [SMM nega sotmaydi]({a:smm-sotmaydi}) maqolasida.

## SMM xizmati narxi

Narx platformalar soni, suratga olish hajmi va nashrlar soniga bog‘liq. Brifdan keyin hisoblaymiz. Bozorda narx nimalardan tashkil topishi [SMM xizmati narxi]({a:smm-xizmati-narxi}) maqolasida.""",
            "faq": [
                ["Qaysi ijtimoiy tarmoqlarni yuritasiz?", "Instagram, Telegram va YouTube. Platformalar to‘plamini strategiya bosqichida aniqlaymiz."],
                ["Suratga olish bizning joyimizda bo‘ladimi?", "Ha. Suratga olish kuni sizda o‘tadi: vaqt, joy va mahsulot kerak. Ssenariylar oldindan tayyorlanadi."],
                ["Oyiga nechta Reels bo‘ladi?", "Maqsad va byudjetga bog‘liq. Organik uchun amaliy mo‘ljal — oyiga taxminan 12 ta Reels; aniq son rejada yoziladi."],
                ["Faqat SMM, reklamasiz buyurtma qilsa bo‘ladimi?", "Bo‘ladi. Lekin arizalar uchun kontent odatda target bilan kuchaytiriladi — buni brifda muhokama qilamiz."],
                ["Hisobot qanday beriladi?", "Har oy mutaxassisimiz ofisingizga kelib natijalar va keyingi oy rejasini ko‘rsatadi."],
            ],
        },
        "en": {
            "path": "/services/smm/",
            "title": "SMM agency in Tashkent: social media management — Level Marketing",
            "desc": "SMM services in Tashkent, Uzbekistan: Instagram, Telegram and YouTube management. Content plan, Reels production, design, Stories and a monthly report from one team.",
            "name": "SMM",
            "card": "Instagram, Telegram and YouTube management: content plan, Reels, design and Stories.",
            "kicker": "SMM · Tashkent",
            "h1": "SMM agency in Tashkent: Instagram, Telegram and YouTube management",
            "lead": "We take over your social media: strategy, content plan, filming, design and publishing. The goal is a profile people trust and write to, not a feed for its own sake.",
            "ticks": ["Filming, editing and design in our own team", "Finished Reels in 48 hours", "Content plan and monthly plan agreed in advance", "A monthly report in your office"],
            "incl_h": "What the service includes",
            "incl": [
                ["Strategy and positioning", "Who we talk to, what makes you different, which content pillars we run."],
                ["Monthly content plan", "Topics for Reels, carousels and Stories across three jobs: reach, trust and sales."],
                ["Reels filming and editing", "Script, a filming day at your place and editing by our team."],
                ["Design", "Posts, carousels and profile visuals in one style."],
                ["Publishing and Stories", "Content goes out regularly, on plan."],
                ["Report", "Once a month: what was published, reach, enquiries and next month's plan."],
            ],
            "body": """## What SMM gives a business

Ads bring a person to your profile, and the decision is made there. So we start with the page: a face, reviews, an open price and clear answers to the main questions. Examples from our published case studies:

| Project | What we did | Result on the case page |
|---|---|---|
| AutoRobot, detailing | Content matrix and before/after videos | 11,000 followers from zero in 8 months, no paid ads |
| iTOPS, Apple gadgets | Live videos with a face on camera | 6M and 4M organic views on the best Reels |
| Online courses | A Telegram audience built before sales | 35,000 and 25,000 subscribers from zero |

These are best results, not a promise: the number depends on the industry, the product and consistency.

## SMM and paid ads: when you need both

Organic content rarely brings leads by itself. We usually amplify the strongest videos with ads; see [paid social ads]({svc:target}). Why social media may not sell, and what to do about it, is covered in [why SMM does not sell]({a:smm-sotmaydi}).

## What SMM costs

The price depends on the number of platforms, the amount of filming and how much is published. We calculate it after the brief. What makes up the price on the market is explained in [SMM pricing]({a:smm-xizmati-narxi}).""",
            "faq": [
                ["Which platforms do you manage?", "Instagram, Telegram and YouTube. We choose the mix during strategy."],
                ["Does filming happen at our place?", "Yes. The filming day takes place at your location: we need time, space and the product. Scripts are prepared in advance."],
                ["How many Reels per month will there be?", "It depends on the goal and budget. A practical benchmark for organic growth is about 12 Reels a month; the exact number is fixed in the plan."],
                ["Can I order SMM without ads?", "Yes. For leads, though, content is usually amplified with paid ads. We discuss that at the brief."],
                ["How do you report?", "Every month our specialist visits your office and presents the results and next month's plan."],
            ],
        },
    },
    {
        "id": "video",
        "cases": ["keys-teh", "keys-express-school", "keys-itops"],
        "articles": ["oyiga-nechta-reels-kerak", "reels-formatlari-royxati", "video-suratga-olish-brifi"],
        "ru": {
            "path": "/uslugi/reels-i-video/",
            "title": "Съёмка Reels и рекламных роликов в Ташкенте — Level Marketing",
            "desc": "Съёмка Reels и рекламных роликов для бизнеса в Ташкенте: сценарий, съёмочный день, монтаж. Готовые Reels за 48 часов. Ролики под таргет и под органику.",
            "name": "Reels и видео",
            "card": "Сценарий, съёмка и монтаж Reels и рекламных роликов. Готово за 48 часов.",
            "kicker": "Видеопродакшн · Ташкент",
            "h1": "Съёмка Reels и рекламных роликов в Ташкенте",
            "lead": "Пишем сценарии, снимаем у вас и монтируем. Ролики делаем под задачу: для рекламы, для органического охвата или для запуска.",
            "ticks": ["Готовые Reels за 48 часов", "Видеографы, монтажёры и дизайнеры в одной команде", "Сценарии под заявки, а не под «красиво»", "Тот же ролик работает и в ленте, и в рекламе"],
            "incl_h": "Что входит в услугу",
            "incl": [
                ["Идеи и сценарии", "Темы из вопросов ваших клиентов, первые секунды и призыв к действию."],
                ["Съёмочный день", "Снимаем у вас: продукт, процесс, команда, клиенты."],
                ["Монтаж", "Титры, звук и формат под Reels, Stories и рекламу."],
                ["Серии", "Форматы, которые можно повторять каждый месяц, а не разовый ролик."],
                ["Версии для рекламы", "Из одной съёмки — несколько креативов для тестов."],
                ["Разбор цифр", "Смотрим досмотры и цену заявки по каждому ролику и меняем следующий план."],
            ],
            "body": """## Почему мы смотрим на цифры ролика, а не на вкус

Мы расшифровали около 3 000 собственных рекламных видео и сравнили удержание первых секунд, досмотры и стоимость заявки. Отсюда наши правила для первых фраз и длины ролика.

Насколько ролики отличаются по результату, видно в одном проекте — [TEH]({a:keys-teh}):

| Что известно из кейса | Цифра |
|---|---|
| Снято Reels за 15 месяцев | 217, в среднем около 14 в месяц |
| Ролик с конкретным предложением | обращение по $0,27 |
| Обзорное видео без предложения | обращение по $3,03 |

Количество не заменяет предложение, поэтому сценарий начинается с вопроса «что мешает человеку купить».

## Сколько роликов нужно

Зависит от цели: для рекламы — столько, сколько бюджет способен проверить; для органики — около 12 в месяц; для запуска — запас до старта. Расчёт — в статье [сколько Reels в месяц нужно бизнесу]({a:oyiga-nechta-reels-kerak}).

## Сколько стоит съёмка

Цена зависит от числа роликов, сложности сцен и количества съёмочных дней. Считаем после брифа. Если кроме видео нужны публикации и ведение профиля, смотрите [SMM]({svc:smm}); если заявки — [таргетированную рекламу]({svc:target}).""",
            "faq": [
                ["Как быстро вы отдаёте ролики?", "Готовые Reels — за 48 часов."],
                ["Что нужно от нас для съёмки?", "Время, место и продукт. Сценарии и план съёмочного дня готовим мы и согласуем заранее."],
                ["Сколько роликов можно снять за день?", "Ориентир — 10–15 простых Reels при готовых сценариях и одной локации; сложных сцен — 4–6."],
                ["Вы снимаете только Reels?", "Нет. Также интервью и рекламные ролики."],
                ["Можно заказать видео без ведения соцсетей?", "Да, продакшн можно заказать отдельно."],
            ],
        },
        "uz": {
            "path": "/xizmatlar/reels-va-video/",
            "title": "Toshkentda Reels va reklama roligi suratga olish — Level Marketing",
            "desc": "Toshkentda biznes uchun Reels va reklama roliklarini suratga olish: ssenariy, suratga olish kuni, montaj. Tayyor Reels 48 soatda. Target va organik uchun roliklar.",
            "name": "Reels va video",
            "card": "Reels va reklama roliklari: ssenariy, suratga olish va montaj. 48 soatda tayyor.",
            "kicker": "Video prodakshn · Toshkent",
            "h1": "Toshkentda Reels va reklama roliklarini suratga olish",
            "lead": "Ssenariy yozamiz, sizning joyingizda suratga olamiz va montaj qilamiz. Roliklar vazifaga qarab tayyorlanadi: reklama, organik qamrov yoki ishga tushirish uchun.",
            "ticks": ["Tayyor Reels 48 soatda", "Videograf, montajchi va dizaynerlar bitta jamoada", "Ssenariylar «chiroyli» uchun emas, ariza uchun", "Bitta rolik lentada ham, reklamada ham ishlaydi"],
            "incl_h": "Xizmatga nimalar kiradi",
            "incl": [
                ["G‘oya va ssenariylar", "Mijozlaringiz savollaridan mavzular, birinchi soniyalar va harakatga chaqiriq."],
                ["Suratga olish kuni", "Sizning joyingizda: mahsulot, jarayon, jamoa, mijozlar."],
                ["Montaj", "Titrlar, ovoz va Reels, Stories hamda reklama uchun format."],
                ["Seriyalar", "Bir martalik rolik emas, har oy takrorlanadigan formatlar."],
                ["Reklama uchun versiyalar", "Bitta suratga olishdan test uchun bir nechta kreativ."],
                ["Raqamlar tahlili", "Har bir rolik bo‘yicha oxirigacha ko‘rish va ariza narxini ko‘rib, keyingi rejani o‘zgartiramiz."],
            ],
            "body": """## Nega didga emas, rolik raqamlariga qaraymiz

Biz o‘zimizning 3 000 ga yaqin reklama videomizni matnga aylantirib, birinchi soniyalardagi ushlab qolish, oxirigacha ko‘rish va ariza narxini solishtirdik. Birinchi jumlalar va rolik uzunligi bo‘yicha qoidalarimiz shundan.

Roliklar natija bo‘yicha qanchalik farq qilishi bitta loyihada ko‘rinadi — [TEH]({a:keys-teh}):

| Keysdan ma’lum | Raqam |
|---|---|
| 15 oyda suratga olingan Reels | 217 ta, oyiga o‘rtacha 14 ta atrofida |
| Aniq taklifli rolik | murojaat $0,27 |
| Taklifsiz obzor video | murojaat $3,03 |

Son taklifning o‘rnini bosmaydi, shuning uchun ssenariy «odamga sotib olishga nima xalaqit beradi» degan savoldan boshlanadi.

## Nechta rolik kerak

Maqsadga bog‘liq: reklama uchun — byudjet tekshira oladigancha; organik uchun — oyiga taxminan 12 ta; ishga tushirish uchun — boshlanishdan oldin zaxira. Hisob [biznesga oyiga nechta Reels kerak]({a:oyiga-nechta-reels-kerak}) maqolasida.

## Suratga olish narxi

Narx roliklar soni, sahnalar murakkabligi va suratga olish kunlari soniga bog‘liq. Brifdan keyin hisoblaymiz. Videodan tashqari sahifani yuritish kerak bo‘lsa — [SMM]({svc:smm}), ariza kerak bo‘lsa — [target reklama]({svc:target}) sahifasiga qarang.""",
            "faq": [
                ["Roliklarni qancha vaqtda topshirasiz?", "Tayyor Reels — 48 soat ichida."],
                ["Suratga olish uchun bizdan nima kerak?", "Vaqt, joy va mahsulot. Ssenariylar va suratga olish kuni rejasini biz tayyorlab, oldindan kelishamiz."],
                ["Bir kunda nechta rolik olish mumkin?", "Mo‘ljal — ssenariylar tayyor va joy bitta bo‘lsa, 10–15 ta oddiy Reels; murakkab sahnalar — 4–6 ta."],
                ["Faqat Reels olasizmi?", "Yo‘q. Intervyu va reklama roliklarini ham tayyorlaymiz."],
                ["Videoni ijtimoiy tarmoqni yuritmasdan buyurtma qilsa bo‘ladimi?", "Ha, prodakshnni alohida buyurtma qilish mumkin."],
            ],
        },
        "en": {
            "path": "/services/reels-and-video/",
            "title": "Reels and ad video production in Tashkent — Level Marketing",
            "desc": "Reels and ad video production for businesses in Tashkent, Uzbekistan: script, filming day and editing. Finished Reels in 48 hours, made for paid ads and organic reach.",
            "name": "Reels and video",
            "card": "Script, filming and editing of Reels and ad videos. Ready in 48 hours.",
            "kicker": "Video production · Tashkent",
            "h1": "Reels and ad video production in Tashkent",
            "lead": "We write the scripts, film at your location and edit. Each video is made for a job: paid ads, organic reach or a launch.",
            "ticks": ["Finished Reels in 48 hours", "Videographers, editors and designers in one team", "Scripts written for leads, not for looks", "The same video works in the feed and in ads"],
            "incl_h": "What the service includes",
            "incl": [
                ["Ideas and scripts", "Topics from your customers' questions, the first seconds and a call to action."],
                ["Filming day", "At your location: product, process, team, customers."],
                ["Editing", "Captions, sound and formats for Reels, Stories and ads."],
                ["Series", "Formats you can repeat every month, not a one-off video."],
                ["Ad versions", "Several creatives for testing from one shoot."],
                ["Numbers review", "We check completion and cost per lead for each video and adjust the next plan."],
            ],
            "body": """## Why we judge a video by its numbers, not by taste

We transcribed about 3,000 of our own ad videos and compared first-second retention, completion and cost per lead. Our rules for opening lines and video length come from that.

How much videos differ in results is visible inside one project, [TEH]({a:keys-teh}):

| Known from the case | Number |
|---|---|
| Reels filmed in 15 months | 217, about 14 a month on average |
| Video with a specific offer | $0.27 per enquiry |
| Overview video with no offer | $3.03 per enquiry |

Volume does not replace the offer, so a script starts with the question of what stops a person from buying.

## How many videos you need

It depends on the goal: for ads, as many as the budget can test; for organic reach, about 12 a month; for a launch, a stock before the start. The calculation is in [how many Reels per month a business needs]({a:oyiga-nechta-reels-kerak}).

## What filming costs

The price depends on the number of videos, scene complexity and filming days. We calculate it after the brief. If you also need publishing and profile management, see [SMM]({svc:smm}); if you need leads, see [paid social ads]({svc:target}).""",
            "faq": [
                ["How fast do you deliver?", "Finished Reels within 48 hours."],
                ["What do you need from us for filming?", "Time, a location and the product. We prepare the scripts and the filming-day plan and agree them in advance."],
                ["How many videos can be filmed in a day?", "As a benchmark, 10–15 simple Reels with ready scripts and one location; 4–6 for complex scenes."],
                ["Do you only film Reels?", "No. We also produce interviews and ad videos."],
                ["Can I order video without social media management?", "Yes, production can be ordered separately."],
            ],
        },
    },
    {
        "id": "brand",
        "cases": ["keys-shaxsiy-brend", "keys-onlayn-kurslar"],
        "articles": ["shaxsiy-brend-qayerdan-boshlash", "ekspert-uchun-reels", "ekspert-intervyu-video"],
        "ru": {
            "path": "/uslugi/lichnyy-brend/",
            "title": "Личный бренд в Ташкенте для экспертов и руководителей — Level Marketing",
            "desc": "Развитие личного бренда в Ташкенте для юристов, врачей, экспертов и руководителей: позиционирование, профиль, регулярная съёмка видео и рост аудитории.",
            "name": "Личный бренд",
            "card": "Позиционирование, профиль и регулярные видео для экспертов и руководителей.",
            "kicker": "Личный бренд · Ташкент",
            "h1": "Личный бренд под ключ для экспертов и руководителей",
            "lead": "Помогаем юристам, врачам, экспертам и владельцам бизнеса стать заметными: позиционирование, профиль, регулярная съёмка и рост аудитории, которая доверяет до первой встречи.",
            "ticks": ["От вас — несколько часов в неделю на съёмку", "2–3 видео в неделю за один съёмочный день", "Сценарии, монтаж и оформление — на нас", "Рекламу подключаем, когда контент готов"],
            "incl_h": "Что входит в услугу",
            "incl": [
                ["Позиционирование", "Кто вы, для кого и чем отличаетесь от коллег."],
                ["Профиль", "Шапка, закреплённые материалы и оформление, по которым понятно, чем вы полезны."],
                ["Темы и сценарии", "Из вопросов, которые вам задают клиенты каждый день."],
                ["Регулярная съёмка", "Один съёмочный день закрывает 2–3 видео в неделю."],
                ["Монтаж и публикации", "Готовые ролики выходят по плану без вашего участия."],
                ["Рост аудитории", "Органика и, когда нужно, реклама на подписчиков или заявки."],
            ],
            "body": """## Кому это нужно

Дорогую услугу, где выбирают человека, плохо покупают с первого касания. Клиенту юриста, врача или консультанта нужно сначала увидеть, как эксперт думает и говорит. Личный бренд решает именно это: к моменту обращения человек вас уже знает.

Мы работаем с юристами, врачами и экспертами — примеры на странице [кейсы личного бренда]({a:keys-shaxsiy-brend}). В [кейсе онлайн-курсов]({a:keys-onlayn-kurslar}) аудиторию в Telegram собирали до старта продаж: 35 000 и 25 000 подписчиков с нуля.

## Как устроена работа

| Этап | Что делаем | Что нужно от вас |
|---|---|---|
| Бриф | Разбираем практику, клиентов и цели | 1–2 часа разговора |
| Позиционирование и профиль | Формулируем отличие и собираем страницу | Согласовать |
| Съёмка | Снимаем пакет видео за один день | Несколько часов в неделю |
| Публикации и рост | Монтаж, выход по плану, реклама при необходимости | Ответы на обращения |

## Сколько стоит

Зависит от числа видео в месяц, площадок и того, нужна ли реклама. Считаем после брифа. С чего начать самостоятельно — в статье [личный бренд: с чего начать]({a:shaxsiy-brend-qayerdan-boshlash}).""",
            "faq": [
                ["Сколько времени это займёт у меня?", "Несколько часов в неделю на съёмку. Сценарии, монтаж и публикации делаем мы."],
                ["Я не умею говорить на камеру. Это проблема?", "Нет. Сценарии готовим заранее, а на съёмке помогаем с подачей."],
                ["С какими специалистами вы работаете?", "С юристами, врачами, экспертами и руководителями."],
                ["На каких площадках ведёте личный бренд?", "Instagram, Telegram и YouTube — набор определяем на этапе стратегии."],
                ["Нужна ли реклама?", "Не всегда с первого дня. Сначала готовим профиль и контент, затем решаем, усиливать ли их рекламой."],
            ],
        },
        "uz": {
            "path": "/xizmatlar/shaxsiy-brend/",
            "title": "Toshkentda shaxsiy brend xizmati — Level Marketing",
            "desc": "Toshkentda yurist, shifokor, ekspert va rahbarlar uchun shaxsiy brend: pozitsiya, profil, muntazam video suratga olish va auditoriya o‘sishi. Bepul audit.",
            "name": "Shaxsiy brend",
            "card": "Ekspert va rahbarlar uchun pozitsiya, profil va muntazam videolar.",
            "kicker": "Shaxsiy brend · Toshkent",
            "h1": "Ekspert va rahbarlar uchun shaxsiy brend xizmati",
            "lead": "Yurist, shifokor, ekspert va biznes egalariga ko‘zga ko‘rinishda yordam beramiz: pozitsiya, profil, muntazam suratga olish va birinchi uchrashuvgacha ishonadigan auditoriya.",
            "ticks": ["Sizdan — haftasiga bir necha soat suratga olishga", "Bitta suratga olish kunida haftasiga 2–3 ta video", "Ssenariy, montaj va bezak — bizda", "Reklamani kontent tayyor bo‘lganda ulaymiz"],
            "incl_h": "Xizmatga nimalar kiradi",
            "incl": [
                ["Pozitsiya", "Siz kimsiz, kim uchun ishlaysiz va hamkasblardan farqingiz nimada."],
                ["Profil", "Shapka, mahkamlangan materiallar va bezak — nimada foydali ekaningiz tushunarli bo‘lsin."],
                ["Mavzu va ssenariylar", "Mijozlar sizga har kuni beradigan savollardan."],
                ["Muntazam suratga olish", "Bitta suratga olish kuni haftasiga 2–3 ta videoni yopadi."],
                ["Montaj va joylash", "Tayyor roliklar reja bo‘yicha, sizning ishtirokingizsiz chiqadi."],
                ["Auditoriya o‘sishi", "Organik va kerak bo‘lganda obunachi yoki ariza uchun reklama."],
            ],
            "body": """## Bu kimga kerak

Odamni tanlaydigan qimmat xizmat birinchi ko‘rishda yomon sotiladi. Yurist, shifokor yoki maslahatchining mijozi avval ekspert qanday fikrlashi va gapirishini ko‘rishi kerak. Shaxsiy brend aynan shuni hal qiladi: murojaat qilgan paytda odam sizni allaqachon taniydi.

Biz yurist, shifokor va ekspertlar bilan ishlaymiz — misollar [shaxsiy brend keyslari]({a:keys-shaxsiy-brend}) sahifasida. [Onlayn kurslar keysi]({a:keys-onlayn-kurslar})da Telegram auditoriyasi sotuvdan oldin yig‘ilgan: noldan 35 000 va 25 000 obunachi.

## Ish qanday tashkil etiladi

| Bosqich | Nima qilamiz | Sizdan nima kerak |
|---|---|---|
| Brif | Amaliyot, mijozlar va maqsadlarni ko‘rib chiqamiz | 1–2 soat suhbat |
| Pozitsiya va profil | Farqingizni ifodalaymiz va sahifani yig‘amiz | Tasdiqlash |
| Suratga olish | Bir kunda videolar paketini olamiz | Haftasiga bir necha soat |
| Joylash va o‘sish | Montaj, reja bo‘yicha chiqish, kerak bo‘lsa reklama | Murojaatlarga javob |

## Narxi

Oyiga videolar soni, platformalar va reklama kerak-kerakmasligiga bog‘liq. Brifdan keyin hisoblaymiz. Mustaqil nimadan boshlash [shaxsiy brendni qayerdan boshlash]({a:shaxsiy-brend-qayerdan-boshlash}) maqolasida.""",
            "faq": [
                ["Bu mendan qancha vaqt oladi?", "Haftasiga bir necha soat suratga olishga. Ssenariy, montaj va joylashni biz qilamiz."],
                ["Kamera oldida gapira olmayman. Bu muammomi?", "Yo‘q. Ssenariylar oldindan tayyorlanadi, suratga olishda taqdimotda yordam beramiz."],
                ["Qaysi mutaxassislar bilan ishlaysiz?", "Yuristlar, shifokorlar, ekspertlar va rahbarlar bilan."],
                ["Shaxsiy brendni qaysi platformalarda yuritasiz?", "Instagram, Telegram va YouTube — to‘plam strategiya bosqichida aniqlanadi."],
                ["Reklama kerakmi?", "Har doim ham birinchi kundan emas. Avval profil va kontentni tayyorlaymiz, keyin reklama bilan kuchaytirishni hal qilamiz."],
            ],
        },
        "en": {
            "path": "/services/personal-brand/",
            "title": "Personal branding in Tashkent for experts and executives — Level Marketing",
            "desc": "Personal brand development in Tashkent, Uzbekistan for lawyers, doctors, experts and executives: positioning, profile, regular video filming and audience growth.",
            "name": "Personal brand",
            "card": "Positioning, profile and regular videos for experts and executives.",
            "kicker": "Personal brand · Tashkent",
            "h1": "Personal branding for experts and executives",
            "lead": "We help lawyers, doctors, experts and business owners become visible: positioning, profile, regular filming and an audience that trusts you before the first meeting.",
            "ticks": ["A few hours a week from you for filming", "2–3 videos a week from one filming day", "Scripts, editing and design are on us", "Ads are added once the content is ready"],
            "incl_h": "What the service includes",
            "incl": [
                ["Positioning", "Who you are, who you serve and how you differ from your peers."],
                ["Profile", "Bio, pinned content and visuals that make your value clear."],
                ["Topics and scripts", "Built from the questions clients ask you every day."],
                ["Regular filming", "One filming day covers 2–3 videos a week."],
                ["Editing and publishing", "Finished videos go out on plan without your involvement."],
                ["Audience growth", "Organic reach and, when needed, ads for followers or leads."],
            ],
            "body": """## Who needs it

An expensive service where people choose a person rarely sells on first contact. A client of a lawyer, doctor or consultant first needs to see how the expert thinks and speaks. A personal brand does exactly that: by the time they reach out, they already know you.

We work with lawyers, doctors and experts; examples are on the [personal brand cases]({a:keys-shaxsiy-brend}) page. In the [online courses case]({a:keys-onlayn-kurslar}) a Telegram audience was built before sales opened: 35,000 and 25,000 subscribers from zero.

## How the work is organised

| Stage | What we do | What we need from you |
|---|---|---|
| Brief | We go through your practice, clients and goals | A 1–2 hour conversation |
| Positioning and profile | We word your difference and build the page | Approval |
| Filming | A batch of videos in one day | A few hours a week |
| Publishing and growth | Editing, scheduled publishing, ads if needed | Replies to enquiries |

## What it costs

It depends on the number of videos per month, the platforms and whether ads are needed. We calculate it after the brief. Where to start by yourself is covered in [personal brand: where to start]({a:shaxsiy-brend-qayerdan-boshlash}).""",
            "faq": [
                ["How much of my time will it take?", "A few hours a week for filming. Scripts, editing and publishing are done by us."],
                ["I am not good on camera. Is that a problem?", "No. Scripts are prepared in advance and we help with delivery on set."],
                ["Which professionals do you work with?", "Lawyers, doctors, experts and executives."],
                ["Which platforms do you use for a personal brand?", "Instagram, Telegram and YouTube. The mix is chosen during strategy."],
                ["Are ads necessary?", "Not always from day one. We prepare the profile and content first, then decide whether to amplify them with ads."],
            ],
        },
    },
]
