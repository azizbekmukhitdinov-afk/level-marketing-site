---
title: Xavfsizlik zaxirasi nima: formulasi va hisoblash
description: Xavfsizlik zaxirasi nima, talab va yetkazib berish tebranishidan hisoblash formulalari, so‘mdagi misol, qayta buyurtma nuqtasi va xatolar.
date: 2026-12-26
slug: xavfsizlik-zaxirasi-nima
type: article
tags: xavfsizlik zaxirasi, ombor, qayta buyurtma, talab
key: xavfsizlik-zaxirasi-nima
rubric: biznes
cohort: biz2
---
Xavfsizlik zaxirasi — talab kutilganidan yuqori chiqsa yoki yetkazib berish kechiksa, tovarsiz qolmaslik uchun ushlanadigan qo‘shimcha qoldiq. Oddiy ko‘rinishda: (eng katta kunlik sotuv × eng uzun yetkazish muddati) − (o‘rtacha kunlik sotuv × o‘rtacha muddat). U qayta buyurtma nuqtasining bir qismidir.

## Nima uchun kerak

Zaxira bo‘lmasa, mashhur tovar tugaydi va mijoz boshqa joyga ketadi. Zaxira ortiqcha bo‘lsa, pul javonda yotadi, ayrim tovar eskiradi. Maqsad — ikkisi o‘rtasidagi oqilona chegara.

## Oddiy formula va misol

Shartli misol, qadoqlangan choy:

| Ko‘rsatkich | Qiymat |
|---|---|
| O‘rtacha kunlik sotuv | 20 dona |
| Eng katta kunlik sotuv | 30 dona |
| O‘rtacha yetkazish muddati | 7 kun |
| Eng uzun yetkazish muddati | 10 kun |
| Bir dona tannarxi | 25 000 so‘m |

Xavfsizlik zaxirasi = 30 × 10 − 20 × 7 = 300 − 140 = **160 dona**. Bu pulda 160 × 25 000 = 4 000 000 so‘m.

Qayta buyurtma nuqtasi = o‘rtacha talab × muddat + zaxira = 20 × 7 + 160 = **300 dona**. Qoldiq 300 donaga tushganda yangi buyurtma beriladi.

## Statistik formula

Ma’lumot yetarli bo‘lsa, aniqroq variant:

**SS = z × σ_talab × √L**

z — xizmat darajasi koeffitsiyenti, σ — kunlik talabning standart chetlanishi, L — yetkazish muddati (kunda). Bu formula muddat barqaror va talab taxminan normal taqsimlangan holatga mos.

| Xizmat darajasi | z |
|---|---|
| 90% | 1,28 |
| 95% | 1,65 |
| 98% | 2,05 |
| 99% | 2,33 |

Yuqoridagi misolda σ = 5 dona, L = 7 kun bo‘lsa, 95% darajada SS = 1,65 × 5 × 2,65 ≈ 22 dona. Oddiy usul bilan farqi katta: u eng yomon holatlar birga kelishini taxmin qiladi, statistik usul esa ehtimolni hisoblaydi. Yetkazish muddati ham tebransa, bu formula yetmaydi.

## Qaysi usulni tanlash

| Holat | Usul |
|---|---|
| Ma’lumot kam, tovar muhim | Oddiy formula |
| 3–6 oylik kunlik sotuv bor | Statistik formula |
| Muddat beqaror, import | Ikkala tebranishni hisobga olish yoki zaxirani qo‘lda oshirish |
| Arzon va ortiqcha saqlasa bo‘ladi | Sodda qoida: bir necha kunlik sotuv |

Talab barqarorligini [XYZ tahlil nima: formulasi va Excel’da hisoblash](/blog/xyz-tahlil-nima/) orqali aniqlang.

## Xizmat darajasi va pul

Darajani 95% dan 99% ga ko‘tarish zaxirani sezilarli oshiradi: z 1,65 dan 2,33 ga chiqadi, ya’ni taxminan 40% ko‘proq. Shuning uchun yuqori darajani faqat eng muhim va foydali tovarlarga bering.

## Level Marketing tajribasi: reklamadan oldin zaxirani tekshiring

Biz Toshkentda 3 yildan beri ishlaydigan marketing agentlikmiz, Meta reklama kabinetlarida 600 000 dollardan ortiq byudjet boshqarganmiz. Reklama ishlasa, talab odatdagi tebranishdan tez chiqib ketishi mumkin, shuning uchun aksiya davrida odatiy xavfsizlik zaxirasi yetmaydi.

Elektronika va asbob do‘konlarida reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi $0,39 — arizalar arzon va tez keladi. Bu ariza narxi, sotuv emas. Maslahatimiz: kampaniya boshlashdan oldin omborda necha kunlik sotuvga tovar borligini hisoblang, ta’minotchidan muddatni yozma oling va qoldiq tugasa reklamani to‘xtatadigan mas’ulni belgilang. Reklama rejangizni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Bu tekshiruv yarim soat oladi, ammo behuda ketgan byudjet va xafa mijozlardan asraydi.

Mas’ul ismini zaxira jadvaliga ham yozib qo‘ying, shunda signal egasiz qolmaydi va qaror tez qabul qilinadi.

## Amaliy tartib

1. Muhim tovarlar ro‘yxatini tuzing.
2. Kunlik sotuv va yetkazish muddatini kamida uch oy yozing.
3. Formulani tanlang va qoldiq chegarasini belgilang.
4. Qoldiq chegaraga tushsa, xabar beradigan jadval shartini qo‘ying.
5. Har chorakda qayta hisoblang, ta’minotchi o‘zgarsa darhol.

Excel’da: statistik usul uchun `=1.65*STDEV.S(B2:B91)*SQRT(7)`, qayta buyurtma uchun `=AVERAGE(B2:B91)*7+H2`.

## Ko‘p uchraydigan xatolar

Tovar tugagan kunlarni nol sotuv deb olish; yetkazish muddatini ta’minotchi va’dasi bo‘yicha yozish, haqiqiy kunlarni emas; bayram va aksiyani hisobga olmaslik; hamma tovarga bir xil zaxira qo‘yish. Muddatni har buyurtmada sanab yozib boring — bir necha oydan keyin haqiqiy raqam chiqadi.

## Importdagi tovar uchun ehtiyot choralar

Chetdan olinadigan mahsulotda muddat bir necha bosqichdan iborat: ishlab chiqarish, jo‘natish, chegara va bojxona, ombor qabul qilishi. Har bosqich alohida cho‘zilishi mumkin. Shuning uchun so‘nggi buyurtmalar bo‘yicha haqiqiy kunlarni yozib chiqing va eng uzun holatni hisobga oling. Shartli misol: o‘rtacha muddat 30 kun, eng uzuni 45 kun, kunlik sotuv 10 dona, eng kattasi 14 dona bo‘lsa, oddiy formula 14 × 45 − 10 × 30 = 330 dona beradi. Bu katta mablag‘, shuning uchun uni faqat muhim tovarlarga qo‘llang yoki zaxira ta’minotchi toping.

## Zaxirani kamaytirish yo‘llari

Zaxira — noaniqlik uchun to‘lov, demak noaniqlik kamaysa, u ham kamayadi:

| Harakat | Natija |
|---|---|
| Ta’minotchi bilan muddatni yozma kelishish | Kechikish kamayadi |
| Tez-tez, kichik partiyada buyurtma | Javondagi pul kamayadi |
| Ikkinchi ta’minotchi | Uzilish xavfi pasayadi |
| Aksiyani omborga oldindan aytish | Kutilmagan sakrash bo‘lmaydi |
| Qoldiqni har kuni yangilash | Kech qolgan buyurtma kamayadi |

Har o‘zgarishdan keyin hisobni yangilang. Qoldiq ma’lumoti noto‘g‘ri bo‘lsa, eng yaxshi formula ham yordam bermaydi, shuning uchun davriy sanoqni bekor qilmang.

## Zaxira yetarli ekanini qanday bilish mumkin

Ikki ko‘rsatkichni oyma-oy kuzating. Birinchisi — tovar tugab qolgan kunlar soni: u ko‘paysa, chegara past. Ikkinchisi — zaxiraga umuman tegilmagan oylar: ular uzoq davom etsa, qoldiq ortiqcha bo‘lishi mumkin. Shartli misol: olti oy davomida choy qoldig‘i 160 donadan pastga tushmagan bo‘lsa, zaxirani bosqichma-bosqich kamaytirib sinash mumkin. Birdan yarmiga qisqartirmang, o‘n-yigirma foizdan boshlang va natijani keyingi buyurtmadan so‘ng tekshiring.

## Yozuvni nimadan boshlash kerak

Hozircha ma’lumot bo‘lmasa, oddiy jadval oching: sana, tovar, sotilgan dona, qoldiq, buyurtma berilgan va kelgan kun. Bir oyda birinchi taxmin, uch oyda ancha ishonchli raqam chiqadi.

## Oddiy boshlang

Avval bitta eng muhim tovarda sinab ko‘ring, natija ko‘ringach boshqalarga ham tatbiq qiling.

## Savol-javob

### Xavfsizlik zaxirasi va qayta buyurtma nuqtasi farqi nima?
Zaxira — qo‘shimcha qoldiq, qayta buyurtma nuqtasi — yetkazish davri talabi va zaxira yig‘indisi.

### Zaxirani tez-tez ishlatsam nima bo‘ladi?
Bu chegara past yoki muddat uzayganini ko‘rsatadi: qayta hisoblang.

### Kichik do‘konga formula kerakmi?
Oddiy formula yetarli boshlanish.

### Mavsumiy tovarda-chi?
Mavsum oldidan alohida hisoblang va mavsumdan so‘ng kamaytiring.

## Xulosa

Xavfsizlik zaxirasi — xotirjamlikning narxi. Talab va muddatni yozib boring, formulani tanlang va natijani pulga aylantirib baholang.

## Shu mavzuda yana
- [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/)
- [XYZ tahlil nima: formulasi va Excel’da hisoblash](/blog/xyz-tahlil-nima/)
- [Tovar qoldig‘i nima: formula va inventarizatsiya](/blog/tovar-qoldigi-nima/)
