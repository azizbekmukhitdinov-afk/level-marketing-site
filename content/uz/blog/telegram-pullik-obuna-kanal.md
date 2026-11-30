---
title: Telegram’da pullik obuna kanal: Stars bilan oylik to‘lov
description: Telegram kanalga Stars orqali oylik pullik obuna: havola qanday yaratiladi, narx qanday tanlanadi, churn hisobi va maktab yoki ekspert uchun qachon foydali ekani.
date: 2026-12-01
slug: telegram-pullik-obuna-kanal
type: article
tags: Telegram, pullik obuna, Telegram Stars, onlayn ta’lim
key: telegram-pullik-obuna-kanal
rubric: biznes
---

Telegram’da yopiq kanalga kirishni pullik qilish uchun endi alohida bot yoki qo‘lda tekshirish shart emas: kanal egasi Telegram Stars’da oylik to‘lov talab qiladigan taklif havolasini yaratishi mumkin. Bu qulay vosita, lekin har bir biznesga mos emas. Maqolada mexanika qanday ishlashini, narxni qanday hisoblashni, obunachilar ketishini (churn) qanday o‘lchashni va o‘quv markazi yoki ekspert uchun bu model qachon o‘zini oqlashini ko‘rib chiqamiz.

## Stars obunasi qanday ishlaydi

Telegram 2024-yil avgustida kanallar uchun Stars obunalarini e’lon qildi ([Telegram blogi](https://telegram.org/blog/superchannels-star-reactions-subscriptions)). Mexanika oddiy:

- Obuna **yopiq (private) kanal** uchun maxsus taklif havolasi orqali ishlaydi.
- Havolada oylik narx Stars’da belgilanadi. Hozircha yagona davr — 30 kun ([Telegram API hujjati](https://core.telegram.org/api/subscriptions)).
- Foydalanuvchi havolani ochadi, to‘laydi va kanalga avtomatik qo‘shiladi. Har 30 kunda Stars uning balansidan qayta yechiladi.
- Obunachi obunani istalgan vaqtda bekor qilishi mumkin. Agar u kanaldan chiqib ketsa-yu, obunani bekor qilmagan bo‘lsa, to‘langan muddat ichida qayta to‘lamasdan qaytib kira oladi.
- Tushgan Stars kanal balansiga yoziladi. Ularni Fragment orqali TON hamyonga yechish yoki Telegram Ads reklamasiga sarflash mumkin — API hujjatiga ko‘ra kanal balansidagi Stars bilan reklama 30% chegirmali kursda olinadi ([Telegram Stars API](https://core.telegram.org/api/stars)).

Maksimal oylik narx, minimal yechish summasi va yechishgacha kutish muddati Telegram konfiguratsiyasida belgilanadi va vaqti-vaqti bilan o‘zgaradi. Shuning uchun aniq raqamlarni ilovaning o‘zida, havola yaratish oynasida va kanal daromad bo‘limida tekshiring. Telegram komissiyasi ham shu yerda ko‘rinadi — uni hisob-kitobga albatta kiriting.

## Havola qanday yaratiladi

Menyular ilova versiyasiga qarab biroz farq qiladi, lekin yo‘l taxminan shunday:

1. Kanalni oching va sozlamalarga kiring (kanal nomi → «Tahrirlash»).
2. «Kanal turi» bo‘limida kanal yopiq ekanini tekshiring.
3. «Taklif havolalarini boshqarish» → «Yangi havola yaratish».
4. «Oylik to‘lov talab qilish» (Require Monthly Fee) tugmasini yoqing va Stars’dagi narxni kiriting.
5. Havolaga nom bering, masalan «Ingliz B1 — dekabr». Nom keyinchalik qaysi havoladan qancha obunachi kelganini ajratishga yordam beradi.

Bitta kanalda bir nechta pullik havola yaratish mumkin. Masalan, sayt, Instagram bio va hamkor kanal uchun alohida havolalar qilsangiz, qaysi manba to‘lovchi obunachi olib kelganini ko‘rasiz. Kanalning o‘zini ochish bo‘yicha asosiy sozlamalar [Telegram kanal ochish: biznes uchun qadamma-qadam qo‘llanma](/blog/telegram-kanal-ochish/) maqolasida bor.

## Kimga mos, kimga mos emas

Pullik kanal — bu mahsulot. Odamlar har oy to‘lashda davom etishi uchun kanal har oy yangi qiymat berishi kerak. Quyidagi jadval qaror qabul qilishda yordam beradi.

| Vaziyat | Pullik Stars kanal | Yaxshiroq muqobil |
|---|---|---|
| Ekspert har hafta yangi tahlil, signal yoki darslar beradi | Mos | — |
| O‘quv markazi kurs bitiruvchilari uchun «klub» ochmoqchi | Mos, agar har hafta yangi material bo‘lsa | — |
| Bir martalik kurs yoki vebinar | Mos emas: bir marta to‘lov kerak | Bot orqali to‘lov yoki sayt |
| Do‘kon yoki kafe mijozlarini yig‘moqchi | Mos emas: ular chegirma uchun keladi | Bepul kanal + aksiyalar |
| Katta summali B2B xizmat | Mos emas | Shartnoma va hisob-faktura |
| Auditoriya Stars sotib olishni bilmaydi | Ehtiyot bo‘ling: konversiya pasayadi | Avval bepul kanalda o‘rgating |

Oddiy qoida: agar siz oyiga kamida 8–12 ta haqiqatan yangi va foydali post bera olmasangiz, pullik obuna tez orada churn muammosiga aylanadi. Bitta mahsulot sotmoqchi bo‘lsangiz, [Telegram Mini App biznes uchun: katalog, bron va to‘lov](/blog/telegram-mini-app/) yoki bot orqali to‘lov yaxshiroq ishlaydi.

## Narxni qanday tanlash

Stars’dagi narxni so‘mga o‘girganda uchta qatlamni hisobga oling: foydalanuvchi Stars sotib olgandagi narx, Telegram komissiyasi va siz yechib olgandagi kurs. Shu uchtasi orasidagi farq sezilarli bo‘lishi mumkin, shuning uchun narxni «qo‘lga tegadigan» summadan teskari hisoblang.

Narx tanlashda uchta savol bering:

- **Muqobil qancha turadi?** Shu bilimni oflayn kurs yoki shaxsiy konsultatsiya orqali olish qancha turadi? Oylik obuna odatda undan bir necha barobar arzon bo‘lishi kerak.
- **Bir oyda nima oladi?** Agar obunachi bir oyda bitta foydali qaror qabul qilsa yoki bitta xatodan qochsa — bu qancha pul?
- **Ketish narxi qancha?** Narx qanchalik yuqori bo‘lsa, birinchi oydan keyin ketuvchilar shunchalik ko‘p bo‘ladi.

Umumiy narx mantiqi bo‘yicha batafsil: [Narx belgilash: mahsulot va xizmatga to‘g‘ri narx qo‘yish](/blog/narx-belgilash/).

## Hisob-kitob misoli

Quyidagi raqamlar — **shartli misol**. Toshkentdagi ingliz tili markazi IELTS tayyorlov bo‘yicha yopiq kanal ochadi: haftasiga 3 ta dars-post, 1 ta jonli tahlil va mashqlar.

| Ko‘rsatkich | Qiymat |
|---|---|
| Bepul kanaldagi obunachilar | 6 000 |
| Pullik havolani bosganlar (oyiga) | 600 (10%) |
| To‘lovni yakunlaganlar | 90 (15%) |
| Oylik narx, qo‘lga tegadigan summa | 60 000 so‘m |
| Oylik churn | 25% |

Birinchi oy: 90 × 60 000 = 5,4 mln so‘m. Ikkinchi oyda 90 kishining 25% i ketadi, 67 kishi qoladi, ustiga yana 90 yangi keladi — 157 obunachi, 9,4 mln so‘m. Agar har oy 90 yangi obunachi kelsa va churn 25% bo‘lsa, kanal taxminan 90 / 0,25 = 360 obunachida barqarorlashadi. Bu oyiga 21,6 mln so‘m.

Endi churn 15% bo‘lsa: 90 / 0,15 = 600 obunachi, oyiga 36 mln so‘m. Ya’ni churnni 10 punktga kamaytirish yangi obunachilar oqimini deyarli ikki baravar oshirish bilan teng. Shuning uchun pullik kanalda asosiy ish — reklama emas, qolish.

O‘rtacha obunachi «umri» = 1 / churn. 25% churnda bu 4 oy, ya’ni bitta obunachi 240 000 so‘m olib keladi. Bitta to‘lovchi obunachini jalb qilish narxi shundan ancha past bo‘lishi kerak — bu mantiq [LTV:CAC nisbati: marja bo‘yicha hisoblash va 3:1 nimani anglatadi](/blog/ltv-cac-nisbati/) maqolasida batafsil.

## Churnni qanday kamaytirish

Obunachi to‘lashni bekor qilishdan oldin odatda bir necha belgi beradi: postlarni ochmay qo‘yadi, jonli efirlarga kirmaydi. Quyidagi amaliyotlar churnni pasaytiradi:

- **Birinchi 7 kun.** Yangi obunachi darhol natija ko‘rishi kerak: «bu yerdan boshlang» posti, eng foydali 5 ta materialga havolalar, birinchi hafta rejasi. Navigatsiya bo‘yicha: [Telegram kanal navigatsiyasi](/blog/telegram-kanal-navigatsiya/).
- **Doimiy jadval.** Masalan, dushanba — dars, chorshanba — mashq, juma — tahlil. Odam nimani qachon kutishni bilsa, to‘lashda davom etadi. Chastota bo‘yicha: [Telegram’da qancha tez-tez post qilish kerak](/blog/telegram-post-chastotasi/).
- **Oy oxiridagi «hisobot» posti.** «Bu oy kanalda nima bo‘ldi» ro‘yxati obunachiga to‘lagan pulining qiymatini eslatadi.
- **Arxiv qiymati.** Yangi obunachi eski materiallarga ham kirishini ta’kidlang — bu narxni oqlaydi.
- **Ketganlarni tahlil qilish.** Muddati tugaganlar ro‘yxatini ko‘rib, bir qismiga qisqa so‘rov yuboring: nima yetishmadi?

Churn formulasi va erta signallar haqida umumiy maqola: [Mijozlar ketishi (churn): formula, erta signallar va qaytarish](/blog/mijozlar-ketishi-churn/).

## Ishga tushirish rejasi

1. Bepul kanalda 2–4 hafta davomida pullik kanal mavzusini sinang: qaysi postlar ko‘p saqlanadi va ulashiladi?
2. Pullik kanal uchun 4 haftalik kontent rejasini oldindan yozing.
3. Narxni qo‘lga tegadigan summadan teskari hisoblang.
4. Har bir manba uchun alohida pullik havola yarating.
5. Bepul kanalda «pullik kanalda nima bor» degan ochiq namunani joylang: bitta dars to‘liq bepul.
6. Stars sotib olish bo‘yicha qisqa yo‘riqnoma bering — ko‘p foydalanuvchi buni birinchi marta qiladi.
7. Har oy: yangi obunachilar, ketganlar, churn, daromad — to‘rt raqam.

## Ko‘p uchraydigan xatolar

- **Bepul kanalni butunlay yopish.** Pullik kanalga odamlar bepul kanaldan keladi. Bepul «vitrina»ni saqlang.
- **Narxni Stars’da ko‘rib, so‘mda hisoblamaslik.** Komissiya va kurs farqi kutilgan daromadning sezilarli qismini olib ketishi mumkin.
- **Kontentni bepul kanalda takrorlash.** Agar pullik materiallar bir haftadan keyin bepul kanalda chiqsa, to‘lashga sabab qolmaydi.
- **Qaytarish va’dasini berish.** Stars xaridlari qoida bo‘yicha qaytarilmaydi ([Stars shartlari](https://telegram.org/tos/stars)). Ochiqchasiga yozing: istalgan vaqtda bekor qilish mumkin, keyingi oy yechilmaydi.
- **Faqat Stars’ga tayanish.** Ba’zi mijozlar karta orqali to‘lashni afzal ko‘radi. Katta paketlar uchun alternativ to‘lov yo‘lini qoldiring.

## Savol-javob

### Ochiq (public) kanalni pullik qilish mumkinmi?

Yo‘q, Stars obunasi yopiq kanal uchun taklif havolasi orqali ishlaydi. Amaliy yechim: ochiq kanal — bepul vitrina, yopiq kanal — pullik kontent.

### Obunachi kanaldan chiqib ketsa, puli qaytadimi?

Yo‘q. Agar u obunani bekor qilmagan bo‘lsa, to‘langan muddat ichida qayta to‘lamasdan qaytib kira oladi. Bekor qilsa, keyingi oy yechilmaydi.

### Stars’ni qanday qilib pulga aylantirish mumkin?

Kanal balansidagi Stars Fragment orqali TON hamyonga yechiladi yoki Telegram Ads’ga sarflanadi. Minimal summa va kutish muddati ilovada ko‘rsatiladi. Kriptovalyutani so‘mga aylantirish bo‘yicha soliq va valyuta qoidalarini buxgalteringiz bilan oldindan aniqlang.

### Qancha obunachidan boshlash mantiqli?

Aniq chegara yo‘q, lekin bepul kanalda faol auditoriya bo‘lmasa, pullik havolaga konversiya juda past bo‘ladi. Avval bepul kanalni o‘stiring: [Telegram kanalni noldan qanday o‘stirish mumkin](/blog/telegram-kanal-osish/).

## Xulosa

Stars obunasi ekspert va o‘quv markazlari uchun to‘lovni avtomatlashtiradi, lekin muvaffaqiyatni texnika emas, har oy beriladigan qiymat belgilaydi. Narxni qo‘lga tegadigan summadan hisoblang, churnni har oy kuzating va bepul kanalni vitrina sifatida saqlang. Agar Telegram auditoriyangizni pullik mahsulotga aylantirish rejasini tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — kanalingiz va voronkangizni ko‘rib chiqamiz.

## Shu mavzuda yana

- [Telegram kanal statistikasi: o‘qish va oylik hisobot tuzish](/blog/telegram-kanal-statistikasi/)
- [Shaxsiy brend: ekspert qayerdan boshlashi kerak](/blog/shaxsiy-brend-qayerdan-boshlash/)
- [Mijozlar ketishi (churn): formula, erta signallar va qaytarish](/blog/mijozlar-ketishi-churn/)
