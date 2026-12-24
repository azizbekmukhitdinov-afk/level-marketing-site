---
title: Moodle ro‘yxatdan o‘tish: akkaunt qayerdan ochiladi
description: Moodle ro‘yxatdan o‘tish bitta umumiy saytda emas: har bir universitetning o‘z tizimi bor. Akkaunt kim ochadi, Create new account, kurs kaliti va muammolar.
date: 2026-12-24
slug: moodle-royxatdan-otish
type: article
tags: Moodle, ro‘yxatdan o‘tish, universitet, masofaviy ta’lim
key: moodle-royxatdan-otish
rubric: biznes
cohort: reach
---

Moodle’da hamma uchun yagona ro‘yxatdan o‘tish sayti yo‘q. Moodle — dastur, uni har bir universitet, maktab yoki o‘quv markazi o‘z serveriga o‘rnatadi ([moodle.org](https://moodle.org)). Akkaunt muassasangiz saytida ochiladi: ko‘pincha login va parolni administrator beradi, ba’zi saytlarda esa **Create new account** tugmasi bor.

Biz Moodle yoki biror o‘quv yurti emasmiz: bu mustaqil qo‘llanma. Parolni faqat o‘z muassasangiz sahifasida kiriting.

## Avval: akkauntni kim ochadi

| Holat | Akkaunt qanday paydo bo‘ladi |
|---|---|
| Universitet talabasi | odatda dekanat yoki IT bo‘limi beradi |
| O‘quv markazi o‘quvchisi | markaz administratori qo‘shadi |
| Ochiq kurs sayti | o‘zingiz ro‘yxatdan o‘tasiz |
| Kompaniya xodimi | o‘qitish mas’uli qo‘shadi |

Saytingiz qaysi turga kirishini kirish sahifasidan bilasiz: **Create new account** (yoki “Yangi akkaunt yaratish”) tugmasi bo‘lmasa, o‘zingiz ochib bo‘lmaydi. Tugma bormi-yo‘qligini administrator hal qiladi, buning uchun email orqali mustaqil ro‘yxatdan o‘tish yoqilgan bo‘lishi kerak ([Moodle hujjati](https://docs.moodle.org/502/en/Email-based_self-registration)).

Manzilni topish va parol bilan kirish alohida maqolada: [Moodle kirish: universitet tizimiga qanday kiriladi](/blog/moodle-kirish/).

## O‘zingiz ro‘yxatdan o‘tsangiz

1. Muassasangiz Moodle sahifasini rasmiy saytdagi havola orqali oching.
2. **Kirish** (Log in) sahifasida **Create new account** tugmasini bosing.
3. Foydalanuvchi nomi, parol, email, ism va familiyani yozing. Maydonlar saytga qarab farq qiladi.
4. Emailingizga kelgan tasdiqlash xatidagi havolani bosing.
5. Akkauntga kiring va kursni qidiring.

Tasdiqlash xati kelmasa, **Spam** papkasini ko‘ring va email to‘g‘ri yozilganini tekshiring. Administrator akkauntni qo‘lda tasdiqlashi ham mumkin. Ba’zi saytlar faqat muassasa pochtasini (domenini) qabul qiladi.

Telefonda tartib bir xil: brauzerda saytni oching. [Moodle ilovasi](https://download.moodle.org/mobile/) asosan mavjud akkaunt bilan kirish uchun, ro‘yxatdan o‘tish tugmasi sizda ko‘rinmasa, brauzerdan foydalaning.

## Akkaunt ocha olmasangiz: tayyor xabar

Dekanat yoki markaz administratoriga shu matnni yuboring:

> Assalomu alaykum. Men [ism, familiya], [guruh yoki kurs] talabasiman. Moodle akkauntim yo‘q (yoki kira olmayapman). Emailim: [email]. Login berishingizni yoki akkauntimni tekshirishingizni so‘rayman.

Xabarda parol yozmang. Akkaunt avvaldan ochilgan bo‘lsa, yangisini yaratishga urinmang: parolni tiklash havolasi yetarli.

## Akkaunt bor, kurs yo‘q: yozilish kaliti

Ro‘yxatdan o‘tish akkaunt ochadi, kursga kiritmaydi. Kurs sahifasida **Enrol me in this course** (“Kursga yozilish”) tugmasi chiqsa, bosing. Kalit so‘rasa (enrolment key), uni o‘qituvchi beradi; bu parolingiz emas ([Self enrolment](https://docs.moodle.org/502/en/Self_enrolment)). Tugma ham, kalit ham bo‘lmasa, o‘qituvchidan sizni guruhga qo‘shishni so‘rang.

## Level Marketing tajribasi: birinchi kirish ham sotuvning davomi

Level Marketing — Toshkentdagi marketing agentligi, ta’lim sohasida 25 dan ortiq loyiha bilan ishlaganmiz. Reklama kabinetlarimiz bo‘yicha Toshkentda ta’lim arizasi o‘rtacha 1,27 dollar, viloyatlarda 2,13 dollar; bu reklama raqami, sotuv emas.

Bundan xulosa: ariza bergan odamni platforma oldida yo‘qotmang. Moodle’da mustaqil ro‘yxatdan o‘tish yoqilsa, o‘quvchi email tasdiqlashda qoqilishi mumkin. Kichik markaz uchun maslahat: akkauntni o‘zingiz yarating, login bilan bitta rasmli yo‘riqnoma yuboring va o‘sha kuni kirganini so‘rang. Reklamadan o‘qishgacha bo‘lgan yo‘lingizni birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

## O‘qituvchi yoki administrator: foydalanuvchi qo‘shish

Foydalanuvchilarni bittalab qo‘shish yoki CSV fayl bilan yuklash mumkin: **Site administration → Users** bo‘limida. CSV’ning majburiy ustunlari — `username, firstname, lastname, email` ([Upload users](https://docs.moodle.org/502/en/Upload_users)). Parol sozlamasiga qarab `password` ustuni ham kerak bo‘lishi mumkin.

Namuna (shartli):

```
username,firstname,lastname,email
aziza.k,Aziza,Karimova,aziza@example.com
bek.t,Bek,Toshev,bek@example.com
```

Avval 2–3 ta qator bilan sinang. O‘z tizimingizni o‘rnatmoqchi bo‘lsangiz: [Moodle nima: o‘quv markazi uchun narx va o‘rnatish](/blog/moodle-biznes-uchun/).

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| “Create new account” yo‘q | mustaqil ro‘yxatdan o‘tish o‘chirilgan | administratorga yozing |
| Xat kelmaydi | spam yoki xato email | spamni ko‘ring, administratorga ayting |
| “Email allaqachon band” | akkaunt avval ochilgan | parolni tiklash havolasidan foydalaning |
| Kurs ko‘rinmaydi | kursga yozilmagansiz | kalit yoki o‘qituvchi |
| Parol qabul qilinmaydi | talablarga mos emas | uzunroq, harf va raqamli parol tanlang |

## Soxta sahifadan ehtiyot bo‘ling

Telegram’da kelgan “Moodle ro‘yxatdan o‘ting” havolasini bosmang, manzilni universitet saytidan oling. Moodle ro‘yxatdan o‘tishda pasport, karta yoki SMS kodni odatda so‘ramaydi; so‘rasa, dekanatdan tasdiqlang. “Test javoblari” va “avtomatik yozib beraman” botlariga login bermang. Agar parolni begona sahifaga kiritgan bo‘lsangiz, darhol almashtiring va administratorga xabar bering. Umumiy kompyuterda parolni saqlamang.

## moodle.org akkaunti bilan adashtirmang

moodle.org saytidagi ro‘yxatdan o‘tish Moodle hamjamiyati uchun. U universitetingiz kurslariga kirish bermaydi va u yerdagi parol universitet tizimida ishlamaydi.

## Savol-javob

### Moodle’da ro‘yxatdan o‘tish bepulmi?

Akkaunt ochish uchun o‘quv yurtlari odatda pul olmaydi; pullik kurs bo‘lsa, shart muassasaga bog‘liq.

### Foydalanuvchilarni qanday ro‘yxatdan o‘tkazaman?

Administrator sifatida bittalab yoki CSV bilan **Users** bo‘limida qo‘shasiz.

### Moodle BGEU, MSLU kabi universitetlarda qanday ro‘yxatdan o‘tiladi?

Har birining o‘z qoidasi bor. O‘sha universitet rasmiy saytidagi Moodle yo‘riqnomasini oching yoki dekanatdan so‘rang.

## Shu mavzuda yana

- [Moodle kirish: universitet tizimiga qanday kiriladi](/blog/moodle-kirish/)
- [Moodle nima: o‘quv markazi uchun narx, o‘rnatish, TZ namunasi](/blog/moodle-biznes-uchun/)
- [HEMIS kirish: talaba va o‘qituvchi uchun login yo‘li](/blog/hemis-kirish/)
