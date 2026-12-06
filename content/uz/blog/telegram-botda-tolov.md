---
title: Telegram botda to‘lov: provayder, havola yoki Stars
description: Telegram botda to‘lov: Bot Payments API asoslari, provayder va to‘lov havolasi farqi, raqamli tovarlar uchun Stars qoidasi, cheklar va ishga tushirishdan oldingi tekshiruv.
date: 2026-12-01
slug: telegram-botda-tolov
type: article
tags: telegram bot, onlayn to‘lov, Telegram Stars, savdo
key: telegram-botda-tolov
rubric: sotuv
---

Buyurtma boti ishlay boshlagach, navbatdagi savol — to‘lovni ham bot ichida qabul qilish kerakmi? Telegram’da buning uchun uch yo‘l bor: to‘lov provayderi orqali ichki hisob (invoice), tashqi to‘lov sahifasiga havola va Telegram Stars. Ular turli tovarlar uchun mo‘ljallangan va har birining o‘z qoidalari bor. Quyida qaysi biri sizga mosligi va ishga tushirishdan oldin nimalarni tekshirish kerakligini ko‘rib chiqamiz.

## Uch yo‘l: qisqa taqqoslash

| | Provayder orqali invoice | To‘lov havolasi | Telegram Stars |
|---|---|---|---|
| Nima uchun | Jismoniy tovar va xizmatlar | Har qanday, agar provayderda tayyor sahifa bo‘lsa | Raqamli tovar va xizmatlar |
| Mijoz qayerda to‘laydi | Telegram ichidagi to‘lov oynasida | Provayder sahifasida (brauzerda) | Telegram ichida, Stars bilan |
| Bot to‘lovni qanday biladi | Avtomatik xabar keladi | Provayderdan alohida integratsiya kerak | Avtomatik xabar keladi |
| Valyuta | So‘m va boshqa valyutalar | Provayderga bog‘liq | Faqat Stars (XTR) |
| Kim bilan shartnoma | To‘lov provayderi | To‘lov provayderi | Telegram qoidalari |

Asosiy qoida: jismoniy tovar (taom, kiyim, mebel) va oflayn xizmat — provayder yoki havola orqali. Raqamli tovar (kurs yozuvi, elektron kitob, obuna) — Stars orqali.

## Bot Payments API qanday ishlaydi

Telegram’ning [Bot Payments hujjatiga](https://core.telegram.org/bots/payments) ko‘ra, jarayon quyidagicha:

1. BotFather’da botingizni tanlang → «Bot Settings» → «Payments» va ro‘yxatdan provayderni tanlang. Ulangandan so‘ng BotFather provayder tokenini beradi.
2. Bot mijozga hisob yuboradi (dasturchilar uchun: sendInvoice yoki createInvoiceLink metodi). Hisobda nom, tavsif, narx va kerak bo‘lsa yetkazish manzili so‘raladi.
3. Mijoz «To‘lash» tugmasini bosganda bot oldindan tekshiruv so‘rovini oladi va unga 10 soniya ichida javob berishi kerak, aks holda tranzaksiya bekor qilinadi. Bu vaqtda tovar hali bormi, narx o‘zgarmaganmi — tekshiriladi.
4. To‘lov muvaffaqiyatli bo‘lsa, bot «successful_payment» xabarini oladi. Faqat shundan keyin buyurtma «to‘langan» deb belgilanadi.

Dasturchi uchun muhim detal: summa valyutaning eng kichik birligida beriladi. Telegram’ning [valyutalar ro‘yxatida](https://core.telegram.org/bots/payments/currencies.json) so‘m uchun kasr qismi 2 xona, ya’ni 50 000 so‘m 5 000 000 deb yoziladi. Xuddi shu ro‘yxatda har bir valyuta uchun minimal va maksimal summa bor — hujjatga ko‘ra bu taxminan 1 dan 10 000 AQSh dollarigacha bo‘lgan ekvivalent va kursga qarab o‘zgaradi.

Bot qanday yaratilishi haqida [Telegram bot yaratish](/blog/telegram-bot-yaratish/) maqolasida, buyurtma oqimi haqida esa [Telegram buyurtma boti](/blog/telegram-buyurtma-boti/) maqolasida yozganmiz.

## O‘zbekistondagi provayderlar

Telegram’ning rasmiy @BotNews kanalida [CLICK provayderi qo‘shilgani](https://t.me/s/BotNews/43) e’lon qilingan: BotFather → Edit Bot → Payments bo‘limida «CLICK Uzbekistan»ni tanlash mumkin. Boshqa mahalliy provayderlar mavjudligini BotFather’dagi ro‘yxatdan tekshiring — u vaqt o‘tishi bilan o‘zgaradi.

Provayderni ulash uchun odatda u bilan merchant (savdogar) shartnomasi kerak bo‘ladi: yuridik shaxs yoki YaTT ma’lumotlari, hisob raqam va hokazo. Aniq talablar va komissiyani provayderning o‘zidan so‘rang.

Test rejimi: Telegram hujjatida sinov uchun «Stripe TEST MODE» provayderi ko‘rsatilgan — u real kartadan pul yechmaydi va oqimni sinab ko‘rishga yaraydi. Mahalliy provayder bilan ishlashdan oldin uning test muhiti bormi, aniqlang.

## Telegram Stars: faqat raqamli tovarlar uchun

Telegram’ning [Stars to‘lovlari hujjatida](https://core.telegram.org/bots/payments-stars) aniq yozilgan: raqamli tovar va xizmatlar sotuvi Telegram Stars’da, valyuta kodi XTR bilan amalga oshirilishi kerak. Raqamli tovarni boshqa valyuta yoki uchinchi tomon provayderi orqali sotsangiz, Telegram botingizni yoki Mini App’ingizni mobil foydalanuvchilarga ko‘rsatmasligi mumkin.

Stars bilan ishlaganda majburiy talablar:

- Bot «/paysupport» buyrug‘iga javob berishi kerak — to‘lov bo‘yicha murojaatlar uchun.
- Foydalanuvchi xariddan oldin shartlaringizni o‘qib, rozilik bildirishi kerak (masalan, «/terms» buyrug‘i orqali).
- Qaytarish (refund) maxsus metod orqali qilinadi, nizolarni hal qilish esa to‘liq sotuvchining zimmasida.

Stars’ni pulga aylantirish shartlari Telegram qoidalarida belgilanadi va o‘zgarib turadi — narx qo‘yishdan oldin joriy qoidalarni tekshiring.

Qanday tovar «raqamli» hisoblanadi? Amaliy qoida: agar mijoz to‘lovdan keyin faqat ekranda nimadir oladi (video kurs, PDF, yopiq kanalga kirish), bu raqamli. Agar kuryer, ofis yoki xona kerak bo‘lsa (taom, oflayn dars, klinika qabul), bu jismoniy tovar yoki xizmat. Shubha bo‘lsa, Telegram qoidalarini o‘qing.

## To‘lov havolasi: oddiy, lekin bir sharti bor

Ko‘p bizneslar provayder bergan to‘lov sahifasiga havola yuboradi. Afzalligi — tez ishga tushadi, dasturchi kam kerak. Kamchiligi — bot to‘lov bo‘lganini o‘zi bilmaydi. Provayderdan avtomatik xabar (webhook) sozlanmasa, operator har bir to‘lovni qo‘lda tekshiradi, va bu yerda xatolar va kechikishlar paydo bo‘ladi.

Shuning uchun qoida: havola ishlatsangiz, provayder to‘lov haqida xabarni sizning tizimingizga (bot yoki CRM) yuborishini sozlang. To‘lov ma’lumoti buyurtma bilan birga CRM’ga tushishi kerak — tizim tanlash haqida [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/) maqolasida.

## Cheklar va hujjatlar

Telegram to‘lov oynasidan keyin chiqadigan tasdiq — bu fiskal chek emas. Onlayn to‘lov uchun chek qanday berilishi kerakligi soliq qoidalariga bog‘liq. Buni provayder va buxgalteringiz bilan aniqlang va joriy talablarni [soliq.uz](https://soliq.uz) saytida tekshiring.

Telegram’ning o‘zi to‘lovlar bo‘yicha shikoyat, chargeback va qaytarishlar bilan shug‘ullanmaydi — Bot Payments hujjatiga ko‘ra, bu bot egasi, provayder va bank o‘rtasidagi masala. Shuning uchun botda aniq yordam kanali bo‘lishi shart.

## Ishga tushirishdan oldingi tekshiruv

| Tekshiruv | Ha/Yo‘q |
|---|---|
| Tovar turi aniqlangan: jismoniy (provayder) yoki raqamli (Stars) | |
| Provayder bilan shartnoma, BotFather’da token olingan | |
| Test rejimida kamida 5 ta to‘lov sinab ko‘rilgan, shu jumladan bekor qilingan | |
| Oldindan tekshiruv 10 soniyada javob beradi, tovar qoldig‘i tekshiriladi | |
| Buyurtma faqat successful_payment’dan keyin «to‘langan» bo‘ladi | |
| Shartlar (/terms) va yordam (/support yoki /paysupport) buyruqlari ishlaydi | |
| Qaytarish tartibi yozilgan va operator uni biladi | |
| Fiskal chek masalasi buxgalter bilan kelishilgan | |
| To‘lov ma’lumoti CRM’ga tushadi, manba belgisi bilan | |

## Ishlangan misol: oldindan to‘lov foyda beradimi?

Shartli misol. Toshkentdagi onlayn kiyim do‘koni oyiga 400 ta buyurtma oladi, o‘rtacha chek 280 000 so‘m. Hozir hammasi kuryerga to‘lov bilan, va 9% mijoz eshik oldida rad etadi: 36 ta bekor yetkazish. Har bir bekor yetkazish kuryerga 30 000 so‘m turadi — oyiga 1 080 000 so‘m.

Do‘kon botga onlayn to‘lovni qo‘shadi. Faraz: 45% mijoz (180 ta) oldindan to‘laydi va ular orasida rad etish 1% ga tushadi.

| Ko‘rsatkich | Oldin | Keyin |
|---|---|---|
| Oldindan to‘lov | 0 | 180 buyurtma |
| Rad etishlar | 36 | 2 + 20 = 22 |
| Kuryer yo‘qotishi | 1 080 000 so‘m | 660 000 so‘m |
| Tejov | — | 420 000 so‘m |
| Provayder komissiyasi (shartli 1%) | — | 504 000 so‘m |

Natija kutilmagan: barcha buyurtmalar uchun onlayn to‘lov bu do‘konga foyda keltirmaydi — komissiya tejovdan katta. Lekin xulosa «to‘lovni ulamaslik» emas, balki uni to‘g‘ri joyda talab qilish: masalan, 1 mln so‘mdan yuqori buyurtmalar, uzoq zona yoki tikib beriladigan mahsulotlar uchun oldindan to‘lov majburiy, qolganlarda ixtiyoriy. Komissiya foizini provayderingizdan aniq bilib, o‘z raqamlaringiz bilan qayta hisoblang.

Onlayn do‘kon iqtisodiyoti haqida ko‘proq [onlayn do‘kon marketingi](/blog/onlayn-dokon-marketing/) maqolasida.

## Ko‘p uchraydigan xatolar

- **To‘lovni skrinshot orqali tasdiqlash.** Soxta skrinshot — eng keng tarqalgan firibgarlik. Tasdiq faqat tizimdan.
- **Raqamli kursni karta orqali sotish.** Telegram qoidalariga zid va bot ko‘rinishiga ta’sir qilishi mumkin.
- **Oldindan tekshiruvda tovar qoldig‘i tekshirilmaydi.** Mijoz to‘laydi, keyin «tugagan» deb aytiladi.
- **Qaytarish tartibi yo‘q.** Mijoz pulini qaytarish uchun kimga yozishni bilmaydi.
- **Test rejimidan jonli rejimga o‘tishni sinamaslik.** Tokenlar almashmay qoladi va birinchi haqiqiy to‘lov xato beradi.

## Savol-javob

### Shaxsiy kartaga o‘tkazma qabul qilsam bo‘ladimi?

Bu Telegram to‘lovi emas, oddiy bank o‘tkazmasi. Uni avtomatik tekshirib bo‘lmaydi, soliq va hisob nuqtai nazaridan ham savollar tug‘diradi. Buxgalteringiz bilan maslahatlashing va rasmiy merchant hisobini afzal ko‘ring.

### Oflayn kursga joyni Stars bilan sotsa bo‘ladimi?

Stars raqamli tovar va xizmatlar uchun mo‘ljallangan. Oflayn dars — jismoniy dunyodagi xizmat, uni provayder yoki to‘lov havolasi orqali sotgan ma’qul. Kursning yozuvini esa Stars bilan sotish mumkin.

### Mijoz to‘lovni bekor qilmoqchi bo‘lsa-chi?

Provayder orqali to‘lovlarda qaytarish provayder tizimi orqali qilinadi; Stars to‘lovlari uchun Bot API’da alohida qaytarish metodi bor. Ikkala holatda ham qaytarish qoidalari shartlaringizda yozilgan bo‘lishi kerak.

### Mini App ichida to‘lov boshqacha ishlaydimi?

Mantiq bir xil: jismoniy tovar — provayder, raqamli — Stars. Farqi faqat interfeysda. Batafsil [Telegram Mini App](/blog/telegram-mini-app/) maqolasida.

## Xulosa

Botdagi to‘lov — bu tugma emas, balki qoidalar to‘plami: tovar turi qaysi yo‘lni belgilaydi, buyurtma faqat tizim tasdig‘idan keyin to‘langan hisoblanadi, cheklar va qaytarish oldindan kelishilgan bo‘ladi. Oldindan to‘lovni hamma joyda emas, u foyda keltiradigan joyda talab qiling. Bot va reklama orqali sotuvingiz qayerda pul yo‘qotayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Telegram buyurtma boti: menyu, savat va operator kartochkasi](/blog/telegram-buyurtma-boti/)
- [Telegram Mini App biznes uchun: katalog, bron va to‘lov](/blog/telegram-mini-app/)
- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
