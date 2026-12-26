---
title: Excelda absolyut va nisbiy manzil: farqi va $ belgisi
description: Excelda absolyut va nisbiy katak manzili: farqi, $ belgisi, F4 tugmasi, aralash manzil, valyuta kursi va ko‘paytirish jadvali misollari.
date: 2026-12-27
slug: excel-da-absolyut-va-nisbiy-katak-manzili
type: article
tags: Excel, absolyut manzil, nisbiy manzil, formulalar
key: excel-da-absolyut-va-nisbiy-katak-manzili
rubric: biznes
cohort: biz3
---

Excelda nisbiy manzil (A1) formula ko‘chirilganda o‘zgaradi, absolyut manzil ($A$1) esa doim shu katakka ishora qiladi. $ belgisi ustun yoki qatorni mustahkamlaydi: $A1 da ustun, A$1 da qator qotadi. Formula yozayotganda manzil ustida F4 tugmasi bilan shu to‘rt holatni almashtirish mumkin.

## Absolyut va nisbiy manzil farqi

| Yozuv | Turi | Formula 2 qator pastga, 2 ustun o‘ngga ko‘chirilsa |
|---|---|---|
| A1 | nisbiy | C3 |
| $A$1 | absolyut | $A$1 |
| A$1 | aralash (qator qotgan) | C$1 |
| $A1 | aralash (ustun qotgan) | $A3 |

Bu jadval [Microsoft yordam sahifasidagi](https://support.microsoft.com/en-us/excel/switch-between-relative-absolute-and-mixed-references) qoidaga mos. Nisbiy manzilni Excel «shu katakdan falon qadam narida» deb o‘qiydi, shuning uchun ko‘chirilganda qadam saqlanadi.

## Nisbiy manzil misoli

Buyurtmalar ro‘yxatida har qatorda summa = miqdor × narx.

| | A | B | C |
|---|---|---|---|
| 1 | Miqdor | Narx | Summa |
| 2 | 3 | 45 000 | =A2*B2 |
| 3 | 5 | 30 000 | =A3*B3 |
| 4 | 2 | 80 000 | =A4*B4 |

C2 ni yozib pastga torting: Excel har qatorda o‘z kataklarini oladi. Natijalar 135 000, 150 000 va 160 000 so‘m.

## Absolyut manzil misoli: valyuta kursi

Kurs bitta katakda turadi, narxlar ko‘p. Kurs shartli, haqiqiy qiymatni Markaziy bank saytidan oling.

| | A | B | C |
|---|---|---|---|
| 1 | Kurs, so‘m | 12500 | |
| 2 | Tovar | Narx, $ | Narx, so‘m |
| 3 | Lampa | 8 | =B3*$B$1 |
| 4 | Stul | 25 | =B4*$B$1 |
| 5 | Stol | 60 | =B5*$B$1 |

Natija: 100 000, 312 500 va 750 000 so‘m. Agar =B3*B1 yozilsa, pastga tortilganda C4 formulasi B4*B2 bo‘lib qoladi, B2 da esa «Narx, $» matni turibdi — xato chiqadi. Kurs o‘zgarsa, faqat B1 ni yangilaysiz.

## Level Marketing tajribasi: hisobot jadvalida qotirilgan katak

Level Marketing — Toshkentda 3 yildan beri ishlayotgan marketing agentligi, 30 dan ortiq brend bizga ishonadi, oylik hisobot mijozning ofisida shaxsan taqdim qilinadi. Har qanday hisobot jadvalida kurs, komissiya yoki reja kabi bitta o‘zgarmas qiymat bo‘ladi.

Maslahatimiz: bunday qiymatlarni formulaga qo‘lda yozib yubormang, alohida katakda saqlang va $ bilan mustahkamlang. Reklama sarfi dollarda bo‘lsa, so‘mga o‘girilgan ustun shunday quriladi: kurs bitta joyda o‘zgaradi, butun jadval yangilanadi. Lid narxi ustuni esa nisbiy manzil bilan har qatorda sarfni lidlar soniga bo‘ladi. Shunda hisobotni tekshirish oson bo‘ladi va xato bir joydan topiladi.

Reklama hisobotingizni birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

Shuningdek, o‘zgarmas qiymatlar kataklariga qisqa nom va birlik yozib qo‘ying: bir oydan keyin faylni ochgan hamkasb B1 dagi raqam nima ekanini taxmin qilmaydi.

## F4 tugmasi bilan almashtirish

Formula qatorida manzilni tanlang va F4 ni bosing: A1 → $A$1 → A$1 → $A1 → A1 tartibida aylanadi. Noutbukda Fn bilan birga bosish kerak bo‘lishi mumkin. $ belgisini qo‘lda yozsa ham bo‘ladi.

## Aralash manzil: ko‘paytirish jadvali

Aralash manzil bitta formulani butun jadvalga tarqatishda kerak. Qatorlarda miqdor, ustunlarda narx:

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Miqdor \ Narx | 10 000 | 15 000 | 20 000 |
| 2 | 5 | 50 000 | 75 000 | 100 000 |
| 3 | 10 | 100 000 | 150 000 | 200 000 |
| 4 | 20 | 200 000 | 300 000 | 400 000 |

B2 ga =$A2*B$1 yozing va o‘ngga hamda pastga torting. $A2 da ustun qotgan (miqdor doim A da), B$1 da qator qotgan (narx doim 1-qatorda). D4 da formula =$A4*D$1 bo‘lib qoladi: 20 × 20 000 = 400 000.

## Nomlangan katak — qulay muqobil

B1 ni tanlab, formula qatorining chap tomonidagi nom maydoniga «Kurs» deb yozing va Enter bosing. Endi formula =B3*Kurs ko‘rinishida yoziladi: o‘qilishi oson va ko‘chirilganda o‘zgarmaydi. Google Sheets’da ham nomlangan diapazonlar mavjud.

## Ko‘p uchraydigan xatolar

- kurs yoki foiz katagini mustahkamlamay pastga tortish;
- hamma manzilga $ qo‘yib yuborish: unda formula har qatorda bir xil natija beradi;
- ustun va qatorni adashtirib $A1 o‘rniga A$1 yozish;
- qiymatni formulaning ichiga yozish (=B3*12500);
- nusxalashdan keyin natijani bir-ikki qatorda tekshirmaslik.

Tekshirish uchun oxirgi qatordagi formulani oching va u qaysi kataklarga ishora qilayotganini ko‘ring.

## Misol: xodimlar bonusini hisoblash

Bonus foizi bitta katakda, sotuvlar ro‘yxatda bo‘lsin. E1 = 3% (shartli), A ustunida ism, B da sotuv summasi.

| | A | B | C |
|---|---|---|---|
| 1 | Sotuvchi | Sotuv, so‘m | Bonus |
| 2 | 1-xodim | 40 000 000 | =B2*$E$1 |
| 3 | 2-xodim | 55 000 000 | =B3*$E$1 |

Natija: 1 200 000 va 1 650 000 so‘m. Foiz o‘zgarsa, E1 dagi son yangilanadi. Agar har sotuvchiga alohida foiz bo‘lsa, foizni har qatorning D ustuniga yozib, nisbiy manzil bilan =B2*D2 qilasiz: qaysi qiymat bitta, qaysisi har qatorda boshqa ekani manzil turini belgilaydi.

## Jamidan ulush hisoblash

Har qatorning jamidagi ulushi: =B2/SUM($B$2:$B$3). Diapazon mustahkamlanmasa, pastga tortilganda u ham siljiydi va ulushlar yig‘indisi 100% chiqmaydi. Bu eng ko‘p uchraydigan yashirin xatolardan biri: formula xato bermaydi, lekin javob noto‘g‘ri bo‘ladi. Ulush ustunining yig‘indisini tekshirib qo‘ying.

Xuddi shu qoida VLOOKUP kabi qidiruv formulalarida jadval diapazoniga ham tegishli: =VLOOKUP(A2; $F$2:$G$20; 2; 0). Diapazon qotmasa, pastki qatorlarda qiymat «topilmadi» bo‘lib chiqishi mumkin.

## O‘zingizni tekshiring

C1 katagida =A1+$B$1 formulasi bor. Uni D3 ga nusxalasangiz, nima bo‘ladi? Javob: =B3+$B$1. A1 bir ustun o‘ngga va ikki qator pastga siljidi, $B$1 esa joyida qoldi.

Jadval kattalashsa, doimiy qiymatlarni alohida «Sozlamalar» varag‘iga yig‘ish qulay: hamma formulalar o‘sha yerga $ bilan murojaat qiladi va o‘zgartirish bir joyda bajariladi.

Shunda hisobot yangi xodimga ham tushunarli bo‘ladi.

## Savol-javob

### $ belgisi pul bilan bog‘liqmi?

Yo‘q. Bu faqat manzilni mustahkamlash belgisi, katak formatiga ta’sir qilmaydi.

### Katakni ko‘chirish va nusxalash farqi nima?

Kesib qo‘yganda manzillar odatda saqlanadi, nusxalab qo‘yganda nisbiy manzillar moslashadi.

### Boshqa varaqdagi katakni ham qotirsa bo‘ladimi?

Ha: =Sozlamalar!$B$1 ko‘rinishida yoziladi.

## Xulosa

O‘zgaradigan qatorlar uchun nisbiy, bitta doimiy qiymat uchun absolyut, jadval tarqatish uchun aralash manzil ishlating. Marketing hisoblarida yordam uchun [bepul audit](/ariza/) bor.

## Shu mavzuda yana

- [Excel da o‘sish foizini hisoblash: formula va misol](/blog/excel-da-osish-foizini-hisoblash/)
- [O‘rtacha tortilgan qiymat hisoblash: formula va Excel](/blog/ortacha-tortilgan-qiymat-hisoblash/)
- [Excel qanday ishlatiladi: formulalar, jadval va namuna](/blog/excel-qanday-ishlatiladi/)
