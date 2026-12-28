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
            "title": "Услуги таргета в Ташкенте: таргетированная реклама — Level",
            "desc": "Таргет под ключ в Ташкенте: стратегия, креативы, запуск в Instagram, Facebook, Google и TikTok, ежедневный контроль цены заявки и отчёт с продажами каждый месяц.",
            "name": "Таргетированная реклама",
            "card": "Реклама в Instagram, Facebook, Google и TikTok с контролем цены заявки.",
            "kicker": "Таргет · Ташкент",
            "h1": "Профессиональные услуги таргетированной рекламы в Ташкенте",
            "lead": "Настраиваем и ведём рекламу в Instagram, Facebook, Google и TikTok. Считаем не охваты, а заявки, цену заявки и продажи — и каждый месяц показываем это у вас в офисе.",
            "ticks": ["Более $700 000 рекламного бюджета под управлением", "Креативы снимает наша же команда: Reels за 48 часов", "Цену заявки контролируем каждый день", "Бонус специалиста зависит от того, продлеваете ли вы работу с нами"],
            "incl_h": "Что входит в услугу",
            "incl": [
                ["Бриф и точка А", "Разбираем бизнес, текущие продажи, аудиторию и цели, чтобы результат было с чем сравнить."],
                ["Стратегия и оффер", "Площадки, предложение, бюджет и план на месяц с ожидаемыми заявками и ценой заявки."],
                ["Креативы", "Видеографы и дизайнеры готовят ролики и баннеры под рекламу — не нужно искать подрядчика на съёмку."],
                ["Запуск и тесты", "Несколько креативов и аудиторий одновременно, чтобы было с чем сравнивать."],
                ["Оптимизация", "По итогам A/B-тестов переносим бюджет туда, где заявка дешевле и качественнее."],
                ["Отчёт с продажами", "Раз в месяц: расход, заявки, цена заявки и продажи. Что сработало, что нет и план дальше."],
            ],
            "body": """## Какую рекламу мы запускаем

Таргет показывает объявление людям, которых вы выбрали: по городу, возрасту, интересам или по тому, что они уже заходили к вам в профиль. Площадку и цель подбираем под то, как у вас покупают.

| Ваша задача | Что запускаем | Где подробнее |
|---|---|---|
| Нужны номера телефонов | Форма заявки в Instagram и Facebook | [Заявки для бизнеса]({offer:leads}) |
| Клиентам удобнее написать | Реклама на сообщения в Direct, в Telegram ведём по ссылке | [Продвижение в Instagram]({offer:instagram}) |
| Товар уже ищут | Объявления в поиске Google | [Реклама в Google]({offer:google}) |
| Нужны охват и узнаваемость | Короткие вертикальные ролики в Reels, в TikTok после проверки доступа | [Реклама в TikTok]({offer:tiktok}) |
| Покупатели долго решают | Реклама, которая собирает подписчиков в ваш канал | [Реклама в Telegram]({offer:telegram}) |

## Сколько стоит заявка: цифры наших кабинетов

Средняя цена заявки по рекламным кабинетам наших клиентов (лид-формы Meta). Это показатели рекламы, а не продаж, и внутри ниши разброс бывает большим.

| Ниша | Средняя цена заявки |
|---|---|
| Магазины электроники и инструментов | около $0,39 |
| Клиники и медицина | около $0,49 |
| Образование | около $1,59 |
| B2B и производство | около $1,89 |
| Недвижимость | около $2,02 |
| Мебель и интерьер | около $4,39 |

Полная таблица с пояснениями — в статье [стоимость лида по нишам]({a:lid-narxi-sohalar-boyicha}).

## Сколько стоит таргет

Сумма складывается из трёх строк: рекламный бюджет (идёт напрямую платформе), услуги команды и контент. Точную сумму считаем после брифа — она зависит от ниши, города и цели. Как устроен расчёт и где граница, когда вести рекламу самому выгоднее, — в статье [сколько стоит таргет в Узбекистане]({a:target-reklama-narxi-ozbekistonda}).

## Настроить один раз или вести постоянно

Настройки хватит, если у вас есть сотрудник, который дальше сам будет следить за цифрами, и запас роликов на замену. Без присмотра реклама обычно дорожает: одни и те же люди снова и снова видят один ролик. При ведении работа идёт по кругу:

1. Смотрим цену заявки по каждому объявлению и останавливаем слабые.
2. Спрашиваем у ваших продавцов, какие заявки были от настоящих покупателей.
3. Запускаем новые ролики на смену тем, что приелись.
4. Переносим бюджет туда, откуда приходят покупатели.

Сравнение двух вариантов есть в статье [настройка или ведение]({a:bir-martalik-sozlash-yoki-doimiy-yuritish}). Если вы ищете именно специалиста, посмотрите страницу [таргетолог в Ташкенте]({offer:targetolog}).

## Когда таргет не поможет

- На заявки некому отвечать. Человек оставил номер, ему не перезвонили, и он купил в другом месте.
- Цена и условия хуже, чем у конкурентов, и объяснить разницу нечем. Тогда начинаем со [стратегии и предложения]({offer:strategy}).
- Услуга нужна срочно: прорвало трубу, заглохла машина. Такого клиента проще найти через поиск Google, чем в ленте.

Что остаётся на вашей стороне: рекламный бюджет и быстрый ответ на заявки. Продажи считаем вместе с вами — без этого дешёвая заявка остаётся просто красивой цифрой.""",
            "faq": [
                ["Какой нужен рекламный бюджет?", "Зависит от ниши, города и цели. После брифа посчитаем сумму и ожидаемую цену заявки. Ориентир по нишам есть в таблице выше."],
                ["Когда придут первые заявки?", "Обычно в первые дни после запуска. Стабильная цена заявки появляется после тестов и оптимизации, как правило со 2–3-го месяца."],
                ["На каких площадках вы запускаете рекламу?", "Meta (Instagram, Facebook), Google Ads, TikTok Ads и Telegram. Какая площадка подходит вашему бизнесу, определяем на этапе стратегии."],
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
            "h1": "Toshkentda professional target reklama xizmati",
            "lead": "Instagram, Facebook, Google va TikTok’da reklamani sozlaymiz va yuritamiz. Qamrovni emas, arizalar, ariza narxi va sotuvlarni hisoblaymiz — har oy ofisingizda ko‘rsatamiz.",
            "ticks": ["$700 000 dan ortiq reklama byudjeti boshqaruvimizda bo‘lgan", "Kreativlarni o‘z jamoamiz suratga oladi: Reels 48 soatda", "Ariza narxini har kuni nazorat qilamiz", "Mutaxassis bonusi hamkorlikni davom ettirishingizga bog‘liq"],
            "incl_h": "Xizmatga nimalar kiradi",
            "incl": [
                ["Brif va A nuqta", "Biznes, hozirgi sotuvlar, auditoriya va maqsadlarni aniqlaymiz — natijani solishtirish uchun."],
                ["Strategiya va taklif", "Platformalar, taklif, byudjet va kutilayotgan arizalar hamda ariza narxi yozilgan oylik reja."],
                ["Kreativlar", "Videograf va dizaynerlarimiz reklama uchun rolik va bannerlar tayyorlaydi — alohida pudratchi izlash shart emas."],
                ["Ishga tushirish va testlar", "Bir vaqtda bir nechta kreativ va auditoriya — solishtirish uchun."],
                ["Optimallashtirish", "A/B testlar natijasiga qarab byudjetni ariza arzon va sifatli kelayotgan joyga o‘tkazamiz."],
                ["Sotuvlar bilan hisobot", "Oyiga bir marta: xarajat, arizalar, ariza narxi va sotuvlar. Nima ishladi, nima ishlamadi va keyingi reja."],
            ],
            "body": """## Qanday reklama yuritamiz

Target e’lonni siz tanlagan odamlarga ko‘rsatadi: shahri, yoshi, qiziqishi yoki profilingizga kirgani bo‘yicha. Platforma va maqsadni mijozlaringiz qanday xarid qilishiga qarab tanlaymiz.

| Vazifangiz | Nima ishga tushiramiz | Batafsil |
|---|---|---|
| Telefon raqamlari kerak | Instagram va Facebook’da ariza formasi | [Biznes uchun arizalar]({offer:leads}) |
| Mijozlarga yozish qulayroq | Direct’ga yozishga chorlaydigan reklama, Telegram’ga esa havola orqali olib boramiz | [Instagram reklama]({offer:instagram}) |
| Mahsulotingizni odamlar o‘zi qidiradi | Google qidiruvida e’lonlar | [Google reklama]({offer:google}) |
| Tanilish va qamrov kerak | Reels’da qisqa vertikal roliklar, TikTok’da esa reklama ochiqligini tekshirgandan keyin | [TikTok reklama]({offer:tiktok}) |
| Xaridorlar uzoq o‘ylaydi | Kanalingizga obunachi yig‘adigan reklama | [Telegram reklama]({offer:telegram}) |

## Ariza qancha turadi: kabinetlarimiz raqamlari

Mijozlarimiz reklama kabinetlari bo‘yicha o‘rtacha ariza narxi (Meta lid-formalari). Bu reklama ko‘rsatkichlari, sotuv emas; bitta soha ichida ham farq katta bo‘lishi mumkin.

| Soha | O‘rtacha ariza narxi |
|---|---|
| Elektronika va asbob do‘konlari | taxminan $0,39 |
| Klinikalar va tibbiyot | taxminan $0,49 |
| Ta’lim | taxminan $1,59 |
| B2B va ishlab chiqarish | taxminan $1,89 |
| Ko‘chmas mulk | taxminan $2,02 |
| Mebel va interyer | taxminan $4,39 |

To‘liq jadval va izohlar — [sohalar bo‘yicha lid narxi]({a:lid-narxi-sohalar-boyicha}) maqolasida.

## Target reklama narxi

Summa uch qatordan iborat: reklama byudjeti (to‘g‘ridan to‘g‘ri platformaga ketadi), jamoa xizmati va kontent. Aniq summani brifdan keyin hisoblaymiz — u soha, shahar va maqsadga bog‘liq. Hisob qanday tuzilishi [O‘zbekistonda target reklama narxi]({a:target-reklama-narxi-ozbekistonda}) maqolasida ko‘rsatilgan.

## Bir marta sozlashmi yoki doimiy yuritishmi

Raqamlarni keyin o‘zi kuzatadigan xodimingiz va almashtirishga tayyor roliklaringiz bo‘lsa, sozlashning o‘zi yetadi. Qarovsiz qolgan reklama odatda qimmatlashadi: bir xil odamlar bitta rolikni qayta-qayta ko‘radi. Doimiy yuritishda ish shu tartibda takrorlanadi:

1. Har bir e’lon bo‘yicha ariza narxini ko‘ramiz, kuchsizini to‘xtatamiz.
2. Sotuvchilaringizdan qaysi arizani haqiqiy xaridor qoldirganini so‘raymiz.
3. Jonga tekkan roliklar o‘rniga yangisini qo‘yamiz.
4. Byudjetni xaridor kelayotgan joyga o‘tkazamiz.

Ikki variantni [sozlash yoki yuritish]({a:bir-martalik-sozlash-yoki-doimiy-yuritish}) maqolasida solishtirganmiz. Aynan mutaxassis qidirayotgan bo‘lsangiz, [Toshkentda targetolog]({offer:targetolog}) sahifasini oching.

## Target qachon yordam bermaydi

- Arizaga javob beradigan xodim yo‘q. Odam raqamini qoldiradi, unga hech kim qo‘ng‘iroq qilmaydi va u boshqa joydan xarid qiladi.
- Narx va shartlaringiz raqobatchilarnikidan yomonroq, sababini tushuntirish ham qiyin. Unda ishni [strategiya va taklifdan]({offer:strategy}) boshlaymiz.
- Xizmat zudlik bilan kerak: quvur yorilgan, mashina yo‘lda qolgan. Bunday mijozni lentadan ko‘ra Google qidiruvida topish osonroq.

Sizning tomoningizda qoladigani: reklama byudjeti va arizalarga tez javob. Sotuvlarni siz bilan birga hisoblaymiz — busiz arzon ariza shunchaki chiroyli raqam bo‘lib qoladi.""",
            "faq": [
                ["Reklama uchun qancha byudjet kerak?", "Bu soha, shahar va maqsadga bog‘liq. Brifdan keyin summa va kutilayotgan ariza narxini hisoblab beramiz. Sohalar bo‘yicha mo‘ljal yuqoridagi jadvalda."],
                ["Birinchi arizalar qachon keladi?", "Odatda ishga tushgan dastlabki kunlarda. Barqaror ariza narxi test va optimallashtirishdan keyin, odatda 2–3-oydan ko‘rinadi."],
                ["Qaysi platformalarda reklama berasiz?", "Meta (Instagram, Facebook), Google Ads, TikTok Ads va Telegram. Biznesingizga qaysi biri mos kelishini strategiya bosqichida aniqlaymiz."],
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
            "h1": "Professional paid social advertising in Tashkent",
            "lead": "We set up and run ads on Instagram, Facebook, Google and TikTok. We count leads, cost per lead and sales rather than reach, and present the numbers in your office every month.",
            "ticks": ["More than $700,000 in ad budgets managed", "Creatives come from our own team: Reels in 48 hours", "Cost per lead is checked every day", "Our specialist's bonus depends on you renewing"],
            "incl_h": "What the service includes",
            "incl": [
                ["Brief and point A", "We map your business, current sales, audience and goals, so results have a baseline."],
                ["Strategy and offer", "Channels, offer, budget and a monthly plan with expected leads and cost per lead."],
                ["Creatives", "Our videographers and designers produce the ad videos and banners. No separate contractor needed."],
                ["Launch and tests", "Several creatives and audiences at once, so there is something to compare."],
                ["Optimisation", "A/B test results tell us where to move the budget for cheaper, better leads."],
                ["A report with sales", "Once a month: spend, leads, cost per lead and sales. What worked, what did not, and the next plan."],
            ],
            "body": """## Which ads we run

Paid social shows your ad to the people you choose: by city, age, interests, or because they have already visited your profile. We pick the platform and the goal to match the way your customers buy.

| Your goal | What we launch | More |
|---|---|---|
| You need phone numbers | An enquiry form on Instagram and Facebook | [Lead generation]({offer:leads}) |
| Customers prefer to write | Ads that open a chat in Instagram Direct; for Telegram we use a link | [Instagram marketing]({offer:instagram}) |
| People already search for it | Ads in Google search | [Google Ads]({offer:google}) |
| You need reach and recognition | Short vertical videos in Reels, and in TikTok once access is checked | [TikTok ads]({offer:tiktok}) |
| Buyers take a long time to decide | Ads that bring subscribers to your channel | [Telegram ads]({offer:telegram}) |

## What a lead costs: numbers from our ad accounts

Average cost per lead across our clients' ad accounts (Meta lead forms). These are ad metrics, not sales, and the spread inside one industry can be wide.

| Industry | Average cost per lead |
|---|---|
| Electronics and tools stores | about $0.39 |
| Clinics and healthcare | about $0.49 |
| Education | about $1.59 |
| B2B and manufacturing | about $1.89 |
| Real estate | about $2.02 |
| Furniture and interiors | about $4.39 |

The full table with notes is in [cost per lead by industry]({a:lid-narxi-sohalar-boyicha}).

## What paid ads cost

The total has three lines: the ad budget (paid straight to the platform), the team's fee and content. We calculate the exact amount after the brief, because it depends on your industry, city and goal. The logic is explained in [how much paid ads cost in Uzbekistan]({a:target-reklama-narxi-ozbekistonda}).

## One-off setup or ongoing management

A setup is enough if someone on your staff will watch the numbers afterwards and you have spare videos to swap in. Ads left alone usually get more expensive, because the same people keep seeing the same video. With ongoing management the work goes in a loop:

1. We check the cost per lead for each ad and stop the weak ones.
2. We ask your sales people which leads came from real buyers.
3. We launch new videos in place of the worn-out ones.
4. We move the budget to where the buyers come from.

The two options are compared in [setup or management]({a:bir-martalik-sozlash-yoki-doimiy-yuritish}). If you are looking for one specialist, see [paid social specialist in Tashkent]({offer:targetolog}).

## When paid social will not help

- Nobody answers the leads. A person leaves a number, nobody calls back, and they buy elsewhere.
- Your price and terms are worse than your competitors' and you cannot explain the difference. Then we start with [strategy and the offer]({offer:strategy}).
- The service is needed urgently: a burst pipe, a car that will not start. Such a customer is easier to reach through Google search than in the feed.

Two things stay on your side: the ad budget and fast replies to leads. We count sales together with you, because without that a cheap lead is only a nice number.""",
            "faq": [
                ["How much ad budget do I need?", "It depends on your industry, city and goal. After the brief we calculate the amount and the expected cost per lead. The table above gives a benchmark by industry."],
                ["When will the first leads come in?", "Usually in the first days after launch. A stable cost per lead comes after testing and optimisation, typically from month two or three."],
                ["Which platforms do you run ads on?", "Meta (Instagram, Facebook), Google Ads, TikTok Ads and Telegram. We choose the right mix during strategy."],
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
            "title": "SMM в Ташкенте: профессиональное ведение соцсетей — Level Marketing",
            "desc": "Профессиональные услуги SMM в Ташкенте: ведение Instagram, Telegram и YouTube. Контент-план, съёмка Reels, дизайн, Stories и отчёт каждый месяц.",
            "name": "SMM",
            "card": "Ведение Instagram, Telegram и YouTube: контент-план, Reels, дизайн и Stories.",
            "kicker": "SMM · Ташкент",
            "h1": "Профессиональное ведение SMM в Ташкенте: соцсети на нас, отчёт в обращениях, а не в лайках",
            "lead": "Берём на себя Instagram, Telegram и YouTube: план, сценарии, съёмку, дизайн и публикации. Каждый пост отвечает на вопрос покупателя, а в конце месяца вы видите, сколько людей написали.",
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
            "body": """## Что даёт SMM-продвижение

Мало кто пишет после первого поста. Человек подписывается, присматривается, читает отзывы и пишет, когда товар понадобится. Задача SMM — чтобы к этому дню на странице было всё для решения: живые люди, отзывы, открытая цена и ответы на главные вопросы. Примеры из наших опубликованных кейсов:

| Проект | Что делали | Результат |
|---|---|---|
| [AutoRobot]({a:keys-autorobot}), детейлинг | План, где чередуются процесс, результат и истории клиентов; видео «до / после» | 11 000 подписчиков с нуля без таргета |
| [iTOPS]({a:keys-itops}), гаджеты Apple | Живые видео с человеком в кадре | 6 млн и 4 млн органических просмотров у лучших Reels |
| [Онлайн-курсы]({a:keys-onlayn-kurslar}) | Аудитория в Telegram до старта продаж | 35 000 и 25 000 подписчиков с нуля |

Это лучшие результаты, а не обещание: цифра зависит от ниши, продукта и регулярности.

## Первый месяц по неделям

1. **Неделя 1, знакомство.** Записываем точку А: сколько людей пишет сейчас, что есть на странице, какие вопросы повторяются. От вас бриф на 1–2 часа, продажи за последние месяцы и доступ к странице.
2. **Неделя 2, план.** Приносим площадки, рубрики, темы Reels и Stories и цифры, к которым идём. Вы читаете, спорите и утверждаете. У каждого ролика одна роль: привести новых людей, снять сомнение или продать. Если в плане только продающие посты, новые люди не приходят. Если только развлекательные, они приходят и не покупают.
3. **Неделя 3, съёмка.** Приезжаем к вам со сценариями, монтируем и начинаем публиковать. От вас время, место, продукт и быстрые ответы на сообщения.
4. **Неделя 4, разбор.** Смотрим, какие ролики досмотрели и после каких написали. Слабые рубрики убираем, показываем первый отчёт и план на второй месяц. Вы говорите, кто из написавших купил.

Дальше круг повторяется. Для роста без рекламы ориентир — около 12 Reels в месяц, точное число записываем в план.

Без рекламы рост идёт рывками: один ролик выстрелит, несколько следующих пройдут тихо. Поэтому сравниваем месяц с месяцем, а не пост с постом. Чего ждать через месяц, три и шесть, написали в статье [когда SMM даёт результат]({a:smm-natijasi-qachon-korinadi}).

## Что остаётся за вами

- Человек, который покажет товар и расскажет о нём в кадре.
- Место, продукт и время на съёмку.
- Цены и условия: сообщайте об изменениях до того, как вышел пост.
- Согласование плана и роликов, примерно 30–60 минут в неделю.
- Ответы на сообщения и честный список: кто спросил, а кто купил.

Сценарии, монтаж, дизайн, подписи и публикации берём на себя.

## Как отличить профессиональный SMM от постов ради постов

| Посты ради постов | Профессиональное ведение |
|---|---|
| Поздравление с праздником и картинка из интернета | Ваш товар, ваши люди, ваши отзывы |
| Тему придумали утром | План согласован заранее, у каждой темы своя задача: охват, доверие или продажа |
| «Цена в Direct» | Цена открыта или хотя бы написано «от», есть раздел с ценами |
| Пост заканчивается ничем | Понятно, что делать: написать, позвонить, приехать |
| В отчёте лайки | В отчёте сообщения, заявки и сколько из них купили |

Откройте свою страницу и сравните. Если узнали левую колонку в трёх строках из пяти, менять нужно подход, одного нового дизайна не хватит. Проверить ленту подробнее поможет [чек-лист аудита]({a:smm-audit-chek-listi}).

## Когда одного SMM мало

Органика редко даёт заявки сама по себе. Обычно сильные ролики из ленты мы усиливаем через [таргетированную рекламу]({svc:target}). Без неё не обойтись, если:

- продажи нужны на этой неделе, а страница только начинается;
- товар простой и недорогой, его покупают с одного объявления;
- вас мало кто знает, и показывать ролики пока некому.

А ещё SMM не поможет, если на сообщения в Direct отвечают через день: сначала найдите того, кто будет отвечать. Другие причины разобрали в статье [почему SMM не продаёт]({a:smm-sotmaydi}). Если у вас одна площадка и задача получать с неё обращения, посмотрите страницу [продвижение в Instagram]({offer:instagram}).

## Сколько стоит ведение Instagram и других соцсетей

Стоимость зависит от числа площадок, объёма съёмки и количества публикаций. Считаем после брифа. Из чего складывается цена на рынке — в статье [сколько стоит SMM]({a:smm-xizmati-narxi}).""",
            "faq": [
                ["Какие соцсети вы ведёте?", "Instagram, Telegram и YouTube. Набор площадок определяем на этапе стратегии: если покупатели сидят в одной, распыляться на три незачем."],
                ["Съёмка проходит у нас?", "Да. Съёмочный день проходит у вас: нужны время, место и продукт. Сценарии готовим заранее."],
                ["Сколько Reels будет в месяц?", "Зависит от цели и бюджета. Практический ориентир для органики — около 12 Reels в месяц; точное число фиксируем в плане."],
                ["Можно заказать только SMM без рекламы?", "Можно. Но для заявок контент обычно усиливают таргетом, это обсудим на брифе."],
                ["Кто отвечает на комментарии и сообщения?", "На вопросы о цене и наличии быстрее всего отвечает ваш продавец. Кто и за какое время отвечает, решаем на брифе и записываем в план."],
                ["Как вы отчитываетесь?", "Каждый месяц специалист приезжает к вам и показывает результаты и план на следующий месяц."],
            ],
        },
        "uz": {
            "path": "/xizmatlar/smm/",
            "title": "Toshkentda SMM xizmati: professional yuritish — Level Marketing",
            "desc": "Toshkentda professional SMM xizmati: Instagram, Telegram va YouTube’ni yuritamiz. Kontent-reja, Reels suratga olish, dizayn, Stories va har oy hisobot.",
            "name": "SMM",
            "card": "Instagram, Telegram va YouTube’ni yuritish: kontent-reja, Reels, dizayn va Stories.",
            "kicker": "SMM · Toshkent",
            "h1": "Toshkentda professional SMM xizmati: sahifalarni biz yuritamiz, hisobotda layk emas, murojaatlar",
            "lead": "Instagram, Telegram va YouTube’ni o‘z zimmamizga olamiz: reja, ssenariy, suratga olish, dizayn va joylash. Har bir post xaridorning savoliga javob beradi, oy oxirida esa nechta odam yozganini ko‘rasiz.",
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

Birinchi postdan keyin kamdan-kam odam yozadi. Odam obuna bo‘ladi, kuzatadi, sharhlarni o‘qiydi va mahsulot kerak bo‘lganda yozadi. SMM’ning vazifasi shu kungacha sahifada qaror uchun kerakli hamma narsani tayyorlab qo‘yish: jonli odamlar, sharhlar, ochiq narx va asosiy savollarga javob. E’lon qilingan keyslarimizdan misollar:

| Loyiha | Nima qildik | Natija |
|---|---|---|
| [AutoRobot]({a:keys-autorobot}), deteyling | Jarayon, natija va mijoz hikoyalari almashib turadigan reja; «oldin / keyin» videolar | Noldan 11 000 obunachi, targetsiz |
| [iTOPS]({a:keys-itops}), Apple gadjetlari | Kadrda odam bor jonli videolar | Eng yaxshi Reels’larda 6 mln va 4 mln organik ko‘rish |
| [Onlayn kurslar]({a:keys-onlayn-kurslar}) | Sotuvdan oldin Telegram’da auditoriya | Noldan 35 000 va 25 000 obunachi |

Bular eng yaxshi natijalar, va’da emas: raqam soha, mahsulot va muntazamlikka bog‘liq.

## Birinchi oy haftama-hafta

1. **1-hafta, tanishuv.** A nuqtani yozib olamiz: hozir nechta odam yozadi, sahifada nima bor, qaysi savollar takrorlanadi. Sizdan 1–2 soatlik brif, oxirgi oylardagi savdo raqamlari va sahifaga ruxsat kerak.
2. **2-hafta, reja.** Platformalar, rubrikalar, Reels va Stories mavzulari hamda ko‘zlagan raqamlarimizni olib kelamiz. Siz o‘qiysiz, bahslashasiz va tasdiqlaysiz. Har bir rolikning bitta vazifasi bor: yangi odam olib kelish, shubhani yo‘qotish yoki sotish. Rejada faqat sotuv postlari bo‘lsa, yangi odam kelmaydi. Faqat ko‘ngilochar bo‘lsa, keladi-yu, sotib olmaydi.
3. **3-hafta, suratga olish.** Ssenariylar bilan sizga boramiz, montaj qilamiz va joylashni boshlaymiz. Sizdan vaqt, joy, mahsulot va xabarlarga tez javob.
4. **4-hafta, tahlil.** Qaysi rolik oxirigacha ko‘rilgani va qaysidan keyin yozishganiga qaraymiz. Kuchsiz rubrikalarni olib tashlaymiz, birinchi hisobot va ikkinchi oy rejasini ko‘rsatamiz. Siz yozganlardan kim sotib olganini aytasiz.

Keyin shu aylana takrorlanadi. Reklamasiz o‘sish uchun mo‘ljal — oyiga taxminan 12 ta Reels, aniq sonini rejaga yozamiz.

Reklamasiz o‘sish bir tekis bo‘lmaydi: bitta rolik ko‘p ko‘riladi, keyingi bir nechtasi jimgina o‘tib ketadi. Shuning uchun postni post bilan emas, oyni oy bilan solishtiramiz. Bir, uch va olti oydan keyin nimani kutish mumkinligi [SMM natijasi qachon ko‘rinadi]({a:smm-natijasi-qachon-korinadi}) maqolasida yozilgan.

## Sizning zimmangizda nima qoladi

- Mahsulotni kadrda ko‘rsatib, u haqida gapirib beradigan odam.
- Suratga olish uchun joy, mahsulot va vaqt.
- Narx va shartlar: o‘zgarsa, post chiqishidan oldin ayting.
- Reja va roliklarni tasdiqlash, haftasiga taxminan 30–60 daqiqa.
- Xabarlarga javob va ochiq ro‘yxat: kim so‘radi, kim sotib oldi.

Ssenariy, montaj, dizayn, post matni va joylashni o‘zimizga olamiz.

## Professional SMM shunchaki post tashlashdan nimasi bilan farq qiladi

| Shunchaki post | Professional yuritish |
|---|---|
| Bayram tabrigi va internetdan olingan rasm | O‘z mahsulotingiz, odamlaringiz, mijozlaringiz fikri |
| Mavzu ertalab o‘ylab topilgan | Reja oldindan kelishilgan, har bir mavzuning vazifasi bor: qamrov, ishonch yoki savdo |
| «Narxi Direct’da» | Narx ochiq yoki hech bo‘lmasa «...dan» deb yozilgan, narxlar bo‘limi bor |
| Post hech narsa bilan tugamaydi | Nima qilish aniq: yozish, qo‘ng‘iroq qilish, kelish |
| Hisobotda layklar | Hisobotda xabarlar, arizalar va ulardan qanchasi sotib olgani |

Sahifangizni ochib solishtiring. Besh qatordan uchtasida chap ustunni tanisangiz, yondashuvni o‘zgartirish kerak, yangi dizaynning o‘zi yetmaydi. Lentani batafsil tekshirishga [SMM audit chek-listi]({a:smm-audit-chek-listi}) yordam beradi.

## SMM’ning o‘zi qachon kamlik qiladi

Organik kontent o‘zi kamdan-kam ariza beradi. Odatda lentadagi kuchli roliklarni [target reklama]({svc:target}) bilan kuchaytiramiz. Quyidagi holatlarda usiz bo‘lmaydi:

- savdo shu hafta kerak, sahifa esa endi boshlanyapti;
- tovar oddiy va arzon, uni bitta e’londan keyin olishaveradi;
- sizni hali kam odam biladi, rolikni ko‘rsatadigan auditoriya yo‘q.

Direct’dagi xabarga bir kundan keyin javob berilsa ham SMM yordam bermaydi: avval javob beradigan odamni toping. Boshqa sabablarni [SMM nega sotmaydi]({a:smm-sotmaydi}) maqolasida yozganmiz. Sizda bitta platforma bo‘lsa va undan murojaat olmoqchi bo‘lsangiz, [Instagram reklama]({offer:instagram}) sahifasiga qarang.

## Instagram va boshqa tarmoqlarni yuritish narxi

Narx platformalar soni, suratga olish hajmi va nashrlar soniga bog‘liq. Aniq summani brifdan keyin hisoblab beramiz. Bozorda narx nimalardan tashkil topishi [SMM xizmati narxi]({a:smm-xizmati-narxi}) maqolasida.""",
            "faq": [
                ["Qaysi ijtimoiy tarmoqlarni yuritasiz?", "Instagram, Telegram va YouTube. Platformalarni strategiya bosqichida tanlaymiz: xaridorlaringiz bittasida bo‘lsa, uchtasiga bo‘linib ketishning keragi yo‘q."],
                ["Suratga olish bizning joyimizda bo‘ladimi?", "Ha. Suratga olish kuni sizda o‘tadi: vaqt, joy va mahsulot kerak. Ssenariylar oldindan tayyorlanadi."],
                ["Oyiga nechta Reels bo‘ladi?", "Maqsad va byudjetga bog‘liq. Organik uchun amaliy mo‘ljal — oyiga taxminan 12 ta Reels; aniq son rejada yoziladi."],
                ["Faqat SMM, reklamasiz buyurtma qilsa bo‘ladimi?", "Bo‘ladi. Lekin arizalar uchun kontent odatda target bilan kuchaytiriladi, buni brifda muhokama qilamiz."],
                ["Izoh va xabarlarga kim javob beradi?", "Narx va mahsulot bor-yo‘qligi haqidagi savolga eng tez javobni sotuvchingiz beradi. Kim va qancha vaqtda javob berishini brifda hal qilib, rejaga yozamiz."],
                ["Hisobot qanday beriladi?", "Har oy mutaxassisimiz ofisingizga kelib natijalar va keyingi oy rejasini ko‘rsatadi."],
            ],
        },
        "en": {
            "path": "/services/smm/",
            "title": "Professional SMM services in Tashkent — Level Marketing",
            "desc": "Professional SMM in Tashkent, Uzbekistan: Instagram, Telegram and YouTube management. Content plan, Reels production, design, Stories and a monthly report.",
            "name": "SMM",
            "card": "Instagram, Telegram and YouTube management: content plan, Reels, design and Stories.",
            "kicker": "SMM · Tashkent",
            "h1": "Professional SMM services in Tashkent: we run your pages and report enquiries, not likes",
            "lead": "We take over your Instagram, Telegram and YouTube: planning, scripts, filming, design and publishing. Every post answers a buyer’s question, and at the end of the month you see how many people wrote to you.",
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

Few people write after the first post. They follow you, watch for a while, read the reviews and write when they need the product. The job of SMM is to have everything ready on the page by that day: real people, reviews, an open price and answers to the main questions. Examples from our published case studies:

| Project | What we did | Result |
|---|---|---|
| [AutoRobot]({a:keys-autorobot}), detailing | A plan that alternates process, results and customer stories, plus before/after videos | 11,000 followers from zero, no paid ads |
| [iTOPS]({a:keys-itops}), Apple gadgets | Lively videos with a person on camera | 6M and 4M organic views on the best Reels |
| [Online courses]({a:keys-onlayn-kurslar}) | A Telegram audience built before sales | 35,000 and 25,000 subscribers from zero |

These are best results, not a promise: the number depends on the industry, the product and consistency.

## The first month, week by week

1. **Week 1, getting to know you.** We write down the starting point: how many people message you now, what is on the page, which questions keep coming up. From you: a brief of 1–2 hours, sales for the last few months and access to the page.
2. **Week 2, the plan.** We bring the platforms, content themes, topics for Reels and Stories and the numbers we are aiming for. You read, argue and approve. Every video has one job: bring in new people, remove a doubt or sell. If the plan is all selling posts, new people do not come. If it is all entertainment, they come and do not buy.
3. **Week 3, filming.** We come to you with scripts, edit and start publishing. From you: time, a place, the product and quick replies to messages.
4. **Week 4, review.** We look at which videos were watched to the end and which ones made people write. Weak themes go, and you get the first report and a plan for month two. You tell us which of those people bought.

Then the cycle repeats. For growth without ads the benchmark is about 12 Reels a month, and the exact number goes into the plan.

Without ads growth comes in jumps: one video takes off and the next few pass quietly. So we compare month with month, not post with post. What to expect after one, three and six months is covered in [how long SMM takes to show results]({a:smm-natijasi-qachon-korinadi}).

## What stays with you

- A person who will show the product and talk about it on camera.
- A place, the product and time for filming.
- Prices and terms: tell us about changes before a post goes out.
- Approving the plan and videos, roughly 30–60 minutes a week.
- Replies to messages and an honest list of who asked and who bought.

Scripts, editing, design, captions and publishing are on us.

## How to tell professional SMM from posting for the sake of posting

| Posting for the sake of posting | Professional management |
|---|---|
| A holiday greeting and a picture from the internet | Your product, your people, your reviews |
| The topic was invented this morning | The plan is agreed in advance and every topic has a job: reach, trust or a sale |
| “Message us for the price” | The price is open, or at least a “from”, and there is a prices section |
| The post leads nowhere | It is clear what to do: write, call or visit |
| The report shows likes | The report shows messages, enquiries and how many of them bought |

Open your own page and compare. If you recognise the left column in three rows out of five, the approach has to change, and a new design alone will not be enough. Our [audit checklist]({a:smm-audit-chek-listi}) will help you check the feed in detail.

## When SMM alone is not enough

Organic content rarely brings enquiries by itself. We usually amplify the strongest videos with [paid social ads]({svc:target}). You will need them if:

- you need sales this week and the page is only starting;
- the product is simple and cheap, and people buy it from a single ad;
- few people know you yet, so there is nobody to show the videos to.

SMM will not help either if messages in Direct are answered a day later: first find the person who will reply. Other reasons are covered in [why SMM does not sell]({a:smm-sotmaydi}). If you have one platform and want enquiries from it, see [Instagram marketing]({offer:instagram}).

## What it costs to run Instagram and other networks

The price depends on the number of platforms, the amount of filming and how much is published. We calculate it after the brief. What makes up the price on the market is explained in [SMM pricing]({a:smm-xizmati-narxi}).""",
            "faq": [
                ["Which platforms do you manage?", "Instagram, Telegram and YouTube. We choose the mix during strategy: if your buyers are on one of them, there is no need to spread over three."],
                ["Does filming happen at our place?", "Yes. The filming day takes place at your location: we need time, space and the product. Scripts are prepared in advance."],
                ["How many Reels per month will there be?", "It depends on the goal and budget. A practical benchmark for organic growth is about 12 Reels a month; the exact number is fixed in the plan."],
                ["Can I order SMM without ads?", "Yes. For enquiries, though, content is usually amplified with paid ads. We discuss that at the brief."],
                ["Who answers comments and messages?", "Your salesperson is the quickest to answer questions about price and availability. Who replies and how fast is decided at the brief and written into the plan."],
                ["How do you report?", "Every month our specialist visits your office and presents the results and next month’s plan."],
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
