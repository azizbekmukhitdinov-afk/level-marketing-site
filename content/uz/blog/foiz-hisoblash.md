---
title: Foiz hisoblash: formulalar, misollar va jadval
description: Foiz hisoblash formulalari: sondan foiz, foizga oshirish va kamaytirish, foiz o‘zgarishi, teskari hisob, Excel formulalari va biznesdan misollar.
date: 2026-12-25
slug: foiz-hisoblash
type: article
tags: foiz, hisob-kitob, formulalar, biznes, excel
key: foiz-hisoblash
rubric: biznes
cohort: biz
---

Foiz hisoblash uchun sonni foizga ko‘paytirib, 100 ga bo‘ling: 800 000 ning 15 foizi 800 000 × 15 ÷ 100 = 120 000 so‘m. Foiz — butunning yuzdan bir ulushi. Qolgan vazifalar (qo‘shish, ayirish, o‘zgarish, teskari hisob) shu bitta qoidaga tayanadi.

## Foiz formulalari bir jadvalda

| Vazifa | Formula | Misol |
|---|---|---|
| Sonning X foizi | A × X ÷ 100 | 800 000 × 15% = 120 000 |
| Foizga oshirish | A × (1 + X/100) | 500 000 + 12% = 560 000 |
| Foizga kamaytirish | A × (1 − X/100) | 500 000 − 20% = 400 000 |
| B son A ning necha foizi | B ÷ A × 100 | 45 / 300 = 15% |
| O‘zgarish foizi | (yangi − eski) ÷ eski × 100 | 80 → 100 = +25% |
| Butunni topish | Qism ÷ X × 100 | 90 = 30% → 300 |

## Sondan foizni tez topish

Avval 10 foizni toping: sonni 10 ga bo‘ling. Keyin kerakli miqdorni yig‘ing. 640 000 ning 25 foizi: 10% = 64 000, 20% = 128 000, 5% = 32 000, jami 160 000. Ichida chalkashmaslik uchun 1 foizni ham biling: 640 000 ÷ 100 = 6 400.

## Foizga oshirish va kamaytirish

Narx 500 000 so‘m bo‘lib 12% oshsa, 560 000 bo‘ladi. Undan 12% tushirsangiz 560 000 × 0,88 = 492 800 bo‘ladi, ya’ni boshlang‘ich 500 000 ga qaytmaydi. Sabab: ikkinchi foiz kattaroq bazadan olinadi.

Bazaga qaytarish uchun oshgan summani yangi narxga bo‘ling: 60 000 ÷ 560 000 = 10,7%.

## Foiz o‘zgarishi va foiz punkt farqi

Konversiya 4% dan 5% ga chiqsa, o‘sish 1 foiz punkt, lekin nisbiy o‘sish 25%: (5 − 4) ÷ 4 × 100. Hisobotda qaysi biri ekanini yozing, aks holda natija ikki xil tushuniladi.

## Teskari hisob: butunni topish

Sizda qism bor, butun noma’lum. 90 ta ariza 30% bo‘lsa, jami 90 ÷ 30 × 100 = 300 ta. QQSli narxdan soliqsiz summani topish ham shunday: 1 120 000 ÷ 1,12 = 1 000 000, bu haqda [QQS hisoblash](/blog/qqs-hisoblash/) maqolasi bor.

## Excelda foiz hisoblash

- Sondan foiz: =A2*B2 (B2 ga 15% formatida yozing)
- Oshirish: =A2*(1+B2)
- O‘zgarish: =(C2-B2)/B2
- Ulush: =B2/SUM($B$2:$B$10)

Natija katagiga foiz formatini bering, shunda 100 ga ko‘paytirish shart emas. Excel tili boshqa bo‘lsa, funksiya nomi ham boshqacha yozilishi mumkin, dasturingizdagi ro‘yxatdan tekshiring.

## Level Marketing tajribasi: hisobotda foizni to‘g‘ri o‘qish

Level Marketing — Toshkentdagi 3 yillik marketing agentligi; oylik hisobotni mijozning ofisida shaxsan taqdim etamiz va unda reja bilan faktni yonma-yon qo‘yamiz. Faqat «25% o‘sdi» degan raqam yetarli emas: 4 dan 5 ga ham 25%, 400 dan 500 ga ham.

Maslahat: har foiz yoniga asl sonni yozing va davrni ko‘rsating. Reklama kabinetlarimiz bo‘yicha o‘rtacha ariza ta’limda $1,59, B2B va ishlab chiqarishda $1,89; ko‘rsatkichni o‘z nishangiz bilan solishtirayotganda foizdagi farqni pulga ham aylantiring. Raqamlaringizni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Loyiha boshida boshlang‘ich nuqtani yozib olamiz, shunda foiz nimaga nisbatan ekani bahsli bo‘lmaydi.

Shunda oy oxiridagi hisobotda har kim bir xil raqamni ko‘radi.

## Biznesda ko‘p uchraydigan vazifalar

**Chegirma:** 240 000 so‘mdan 15% = 36 000, to‘lanadigan 204 000. To‘liqroq: [chegirma foizini hisoblash](/blog/chegirma-foizini-hisoblash/).

**Marja:** (narx − tannarx) ÷ narx; batafsil [marja hisoblash](/blog/marja-hisoblash/).

**Bonus:** 8 000 000 so‘mlik sotuvdan 5% = 400 000 so‘m.

**Konversiya:** 2 000 ko‘rinishdan 40 ariza = 40 ÷ 2000 × 100 = 2%.

## Ko‘p uchraydigan xatolar

- Oshirib, so‘ng shuncha foiz kamaytirsa boshiga qaytadi deb o‘ylash.
- Foiz punkt bilan nisbiy foizni aralashtirish.
- Kichik bazadagi katta foizga ishonish (1 dan 2 ta sotuv = 100%).
- O‘rtacha foizlarni oddiy qo‘shib bo‘lish: avval jami sonlarni hisoblang.

Oxirgisi misol: bir kanal 10 arizadan 5 sotuv (50%), ikkinchisi 90 arizadan 9 sotuv (10%). Jami 14 ÷ 100 = 14%, oddiy o‘rtacha 30% emas.

## Murakkab foiz

Har davr foiz avvalgi natijaga qo‘shilsa, formula: A × (1 + r)^n. 10 000 000 so‘m yillik 20% bilan 2 yilda 10 000 000 × 1,2 × 1,2 = 14 400 000 bo‘ladi, oddiy hisobdagi 14 000 000 emas. Kredit foizi haqida [alohida maqola](/blog/kredit-foizini-hisoblash/) bor.

## Aralash vazifa: bosqichma-bosqich

Shartli misol: do‘kon tovarni 400 000 so‘mga oldi, 50% ustama qo‘ydi, keyin 20% chegirma e’lon qildi. Narx 400 000 × 1,5 = 600 000, chegirmadan keyin 600 000 × 0,8 = 480 000. Foyda 80 000 so‘m, tannarxga nisbatan 20%, sotish narxiga nisbatan 80 000 ÷ 480 000 ≈ 16,7%. «50% ustama, 20% chegirma, demak 30% qoladi» degan fikr noto‘g‘ri: foizlar turli bazalardan olinadi.

## Byudjetni foiz bo‘yicha taqsimlash

Shartli misol: oylik marketing byudjeti 20 000 000 so‘m. Reklamaga 60%, kontentga 25%, sinovlarga 15% ajratilsa, summalar 12 000 000, 5 000 000 va 3 000 000 so‘m bo‘ladi. Tekshiruv oddiy: foizlar yig‘indisi 100%, summalar yig‘indisi esa byudjetga teng bo‘lishi kerak.

Keyingi oyda byudjet 24 000 000 ga chiqsa, o‘sish (24 − 20) ÷ 20 × 100 = 20%. Ulushlar saqlansa, reklama 14 400 000 so‘m bo‘ladi. Jadvalda foizni bitta katakka, summani formula bilan yozing, shunda byudjet o‘zgarganda hammasi o‘zi yangilanadi.

## Savol-javob

### 1 000 000 so‘mning 12 foizi qancha?

120 000 so‘m.

### 150 000 — 600 000 ning necha foizi?

25 foiz.

### 20% oshirilgan narx 720 000 bo‘lsa, eskisi?

720 000 ÷ 1,2 = 600 000.

### Ikki marta 10% chegirma 20% ga tengmi?

Yo‘q, 0,9 × 0,9 = 0,81, ya’ni 19%.

## Xulosa

Avval bazani aniqlang, keyin formulani tanlang va natija yoniga asl sonni yozing. Marketing raqamlaringizni [bepul auditda](/ariza/) tekshiramiz.

## Shu mavzuda yana

- [Chegirma foizini hisoblash: formula va jadval](/blog/chegirma-foizini-hisoblash/)
- [Marja hisoblash: formula, buyurtma marjasi va jadval](/blog/marja-hisoblash/)
- [Kredit foizini hisoblash: annuitet va differensial](/blog/kredit-foizini-hisoblash/)
