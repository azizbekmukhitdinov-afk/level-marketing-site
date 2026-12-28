"""What the client receives: the free audit, the first month by weeks, a sample of the monthly report, where to start.

Every fact comes from our own articles; "key" values are post keys (front matter `key`) that exist in uz, ru and en.
The numbers in REPORT are invented for the example and labelled so: spend / enquiries = cost per enquiry in every column.
"""

# Form page (/ariza/, /ru/zayavka/, /en/request/). Source: bepul-marketing-auditi, keys-teh.
AUDIT = {
    "uz": {
        "look_h": "Nimalarni ko‘rib chiqamiz",
        "look": [
            ["Reklama", "Ko‘p uchraydigan holat: byudjetning katta qismi bir-ikkita kuchsiz kreativga ketadi."],
            ["Profil va kontent", "Ko‘p uchraydigan holat: odam reklamadan sahifaga kiradi, lekin mahsulot qancha turishini bila olmaydi."],
            ["Arizalar bilan ishlash", "Ko‘p uchraydigan holat: arizaga bir necha soatdan keyin javob beriladi, mijoz esa bu orada sovib qoladi."],
        ],
        "get_h": "Natijada nima olasiz",
        "get": [
            "Tahlil asosida bir oylik reja",
            "Hech qanday majburiyat yo‘q: shartnoma tuzish-tuzmaslikni o‘zingiz hal qilasiz",
            "Rejani bizsiz, o‘z kuchingiz bilan ham bajarishingiz mumkin",
        ],
        "after_h": "Ariza qoldirganingizdan keyin nima bo‘ladi",
        "after": [
            ["Bog‘lanamiz", "Marketolog ish vaqtida 30 daqiqa ichida siz bilan bog‘lanadi."],
            ["Ko‘rib chiqamiz", "Reklamangiz, Instagram sahifangiz va arizadan sotuvgacha bo‘lgan yo‘lni o‘rganamiz."],
            ["Reja taklif qilamiz", "Bir oylik rejani ko‘rsatamiz. Qarorni o‘zingiz qabul qilasiz."],
        ],
        "prep_h": "Nimalarni tayyorlab qo‘yish kerak",
        "prep": [
            "Oxirgi uch oylik sotuv va o‘rtacha chek: 5 daqiqa",
            "Reklama kabinetining oxirgi oy bo‘yicha skrinshotlari: 10 daqiqa",
            "Mijozlar bilan 5–10 ta yozishma, shaxsiy ma’lumotlarsiz: 10 daqiqa",
            "Asosiy savolingiz, bitta gap bilan: 5 daqiqa",
        ],
        "prep_note": "Tayyorgarlikka taxminan 30 daqiqa ketadi. «Faqat ko‘rish» huquqi yetarli, parol kerak emas.",
        "ex_h": "Audit nimani ko‘rsatadi: misol",
        "ex_p": "TEH keysida reklama forma orqali 13 734 ta ariza va Direct’da 4 927 ta yozishma olib kelgan. Faqat formalar hisoblansa, murojaatlarning chorak qismidan ko‘prog‘i ko‘rinmay qoladi. Videolar ham har xil ishlagan: aniq taklif aytilgan videodan bitta murojaat $0,27 ga, oddiy obzor videodan esa $3,03 ga tushgan.",
        "ex_note": "E’lon qilingan TEH keysi asosidagi misol",
        "ex_link": "TEH keysini o‘qish",
        "ex_key": "keys-teh",
    },
    "ru": {
        "look_h": "Что посмотрим",
        "look": [
            ["Реклама", "Частая находка: большая часть бюджета уходит на один-два слабых креатива."],
            ["Профиль и контент", "Частая находка: человек пришёл из рекламы и не понимает, сколько стоит товар."],
            ["Обработка заявок", "Частая находка: на заявку отвечают через несколько часов, и клиент остывает."],
        ],
        "get_h": "Что вы получите",
        "get": [
            "План на месяц по итогам разбора",
            "Никаких обязательств: заключать договор или нет, решаете вы",
            "План можно выполнить самостоятельно, без нас",
        ],
        "after_h": "Что будет после заявки",
        "after": [
            ["Свяжемся с вами", "Маркетолог ответит на заявку в течение 30 минут в рабочее время."],
            ["Разберём маркетинг", "Посмотрим рекламу, Instagram и путь клиента от заявки до покупки."],
            ["Предложим план", "Покажем план на месяц. Решение за вами."],
        ],
        "prep_h": "Что подготовить",
        "prep": [
            "Продажи за три месяца и средний чек: 5 минут",
            "Скриншоты рекламного кабинета за последний месяц: 10 минут",
            "5–10 переписок с клиентами без личных данных: 10 минут",
            "Ваш главный вопрос одной фразой: 5 минут",
        ],
        "prep_note": "Подготовка займёт около 30 минут. Доступа «только просмотр» достаточно, пароли не нужны.",
        "ex_h": "Что показывает аудит: пример",
        "ex_p": "В кейсе TEH реклама принесла 13 734 заявки через форму и 4 927 переписок в Direct. Если считать только формы, больше четверти обращений не видно. Ролики тоже сработали по-разному: обращение с видео, где есть конкретное предложение, стоило $0,27, а с обычного обзора — $3,03.",
        "ex_note": "Пример по опубликованному кейсу TEH",
        "ex_link": "Читать кейс TEH",
        "ex_key": "keys-teh",
    },
    "en": {
        "look_h": "What we look at",
        "look": [
            ["Advertising", "A common finding: most of the budget goes on one or two weak creatives."],
            ["Profile and content", "A common finding: people arrive from an ad and cannot tell what the product costs."],
            ["Handling of enquiries", "A common finding: the reply comes several hours later, and the customer has gone cold."],
        ],
        "get_h": "What you get",
        "get": [
            "A plan for the month based on the review",
            "No obligation: whether to sign a contract is up to you",
            "You can carry out the plan yourself, without us",
        ],
        "after_h": "What happens after you send the form",
        "after": [
            ["We contact you", "A marketer gets in touch within 30 minutes during working hours."],
            ["We review your marketing", "We look at your ads, Instagram and the path from enquiry to sale."],
            ["We suggest a plan", "You see a plan for the month. The decision is yours."],
        ],
        "prep_h": "What to prepare",
        "prep": [
            "Sales for the last three months and the average order value: 5 minutes",
            "Screenshots of the ad account for the last month: 10 minutes",
            "5–10 customer chats without personal details: 10 minutes",
            "Your main question in one sentence: 5 minutes",
        ],
        "prep_note": "Preparation takes about 30 minutes. View-only access is enough, no passwords needed.",
        "ex_h": "What an audit shows: an example",
        "ex_p": "In the TEH case, ads brought 13,734 form submissions and 4,927 conversations in Direct. Count only the forms and you miss more than a quarter of the enquiries. The videos also performed differently: an enquiry from a video with a specific offer cost $0.27, while one from a plain review video cost $3.03.",
        "ex_note": "Example based on the published TEH case",
        "ex_link": "Read the TEH case",
        "ex_key": "keys-teh",
    },
}

# Service pages target, smm, video. Source: agentlik-bilan-birinchi-30-kun, agentlik-bilan-ishlash-qancha-vaqt-oladi.
# The usual course of work, not a promise. Cells up to 90 characters.
MONTH = {
    "uz": {
        "h": "Birinchi oy haftama-hafta",
        "p": "To‘liq siklni buyurtma qilsangiz, ish odatda shunday boradi. Bitta xizmatni alohida buyurtma qilish ham mumkin.",
        "th": ["Hafta", "Biz nima qilamiz", "Sizdan nima kerak", "Qo‘lingizda nima bo‘ladi"],
        "rows": [
            ["1. Brif va A nuqta", "Biznesingiz, hozirgi ariza va sotuvlar, reklama va profilni o‘rganamiz", "Brifga 1–2 soat, 3–6 oylik sotuv raqamlari, kabinet va sahifaga kirish huquqi", "A nuqta: ish boshlanishidan oldingi raqamlaringiz"],
            ["2. Strategiya va reja", "Platforma, taklif va byudjetni belgilaymiz, video mavzulari va oylik rejani tuzamiz", "Strategiyani o‘qib chiqish, savol berish va tasdiqlash", "Strategiya va oylik reja: arizalar, ariza narxi, xarajat"],
            ["3. Suratga olish va reklama", "Sizning joyingizda suratga olamiz, montaj qilamiz va reklamani ishga tushiramiz", "Suratga olish uchun vaqt, joy va mahsulot, arizalarga tez javob", "Tayyor videolar va ishlayotgan reklama"],
            ["4. Optimizatsiya va hisobot", "Byudjetni yaxshi ishlayotgan reklamaga o‘tkazamiz, kuchsizini to‘xtatamiz", "Qaysi arizalar xaridga aylanganini aytish", "Birinchi hisobot: xarajat, arizalar, ariza narxi va keyingi oy rejasi"],
        ],
        "note": "Birinchi arizalar odatda reklama ishga tushgan dastlabki kunlarda keladi. Ariza narxi esa odatda 2–3-oydan barqarorlashadi.",
        "link": "Agentlik bilan birinchi 30 kun: batafsil",
        "key": "agentlik-bilan-birinchi-30-kun",
    },
    "ru": {
        "h": "Первый месяц по неделям",
        "p": "Так обычно идёт работа, когда вы заказываете полный цикл. Можно заказать и одну услугу.",
        "th": ["Неделя", "Что делаем мы", "Что нужно от вас", "Что у вас на руках"],
        "rows": [
            ["1. Бриф и точка А", "Разбираем бизнес, текущие заявки и продажи, смотрим рекламу и профиль", "1–2 часа на бриф, продажи за 3–6 месяцев, доступ к кабинету и странице", "Точка А: ваши цифры до начала работы"],
            ["2. Стратегия и план", "Выбираем площадки, предложение и бюджет, готовим темы роликов и план на месяц", "Прочитать стратегию, задать вопросы и утвердить", "Стратегия и план на месяц: заявки, цена заявки, расход"],
            ["3. Съёмка и запуск", "Снимаем у вас, монтируем и запускаем рекламу", "Время, место и продукт для съёмки, быстрый ответ на заявки", "Готовые ролики и запущенная реклама"],
            ["4. Оптимизация и отчёт", "Переносим бюджет на то, что работает, слабое останавливаем", "Сказать, какие заявки стали покупками", "Первый отчёт: расход, заявки, цена заявки и план на следующий месяц"],
        ],
        "note": "Первые заявки обычно приходят в первые дни после запуска. Цена заявки обычно становится стабильной со 2–3-го месяца.",
        "link": "Подробно о первых 30 днях с агентством",
        "key": "agentlik-bilan-birinchi-30-kun",
    },
    "en": {
        "h": "The first month, week by week",
        "p": "This is how the work usually goes when you order the full cycle. You can also order a single service.",
        "th": ["Week", "What we do", "What we need from you", "What you have at the end"],
        "rows": [
            ["1. Brief and point A", "Study your business, current enquiries and sales, review the ads and the profile", "1–2 hours for the brief, sales for 3–6 months, access to the ad account and page", "Point A: your numbers before the work starts"],
            ["2. Strategy and plan", "Choose platforms, the offer and the budget, prepare video topics and a monthly plan", "Read the strategy, ask questions and approve it", "A strategy and a monthly plan: enquiries, cost per enquiry, spend"],
            ["3. Filming and launch", "Film at your place, edit the videos and launch the ads", "Time, a place and the product for filming, quick replies to enquiries", "Finished videos and running ads"],
            ["4. Optimisation and report", "Move the budget to what works and stop what does not", "Tell us which enquiries became purchases", "The first report: spend, enquiries, cost per enquiry, next month’s plan"],
        ],
        "note": "The first enquiries usually come in the first days after launch. The cost per enquiry usually becomes stable from month two or three.",
        "link": "More about the first 30 days with an agency",
        "key": "agentlik-bilan-birinchi-30-kun",
    },
}

# Target and SMM pages, home page. Source: reklama-hisoboti, smm-hisobot-namunasi.
# Columns: metric, plan, fact, last month. 600/240 = 2.50, 588/245 = 2.40, 560/200 = 2.80.
# The lines in "next" quote these numbers: change them together.
REPORT = {
    "uz": {
        "h": "Hisobotda nima bo‘ladi",
        "p": "Har oy mutaxassisimiz ofisingizga kelib, natijalarni va keyingi oy rejasini ko‘rsatadi.",
        "label": "Namuna, raqamlar shartli",
        "th": ["Ko‘rsatkich", "Reja", "Fakt", "O‘tgan oy"],
        "rows": [
            ["Reklama xarajati", "$600", "$588", "$560"],
            ["Qamrov", "110 000", "118 000", "104 000"],
            ["Arizalar", "240", "245", "200"],
            ["Ariza narxi", "$2,50", "$2,40", "$2,80"],
            ["Sifatli arizalar", "150", "135", "108"],
            ["Sotuvlar (siz bergan ma’lumot)", "24", "22", "17"],
        ],
        "next_h": "Keyingi oyda nimani o‘zgartiramiz",
        "next": [
            "Ariza rejadagidan arzon tushdi: byudjetni sifatli arizalar ko‘proq kelgan videolarga o‘tkazamiz.",
            "Sifatli arizalar 150 ta o‘rniga 135 ta: formaga aniqlashtiruvchi savol qo‘shamiz va auditoriyani tekshiramiz.",
            "Sotuvlar 24 ta o‘rniga 22 ta: rad etish sabablarini sotuv bo‘limingiz bilan birga ko‘rib chiqamiz.",
        ],
        "link": "Reklama hisobotida nima bo‘lishi kerak",
        "key": "reklama-hisoboti",
    },
    "ru": {
        "h": "Что будет в отчёте",
        "p": "Раз в месяц наш специалист приезжает к вам в офис, показывает результаты и план на следующий месяц.",
        "label": "Пример, цифры условные",
        "th": ["Показатель", "План", "Факт", "Прошлый месяц"],
        "rows": [
            ["Расход на рекламу", "$600", "$588", "$560"],
            ["Охват", "110 000", "118 000", "104 000"],
            ["Заявки", "240", "245", "200"],
            ["Цена заявки", "$2,50", "$2,40", "$2,80"],
            ["Качественные заявки", "150", "135", "108"],
            ["Продажи (по вашим данным)", "24", "22", "17"],
        ],
        "next_h": "Что меняем в следующем месяце",
        "next": [
            "Заявка вышла дешевле плана: переносим бюджет на ролики, которые дали больше качественных заявок.",
            "Качественных заявок 135 вместо 150: добавляем в форму уточняющий вопрос и проверяем аудиторию.",
            "Продаж 22 вместо 24: вместе с вашим отделом продаж разбираем причины отказов.",
        ],
        "link": "Что должно быть в отчёте по рекламе",
        "key": "reklama-hisoboti",
    },
    "en": {
        "h": "What is in the report",
        "p": "Once a month our specialist comes to your office and presents the results and the plan for the next month.",
        "label": "Example, illustrative numbers",
        "th": ["Metric", "Plan", "Actual", "Last month"],
        "rows": [
            ["Ad spend", "$600", "$588", "$560"],
            ["Reach", "110,000", "118,000", "104,000"],
            ["Enquiries", "240", "245", "200"],
            ["Cost per enquiry", "$2.50", "$2.40", "$2.80"],
            ["Qualified enquiries", "150", "135", "108"],
            ["Sales (from your data)", "24", "22", "17"],
        ],
        "next_h": "What we change next month",
        "next": [
            "Enquiries cost less than planned: we move the budget to the videos that brought more qualified ones.",
            "135 qualified enquiries instead of 150: we add a clarifying question to the form and check the audience.",
            "22 sales instead of 24: we go through the reasons for refusals with your sales team.",
        ],
        "link": "What an ad report should include",
        "key": "reklama-hisoboti",
    },
}

# Services page (/xizmatlar/, /ru/uslugi/, /en/services/). Sources are the keys below. "svc" = service id in services.py.
START = {
    "uz": {
        "pain_h": "Hozir sizni nima qiynayapti?",
        "pain": [
            {"q": "Ariza bor, sotuv yo‘q", "a": "Ko‘pincha mijoz arizadan keyin yo‘qoladi: javob kech beriladi yoki keyingi qadam taklif qilinmaydi.", "key": "reklama-sotuv-bermasa", "svc": "target"},
            {"q": "Sahifa chiroyli, lekin ariza yo‘q", "a": "Ko‘pincha postlar biznesning o‘zi haqida bo‘ladi, mijozning savoliga javob bermaydi va keyingi qadamni aytmaydi.", "key": "smm-sotmaydi", "svc": "smm"},
            {"q": "Marketingga pul to‘ladik, natija ko‘rinmayapti", "a": "Ko‘pincha boshida raqamlar yozib qo‘yilmagan, shuning uchun natijani solishtiradigan narsa yo‘q.", "key": "agentlik-bilan-muvaffaqiyatsiz-tajribadan-keyin", "svc": "target"},
            {"q": "Arizalarga javob berishga ulgurmayapmiz", "a": "Odatda mas’ul odam belgilanmagan, kechqurun va dam olish kunlari esa hech kim javob bermaydi.", "key": "arizaga-javob-tezligi", "svc": ""},
            {"q": "Video suratga oladigan odam yo‘q", "a": "Odatda video ish orasida, reja va ssenariysiz olinadi, bir oylik kontentga esa 1–2 kunlik suratga olish yetadi.", "key": "bir-oylik-kontent-xizmati", "svc": "video"},
        ],
        "read": "Batafsil",
        "vs_h": "Agentlik, frilanser yoki o‘z xodimingiz",
        "vs_th": ["", "Agentlik", "Frilanser", "O‘z xodimingiz"],
        "vs": [
            ["Kim ishlaydi", "Jamoa: strategiya, target, video, dizayn, SMM", "Bitta mutaxassis, bir nechta mijozi bor", "Bitta odam, butun ish vaqti sizniki"],
            ["Nima kiradi", "Bitta shartnomada bir nechta yo‘nalish", "Odatda bitta yo‘nalish", "Mahsulotni yaxshi biladi, lekin video va dizayn uchun yana odam kerak"],
            ["Kim boshqaradi", "Loyiha menejeri", "Siz", "Siz"],
            ["Asosiy xavf", "Noto‘g‘ri tanlansa, ish andoza bo‘ladi, kichik mijozga e’tibor kamayadi", "Band bo‘lib qolsa, kasal bo‘lsa yoki ketsa, ish to‘xtaydi", "Ishdan ketsa, bilim ham u bilan ketadi"],
        ],
        "vs_key": "agentlik-frilanser-yoki-shtat",
        "vs_link": "To‘liq taqqoslash va tanlash uchun 5 ta savol",
        "early_h": "Agentlikka murojaat qilish hali erta, agar",
        "early": [
            "reklama byudjeti jamoaga to‘lanadigan haqdan ancha kam bo‘lsa",
            "buyurtmadan qoladigan foyda ariza xarajatini qoplamasa",
            "mahsulotni hali hech kim reklamasiz sotib olmagan bo‘lsa",
            "arizalarga javob beradigan odam bo‘lmasa",
            "hozirgi ariza va sotuvlar hisobi yuritilmasa",
            "loyihaga ajratadigan vaqtingiz bo‘lmasa",
        ],
        "early_p": "Avval bitta buyurtmadan qoladigan foydani hisoblang va arizalarga mas’ul odamni belgilang. Keyin reklamani kichik byudjet bilan sinab ko‘ring.",
        "early_key": "agentlikka-borishga-qachon-erta",
        "early_link": "Agentliksiz 30 kunlik reja",
    },
    "ru": {
        "pain_h": "Что сейчас не так?",
        "pain": [
            {"q": "Заявки есть, а продаж нет", "a": "Чаще всего клиент теряется после заявки: ответили поздно или не предложили следующий шаг.", "key": "reklama-sotuv-bermasa", "svc": "target"},
            {"q": "Страница красивая, а заявок нет", "a": "Часто посты рассказывают о бизнесе, но не отвечают на вопросы клиента и не говорят, что делать дальше.", "key": "smm-sotmaydi", "svc": "smm"},
            {"q": "За маркетинг платили, а результата не видно", "a": "Часто на старте не записали цифры, поэтому результат не с чем сравнить.", "key": "agentlik-bilan-muvaffaqiyatsiz-tajribadan-keyin", "svc": "target"},
            {"q": "Не успеваем отвечать на заявки", "a": "Обычно не назначен ответственный, а вечером и в выходные не отвечает никто.", "key": "arizaga-javob-tezligi", "svc": ""},
            {"q": "Некому снимать видео", "a": "Обычно снимают между делами, без плана и сценариев, а на месяц контента хватает 1–2 съёмочных дней.", "key": "bir-oylik-kontent-xizmati", "svc": "video"},
        ],
        "read": "Подробнее",
        "vs_h": "Агентство, фрилансер или свой сотрудник",
        "vs_th": ["", "Агентство", "Фрилансер", "Свой сотрудник"],
        "vs": [
            ["Кто работает", "Команда: стратегия, таргет, видео, дизайн, SMM", "Один специалист, у него несколько клиентов", "Один человек, всё рабочее время у вас"],
            ["Что входит", "Несколько направлений по одному договору", "Обычно одно направление", "Хорошо знает продукт, но на видео и дизайн понадобятся ещё люди"],
            ["Кто управляет", "Менеджер проекта", "Вы", "Вы"],
            ["Главный риск", "При неудачном выборе: работа по шаблону, мало внимания небольшому клиенту", "Будет занят, заболеет или уйдёт, и работа встанет", "Уволится, и знания уйдут вместе с ним"],
        ],
        "vs_key": "agentlik-frilanser-yoki-shtat",
        "vs_link": "Полное сравнение и 5 вопросов для выбора",
        "early_h": "Рано обращаться, если",
        "early": [
            "рекламный бюджет намного меньше оплаты команды",
            "прибыль с заказа не покрывает расходы на заявки",
            "без рекламы продукт ещё никто не покупал",
            "на заявки некому отвечать",
            "вы не ведёте учёт заявок и продаж",
            "у вас нет времени на проект",
        ],
        "early_p": "Сначала посчитайте прибыль с одного заказа и назначьте того, кто отвечает на заявки. Потом запустите рекламу на небольшом тестовом бюджете.",
        "early_key": "agentlikka-borishga-qachon-erta",
        "early_link": "План на 30 дней без агентства",
    },
    "en": {
        "pain_h": "What is not working now?",
        "pain": [
            {"q": "We get enquiries but no sales", "a": "Most often the customer is lost after the enquiry: the reply is late or no next step is offered.", "key": "reklama-sotuv-bermasa", "svc": "target"},
            {"q": "The page looks good but brings no enquiries", "a": "Often the posts talk about the business, do not answer customers’ questions and give no next step.", "key": "smm-sotmaydi", "svc": "smm"},
            {"q": "We paid for marketing and see no result", "a": "Often the starting numbers were never written down, so there is nothing to compare with.", "key": "agentlik-bilan-muvaffaqiyatsiz-tajribadan-keyin", "svc": "target"},
            {"q": "We are slow to answer enquiries", "a": "Usually nobody is put in charge, and no one replies in the evenings and at weekends.", "key": "arizaga-javob-tezligi", "svc": ""},
            {"q": "We have nobody to film", "a": "Videos are usually shot between other tasks, with no plan or scripts, while 1–2 filming days cover a month of content.", "key": "bir-oylik-kontent-xizmati", "svc": "video"},
        ],
        "read": "Read more",
        "vs_h": "Agency, freelancer or your own employee",
        "vs_th": ["", "Agency", "Freelancer", "Your own employee"],
        "vs": [
            ["Who does the work", "A team: strategy, paid ads, video, design, SMM", "One specialist with several clients", "One person, full time in your business"],
            ["What is included", "Several areas under one contract", "Usually one area", "Knows the product well, but video and design need more people"],
            ["Who manages", "A project manager", "You", "You"],
            ["Main risk", "With the wrong agency: template work, little attention to a small client", "If they are busy, fall ill or leave, the work stops", "If they leave, the knowledge goes with them"],
        ],
        "vs_key": "agentlik-frilanser-yoki-shtat",
        "vs_link": "Full comparison and 5 questions to help you choose",
        "early_h": "It is too early for an agency if",
        "early": [
            "your ad budget is far smaller than the team’s fee",
            "the profit per order does not cover the cost of enquiries",
            "nobody has bought the product without ads yet",
            "there is nobody to answer enquiries",
            "you do not track current enquiries and sales",
            "you have no time for the project",
        ],
        "early_p": "First work out the profit per order and put someone in charge of enquiries. Then run ads on a small test budget.",
        "early_key": "agentlikka-borishga-qachon-erta",
        "early_link": "A 30-day plan without an agency",
    },
}
