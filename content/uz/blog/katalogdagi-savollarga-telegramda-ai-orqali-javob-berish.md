---
title: Katalogdagi savollarga Telegramda AI orqali javob berish
description: Katalogdagi savollarga Telegramda AI orqali javob berish: narxnomani tayyorlash, bot turini tanlash, ko‘rsatma matni, sinov savollari va menejerga uzatish.
date: 2026-12-27
slug: katalogdagi-savollarga-telegramda-ai-orqali-javob-berish
type: article
tags: Telegram bot, narxnoma, sun’iy intellekt, sotuv
key: katalogdagi-savollarga-telegramda-ai-orqali-javob-berish
rubric: sotuv
cohort: biz3
---

Katalogdagi savollarga Telegramda AI orqali javob berish uchun uch narsa kerak: tartiblangan narxnoma, «faqat shu ro‘yxatdan javob ber» degan qat’iy ko‘rsatma va noaniq savolni menejerga uzatadigan qoida. Bot narx va mavjudlikni aytadi, kelishuv, chegirma va shikoyatni esa odam hal qiladi.

## Qachon bunday bot foyda beradi

Xaridorlar bir xil savollarni qayta-qayta bersa: «narxi qancha», «o‘lchami bormi», «yetkazib berasizmi», «muddati necha kun». Menejer kech qolsa, mijoz boshqa sotuvchiga yozadi. Agar har mahsulot individual hisob talab qilsa, bot faqat ariza yig‘sin, narx aytmasin.

## Qaysi yo‘lni tanlash

| Yo‘l | Qanday ishlaydi | Kimga mos |
|---|---|---|
| Tugmali bot | Menyu va tayyor javoblar | Mahsulot kam, savollar bir xil |
| AI ulangan bot | Erkin savolni tushunadi, narxnomadan javob beradi | Assortiment katta |
| Shaxsiy yoki biznes profilga ulangan bot | Javob sizning chatingizda ko‘rinadi | Mijozlar sizga bevosita yozadi |

Telegram 2026-yilda [har bir foydalanuvchi botni o‘z profiliga ulay olishini](https://telegram.org/blog/ai-bot-revolution-11-new-features) e’lon qilgan: sozlamalardagi Chat Automation bo‘limida bot qaysi chatlarga kirishini tanlaysiz. Alohida bot yaratishdan boshlamoqchi bo‘lsangiz, [Telegram bot yaratish](/blog/telegram-bot-yaratish/) maqolasini o‘qing; konstruktor va buyurtma farqi [konstruktorlar haqidagi maqolada](/blog/telegram-bot-konstruktorlari/).

## Narxnomani botga tayyorlash

Bot qanchalik to‘g‘ri javob berishi jadvalga bog‘liq. PDF skaneri o‘rniga oddiy jadval tuzing.

| Kod | Nomi | Narx (so‘m) | Birlik | Mavjudligi | Yangilangan |
|---|---|---|---|---|---|
| K-01 | Oshxona javoni 60 sm | 850 000 | dona | bor | 27.12 |
| K-02 | Oshxona javoni 80 sm | 1 050 000 | dona | buyurtma, 10 kun | 27.12 |
| Y-01 | Yetkazib berish, Toshkent | 60 000 | manzil | — | 27.12 |

Bu shartli misol. Har qatorga bitta mahsulot yozing, birlashtirilgan katak ishlatmang. Mijozlar ishlatadigan sinonimlarni alohida ustunga qo‘shing: «shkaf», «javon», «polka».

## Botga ko‘rsatma matni

```
Sen [do‘kon nomi] yordamchisisan.
Narx va mavjudlikni faqat berilgan jadvaldan ayt.
Jadvalda yo‘q bo‘lsa, taxmin qilma: «Menejer aniqlab beradi» de.
Chegirma, muddat yoki kafolatni o‘zingdan va’da qilma.
Javob qisqa bo‘lsin, oxirida bitta aniqlovchi savol ber.
Mijoz xafa bo‘lsa yoki to‘lov haqida yozsa, menejerga uzat.
Savolga mijoz qaysi tilda yozgan bo‘lsa, shu tilda javob ber.
```

## Menejerga uzatish qoidasi

Uzatishni aniq belgilang: mijoz «operator» desa, ikki marta bir xil narsani so‘rasa, buyurtma berishga tayyor bo‘lsa yoki shikoyat qilsa. Uzatilganda menejer butun yozishmani va telefon raqamini ko‘rsin, mijoz qayta tushuntirmasin. Bu qism [Telegram’da AI-javobchi](/blog/telegram-ai-javobchi/) maqolasida kengroq yoritilgan.

## Suhbat namunasi (shartli misol)

Ko‘rsatma to‘g‘ri yozilsa, yozishma taxminan shunday ko‘rinadi:

| Kim | Xabar |
|---|---|
| Mijoz | 80 lik javon bormi? Yunusobodga olib kelasizlarmi? |
| Bot | 80 sm oshxona javoni buyurtma asosida, 10 kunda tayyor bo‘ladi, narxi 1 050 000 so‘m. Toshkent bo‘ylab yetkazish 60 000 so‘m. Qaysi rang kerak? |
| Mijoz | Oq. Ozroq tushirib berasizmi? |
| Bot | Chegirma bo‘yicha menejer javob beradi, unga savolingizni uzatdim. Telefon raqamingizni yozib qoldirasizmi? |

E’tibor bering: bot narxni jadvaldan oldi, chegirma va’da qilmadi va suhbatni yopmasdan keyingi qadamni so‘radi. Rang jadvalda ko‘rsatilmagan bo‘lsa, bot buni ham menejerdan aniqlashini aytishi kerak.

## Katalog har xil sohada

Kiyim do‘konida jadvalga o‘lcham va rang ustunlari qo‘shiladi, ehtiyot qismlar sotuvida avtomobil modeli va yili so‘raladi, qurilish materiallarida esa o‘lchov birligi (qop, kub, metr) aniq yozilishi shart. Savol qaysi parametrga bog‘liq bo‘lsa, bot avval shuni so‘rasin, keyin narx aytsin. Aks holda to‘g‘ri jadval bilan ham noto‘g‘ri javob chiqadi.

## Level Marketing tajribasi: javob tezligi va ariza narxi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis. Bizda lidga 30 daqiqa ichida javob berish mezoni bor. Reklama kabinetlarimiz bo‘yicha elektronika va asbob do‘konlarida bitta arizaning o‘rtacha narxi 0,39 dollar atrofida, mebel va interyerda esa 4,39 dollar. Har bir shunday ariza javobsiz qolsa, unga to‘langan pul ham yo‘qoladi.

Oylik hisobotda reklama natijasi bilan birga javobsiz qolgan murojaatlar ham ko‘rib chiqilsa, byudjetni oshirishdan oldin nimani tuzatish kerakligi ko‘rinadi.

Maslahatimiz: botni reklama boshlanishidan oldin sinang, kechqurun va dam olish kunlari kelgan savollarga qanday javob berayotganini tekshiring. Mijozga bot bilan gaplashayotganini ayting. Arizalaringiz qayerda qolib ketayotganini bepul auditda ko‘ramiz: [ariza qoldiring](/ariza/).

Qaysi reklamadan kelgan odam qaysi savolni berayotganini ham yozib boring: bir xil savol ko‘p takrorlansa, javobni reklamaning o‘ziga chiqarish mumkin.

## Sinov: 20 savol

Ishga tushirishdan oldin haqiqiy yozishmalardan 20 savol yig‘ing. Ichida bo‘lsin: narxnomada bor mahsulot, yo‘q mahsulot, xato yozilgan nom, rus va o‘zbek aralash savol, chegirma so‘rash, shikoyat. Har javobni uch mezonda belgilang: to‘g‘ri, to‘liq emas, xavfli. Xavfli javob (to‘qilgan narx yoki va’da) bitta bo‘lsa ham, ko‘rsatmani tuzatib, qayta sinang.

## Ma’lumotni yangilab turish

Narx o‘zgarsa, jadval ham o‘sha kuni yangilanishi kerak. Mas’ul odamni belgilang. Haftada bir marta botning «bilmayman» degan savollarini ko‘rib chiqing: ular narxnomaga qo‘shiladigan bandlar va sayt uchun savol-javob materialidir.

## Xavfsizlik

Bot tokenini hech kimga bermang va kodga ochiq yozmang. Mijoz karta raqami yoki pasportini yozsa, bot so‘ramasin va saqlamasin. Kim yozishmalarni ko‘ra olishini cheklang.

## Natijani o‘lchash

Uchta raqamni yuriting: nechta savol keldi, nechtasiga bot o‘zi javob berdi, nechtasi menejerga o‘tdi. Keyin buyurtmaga aylanganlarini sanang. Faqat javoblar soni ko‘pligi foyda degani emas.

## Ko‘p uchraydigan xatolar

Narxnomani rasm qilib berish; eskirgan narx; botni odam sifatida tanishtirish; menejerga o‘tish yo‘lini yashirish; bir vaqtda hamma savolni avtomatlashtirishga urinish.

## Savol-javob

### Bot o‘zbek tilida tushunadimi?
Ko‘p modellar tushunadi, lekin shevada va aralash yozilgan savollarda xato bo‘ladi. Sinov savollariga shunday misollarni qo‘shing.

### Buyurtmani bot qabul qila oladimi?
Ha, mahsulot, miqdor, manzil va telefonni yig‘ishi mumkin. Yakuniy tasdiqni menejer bersin.

### Narxi qancha?
Konstruktor obunasi, AI so‘rovlari va sozlash vaqtiga bog‘liq. [Telegram bot narxi](/blog/telegram-bot-narxi/) maqolasidagi omillarni ko‘ring va rasmiy tariflarni tekshiring.

## Xulosa

Toza jadval, qat’iy ko‘rsatma va oson uzatish bo‘lsa, bot takroriy savollarni oladi va menejer savdoga vaqt topadi. [Bepul auditga yoziling](/ariza/).

## Shu mavzuda yana

- [Telegram’da AI-javobchi: arizalarga 24/7 javob](/blog/telegram-ai-javobchi/)
- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Telegram bot narxi: konstruktor yoki buyurtma, narx omillari](/blog/telegram-bot-narxi/)
