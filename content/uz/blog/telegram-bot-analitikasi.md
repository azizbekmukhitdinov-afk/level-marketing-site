---
title: Telegram bot analitikasi: voronka, voqealar va kogorta
description: Telegram bot voronkasini o‘lchash: start, qadamlar, ariza, to‘lov va bloklar. Voqealar jurnali, kogorta jadvali va birinchi nimani tuzatish qoidalari.
date: 2026-12-01
slug: telegram-bot-analitikasi
type: article
tags: Telegram bot, analitika, voronka, kogorta, sotuv
key: telegram-bot-analitikasi
rubric: sotuv
---

**Telegram bot analitikasi** ko‘p bizneslarda bitta raqamga tushib qoladi: «botda nechta odam bor». Bu raqam sotuv haqida deyarli hech narsa aytmaydi. Pul qayerda yo‘qolayotganini bilish uchun har bir qadamni alohida sanash kerak: kim botni ochdi, kim savollarga javob berdi, kim telefon qoldirdi, kim to‘ladi va kim botni blokladi. Quyida shu voronkani qanday yig‘ish, qanday o‘qish va birinchi nimani tuzatish kerakligini ko‘rib chiqamiz.

## Nega tayyor hisobot yetmaydi

Telegram bot egasiga reklama kabinetidagidek tayyor voronka hisobotini bermaydi. [Bot API](https://core.telegram.org/bots/api) sizga xabarlar va hodisalarni yuboradi, ularni saqlash va sanash esa botingiz kodining vazifasi. Konstruktorlarda ba’zan oddiy hisoblagichlar bo‘ladi, lekin ular odatda «nechta foydalanuvchi» va «nechta xabar» bilan cheklanadi.

Shuning uchun birinchi qoida: **bot har bir muhim harakatni voqea sifatida yozib borishi kerak**. Agar bot hali yo‘q bo‘lsa, uni loyihalash bosqichidayoq shu jurnalni rejaga kiriting — bu haqda [Telegram bot yaratish](/blog/telegram-bot-yaratish/) maqolasida ham yozganmiz. Keyin qo‘shish ancha qimmatga tushadi, chunki o‘tgan oylar ma’lumoti qaytmaydi.

## Bot voronkasining 6 ta metrikasi

Har qanday savdo boti — buyurtma, yozilish yoki ariza boti — taxminan bir xil zinapoyadan iborat. Uni [sotuv voronkasi](/blog/sotuv-voronkasi/) mantig‘ida o‘qing: har bir pog‘ona oldingisiga nisbatan foizda.

| Metrika | Nimani sanaydi | Formula | Qanday savolga javob beradi |
|---|---|---|---|
| Start | /start bosgan yangi foydalanuvchilar | noyob user_id soni | Reklama va havolalar odam olib kelyaptimi? |
| Qadam tugatish | Har bir savolga javob berganlar | qadam N / start | Qaysi savolda odamlar to‘xtayapti? |
| Ariza (lid) | Telefon yoki kontakt qoldirganlar | ariza / start | Taklif va savollar soni to‘g‘rimi? |
| Sifatli lid | Menejer «maqsadli» deb belgilaganlar | sifatli / ariza | Bot to‘g‘ri odamlarni olib kelyaptimi? |
| To‘lov | Birinchi to‘lov qilganlar | to‘lov / sifatli lid | Sotuv bo‘limi lidni pulga aylantira oladimi? |
| Blok | Botni bloklaganlar | blok / start (davr bo‘yicha) | Xabarlar bezovta qilyaptimi? |

Bloklarni taxmin qilish shart emas. Bot API’da `my_chat_member` hodisasi bor: shaxsiy chatda u aynan foydalanuvchi botni bloklaganda yoki blokdan chiqarganda keladi ([Bot API, Update](https://core.telegram.org/bots/api#update)). Bu hodisani saqlang — u rassilka sifatining eng halol o‘lchovi.

## Voqealar jurnali: minimal tuzilma

Murakkab analitika tizimi shart emas. Bitta jadval (ma’lumotlar bazasi yoki Google Sheets) yetadi, agar unda quyidagi ustunlar bo‘lsa:

| Ustun | Misol | Nega kerak |
|---|---|---|
| user_id | 123456789 | Bir odamni barcha qadamlarda bog‘lash |
| event | start, step_done, lead, paid, blocked | Voronka pog‘onasi |
| step | 2 (savol raqami) | Qaysi savolda tushib qolishini ko‘rish |
| source | ads_reels_dec | Qaysi reklama yoki kanal odam olib keldi |
| created_at | 2026-12-01 14:05 | Kogorta va tezlikni hisoblash |
| meta | xizmat turi, filial | Segmentlash |

**Manba (source)** uchun start parametridan foydalaning: `t.me/sizning_bot?start=ads_reels_dec` ko‘rinishidagi havola botga shu matnni uzatadi. Telegram hujjatiga ko‘ra parametr 64 belgigacha bo‘lishi mumkin va faqat lotin harflari, raqamlar, `_` va `-` ishlatiladi ([Bot features, deep linking](https://core.telegram.org/bots/features#deep-linking)). Har bir reklama, kanal posti va hamkor uchun alohida parametr bering. Kanaldan botga havola qo‘yishni [kanal obunachilarini botga o‘tkazish](/blog/kanal-obunachilarini-botga-otkazish/) maqolasida batafsil yozganmiz.

Uchta qoida jurnalni ishonchli qiladi:

- **Voqea faqat bir marta yoziladi.** Foydalanuvchi /start’ni uch marta bossa, «yangi start» bitta bo‘ladi, qolganlari alohida belgilanadi.
- **Ariza va to‘lov CRM’dan qaytadi.** Sifatli lid va to‘lovni bot bilmaydi — buni menejer CRM’da belgilaydi. CRM’ni bot bilan user_id yoki telefon orqali bog‘lang; tizim tanlashda [CRM tanlash](/blog/crm-tanlash/) bo‘yicha maqola yordam beradi.
- **Vaqt bitta mintaqada.** Toshkent vaqtini tanlang va hamma joyda shuni ishlating, aks holda kechki arizalar boshqa kunga «ko‘chib» ketadi.

## Kogorta jadvali: qachon boshlaganini hisobga olish

Oddiy oylik hisobot aldashi mumkin: dekabrdagi to‘lovlarning bir qismi noyabrda botni ochgan odamlardan keladi. Kogorta jadvali odamlarni **botni ochgan haftasi** bo‘yicha guruhlaydi va har bir guruh keyin qanday harakat qilganini ko‘rsatadi.

Shartli misol, haftalik kogortalar:

| Start haftasi | Start | 1-kun ichida ariza | 7 kun ichida ariza | 30 kun ichida to‘lov | 30 kun ichida blok |
|---|---|---|---|---|---|
| 1-hafta | 400 | 18% | 24% | 6,0% | 9% |
| 2-hafta | 520 | 15% | 20% | 4,8% | 14% |
| 3-hafta | 380 | 19% | 25% | 6,3% | 8% |

2-hafta yaqqol ajralib turadi: start ko‘p, lekin ariza va to‘lov kam, blok esa ko‘p. Odatda bu boshqa auditoriyani olib kelgan reklama yoki o‘sha haftadagi agressiv rassilka belgisi. Source ustuni bo‘yicha filtrlab, sababni bir necha daqiqada topish mumkin. Jadvalni Google Sheets’da yig‘ish usulini [kogorta tahlili](/blog/kogorta-tahlili/) maqolasida ko‘rsatganmiz.

## Ishlangan misol: o‘quv markazi boti

Shartli misol. Toshkentdagi ingliz tili markazi reklamadan botga odam oladi. Bot 4 ta savol beradi (yosh, daraja, filial, qulay vaqt), keyin telefon so‘raydi. Bir oy natijasi:

| Pog‘ona | Odam | Oldingisiga nisbatan |
|---|---|---|
| Start | 1 000 | — |
| 1-savol (yosh) | 860 | 86% |
| 2-savol (daraja) | 790 | 92% |
| 3-savol (filial) | 760 | 96% |
| 4-savol (vaqt) | 480 | 63% |
| Telefon | 300 | 63% |
| Sifatli lid | 210 | 70% |
| Sinov darsiga yozildi va to‘ladi | 63 | 30% |

Reklama 6 000 000 so‘mga tushgan. Demak bitta to‘lovchi talaba narxi 6 000 000 / 63 ≈ 95 200 so‘m.

Eng katta yo‘qotish 4-savolda: 760 dan 480 ga, ya’ni 280 kishi. Tekshirsak, bot vaqtni erkin matn bilan so‘ragan, odamlar nima yozishni bilmay chiqib ketgan. Savol uchta tugmaga almashtirildi («ertalab», «tushdan keyin», «kechqurun»). Agar shu qadam 63% dan 90% ga ko‘tarilsa va keyingi foizlar o‘zgarmasa:

- 4-savol: 760 × 0,90 = 684
- Telefon: 684 × 0,63 ≈ 431
- Sifatli lid: 431 × 0,70 ≈ 302
- To‘lov: 302 × 0,30 ≈ 91

Xuddi shu 6 000 000 so‘mga 91 talaba, ya’ni bittasi ≈ 65 900 so‘m. Reklama byudjeti o‘zgarmadi — faqat bitta savol tuzatildi.

## Birinchi nimani tuzatish kerak

Hamma pog‘onani birdan yaxshilashga urinmang. Quyidagi qoidalar navbatni belgilaydi:

| Belgisi | Ehtimoliy sabab | Birinchi qadam |
|---|---|---|
| Bitta savolda tushish boshqalardan 2 baravar ko‘p | Savol tushunarsiz yoki erkin matn talab qiladi | Tugmalarga o‘tkazing yoki savolni olib tashlang |
| Start ko‘p, 1-savolgacha yetmaydi | Salomlashuv uzun yoki reklama va’dasiga mos emas | Birinchi xabarni 2–3 qatorga qisqartiring, va’dani takrorlang |
| Telefon bosqichida katta yo‘qotish | Nega telefon kerakligi aytilmagan | «Menejer 30 daqiqada qo‘ng‘iroq qiladi» kabi aniq sabab yozing |
| Ariza ko‘p, sifatli lid kam | Bot hammani o‘tkazib yuboradi | Saralovchi savol qo‘shing (byudjet, hudud) |
| Sifatli lid ko‘p, to‘lov kam | Muammo botda emas, sotuvda | Javob tezligi va skriptni tekshiring |
| Blok rassilkadan keyin oshadi | Xabarlar tez-tez yoki foydasiz | Chastotani kamaytiring, segmentlang |

Umumiy tartib: **pulga eng yaqin va mutlaq son bo‘yicha eng katta yo‘qotishdan boshlang**. 5 kishi yo‘qolgan qadamni 50 kishi yo‘qolgan qadamdan oldin tuzatish vaqtni behuda sarflaydi. Bloklar bo‘yicha batafsil qoidalar [Telegram botda rassilka](/blog/telegram-bot-rassilka-qoidalari/) maqolasida.

## Ko‘p uchraydigan xatolar

- **Faqat «jami foydalanuvchilar»ni sanash.** Bu raqam faqat o‘sadi va botni bloklaganlarni ham o‘z ichiga oladi.
- **Manbasiz havolalar.** Hamma reklama bitta `t.me/bot` havolasiga olib borsa, qaysi kreativ to‘lov keltirganini bilib bo‘lmaydi.
- **Bot va CRM ajratilgan.** Bot «300 ariza» deydi, CRM «240» — chunki dubllar, test arizalar yoki xatoli raqamlar bor. Ikkala raqamni bitta jadvalda solishtiring.
- **Bitta haftaga qarab xulosa qilish.** 50–100 start bilan foizlar tasodifiy tebranadi. Qaror uchun har bir variantda kamida bir necha yuz start yig‘ing.
- **Bir vaqtda ko‘p narsani o‘zgartirish.** Savol, matn va reklamani birga almashtirsangiz, nima yordam berganini bilmaysiz.

## Qadamma-qadam reja

1. Voronka pog‘onalarini yozing: start, har bir savol, ariza, sifatli lid, to‘lov, blok.
2. Botga voqealar jurnalini qo‘shing va `my_chat_member` hodisasini saqlang.
3. Har bir reklama va kanal uchun alohida start parametri yarating.
4. CRM’dan sifatli lid va to‘lov holatini user_id yoki telefon orqali qaytaring.
5. Haftalik kogorta jadvalini tuzing.
6. Eng katta mutlaq yo‘qotishni toping, bitta o‘zgarish qiling va 1–2 hafta kuzating.

## Savol-javob

### Bot analitikasi uchun dasturchi kerakmi?

Agar bot o‘zingizniki (kodli) bo‘lsa, voqealar jurnalini qo‘shish dasturchi uchun kichik vazifa. Konstruktorda ishlasangiz, voqealarni tashqi jadvalga yoki CRM’ga yuborish imkoni borligini tekshiring. Bo‘lmasa, hech bo‘lmaganda har bir reklama uchun alohida start parametri bering.

### Bot bloklanganini qanday bilaman?

Bot API shaxsiy chatda foydalanuvchi botni bloklaganda yoki blokdan chiqarganda `my_chat_member` hodisasini yuboradi. Uni saqlasangiz, blok sanasi va qaysi xabardan keyin bo‘lganini ko‘rasiz.

### Qaysi konversiya «yaxshi» hisoblanadi?

Umumiy me’yor yo‘q: taklif, narx va auditoriyaga bog‘liq. O‘z botingizning birinchi 4 haftasini bazaviy daraja deb oling va keyingi o‘zgarishlarni shu bilan solishtiring.

### Kogortani haftalik yoki oylik qilish kerakmi?

Oyiga bir necha yuz start bo‘lsa — oylik, mingdan ko‘p bo‘lsa — haftalik. Kogortada odam soni juda kam bo‘lsa, foizlar ishonchsiz bo‘ladi.

## Xulosa

Bot sotuv vositasi bo‘lsa, uni ham reklama kabinetidek o‘lchash kerak: har bir pog‘ona, manba va kogorta. Ko‘pincha natijani oshirish uchun byudjetni ko‘paytirish emas, bitta noqulay savolni tuzatish yetadi. Agar botingiz va reklamangiz qayerda pul yo‘qotayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga ariza qoldiring — voronkangizni birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/)
- [Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish](/blog/kogorta-tahlili/)
- [Reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/)
