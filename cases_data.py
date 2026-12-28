"""Case pages: the strip of numbers under the heading, the line of facts and the way forward.

Only advertising numbers that stand in the text of the case (enquiries, cost per enquiry, views, reach, followers, budget).
No sales, buyers, revenue or length of work. "~" = "about / nearly" in the text, "+" = "more than". Empty "stats" = no strip.
"""

CASES = {
    # --- edu ---
    "keys-mezhdunarodnaya-shkola": {
        "svc": ["target"], "group": "edu", "niche_article": None,
        "stats": {
            "uz": [["13 000", "ota-onalardan murojaat"], ["~$2", "bitta murojaat narxi"], ["~$27 000", "reklama byudjeti"]],
            "ru": [["13 000", "обращений родителей"], ["~$2", "цена обращения"], ["~$27 000", "рекламный бюджет"]],
            "en": [["13,000", "enquiries from parents"], ["~$2", "cost per enquiry"], ["~$27,000", "ad budget"]],
        },
        "facts": {"uz": "Xususiy xalqaro maktab · Target reklama · Instagram, Facebook", "ru": "Частная международная школа · Таргет · Instagram, Facebook", "en": "Private international school · Paid ads · Instagram, Facebook"},
    },
    "keys-uchebnyy-tsentr": {
        "svc": ["target"], "group": "edu", "niche_article": "oquv-markazi-uchun-marketing-agentligi",
        "stats": {
            "uz": [["17 000", "reklamadan ariza"], ["~$1", "bitta ariza narxi"], ["~$17 500", "reklama byudjeti"]],
            "ru": [["17 000", "заявок с рекламы"], ["~$1", "цена заявки"], ["~$17 500", "рекламный бюджет"]],
            "en": [["17,000", "leads from ads"], ["~$1", "cost per lead"], ["~$17,500", "ad budget"]],
        },
        "facts": {"uz": "O‘quv markazi · Target reklama · Instagram, Facebook", "ru": "Учебный центр · Таргет · Instagram, Facebook", "en": "Learning centre · Paid ads · Instagram, Facebook"},
    },
    "keys-yazykovye-shkoly": {
        "svc": ["target"], "group": "edu", "niche_article": "oquv-markazi-uchun-marketing-agentligi",
        "stats": {
            "uz": [["~11 000", "reklamadan murojaat"], ["~$3,3", "bitta murojaat narxi"], ["~$36 000", "reklama byudjeti"]],
            "ru": [["~11 000", "обращений с рекламы"], ["~$3,3", "цена обращения"], ["~$36 000", "рекламный бюджет"]],
            "en": [["~11,000", "enquiries from ads"], ["~$3.30", "cost per enquiry"], ["~$36,000", "ad budget"]],
        },
        "facts": {"uz": "Til maktablari tarmog‘i · Target reklama · Instagram, Facebook", "ru": "Сеть языковых школ · Таргет · Instagram, Facebook", "en": "Language school chain · Paid ads · Instagram, Facebook"},
    },
    "keys-otkrytie-shkoly": {
        "svc": ["target"], "group": "edu", "niche_article": None,
        "stats": {
            "uz": [["~4 000", "ota-onalardan murojaat"], ["~$2,7", "bitta murojaat narxi"], ["~$10 700", "reklama byudjeti"]],
            "ru": [["~4 000", "обращений родителей"], ["~$2,7", "цена обращения"], ["~$10 700", "рекламный бюджет"]],
            "en": [["~4,000", "enquiries from parents"], ["~$2.70", "cost per enquiry"], ["~$10,700", "ad budget"]],
        },
        "facts": {"uz": "Yangi xususiy maktab · Target reklama · Instagram, Facebook", "ru": "Новая частная школа · Таргет · Instagram, Facebook", "en": "New private school · Paid ads · Instagram, Facebook"},
    },
    "keys-express-school": {
        "svc": ["video", "target"], "group": "edu", "niche_article": "avtomaktab-uchun-marketing-agentligi",
        "stats": {
            "uz": [["5 mln+", "qamrov"]],
            "ru": [["5 млн+", "охват"]],
            "en": [["5M+", "reach"]],
        },
        "facts": {"uz": "Avtomaktab, Toshkent · Reels va target reklama", "ru": "Автошкола, Ташкент · Reels и таргет", "en": "Driving school, Tashkent · Reels and paid ads"},
    },
    "keys-onlayn-kurslar": {
        "svc": ["target"], "group": "edu", "niche_article": "onlayn-kurslar-uchun-marketing-agentligi",
        "stats": {
            "uz": [["35 000", "obunachi psixolog kanalida"], ["25 000", "obunachi dietolog kanalida"], ["$6 000", "har bir kanal reklamasiga"]],
            "ru": [["35 000", "подписчиков у психолога"], ["25 000", "подписчиков у диетолога"], ["$6 000", "на рекламу каждого канала"]],
            "en": [["35,000", "subscribers for the psychologist"], ["25,000", "subscribers for the dietitian"], ["$6,000", "ad budget per channel"]],
        },
        "facts": {"uz": "Psixolog va dietologning onlayn kurslari · Target reklama · Telegram", "ru": "Онлайн-курсы психолога и диетолога · Таргет · Telegram", "en": "Online courses by a psychologist and a dietitian · Paid ads · Telegram"},
    },
    # --- shop ---
    "keys-bytovaya-tehnika": {
        "svc": ["target"], "group": "shop", "niche_article": "telefon-va-texnika-dokoni-uchun-agentlik",
        "stats": {
            "uz": [["~50 000", "reklamadan murojaat"], ["$0,22", "bitta murojaat narxi"], ["~$11 000", "reklama byudjeti"]],
            "ru": [["~50 000", "обращений с рекламы"], ["$0,22", "цена обращения"], ["~$11 000", "рекламный бюджет"]],
            "en": [["~50,000", "enquiries from ads"], ["$0.22", "cost per enquiry"], ["~$11,000", "ad budget"]],
        },
        "facts": {"uz": "Maishiy texnika va telefonlar do‘koni · Target reklama · Instagram, Facebook", "ru": "Магазин бытовой техники и телефонов · Таргет · Instagram, Facebook", "en": "Home appliance and phone store · Paid ads · Instagram, Facebook"},
    },
    "keys-matrasy": {
        "svc": ["target"], "group": "shop", "niche_article": "mebel-kompaniyasi-uchun-marketing-agentligi",
        "stats": {
            "uz": [["26 500", "reklamadan murojaat"], ["$0,56", "bitta murojaat narxi"], ["~$15 000", "reklama byudjeti"]],
            "ru": [["26 500", "обращений с рекламы"], ["$0,56", "цена обращения"], ["~$15 000", "рекламный бюджет"]],
            "en": [["26,500", "enquiries from ads"], ["$0.56", "cost per enquiry"], ["~$15,000", "ad budget"]],
        },
        "facts": {"uz": "Matras brendi · Target reklama · Instagram, Facebook", "ru": "Бренд матрасов · Таргет · Instagram, Facebook", "en": "Mattress brand · Paid ads · Instagram, Facebook"},
    },
    "keys-teh": {
        "svc": ["target", "video"], "group": "shop", "niche_article": "asbob-va-qurilish-mollari-dokoni-uchun-agentlik",
        "stats": {
            "uz": [["18 661", "reklamadan murojaat"], ["$0,51", "bitta murojaat narxi"], ["~$9 500", "reklama byudjeti"]],
            "ru": [["18 661", "обращение с рекламы"], ["$0,51", "цена обращения"], ["~$9 500", "рекламный бюджет"]],
            "en": [["18,661", "enquiries from ads"], ["$0.51", "cost per enquiry"], ["~$9,500", "ad budget"]],
        },
        "facts": {"uz": "Elektr asboblari do‘koni · Target reklama va Reels · Instagram, Facebook", "ru": "Магазин электроинструментов · Таргет и Reels · Instagram, Facebook", "en": "Power tools store · Paid ads and Reels · Instagram, Facebook"},
    },
    "keys-icomfort": {
        "svc": ["smm", "target"], "group": "shop", "niche_article": "telefon-va-texnika-dokoni-uchun-agentlik",
        "stats": {
            "uz": [["2 mln+", "oylik qamrov"], ["$3 000", "oylik marketing byudjeti"]],
            "ru": [["2 млн+", "охват в месяц"], ["$3 000", "маркетинговый бюджет в месяц"]],
            "en": [["2M+", "monthly reach"], ["$3,000", "monthly marketing budget"]],
        },
        "facts": {"uz": "Telefon va texnika do‘koni · SMM va target reklama · Instagram", "ru": "Магазин телефонов и техники · SMM и таргет · Instagram", "en": "Phone and electronics store · SMM and paid ads · Instagram"},
    },
    "keys-itops": {
        "svc": ["smm", "video"], "group": "shop", "niche_article": "telefon-va-texnika-dokoni-uchun-agentlik",
        "stats": {
            "uz": [["6 mln", "ko‘rish eng yaxshi Reels’da"], ["4 mln", "ko‘rish ikkinchi Reels’da"], ["1 000", "obunachi, noldan"]],
            "ru": [["6 млн", "просмотров у лучшего Reels"], ["4 млн", "просмотров у второго Reels"], ["1 000", "подписчиков с нуля"]],
            "en": [["6M", "views on the best Reel"], ["4M", "views on the second Reel"], ["1,000", "followers from zero"]],
        },
        "facts": {"uz": "Apple gadjetlari do‘koni · SMM va Reels · Organik ko‘rishlar", "ru": "Магазин гаджетов Apple · SMM и Reels · Органические просмотры", "en": "Apple gadget store · SMM and Reels · Organic views"},
    },
    "keys-chorsu-gold": {
        "svc": ["target"], "group": "shop", "niche_article": "zargarlik-dokoni-uchun-marketing-agentligi",
        "stats": {},
        "facts": {"uz": "Zargarlik do‘koni, Toshkent · Aydentika, noyob taklif va reklama", "ru": "Ювелирный магазин, Ташкент · Айдентика, уникальное предложение, реклама", "en": "Jewellery store, Tashkent · Visual identity, unique offer, ads"},
    },
    # --- med ---
    "keys-klinika": {
        "svc": ["target"], "group": "med", "niche_article": "klinika-uchun-marketing-agentligi",
        "stats": {
            "uz": [["66 000+", "reklamadan ariza"], ["$0,41", "bitta ariza narxi"], ["~$27 000", "reklama byudjeti"]],
            "ru": [["66 000+", "заявок с рекламы"], ["$0,41", "цена заявки"], ["~$27 000", "рекламный бюджет"]],
            "en": [["66,000+", "leads from ads"], ["$0.41", "cost per lead"], ["~$27,000", "ad budget"]],
        },
        "facts": {"uz": "Klinika · Target reklama · Instagram, Facebook", "ru": "Клиника · Таргет · Instagram, Facebook", "en": "Clinic · Paid ads · Instagram, Facebook"},
    },
    "keys-vrach": {
        "svc": ["target"], "group": "med", "niche_article": "klinika-uchun-marketing-agentligi",
        "stats": {
            "uz": [["95 000", "reklamadan murojaat"], ["$0,17", "bitta murojaat narxi"], ["~$16 500", "reklama byudjeti"]],
            "ru": [["95 000", "обращений с рекламы"], ["$0,17", "цена обращения"], ["~$16 500", "рекламный бюджет"]],
            "en": [["95,000", "enquiries from ads"], ["$0.17", "cost per enquiry"], ["~$16,500", "ad budget"]],
        },
        "facts": {"uz": "Shifokorning shaxsiy brendi · Target reklama · Instagram, Facebook", "ru": "Личный бренд врача · Таргет · Instagram, Facebook", "en": "Doctor’s personal brand · Paid ads · Instagram, Facebook"},
    },
    "keys-farmatsevtika": {
        "svc": ["video"], "group": "med", "niche_article": "farmatsevtika-kompaniyasi-uchun-agentlik",
        "stats": {},
        "facts": {"uz": "Farmatsevtika · Aydentika va ekspert videolar", "ru": "Фармацевтика · Айдентика и экспертные видео", "en": "Pharmaceuticals · Visual identity and expert videos"},
    },
    # --- service ---
    "keys-beki-kitchen": {
        "svc": ["target", "video"], "group": "service", "niche_article": "ishlab-chiqarish-va-b2b-uchun-marketing-agentligi",
        "stats": {
            "uz": [["9 666", "reklamadan murojaat"], ["$1,30", "bitta murojaat narxi"], ["~$12 500", "reklama byudjeti"]],
            "ru": [["9 666", "обращений с рекламы"], ["$1,30", "цена обращения"], ["~$12 500", "рекламный бюджет"]],
            "en": [["9,666", "enquiries from ads"], ["$1.30", "cost per enquiry"], ["~$12,500", "ad budget"]],
        },
        "facts": {"uz": "Restoran jihozlari, B2B · Target reklama va video · Instagram, Facebook", "ru": "Оборудование для ресторанов, B2B · Таргет и видео · Instagram, Facebook", "en": "Restaurant equipment, B2B · Paid ads and video · Instagram, Facebook"},
    },
    "keys-stirka-kovrov": {
        "svc": ["target"], "group": "service", "niche_article": None,
        "stats": {
            "uz": [["~11 000", "reklamadan murojaat"], ["~$1,1", "bitta murojaat narxi"], ["~$11 800", "reklama byudjeti"]],
            "ru": [["~11 000", "обращений с рекламы"], ["~$1,1", "цена обращения"], ["~$11 800", "рекламный бюджет"]],
            "en": [["~11,000", "enquiries from ads"], ["~$1.10", "cost per enquiry"], ["~$11,800", "ad budget"]],
        },
        "facts": {"uz": "Gilam yuvish xizmati · Target reklama · Instagram, Facebook", "ru": "Стирка ковров · Таргет · Instagram, Facebook", "en": "Carpet cleaning · Paid ads · Instagram, Facebook"},
    },
    "keys-autorobot": {
        "svc": ["smm"], "group": "service", "niche_article": "avtoservis-va-deteyling-uchun-agentlik",
        "stats": {
            "uz": [["11 000", "obunachi, noldan va reklamasiz"]],
            "ru": [["11 000", "подписчиков с нуля, без рекламы"]],
            "en": [["11,000", "followers from zero, no paid ads"]],
        },
        "facts": {"uz": "Premium deteyling · SMM va «oldin / keyin» videolari", "ru": "Премиальный детейлинг · SMM и видео «до / после»", "en": "Premium car detailing · SMM and before/after videos"},
    },
    # --- home ---
    "keys-global-avenue": {
        "svc": ["target"], "group": "home", "niche_article": "quruvchi-kompaniya-uchun-marketing-agentligi",
        "stats": {},
        "facts": {"uz": "Turar joy majmuasi · Brending, noyob taklif va reklama", "ru": "Жилой комплекс · Брендинг, уникальное предложение, реклама", "en": "Residential complex · Branding, unique offer, ads"},
    },
    "keys-dizayn-interyera": {
        "svc": ["target"], "group": "home", "niche_article": "mebel-kompaniyasi-uchun-marketing-agentligi",
        "stats": {
            "uz": [["~11 000", "reklamadan murojaat"], ["~$4", "bitta murojaat narxi"], ["~$43 000", "reklama byudjeti"]],
            "ru": [["~11 000", "обращений с рекламы"], ["~$4", "цена обращения"], ["~$43 000", "рекламный бюджет"]],
            "en": [["~11,000", "enquiries from ads"], ["~$4", "cost per enquiry"], ["~$43,000", "ad budget"]],
        },
        "facts": {"uz": "Interyer dizayni va ta’mir studiyasi · Target reklama · Instagram, Facebook", "ru": "Студия дизайна интерьера и ремонта · Таргет · Instagram, Facebook", "en": "Interior design and renovation studio · Paid ads · Instagram, Facebook"},
    },
    # --- brand ---
    "keys-shaxsiy-brend": {
        "svc": ["brand", "video"], "group": "brand", "niche_article": None,
        "stats": {},
        "facts": {"uz": "Yuristlar, shifokorlar, ekspertlar · Profil, kontent va video", "ru": "Юристы, врачи, эксперты · Профиль, контент, видео", "en": "Lawyers, doctors, experts · Profile, content, video"},
    },
}
