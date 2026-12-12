---
title: Google Authenticator nima: kodlar, ko‘chirish va jamoa qoidasi
description: Google Authenticator nima, Instagram va Meta’ga qanday ulanadi, yangi telefonga qanday o‘tkaziladi va reklama kabineti 2FA’si kimda turishi kerak: jadval va misol.
date: 2026-12-13
slug: google-authenticator-biznes-uchun
type: article
tags: google authenticator, 2fa, ikki bosqichli tekshiruv, akkaunt xavfsizligi, meta business
key: google-authenticator-biznes-uchun
rubric: biznes
---

Google Authenticator — bu telefondagi ilova: u parolingizdan keyin so‘raladigan bir martalik kodni (odatda 6 xonali) yaratadi. Kod internetsiz ham chiqadi va qisqa vaqtdan keyin almashadi. Biznes uchun asosiy savol texnik emas, tashkiliy: reklama kabineti, Instagram va domen uchun kodlar kimning telefonida turadi.

## Google Authenticator nima va nega SMS’dan yaxshiroq

Google Authenticator — ikki bosqichli tekshiruv (2FA, 2-Step Verification) uchun kod generatori. Parol o‘g‘irlansa ham, kod ilovasi sizning qurilmangizda bo‘lgani uchun begona odam akkauntga kira olmaydi. Google’ning rasmiy yordam sahifasida yozilishicha, ilova kodlarni internet yoki mobil aloqasiz ham yaratadi: [Google Authenticator bo‘yicha qo‘llanma](https://support.google.com/accounts/answer/1066447).

SMS kodlar telefon raqamiga bog‘liq: raqam almashsa, SIM yo‘qolsa yoki xabar kechiksa, kirish to‘xtaydi. Ilovadagi kod esa raqamga emas, qurilma va (yoqilgan bo‘lsa) Google akkauntiga bog‘langan. Pastda uchala usulni jadvalda solishtiramiz.

## Google Authenticator qanday o‘rnatiladi

Rasmiy yordamda ilova Android va iPhone uchun tavsiflangan; Android uchun 6.0 yoki yangi versiya talab qilinadi. Ilovani faqat Google Play yoki App Store’dan yuklang.

Google akkauntingiz uchun qadamlar rasmiy sahifadagi tartibda:

1. Google akkauntingizda 2-Step Verification sozlamalarini oching.
2. “Set up authenticator” (autentifikator o‘rnatish) tugmasini bosing.
3. Ekrandagi QR kodni ilova bilan skanerlang.
4. Ilovadagi 6 xonali kodni sahifaga kiriting.

Rasmiy sahifaga ko‘ra, Authenticator kirish usuli sifatida ko‘rinishi uchun 7 kungacha vaqt ketishi mumkin. Xuddi shu mantiq Instagram va Facebook uchun ham ishlaydi: Accounts Center’da “Password and security” → “Two-factor authentication” bo‘limida “Authentication app” usulini tanlaysiz, QR kodni Authenticator’da skanerlaysiz va kodni kiritasiz. Menyu nomlari vaqt o‘tishi bilan o‘zgaradi, shuning uchun aynan o‘z ekraningizdagi yozuvga qarang.

Telegram alohida holat: Telegram’ning ikki bosqichli tekshiruvi kod generatoriga emas, siz o‘ylab topgan parol va tiklash email’iga tayanadi. Shuning uchun Authenticator’ga Telegram qo‘shilmaydi; Telegram uchun parol va email’ni jamoa parol menejerida saqlang.

## Google Authenticator for PC, online va extension: bormi

Google’ning rasmiy yordam sahifasida ilova faqat Android va iPhone/iPad uchun tasvirlangan. Kompyuter uchun “Google Authenticator” deb ataluvchi brauzer kengaytmalari va onlayn saytlar boshqa kompaniyalarniki, Google bilan aloqasi yo‘q. Ularga QR kodning maxfiy kalitini kiritish — kalitni begonaga topshirish demakdir.

Agar kodlar kompyuterda kerak bo‘lsa, ishonchli yo‘l: parol menejeri (u kodlarni saqlashi mumkin, rejasi va narxini rasmiy saytda tekshiring) yoki telefon ekranidan o‘qish. Parol menejerlari haqida: [1Password](/blog/1password-biznes-uchun/) va [Bitwarden](/blog/bitwarden-biznes-uchun/).

## Kodlar bulutga sinxronlanadi: foyda va xavf

Rasmiy sahifaga ko‘ra, Google akkauntingizga kirib, kodlarni barcha qurilmalaringizda sinxronlashingiz mumkin (Android’da 6.0, iOS’da 4.0 va undan yangi versiya). Google kodlar uzatishda ham, saqlashda ham shifrlanishini yozadi. Telefon almashganda bu qulay: yangi telefonda akkauntga kirasiz va kodlar tushadi.

Ilovada “Use without an account” (akkauntsiz ishlatish) rejimi ham bor: bunda kodlar faqat shu qurilmada turadi va boshqa qurilmalarda mavjud bo‘lmaydi. Rasmiy matnda ta’kidlanadi: akkauntdagi kodlarni shu rejimga o‘tkazsangiz, ular Google akkauntlaringizdan o‘chadi.

Kompaniya nuqtai nazaridan xavf shu: agar xodim reklama kabineti kodlarini o‘zining shaxsiy Google akkauntiga sinxronlasa, kabinet 2FA’si shu xodimning akkauntiga bog‘lanib qoladi. U ketsa, kod ham u bilan ketadi. Shu sababli kodlar kompaniya akkauntida yoki egasining nazoratidagi vositada turishi kerak.

## Yangi telefonga qanday o‘tkaziladi

Eng ko‘p yo‘qotish telefon almashtirishda bo‘ladi. Eski telefonni topshirishdan oldin quyidagini qiling:

1. Yangi telefonga Google Authenticator’ni o‘rnating va “Get Started” bosing.
2. Google akkauntingizga kiring: kodlar sinxron bo‘lsa, ular o‘zi tushadi.
3. Akkauntsiz ishlatgan bo‘lsangiz, eski telefonda Menu → Transfer codes → Export codes orqali QR yarating (qurilma ochilishini so‘raydi).
4. Yangi telefonda Menu → Transfer codes → Import codes orqali QR’ni skanerlang.
5. Har bir muhim xizmatga (Meta, Google, domen) yangi telefondan kirib, kod ishlashini tekshiring.
6. Faqat shundan keyin eski telefonni tozalang.

Bu qadamlar rasmiy yordamdagi tartibga mos: [kodlarni ko‘chirish](https://support.google.com/accounts/answer/1066447).

## Google Authenticator kodi ishlamasa nima qilish kerak

Eng keng tarqalgan sabab — telefon vaqti. Rasmiy yordamga ko‘ra, 7.0 versiyada vaqtni tuzatish sozlamasi olib tashlangan: ilova telefonning operatsion tizimidagi vaqtdan foydalanadi. Demak, yechim bitta: telefonning sana va vaqtini “avtomatik” rejimga qo‘ying va kodni qayta kiriting.

Ikkinchi sabab — kodni kechikib kiritish: kod almashib ketadi, yangisini kuting. Uchinchisi — bir nechta akkaunt: ilovada bir xil nomli ikki yozuv bo‘lsa, xato kodni olasiz. Yozuvlarga aniq nom bering (“Meta reklama — Level”, “Domen — registrator”). Ilovada nomni tahrirlash mumkin, rasmiy sahifada bu qadam ham tasvirlangan.

## Zaxira kodlar va telefon yo‘qolsa

Google akkaunti uchun rasmiy yordam zaxira (backup) kodlarni beradi: har biri 8 xonali, har biri faqat bir marta ishlaydi, yangi to‘plam yaratsangiz eskisi o‘chadi. Ularni chop etish yoki yuklab olish mumkin: [zaxira kodlar](https://support.google.com/accounts/answer/1187538). Boshqa xizmatlar ham odatda tiklash kodlarini beradi, ularni ham saqlang.

Telefon yo‘qolsa tartib shunday: boshqa qurilmadan Google akkauntga kiring, kodlar sinxron bo‘lsa yangi telefonga tushiring; sinxron bo‘lmasa zaxira kodlardan foydalaning; Meta kabineti uchun esa Business portfolio’dagi boshqa administrator kirishni tiklashi mumkin. Shu uchun kabinetda kamida ikkita administrator bo‘lishi kerak: [Meta biznes portfeli](/blog/meta-business-portfolio/) maqolasida rollar yozilgan.

## Reklama kabineti 2FA’si kimda turadi: kompaniya qoidasi

Kodni “kimning telefonida” deb hal qilmaslik kerak: u yozma qoida bo‘lishi lozim. Quyidagi jadval 5–10 kishilik kompaniya uchun namuna.

| Aktiv | 2FA egasi | Zaxira | Tekshiruv |
|---|---|---|---|
| Meta Business portfolio (administrator) | Egasi va 2-administrator | Tiklash kodlari seyfda | Oyda bir marta |
| Reklama kabineti (xodim roli) | Xodimning shaxsiy kirishi, parolsiz taklif | Administrator tiklaydi | Xodim ketganda darhol |
| Instagram biznes akkaunt | Egasining telefoni | Tiklash kodlari | Chorakda bir marta |
| Domen/registrator | Egasi | Zaxira kodlar | Yilda 2 marta |
| Kompaniya Google akkaunti | Egasi + 2-administrator | Zaxira kodlar | Oyda bir marta |

Qoida: kabinetga kirish parolini va kodni xodimga berish o‘rniga, uni Business portfolio’ga alohida rol bilan qo‘shing. Xodim ketganda rolni olib tashlaysiz, parolni almashtirish shart emas.

## Shartli misol: 8 kishilik jamoada kodlarni ko‘chirish

Shartli misol: kompaniyada 8 xodim, 6 ta muhim kirish (Meta Business, ikkita reklama kabineti, Instagram, Google akkaunti, domen). Barcha kodlar bitta xodimning telefonida turibdi, u ishdan ketadi.

| Holat | Qadamlar | Vaqt (shartli) |
|---|---|---|
| Qoida yo‘q, kodlar xodim telefonida | Har bir xizmatda tiklash so‘rovi, hujjat yuborish, kutish | 3–7 kun |
| Qoida bor, 2 administrator | Ikkinchi administrator rolni tiklaydi, yangi kod ulanadi | 1–2 soat |

Agar kuniga $40 reklama byudjeti 3 kunga to‘xtasa, bu $120 reklama imkoniyati (kabinet ishlamagani uchun lidlar kelmagan kunlar). Eng qimmati pul emas: kampaniya o‘rganish bosqichi qayta boshlanadi. Shu sababli oddiy 30 daqiqalik ish — kodlarni ro‘yxatga olish va ikkinchi administratorni belgilash — oldindan bajarilgani ma’qul.

Ro‘yxat shunday ko‘rinadi: xizmat nomi, qaysi email/telefon bog‘langan, kod qaysi qurilmada, zaxira kodlar qayerda, oxirgi tekshiruv sanasi. Parol va kodlarning o‘zini jadvalga yozmang: jadvalda faqat “qayerda turadi” degan ma’lumot bo‘lsin.

## SMS, ilova va parol menejeri kodlari: neytral taqqoslash

| Mezon | SMS kod | Authenticator ilovasi | Parol menejeridagi kod |
|---|---|---|---|
| Internet kerakmi | Aloqa kerak | Yo‘q | Odatda sinxron uchun ha |
| Telefon raqami almashsa | Kirish yo‘qoladi | Ta’sir qilmaydi | Ta’sir qilmaydi |
| Jamoada ulashish | Qiyin | Qiyin (bitta telefon) | Mumkin, ruxsatlar bilan |
| Xodim ketsa | Raqam almashtiriladi | Kodlarni qayta qo‘yish kerak | Ruxsat olib tashlanadi |
| Xavfi | SIM almashtirish, kechikish | Telefon yo‘qolishi | Menejer akkaunti buzilishi |

Aniq xulosa: yakka foydalanuvchiga ilova yetarli; ko‘p kishi kirishi kerak bo‘lgan kabinetlarga rolli kirish (Business portfolio) va jamoa parol menejeri qulayroq.

## Level Marketing tajribasi: reklama kabinetining kaliti kimda bo‘lishi kerak

Biz — Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz, 30 dan ortiq brend bizga ishonadi va Meta reklama kabinetlarida 600 000 dollardan ko‘p byudjetni boshqarganmiz. Shu hajmda bitta oddiy narsa aniq: kirish masalasi reklama natijasiga to‘g‘ridan-to‘g‘ri ta’sir qiladi.

Kabinetga kira olmay qolgan kunda reklama ham, lidlar ham to‘xtaydi. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lid-forma reklamasi): ta’limda $1,59, klinika va tibbiyotda $0,49, B2B va ishlab chiqarishda $1,89. Bu reklama raqamlari, sotuv emas. Shartli hisob: kuniga $30 byudjet bilan bir kunlik to‘xtash taxminan shuncha lidni yo‘qotish degani.

| Soha | O‘rtacha lid narxi | Shartli: $30/kun byudjetda 1 kunlik lidlar |
|---|---|---|
| Ta’lim | $1,59 | ≈ 19 ta |
| Tibbiyot | $0,49 | ≈ 61 ta |
| B2B va ishlab chiqarish | $1,89 | ≈ 16 ta |

Bundan amaliy qoidalar:

- Reklama boshlanishidan oldin, brif bosqichida, kabinet administratori kim ekanini va 2FA qayerda turishini yozib qo‘ying. Bu jarayonimizning 1-qadami (brif, “A nuqta”) bilan birga bajariladigan ish.
- Agentlikka parol va kod emas, Business portfolio’da rol bering: rolni istalgan vaqtda olib tashlaysiz.
- Lidga 30 daqiqa ichida javob berish qoidasi kabinet ishlab turganda foyda beradi; kabinet yopiq bo‘lsa, bu qoidaning ma’nosi qolmaydi.

Kirish tuzilmangiz va reklama akkauntlaringiz xavfsizligini birga ko‘rib chiqamiz: [bepul audit uchun ariza qoldiring](/ariza/).

## Savol-javob

### Google Authenticator for PC bormi?

Rasmiy yordam sahifasida ilova faqat Android va iPhone/iPad uchun tasvirlangan. Kompyuter uchun “Google Authenticator” deb nomlangan kengaytma yoki onlayn sayt Google’niki emas: ularga maxfiy kalitni kiritmang.

### Google Authenticator kodi “noto‘g‘ri” desa nima qilish kerak?

Telefonning sana va vaqtini avtomatik rejimga qo‘ying: 7.0 versiyada ilova operatsion tizim vaqtidan foydalanadi. Keyin yangi kodni kiriting.

### Telefon yo‘qolsa, kodlar yo‘qoladimi?

Kodlar Google akkauntiga sinxronlangan bo‘lsa, yo‘q: yangi telefonda akkauntga kirasiz. Akkauntsiz rejimda esa kodlar faqat qurilmada turadi, shuning uchun zaxira kodlarni oldindan saqlang.

### Telegram’ni Authenticator’ga qo‘shsa bo‘ladimi?

Yo‘q: Telegram’ning ikki bosqichli tekshiruvi parol va tiklash email’iga tayanadi. Uni jamoa parol menejerida saqlang.

## Xulosa

Authenticator — bepul va oddiy himoya, lekin u faqat tashkiliy qoida bilan ishlaydi: kodlar kompaniya nazoratida turishi, zaxira kodlar saqlanishi va kabinetda kamida ikkita administrator bo‘lishi kerak. Telefon almashtirishdan oldin kodlarni ko‘chiring, ketgan xodimning rolini darhol olib tashlang. Akkaunt xavfsizligini tekshirishda yordam kerak bo‘lsa, Level Marketing bepul auditini so‘rang. Umumiy xavfsizlik qoidalari: [Biznes akkaunt xavfsizligi](/blog/biznes-akkaunt-xavfsizligi/).

## Shu mavzuda yana

- [1Password nima: jamoa uchun parol menejeri, narx va ruxsatlar](/blog/1password-biznes-uchun/)
- [Bitwarden nima: jamoa uchun parol menejeri, narx va qoidalar](/blog/bitwarden-biznes-uchun/)
- [Biznes akkaunt xavfsizligi: Instagram va Telegram himoyasi](/blog/biznes-akkaunt-xavfsizligi/)
