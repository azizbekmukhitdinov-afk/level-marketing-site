---
title: Telegram va CRM integratsiyasi: nimani, qanday va qanchalik tez
description: Telegram’dan CRM’ga nima tushishi kerak: bot arizalari, chatlar va manba. Webhook yoki tayyor integratsiya, dubllarni birlashtirish va menejer javob vaqti standarti.
date: 2026-12-01
slug: telegram-crm-integratsiya
type: article
tags: Telegram, CRM, integratsiya, arizalar, sotuv bo‘limi
key: telegram-crm-integratsiya
rubric: sotuv
---

O‘zbekistonda ko‘p arizalar Telegram orqali keladi: botga, menejerning shaxsiy akkauntiga, kanal postidagi tugma orqali. Muammo shundaki, bu arizalar ko‘pincha CRM’ga umuman tushmaydi yoki menejer ularni kechqurun qo‘lda ko‘chiradi. Natijada reklama hisobotida 400 ta ariza, CRM’da 250 ta, kim javob bermagani esa noma’lum. Bu maqolada Telegram’dan CRM’ga aynan nima tushishi kerakligi, ulashning uch usuli, dubllar va javob vaqti standartini ko‘rib chiqamiz.

## CRM’ga nima tushishi kerak

Telegram’dagi hamma narsa ham lid emas. Kanal obunachisi — auditoriya, botga «salom» yozib chiqib ketgan odam — hali lid emas. CRM’ga sotuv imkoniyati bor narsa tushishi kerak:

| Manba | CRM’ga nima tushadi | Qachon bitim yaratiladi |
|---|---|---|
| Bot: ariza formasi | Ism, telefon, javoblar, manba belgisi, Telegram ID | Telefon yoki asosiy savolga javob berilganda |
| Bot: katalogdan buyurtma | Mahsulotlar, summa, manzil | Buyurtma tasdiqlanganda |
| Biznes akkauntga yozilgan chat | Mijoz, birinchi xabar matni, vaqt | Mijoz birinchi marta yozganda |
| Kanal postidagi tugma | Qaysi post, qaysi kampaniya | Bot yoki chatga o‘tganda |
| Guruhdagi savol | Odatda tushmaydi | Menejer qo‘lda «lid» deb belgilasa |

Minimal maydonlar to‘plami: ism, telefon, Telegram foydalanuvchi ID’si, username (bo‘lsa), manba, birinchi xabar vaqti, mas’ul menejer. Telefon raqamini bot «kontaktni ulashish» tugmasi orqali so‘rashi mumkin — bu qo‘lda yozilgan raqamdagi xatolarni kamaytiradi. Bot orqali ariza yig‘ish asoslari: [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/).

## Manbani yo‘qotmaslik: start parametri

Telegram’da UTM yo‘q, lekin uning o‘rnini start parametri bosadi. Havola `t.me/botingiz?start=insta_dekabr` ko‘rinishida bo‘ladi va foydalanuvchi botni ochganda bot `/start insta_dekabr` matnini oladi. Parametr 64 belgigacha bo‘lishi mumkin va faqat lotin harflari, raqamlar, pastki chiziq va defisdan iborat bo‘ladi ([Telegram Bot Features](https://core.telegram.org/bots/features)).

Amaliy qoida: har bir reklama kampaniyasi, bloger va kanal posti uchun alohida parametr, va bot uni arizaning «manba» maydoniga yozadi. Shunda CRM’da ko‘rinadi: qaysi kanal ariza berdi va qaysi biri sotuv berdi. Saytdagi xuddi shu mantiq: [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/).

## Ulashning uch usuli

### 1. Bot webhook orqali to‘g‘ridan-to‘g‘ri

Bot yangilanishlarni webhook orqali oladi va sizning serveringiz arizani darhol CRM API’siga yuboradi. Bot API webhook uchun 443, 80, 88 va 8443 portlarini qo‘llaydi, `secret_token` parametri esa har bir so‘rov sarlavhasida maxfiy kalitni yuboradi — server so‘rov aynan Telegram’dan kelganini tekshira oladi ([Bot API](https://core.telegram.org/bots/api)). Bu eng tez va eng moslashuvchan usul, lekin dasturchi kerak.

### 2. Tayyor integratsiya yoki oraliq servis

Ko‘p CRM’larda Telegram bilan tayyor ulagich bor, yoki bot konstruktori har bir arizani tashqi URL’ga yuboradi va avtomatlashtirish servisi uni CRM’ga o‘tkazadi. Tez ishga tushadi, lekin har bir bo‘g‘in — yana bitta uzilish nuqtasi. Konstruktor tanlash haqida: [Telegram bot konstruktorlari yoki o‘z botingiz: tanlov mezonlari](/blog/telegram-bot-konstruktorlari/).

### 3. Biznes akkaunt chatlari

Menejerlar shaxsiy akkauntdan sotsa, chatlar CRM’ga o‘z-o‘zidan tushmaydi. Telegram Business’da botni biznes akkauntga ulash mumkin: bot sizning nomingizdan xabarlarni qayta ishlaydi, va siz qaysi chatlarga kirish berishni tanlaysiz ([Telegram blog](https://telegram.org/blog/telegram-business)). Bot API’da bunday bot biznes akkauntdan keladigan xabarlar haqida alohida yangilanishlar oladi ([Bot API](https://core.telegram.org/bots/api)). Bu funksiya Telegram Premium talab qiladi — mavjudligini ilovangizda tekshiring. Sozlamalar haqida: [Telegram Business: ish vaqti, salomlashuv va tezkor javoblar](/blog/telegram-business/).

| Usul | Tezlik | Narx | Xavf | Kimga |
|---|---|---|---|---|
| Webhook + o‘z kod | Soniyalar | Ishlab chiqish | Dasturchiga bog‘liqlik | Oyiga yuzlab ariza, murakkab voronka |
| Tayyor integratsiya | Soniyalar–daqiqalar | Obuna | Bo‘g‘in uzilishi, maydonlar mos kelmasligi | Oddiy ariza formasi |
| Biznes akkauntga ulangan bot | Soniyalar | Premium + bot | Shaxsiy chatlarga kirish | Sotuv chatlarda bo‘ladigan biznes |
| Qo‘lda ko‘chirish | Soatlar | Menejer vaqti | Yo‘qolgan arizalar | Faqat test davri uchun |

## Dubllar: bitta mijoz — bitta kartochka

Telegram’da bitta odam bir haftada botga ham, menejerga ham yozishi mumkin. Dubllarning oldini olish qoidalari:

- **Asosiy kalit — Telegram foydalanuvchi ID’si.** Username o‘zgaradi, ism o‘zgaradi, ID esa bir xil qoladi.
- **Telefonni bir formatga keltiring:** +998 XX XXX XX XX. «90 123 45 67» va «+998901234567» — bitta mijoz.
- **Qayta ariza — yangi bitim emas, eski kartochkaga yangi vazifa,** agar oxirgi bitim hali ochiq bo‘lsa.
- **Manbani yo‘qotmang:** birinchi va oxirgi manbani alohida maydonlarda saqlang.

Batafsil: [CRM’da dubllar: bitta mijoz ikki marta ariza qoldirsa](/blog/crmda-dubllar/).

## Javob vaqti standarti

Integratsiyaning maqsadi — ariza tez va kafolatli ravishda mas’ul odamga yetishi. Level Marketing o‘z arizalariga 30 daqiqa ichida javob beradi. O‘z SLA’ingizni yozma belgilang:

| Holat | Maqsad | CRM nima qiladi |
|---|---|---|
| Ish vaqtida yangi ariza | 15–30 daqiqa | Mas’ulga vazifa va bildirishnoma |
| Muddat o‘tdi, javob yo‘q | Darhol eskalatsiya | Rahbarga xabar |
| Ish vaqtidan tashqari | Ertalab birinchi soatda | Avtojavob: qachon javob berilishi |
| Mijoz ikkinchi marta yozdi | Ustuvor | Kartochka tepaga chiqadi |

Bu raqamlar orientir, sizning nishangiz va menejerlar soniga qarab o‘zgaradi. Nima uchun tezlik muhim: [Arizaga javob berish tezligi sotuvga qanday ta’sir qiladi](/blog/arizaga-javob-tezligi/).

## Shartli misol: maishiy texnika do‘koni

Shartli misol. Do‘kon oyiga Telegram’dan 450 ta murojaat oladi: 300 tasi botdan, 150 tasi menejerlar chatidan. Integratsiyagacha menejerlar chatdagi arizalarni kechqurun qo‘lda kiritadi.

| Ko‘rsatkich | Integratsiyagacha | Integratsiyadan keyin |
|---|---|---|
| CRM’ga tushgan murojaatlar | 330 (73%) | 445 (99%) |
| O‘rtacha birinchi javob | 2 soat | 20 daqiqa |
| Sotuvga konversiya (CRM’dagi murojaatlardan) | 12% | 15% |
| Sotuvlar | 40 | 67 |

O‘rtacha chek 2,5 mln so‘m bo‘lsa, qo‘shimcha 27 ta sotuv oyiga 67,5 mln so‘m tushum beradi. Konversiyaning o‘sishi bu misolda tezroq javobga bog‘langan deb qabul qilingan; o‘z hisobingizda buni bir necha oy kuzatib tekshiring. Muhimi shuki, integratsiyadan keyin birinchi marta reklama kabineti va CRM raqamlarini solishtirish mumkin bo‘ladi.

## Ulash tartibi: 7 qadam

1. Telegram’dagi barcha kirish nuqtalarini ro‘yxatga oling: botlar, menejer akkauntlari, kanal tugmalari.
2. CRM’da maydonlarni yarating: Telegram ID, username, manba, birinchi xabar vaqti.
3. Har bir reklama va hamkor uchun start parametrli havola tuzing.
4. Usulni tanlang: webhook, tayyor integratsiya yoki biznes akkauntga ulangan bot.
5. Dubl qoidalarini sozlang: ID va telefon bo‘yicha birlashtirish.
6. Javob vaqti standarti va eskalatsiyani yoqing.
7. Bir hafta davomida har kuni bot, chatlar va CRM sonini solishtiring — farq 5 foizdan oshsa, uzilish qayerdaligini qidiring.

## Ko‘p uchraydigan xatolar

- **Faqat botni ulash.** Chatlardagi arizalar tashqarida qoladi, menejer esa ularni «keyin kiritaman» deydi.
- **Manbasiz ariza.** CRM’da 400 ta lid bor, lekin qaysi reklama sotganini bilib bo‘lmaydi.
- **Username’ni kalit qilish.** U o‘zgaradi va dubllar ko‘payadi.
- **Bildirishnomasiz integratsiya.** Ariza CRM’ga tushdi, lekin hech kim ko‘rmadi.
- **Uzilishni kuzatmaslik.** Token yangilangan yoki servis to‘lovi tugagan — arizalar bir hafta yo‘qoladi. Raqamlar mos kelmasa nima qilish: [Kabinetdagi lidlar va CRM mos kelmasa: 7 sabab va tekshiruv](/blog/kabinet-va-crm-lidlar/).

## Savol-javob

### Shaxsiy Telegram chatlarini CRM’ga ulash mumkinmi?

Biznes akkauntga ulangan bot orqali — ha, Telegram Premium bilan. Muqobili — mijozni chat o‘rniga botga yo‘naltirish, bot arizani CRM’ga o‘zi yuboradi.

### Qaysi biri yaxshi: webhook yoki tayyor integratsiya?

Oddiy formada tayyor integratsiya yetadi. Katalog, to‘lov, bir necha bot yoki o‘ziga xos taqsimlash qoidalari bo‘lsa, webhook va o‘z kod ishonchliroq.

### Kanal obunachilarini CRM’ga kiritish kerakmi?

Yo‘q. Ular auditoriya, lid emas. CRM’ga faqat botga yoki chatga yozib, aloqa yoki savol qoldirganlar kiradi.

### Integratsiya ishlayotganini qanday bilaman?

Har kuni uch raqamni solishtiring: botdagi yangi arizalar, chatdagi yangi murojaatlar va CRM’dagi yangi bitimlar. Farq doimiy bo‘lsa, uzilish bor.

## Xulosa

Telegram va CRM integratsiyasi texnik loyiha emas, balki sotuv intizomi: har bir murojaat manbasi bilan, dublsiz va belgilangan vaqtda javob bilan. Boshlash uchun barcha kirish nuqtalarini sanab chiqing va eng ko‘p ariza keladiganini birinchi ulang. Arizalaringiz qayerda yo‘qolayotganini ko‘rmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [CRM’da dubllar: bitta mijoz ikki marta ariza qoldirsa](/blog/crmda-dubllar/)
- [Arizaga javob berish tezligi sotuvga qanday ta'sir qiladi](/blog/arizaga-javob-tezligi/)
- [Lid formani CRM’ga ulash: 4 usul va tekshiruv ro‘yxati](/blog/lid-formani-crmga-ulash/)
