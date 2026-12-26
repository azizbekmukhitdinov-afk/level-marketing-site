---
title: O‘rtacha tortilgan qiymat hisoblash: formula va Excel
description: O‘rtacha tortilgan qiymat hisoblash: formula, tannarx va baholash misollari, Excel va Google Sheets’da SUMPRODUCT, oddiy o‘rtachadan farqi.
date: 2026-12-27
slug: ortacha-tortilgan-qiymat-hisoblash
type: article
tags: o‘rtacha tortilgan, SUMPRODUCT, Excel, hisob-kitob
key: ortacha-tortilgan-qiymat-hisoblash
rubric: biznes
cohort: biz3
---

O‘rtacha tortilgan qiymat hisoblash uchun har bir qiymatni uning vazniga (miqdor, ulush yoki muhimlik) ko‘paytirib, natijalarni qo‘shing va vaznlar yig‘indisiga bo‘ling. Excelda: =SUMPRODUCT(B2:B4; C2:C4)/SUM(C2:C4). Oddiy o‘rtachadan farqi — katta hajmli qiymat natijaga ko‘proq ta’sir qiladi.

## O‘rtacha tortilgan qiymat formulasi

**X = (x₁ × w₁ + x₂ × w₂ + … + xₙ × wₙ) ÷ (w₁ + w₂ + … + wₙ)**

Bunda x — qiymatlar (narx, baho, foiz), w — vaznlar (dona, so‘m, soat, ahamiyat koeffitsiyenti). Vaznlar foizda bo‘lib, yig‘indisi 100% bo‘lsa, maxraj 1 ga teng va faqat ko‘paytmalarni qo‘shasiz.

## Misol: tovarning o‘rtacha tannarxi

Do‘kon bitta mahsulotni uch partiyada turli narxda oldi. Raqamlar shartli.

| | A | B | C |
|---|---|---|---|
| 1 | Partiya | Narx, so‘m | Miqdor, dona |
| 2 | 1 | 20 000 | 100 |
| 3 | 2 | 23 000 | 300 |
| 4 | 3 | 26 000 | 50 |

Ko‘paytmalar: 2 000 000 + 6 900 000 + 1 300 000 = 10 200 000. Jami dona: 450. O‘rtacha tortilgan narx: 10 200 000 ÷ 450 ≈ **22 667 so‘m**.

Oddiy o‘rtacha (20 000 + 23 000 + 26 000) ÷ 3 = 23 000 so‘m. Farq kichik ko‘rinadi, lekin 450 donada 150 000 so‘m xato.

## Excel va Google Sheets’da formula

Excelda ([SUMPRODUCT haqida Microsoft ma’lumoti](https://support.microsoft.com/en-us/excel/functions/sumproduct-function)):

=SUMPRODUCT(B2:B4; C2:C4)/SUM(C2:C4)

Google Sheets’da shu formuladan tashqari maxsus funksiya ham bor:

=AVERAGE.WEIGHTED(B2:B4; C2:C4)

Birinchi argument — qiymatlar, ikkinchisi — vaznlar ([Google yordam sahifasi](https://support.google.com/docs/answer/9084098)). Ajratuvchi belgi til va hudud sozlamasiga qarab ; yoki , bo‘ladi. Ikkala diapazon bir xil o‘lchamda bo‘lishi shart, aks holda SUMPRODUCT #VALUE! xatosini beradi.

## Level Marketing tajribasi: lid narxining o‘rtachasi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, 30 dan ortiq brend bizga ishonadi. Reklama hisobotida o‘rtacha tortilgan qiymat har kuni uchraydi: umumiy lid narxi — bu kampaniyalar narxining oddiy o‘rtachasi emas, jami sarfning jami lidlarga bo‘linmasi.

Masalan, kabinetlarimiz bo‘yicha ta’lim nishasida umumiy o‘rtacha lid narxi 1,59 dollar: Toshkentda 1,27, viloyatlarda 2,13 dollar. Ikki raqamning oddiy o‘rtachasi 1,70 bo‘lardi, chunki u hajmni hisobga olmaydi. Bu reklama arizalari narxi, sotuv emas. Maslahatimiz: hisobotda kampaniyalarni sarf va lid soni bilan yozing, umumiy narxni shu ikki ustun yig‘indisidan chiqaring.

Hisobotingizni birga tekshirish uchun [bepul auditga yoziling](/ariza/).

Yana bir foydali odat: hisobotning ostida umumiy qatorni formulaga bog‘lab qo‘ying, qo‘lda yozilgan raqam vaqt o‘tib eskirib qoladi va hech kim sezmaydi.

## Baholash va ball tizimi

Vaznlar foizda bo‘lsa, maxraj kerak emas. Yetkazuvchi tanlash bo‘yicha shartli misol:

| Mezon | Vazn | A yetkazuvchi | B yetkazuvchi |
|---|---|---|---|
| Narx | 40% | 9 | 7 |
| Sifat | 35% | 6 | 9 |
| Muddat | 25% | 7 | 8 |

A: 0,4×9 + 0,35×6 + 0,25×7 = 7,45. B: 0,4×7 + 0,35×9 + 0,25×8 = 7,95. Arzonroq A emas, B tanlanadi. Vaznlarni baholashdan oldin belgilang, natijaga moslab o‘zgartirmang.

## Qayerda ishlatiladi

- ombordagi tovarning o‘rtacha tannarxi ([FIFO](/blog/fifo-nima/) va o‘rtacha usul farqi bilan);
- bir necha filialning o‘rtacha cheki;
- kreditlar bo‘yicha umumiy o‘rtacha stavka;
- talaba yoki xodim bahosi;
- portfel daromadliligi.

Kreditlarga misol: 100 000 000 so‘m 24% va 300 000 000 so‘m 20% bo‘lsa, o‘rtacha stavka (100×24 + 300×20) ÷ 400 = 21%.

## Ko‘p uchraydigan xatolar

- vaznni unutib, oddiy AVERAGE ishlatish;
- foizlarni (marja, konversiya) hajmsiz o‘rtachalash;
- diapazonlarni har xil uzunlikda olish;
- vazn ustunidagi bo‘sh kataklarni sezmay qolish;
- vaznlar yig‘indisi 100% emasligini tekshirmaslik.

Konversiyaga misol: bir kampaniya 1000 kishidan 50 ta, ikkinchisi 100 kishidan 20 ta ariza oldi. Konversiyalar 5% va 20%, oddiy o‘rtacha 12,5%, haqiqiy umumiy konversiya esa 70 ÷ 1100 ≈ 6,4%.

## Shart bo‘yicha o‘rtacha tortilgan qiymat

Faqat bir toifaning o‘rtachasi kerak bo‘lsa, SUMPRODUCT ichiga shart qo‘shiladi. Jadvalda A ustunida toifa, B da narx, C da miqdor bo‘lsin:

| | A | B | C |
|---|---|---|---|
| 1 | Toifa | Narx | Miqdor |
| 2 | Choy | 30 000 | 40 |
| 3 | Qahva | 90 000 | 10 |
| 4 | Choy | 40 000 | 10 |

Choy uchun formula: =SUMPRODUCT((A2:A4="Choy")*B2:B4*C2:C4)/SUMIF(A2:A4; "Choy"; C2:C4). Hisob: (30 000×40 + 40 000×10) ÷ 50 = 32 000 so‘m. Shart to‘g‘ri bo‘lgan qator 1 ga, qolganlari 0 ga aylanadi, shuning uchun qahva natijaga kirmaydi.

## Vaznli o‘rtacha marja

Foizlarni o‘rtachalashda eng ko‘p xato qilinadi. Shartli do‘konda uch mahsulot: birinchisining tushumi 60 000 000 so‘m va marjasi 15%, ikkinchisi 30 000 000 va 30%, uchinchisi 10 000 000 va 50%.

Umumiy marja = (60×15 + 30×30 + 10×50) ÷ 100 = 23%. Oddiy o‘rtacha (15 + 30 + 50) ÷ 3 ≈ 31,7% bo‘lib, biznesni ancha foydaliroq ko‘rsatadi. Qarorni 23% bo‘yicha qiling: aynan shu foiz kassaga tushgan puldan qoladi.

## Natijani tekshirish

O‘rtacha tortilgan qiymat doim eng kichik va eng katta qiymat orasida bo‘ladi. 20 000–26 000 narxlar uchun 30 000 chiqsa, diapazon yoki maxraj noto‘g‘ri. Ikkinchi tekshiruv: natijani jami vaznga ko‘paytiring, umumiy summa chiqishi kerak.

## Vaznni qanday tanlash kerak

Vazn savolning o‘zidan kelib chiqadi. O‘rtacha narx kerak bo‘lsa, vazn — sotib olingan miqdor; o‘rtacha marja kerak bo‘lsa, vazn — tushum; baholashda esa oldindan kelishilgan ahamiyat. Noto‘g‘ri vazn to‘g‘ri formuladan ham noto‘g‘ri javob chiqaradi.

## Savol-javob

### Vaznlar yig‘indisi 1 bo‘lishi shartmi?

Yo‘q. Formula ularni yig‘indisiga bo‘lgani uchun istalgan musbat son bo‘ladi. Foiz vaznlarda 100% bo‘lsa, qulayroq.

### Pivot jadvalda o‘rtacha tortilgan qiymat qanday olinadi?

Avval ko‘paytma ustunini qo‘shing (narx × miqdor), pivotda ko‘paytma va miqdor yig‘indisini oling, keyin bo‘ling.

### Nega natija oddiy o‘rtachadan farq qiladi?

Chunki katta vaznli qiymat natijani o‘ziga tortadi.

## Xulosa

Qiymat va vazn ustunlarini yarating, SUMPRODUCT bilan bo‘ling va diapazon uzunligini tekshiring. Reklama hisoblarini birga ko‘rish uchun [bepul audit](/ariza/) mavjud.

## Shu mavzuda yana

- [Excelda absolyut va nisbiy manzil: farqi va $ belgisi](/blog/excel-da-absolyut-va-nisbiy-katak-manzili/)
- [Tannarx nima va qanday hisoblanadi: formula, 3 misol](/blog/tannarx-hisoblash/)
- [FIFO nima: usuli, hisoblash misoli va LIFO farqi](/blog/fifo-nima/)
