---
title: A/B va multivariant test: qaysi birini qachon tanlash kerak
description: A/B test va multivariant test farqi: har biri qancha trafik talab qiladi, landing sahifa va reklama xabarlarida qaysi birini tanlash, hisob formulasi va misol.
date: 2026-11-30
slug: ab-va-multivariant-test
type: article
tags: ab test, multivariant test, landing sahifa, konversiya, marketing tahlili
key: ab-va-multivariant-test
rubric: biznes
---

A/B test — bu bitta elementning ikki varianti auditoriyaning tasodifiy yarmlariga ko‘rsatilib, qaysi biri yaxshiroq natija berishi solishtiriladigan tajriba. Multivariant test esa bir vaqtda bir nechta elementni (sarlavha, rasm, tugma) o‘zgartirib, ularning barcha kombinatsiyalarini sinaydi. Ikkalasi ham «qaysi variant yaxshi» degan savolga javob beradi, lekin trafik talabi bir necha barobar farq qiladi. Quyida qachon qaysi birini tanlash, qancha tashrif kerakligi va O‘zbekistondagi kichik biznes uchun amaliy qoidalar.

## Asosiy farq

| | A/B test | A/B/n test | Multivariant test |
|---|---|---|---|
| Nima o‘zgaradi | Bitta element yoki butun sahifa | Bitta element, 3–4 variant | Bir nechta element bir vaqtda |
| Variantlar soni | 2 | 3–4 | Kombinatsiyalar ko‘paytmasi (masalan, 3 × 2 × 2 = 12) |
| Javob beradigan savol | «Qaysi biri yaxshiroq?» | «Bir nechta g‘oyadan eng yaxshisi qaysi?» | «Qaysi element qancha ta’sir qiladi va ular qanday birga ishlaydi?» |
| Trafik talabi | Eng kam | O‘rtacha | Eng ko‘p |
| Kimga mos | Deyarli har kimga | O‘rtacha trafikli sayt va reklama | Oyiga yuz minglab tashrifli sayt |

Muhim nuance: A/B test «bitta kichik element» bilan cheklanmaydi. Ikki butunlay boshqa landing sahifani solishtirish ham A/B test. Kichik trafikda aynan shunday katta farqli variantlarni sinash foydaliroq.

## Nega multivariant test ko‘p trafik talab qiladi

Har bir variant o‘z ishonchli natijasi uchun yetarli tashrif olishi kerak. Statistikada keng qo‘llaniladigan taxminiy formula (95% ishonch, 80% quvvat) bir variant uchun kerakli tashriflar sonini beradi:

**n ≈ 16 × p × (1 − p) ÷ d²**

Bu yerda p — hozirgi konversiya, d — siz sezmoqchi bo‘lgan farq (mutlaq qiymatda). Bu taxminiy hisob; aniq hisob uchun onlayn tanlama kalkulyatorlaridan foydalaning.

Formuladan ikkita xulosa chiqadi. Birinchisi: kichik farqni sezish juda qimmat — farq ikki marta kichraysa, kerakli trafik to‘rt marta oshadi. Ikkinchisi: multivariant testda kerakli trafik kombinatsiyalar soniga ko‘paytiriladi. 12 kombinatsiya — A/B testdan olti marta ko‘p tashrif.

## Shartli misol: o‘quv markazi landing sahifasi

Shartli misol. Ingliz tili o‘quv markazining landing sahifasiga kuniga 300 kishi reklamadan keladi, sahifa konversiyasi 4% — kuniga 12 ta ariza. Sahifa va uning bloklari haqida [landing sahifa tuzilmasi](/blog/landing-sahifa/) maqolasida batafsil yozganmiz.

Jamoa uchta element bo‘yicha g‘oyalar to‘pladi: 3 xil sarlavha, 2 xil rasm, 2 xil forma tugmasi. Bu 12 kombinatsiya.

| Stsenariy | Bir variantga kerak | Variantlar | Jami tashrif | Kuniga 300 tashrifda muddat |
|---|---|---|---|---|
| A/B, 4% → 5% ni sezish | 6 144 | 2 | 12 288 | ~41 kun |
| Multivariant, 4% → 5% | 6 144 | 12 | 73 728 | ~246 kun |
| A/B, 4% → 6% ni sezish | 1 536 | 2 | 3 072 | ~10 kun |
| Multivariant, 4% → 6% | 1 536 | 12 | 18 432 | ~61 kun |

Hisob: 16 × 0,04 × 0,96 ÷ 0,01² = 6 144; d = 0,02 bo‘lsa — 1 536.

Xulosa: bunday trafikda multivariant test amalda bajarib bo‘lmaydi — sakkiz oy davomida taklif, mavsum va narxlar o‘zgaradi. To‘g‘ri yo‘l: eng katta ta’sir qilishi mumkin bo‘lgan bitta g‘oyani (masalan, sarlavhadagi taklif: «Bepul daraja testi» va «Birinchi oy 30% chegirma») A/B bilan sinash va 4% dan kamida 6% ga sakrashni kutish mumkin bo‘lgan jasur variant tanlash.

## Trafikka qarab nimani tanlash

| Oyiga tashrif (yoki reklama auditoriyasi) | Nima qilish mumkin | Nimadan qochish kerak |
|---|---|---|
| 3 000 gacha | Katta farqli A/B: boshqa taklif, boshqa sahifa, boshqa forma | Tugma rangi va mayda matn testlari |
| 3 000–20 000 | Har oy bitta A/B, ba’zan 3 variantli A/B/n | Multivariant |
| 20 000–100 000 | Muntazam A/B, ehtiyotkorlik bilan 4 kombinatsiyali kichik multivariant | 10+ kombinatsiya |
| 100 000 dan ko‘p | To‘liq multivariant, elementlar o‘zaro ta’sirini o‘rganish | Bir vaqtda bir-birini kesadigan testlar |

Qoida oddiy: trafik qancha kam bo‘lsa, variantlar orasidagi farq shuncha katta bo‘lishi kerak.

## Landing sahifada nimani birinchi sinash kerak

Ta’sir kuchi bo‘yicha taxminiy tartib:

- **1.** Taklif: nima va qanday shartda berilyapti (bepul konsultatsiya, chegirma, kafolat).
- **2.** Sarlavha va birinchi ekran: odam 3 soniyada nimani tushunadi.
- **3.** Forma: maydonlar soni va savollar. Bu yerda ariza soni va sifati o‘rtasida muvozanat bor — [lid-forma savollari](/blog/lid-forma-savollari/) haqidagi maqolaga qarang.
- **4.** Ishonch elementlari: sharhlar, natijalar, litsenziya.
- **5.** Dizayn detallari: rang, rasmlar, tugma matni.

Konversiya to‘g‘ri hisoblanayotganini avval tekshiring: [konversiya nima va qanday hisoblanadi](/blog/konversiya-nima/). Noto‘g‘ri o‘lchangan konversiyada eng yaxshi test ham yolg‘on natija beradi.

## Reklama xabarlari va kreativlar uchun

Reklamada test tashrif emas, auditoriya va byudjet bilan cheklanadi. Meta Ads Manager’da A/B test vositasi auditoriyani variantlar orasida bo‘ladi, shunda bir odam ikkala variantni ko‘rmaydi; kreativlar testini qanday qurish — [kreativlar uchun A/B test](/blog/kreativlar-ab-test/) maqolasida.

Google Ads’da eksperimentlar asl kampaniya trafigi va byudjetining bir qismini oladi; siz qancha foiz berishni tanlaysiz. Qidiruv kampaniyalarida bo‘linish cookie yoki qidiruv bo‘yicha bo‘lishi mumkin, bir vaqtda faqat bitta eksperiment ishlaydi ([Google Ads yordami](https://support.google.com/google-ads/answer/6261395)).

Telegram va SMS xabarlarida esa testni o‘zingiz qurasiz: mijozlar bazasini tasodifiy ikki qismga bo‘ling (masalan, telefon raqamining oxirgi raqami juft yoki toq), har biriga bitta xabar yuboring va CRM’da sotuvlarni solishtiring. Har bir xabardagi chaqiruv — sayt havolasi yoki ariza formasi, shunda natija to‘liq kuzatiladi.

Reklamada multivariant mantiq ko‘pincha avtomatlashtirilgan: platformalar bir nechta sarlavha va rasmni o‘zlari kombinatsiya qiladi. Bu qulay, lekin u test emas — algoritm byudjetni tezda bitta variantga yo‘naltiradi, qolganlari teng imkoniyat olmaydi.

## Test qoidalari

- **Bitta asosiy metrika.** Oldindan tanlang: ariza, sifatli ariza yoki sotuv. Sakkiz metrikani kuzatsangiz, ulardan biri tasodifan «g‘olib» chiqadi.
- **To‘liq haftalar.** Dushanba va shanba auditoriyasi farq qiladi; testni 7 kunlik sikllar bilan yuriting.
- **Oldindan muddat.** Kerakli hajmni hisoblang va unga yetmaguncha to‘xtatmang. Har kuni qarab, birinchi «farq»da to‘xtatish — yolg‘on g‘olibga eng ko‘p olib keladigan xato.
- **Guruhlar nisbatini tekshiring.** 50/50 rejalangan bo‘lsa-yu, 58/42 chiqsa, bo‘linishda texnik xato bor — natijaga ishonmang.
- **Sotuvgacha kuzating.** Arzon arizalar beradigan variant sifatsiz arizalar ham berishi mumkin. Har bir testni gipotezalar jurnaliga yozing — usul [marketing gipotezalari](/blog/marketing-gipotezalari/) maqolasida.

## Keng tarqalgan xatolar

- **Kam trafikda multivariant test.** Natija oylab kutiladi va baribir noaniq bo‘ladi.
- **Mayda o‘zgarishlarni sinash.** 300 tashrifli kunda tugma rangi farqini sezib bo‘lmaydi.
- **Bir vaqtda bir nechta test.** Landing va reklama bir vaqtda o‘zgarsa, qaysi biri ta’sir qilganini bilib bo‘lmaydi.
- **A/B testni lift test bilan aralashtirish.** A/B «qaysi variant yaxshi»ni ko‘rsatadi, «reklama umuman kerakmi»ni emas. Bu savol uchun [inkrementallik va lift test](/blog/inkrementallik-lift-test/) kerak.

## Savol-javob

### A/B test uchun minimal qancha ariza kerak?

Aniq raqam konversiya va kutilgan farqqa bog‘liq. Amaliy yo‘riqnoma: har bir variantda kamida bir necha o‘nlab maqsadli harakat bo‘lmasa, natija tasodifga juda yaqin. Yuqoridagi formula bilan hisoblang.

### Multivariant test o‘rniga bir nechta A/B testni ketma-ket qilish mumkinmi?

Ha, kichik trafikda bu eng to‘g‘ri yo‘l. Kamchiligi — elementlar o‘zaro qanday ta’sir qilishini ko‘rmaysiz, lekin kichik biznes uchun bu odatda muhim emas.

### Test muddati qancha bo‘lishi kerak?

Kerakli hajmga yetguncha va kamida bitta to‘liq hafta. Bir-ikki oydan oshsa, gipotezani jasurroq qiling yoki trafikni ko‘paytiring.

### G‘olib variantni darhol 100% ga qo‘yish kerakmi?

Ha, lekin keyingi 2–4 hafta natijani kuzating. Ba’zan «yangilik effekti» o‘tgach farq kichrayadi.

## Xulosa

A/B test deyarli har qanday biznesga mos, ayniqsa katta farqli variantlar bilan. Multivariant test esa juda ko‘p trafikni talab qiladi va O‘zbekistondagi ko‘pchilik kichik saytlar uchun amaliy emas. Avval trafikni hisoblang, keyin test turini tanlang. Sayt yoki reklamangizda qaysi testdan boshlash kerakligini aniqlamoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Reklama kreativlari uchun A/B test: qanday o‘tkaziladi](/blog/kreativlar-ab-test/)
- [Inkrementallik va lift test: sotuv reklamasiz ham bo‘larmidi?](/blog/inkrementallik-lift-test/)
- [Landing sahifa: ariza olib keladigan tuzilma](/blog/landing-sahifa/)
