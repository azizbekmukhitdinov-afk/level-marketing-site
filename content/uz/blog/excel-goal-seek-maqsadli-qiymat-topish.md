---
title: Excel Goal Seek: maqsadli qiymatni topish bo‘yicha qo‘llanma
description: Excel Goal Seek bilan kerakli natijaga olib keladigan qiymatni toping: bosqichlar, zararsizlik va foyda maqsadi misoli, kredit hisobi va xatolar.
date: 2026-12-27
slug: excel-goal-seek-maqsadli-qiymat-topish
type: article
tags: Excel, Goal Seek, maqsadli qiymat, zararsizlik
key: excel-goal-seek-maqsadli-qiymat-topish
rubric: biznes
cohort: biz3
---

Excel Goal Seek — formula natijasi ma’lum bo‘lib, unga olib keladigan bitta kirish qiymati noma’lum bo‘lganda uni topib beradigan vosita. U Data yorlig‘ida What-If Analysis > Goal Seek orqali ochiladi: formula katagi, kerakli qiymat va o‘zgaradigan katakni ko‘rsatasiz, Excel qiymatni sinab topadi.

## Goal Seek qachon kerak

Odatda formulani oldinga hisoblaymiz: miqdor kiritamiz va foyda chiqadi. Goal Seek teskari yo‘ldan boradi: foyda qancha bo‘lishi kerakligini aytasiz, miqdorni u topadi. Masalalar:

- oyiga 10 million so‘m foyda uchun nechta mahsulot sotish kerak;
- zararsiz ishlash uchun necha dona yoki qanday narx kerak;
- oylik to‘lov sig‘adigan kredit stavkasi yoki summa qancha;
- reja bajarilishi uchun qolgan oylarda qancha sotuv kerak.

## Qadam-baqadam: foyda maqsadi misoli

Shartli kichik ishlab chiqarish.

| | A | B |
|---|---|---|
| 1 | Sotuv narxi, so‘m | 50000 |
| 2 | Bir dona o‘zgaruvchan xarajat | 30000 |
| 3 | Sotiladigan miqdor | 500 |
| 4 | Doimiy xarajat, oyiga | 20000000 |
| 5 | Foyda | =B3*(B1-B2)-B4 |

Hozir B5 = 500 × 20 000 − 20 000 000 = −10 000 000 so‘m, ya’ni zarar.

1. Data yorlig‘ida What-If Analysis ni, keyin Goal Seek ni bosing.
2. Set cell: B5.
3. To value: 10000000.
4. By changing cell: B3.
5. OK. Excel B3 = **1500** ni topadi.

Tekshiruv: 1500 × 20 000 − 20 000 000 = 10 000 000 so‘m. Goal Seek ning rasmiy tavsifi [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/use-goal-seek-to-find-the-result-you-want-by-adjusting-an-input-value).

## Zararsizlik nuqtasi va kerakli narx

To value ga 0 yozsangiz, zararsizlik miqdori chiqadi: 1000 dona. Bu qo‘lda ham tekshiriladi: 20 000 000 ÷ (50 000 − 30 000).

Miqdor o‘zgarmas, masalan 800 dona bo‘lsa, By changing cell sifatida B1 ni tanlang. Zararsiz narx: 30 000 + 20 000 000 ÷ 800 = 55 000 so‘m. Bozor bu narxni ko‘tara olishini alohida tekshirish kerak — formula talabni bilmaydi.

## Level Marketing tajribasi: maqsaddan byudjetga

Level Marketing Toshkentda 3 yildan beri ishlayotgan marketing agentligi, 200 dan ortiq loyiha qildik. Reklama rejasini ham maqsaddan orqaga hisoblash mumkin: kerakli sotuv soni, lidning sotuvga aylanishi va lid narxidan byudjet chiqadi.

Kabinetlarimiz bo‘yicha klinika va tibbiyotda o‘rtacha lid narxi 0,49 dollar, ammo xizmatga qarab 0,15 dan 3 dollargacha o‘zgaradi. Shuning uchun maslahatimiz: Goal Seek ga o‘rtacha qiymatni qo‘yib qo‘ya qolmang, o‘z xizmatingiz bo‘yicha kichik testdan olingan narx va aylanishni kiriting va eng yomon variantni ham hisoblab ko‘ring. Arizaning narxi arzon bo‘lishi sotuvni kafolatlamaydi.

Reklama hisobini birga tekshirish uchun [bepul auditga yoziling](/ariza/).

Yana bir tavsiya: hisobda ishlatilgan har bir taxminni (lid narxi, sotuvga aylanish, o‘rtacha chek) alohida katakka yozing va manbasini yoniga belgilang. Haqiqiy natija kelgach, faqat shu kataklarni yangilab, rejani qayta hisoblaysiz.

## Kredit misoli: qancha olish mumkin

B1 — kredit summasi, B2 — yillik stavka, B3 — oylar, B4 — oylik to‘lov: =PMT(B2/12; B3; -B1). Goal Seek: Set cell B4, To value 3000000, By changing B1. Shartli 24% va 24 oyda 3 000 000 so‘m to‘lovga sig‘adigan summa taxminan 56 700 000 so‘m. Haqiqiy shart, komissiya va sug‘urtani bankdan aniqlang.

## Cheklovlar va xatolar

Goal Seek faqat bitta katakni o‘zgartiradi. Bir nechta o‘zgaruvchi yoki cheklov bo‘lsa, [Solver](/blog/chiziqli-dasturlash-excel-solver-bilan/) kerak.

Ko‘p uchraydigan xatolar:

- Set cell formulasiz bo‘lsa, vosita ishlamaydi;
- o‘zgaradigan katakda formula bo‘lsa, xato beradi;
- o‘zgaradigan katak formulaga bog‘lanmagan bo‘lsa, yechim topilmaydi;
- natija kasr chiqadi (masalan 1333,3 dona) — yuqoriga yaxlitlang;
- natija oynasida OK bosilsa, asl qiymat almashadi; eskisini qoldirish uchun Cancel bosing.

Bir nechta yechimli formulada Goal Seek boshlang‘ich qiymatga yaqinini topadi, shuning uchun B3 ga oqilona son yozib boshlang.

## Jadval bilan solishtirish

Bitta javob yetmasa, bir necha variantni yonma-yon yozing.

| Maqsad foyda | Kerakli miqdor |
|---|---|
| 0 | 1000 |
| 5 000 000 | 1250 |
| 10 000 000 | 1500 |
| 20 000 000 | 2000 |

Har 5 000 000 so‘m qo‘shimcha foydaga 250 dona kerak, chunki bir donadan 20 000 so‘m qoladi. Shundan keyin ishlab chiqarish va sotuv jamoasi shu hajmni uddalay oladimi, deb so‘rang.

## Reja bajarilishi: qolgan oylarda qancha sotish kerak

Yillik maqsad 600 000 000 so‘m, to‘qqiz oyda 420 000 000 so‘m sotilgan deylik. Jadvalda B1 — bajarilgan summa, B2 — qolgan har oydagi o‘rtacha sotuv, B3 — qolgan oylar (3), B4 formulasi: =B1+B2*B3. Goal Seek’da Set cell B4, To value 600000000, By changing B2. Natija oyiga 60 000 000 so‘m.

Uni hozirgacha bo‘lgan o‘rtacha bilan solishtiring: 420 ÷ 9 ≈ 46,7 million. Demak sur’at qariyb 29% oshishi kerak. Goal Seek faqat arifmetikani beradi, bu o‘sishga qanday erishishni emas. Qo‘shimcha arizalar, o‘rtacha chek yoki takroriy xaridlar orqali yo‘lni alohida rejalang.

## Excel varag‘ini tartibga solish

Kirish qiymatlari, hisob va natijani alohida bloklarda saqlang. Kirish kataklarini bir xil rang bilan belgilang, shunda Goal Seek’da qaysi katakni o‘zgartirish mumkinligi aniq bo‘ladi. Vosita ishga tushishidan oldin varaqning nusxasini saqlang: OK bosgandan keyin asl son almashadi.

Natija haqiqiy hayotga mos kelmasa, masalan manfiy miqdor yoki cheksiz katta narx chiqsa, formulada yoki maqsadda mantiqiy xato bor. Narx o‘zgaruvchan xarajatdan past bo‘lsa, hech qanday miqdor foyda bermaydi va Goal Seek yechim topmaydi: avval narx va tannarxni qayta ko‘ring.

Natijani rahbarga ko‘rsatganda qaysi katak o‘zgartirilgani va qaysilari o‘zgarmas deb olinganini aytib o‘ting.

## Savol-javob

### Goal Seek qayerda joylashgan?

Data yorlig‘idagi What-If Analysis ro‘yxatida.

### Google Sheets’da bormi?

Ha, Google’ning Goal Seek qo‘shimchasi sifatida: o‘rnatilgach, Extensions (kengaytmalar) menyusidan ochiladi va faqat ingliz tilida ishlaydi ([Google yordam sahifasi](https://support.google.com/docs/answer/9506732)).

### Natija taxminiy bo‘lishi mumkinmi?

Ha, u takroriy hisob bilan topiladi, mayda kasr farqlari bo‘lishi mumkin.

## Xulosa

Formulani to‘g‘ri tuzing, maqsad va bitta o‘zgaruvchini ko‘rsating, natijani qo‘lda tekshiring. Marketing hisoblarida yordam uchun [bepul audit](/ariza/) mavjud.

## Shu mavzuda yana

- [Excel Solver bilan chiziqli dasturlash: amaliy misol](/blog/chiziqli-dasturlash-excel-solver-bilan/)
- [Excelda absolyut va nisbiy manzil: farqi va $ belgisi](/blog/excel-da-absolyut-va-nisbiy-katak-manzili/)
- [Excel qanday ishlatiladi: formulalar, jadval va namuna](/blog/excel-qanday-ishlatiladi/)
