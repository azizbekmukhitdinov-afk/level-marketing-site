---
title: Excel da o‘sish foizini hisoblash: formula va misol
description: Excel da o‘sish foizini hisoblash: o‘sish va qo‘shimcha o‘sish sur’ati, zanjir va bazis usuli, tayyor jadval, formulalar va xatolar.
date: 2026-12-27
slug: excel-da-osish-foizini-hisoblash
type: article
tags: Excel, o‘sish foizi, o‘sish sur’ati, formulalar
key: excel-da-osish-foizini-hisoblash
rubric: biznes
cohort: biz3
---

Excel da o‘sish foizini hisoblash uchun yangi qiymatni eskisiga bo‘lib, bittani ayiring: =(B3-B2)/B2 yoki =B3/B2-1, keyin katakka foiz formatini bering. 100 dan 125 ga o‘zgarish +25% bo‘ladi. =B3/B2 (ayirmasiz) esa o‘sish sur’atini, ya’ni 125% ni ko‘rsatadi.

## O‘sish sur’ati va qo‘shimcha o‘sish sur’ati farqi

Ikkalasi ko‘p adashtiriladi.

| Ko‘rsatkich | Formula | 100 → 125 |
|---|---|---|
| O‘sish sur’ati | yangi ÷ eski | 125% |
| Qo‘shimcha o‘sish sur’ati | (yangi − eski) ÷ eski | +25% |
| Mutlaq o‘sish | yangi − eski | +25 birlik |

Rahbarga hisobot berayotganda qaysi biri ekanini ustun nomida yozing: «O‘sish, %» deb qisqartirmang.

## Tayyor jadval va formulalar

Shartli oylik tushum. A ustunida oy, B ustunida tushum.

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Oy | Tushum | Zanjir, % | Bazis, % |
| 2 | Yanvar | 40 000 000 | — | — |
| 3 | Fevral | 46 000 000 | 15,0% | 15,0% |
| 4 | Mart | 43 700 000 | −5,0% | 9,25% |
| 5 | Aprel | 52 440 000 | 20,0% | 31,1% |

Formulalar 3-qatordan yoziladi va pastga cho‘ziladi:

- Zanjir (oldingi oyga nisbatan): =B3/B2-1
- Bazis (birinchi oyga nisbatan): =B3/$B$2-1
- Mutlaq farq: =B3-B2

Bazisda $B$2 dollar belgisi bilan mustahkamlangan, aks holda pastga cho‘zilganda boshlang‘ich katak ham siljiydi. Bu haqda [absolyut va nisbiy manzil](/blog/excel-da-absolyut-va-nisbiy-katak-manzili/) maqolasida.

## Foiz formatini to‘g‘ri qo‘yish

Formula natijasi 0,15 kabi ulush chiqadi. «Bosh sahifa» (Home) bo‘limidagi foiz tugmasi uni 15% qiladi, 100 ga qo‘lda ko‘paytirish kerak emas. Aks holda 1500% chiqadi. Kasr xonalar sonini bitta qoldirsangiz, hisobot o‘qishli bo‘ladi.

Funksiyalarda argument ajratuvchisi tizim sozlamasiga bog‘liq: ko‘p mahalliy sozlamalarda nuqtali vergul (;), inglizcha sozlamada vergul (,). Formula xato bersa, avval shu belgini tekshiring.

## Level Marketing tajribasi: reklama hisobotida o‘sish

Level Marketing — Toshkentda 3 yildan beri ishlayotgan marketing agentligi, 30 dan ortiq brend bizga ishonadi. Oylik hisobotni mijozning ofisida shaxsan taqdim qilamiz, unda reja bilan fakt yonma-yon turadi.

Shunday jadvalda ariza, qo‘ng‘iroq va sotuvni alohida ustunlarga yozishni maslahat beramiz: arizalar 20% o‘sib, sotuv o‘zgarmasa, muammo reklamadan keyingi bosqichda bo‘lishi mumkin. Ariza narxi ustunida esa pasayish yaxshi, shuning uchun foiz ishorasini o‘qiganda adashmang. Videolarimiz bo‘yicha ham hook va hold ko‘rsatkichlarini lid narxi bilan yonma-yon solishtirganmiz — bitta foizning o‘zi qaror uchun yetmaydi.

Reklama hisobingizni birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

Hisobotni tuzishda bitta qoida foydali: har bir foiz yonida u qaysi davrga nisbatan olinganini yozing. «+15%» degan raqam o‘tgan oyga nisbatanmi yoki o‘tgan yilning shu oyiga nisbatanmi, xulosani butunlay o‘zgartiradi.

## Nolga bo‘lish va manfiy qiymat

Eski qiymat bo‘sh yoki nol bo‘lsa, formula #DIV/0! xatosini beradi. Uni yashirish uchun:

=IFERROR(B3/B2-1; "—")

Boshqa tildagi Excelda funksiya nomi tarjima qilingan bo‘lishi mumkin. Lekin barcha xatoni ko‘r-ko‘rona yashirmang: noto‘g‘ri katak ham «—» bo‘lib ko‘rinadi.

Eski qiymat manfiy bo‘lsa (masalan, zarardan foydaga o‘tish), foiz ma’nosiz chiqadi. Bunday holatda foiz o‘rniga mutlaq o‘zgarishni ko‘rsating: «−10 mln dan +5 mln ga».

## O‘rtacha oylik o‘sishni hisoblash

Oylik foizlarni oddiy qo‘shib o‘rtacha olish noto‘g‘ri. To‘g‘ri yo‘l — boshi va oxiridan:

=(B5/B2)^(1/3)-1

Jadvaldagi misolda 52,44 ÷ 40 = 1,311, uch oraliq bo‘yicha o‘rtacha taxminan 9,4%. Ko‘p yillik davr uchun [CAGR](/blog/ortacha-osish-surati-cagr-formulasi/) formulasi aynan shu.

## Shartli formatlash bilan ko‘rish

Foiz ustunini tanlang va Home bo‘limidan Conditional Formatting (shartli formatlash) orqali noldan kichik qiymatga qizil, kattasiga yashil rang bering. Ariza narxi ustunida rang teskari bo‘lishi kerak. Grafik uchun tushumni ustun, o‘sish foizini chiziq qilib ikkinchi o‘qqa qo‘ying.

## Ko‘p uchraydigan xatolar

- =B2/B3-1 deb teskari yozish;
- foizni 100 ga ko‘paytirib, yana foiz formati berish;
- mutlaqo mustahkamlanmagan bazis katagi;
- turli uzunlikdagi davrlarni solishtirish (28 va 31 kun);
- to‘liq bo‘lmagan joriy oyni to‘liq oy bilan taqqoslash.

## Yildan yilga taqqoslash

Mavsumiy biznesda oldingi oy bilan solishtirish adashtiradi. Dekabr noyabrdan kuchli chiqishi tabiiy. Shuning uchun har oyni o‘tgan yilning shu oyi bilan solishtiring. Agar A ustunida oy, B da 2025-yil, C da 2026-yil tushumi bo‘lsa:

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Oy | 2025 | 2026 | O‘zgarish |
| 2 | Yanvar | 32 000 000 | 40 000 000 | 25% |
| 3 | Fevral | 40 000 000 | 46 000 000 | 15% |

D2 formulasi: =C2/B2-1. Yil boshidan jami o‘sishni hisoblash uchun avval yig‘indini oling: =SUM(C2:C3)/SUM(B2:B3)-1. Bu misolda 86 ÷ 72 − 1 ≈ 19,4%. Oylik foizlarning o‘rtachasi (20%) esa boshqa raqam — katta oylarning vazni yo‘qoladi.

## Reja bajarilishi foizi

O‘sish bilan aralashtirmang: reja bajarilishi =fakt/reja, chetga chiqish esa =fakt/reja-1. Fakt 46 000 000, reja 50 000 000 bo‘lsa, bajarilish 92%, og‘ish −8%. Bitta jadvalda uchala ustun — o‘sish, bajarilish va og‘ish — alohida tursin, shunda o‘quvchi ularni adashtirmaydi.

## Formulani tekshirish usuli

Natijaga ishonishdan oldin bitta qatorni qo‘lda hisoblang. Keyin formulani teskari qo‘llang: eski qiymat × (1 + foiz) yangi qiymatga teng chiqishi kerak. Masalan, 40 000 000 × 1,15 = 46 000 000.

## Kichik bazada ehtiyot bo‘ling

2 dan 6 ga o‘sish 200% bo‘lib ko‘rinadi, lekin bu atigi 4 ta buyurtma. Kichik sonlarda foiz yonida mutlaq qiymatni ham ko‘rsating. Rahbar uchun hisobotda uchta ustun yetarli: oldingi qiymat, yangi qiymat va o‘zgarish foizi.

## Savol-javob

### 40 million 52 millionga o‘ssa, necha foiz?

52 ÷ 40 − 1 = 30%.

### Foizli nuqta nima?

Ikki foiz orasidagi ayirma: konversiya 4% dan 5% ga chiqsa, +1 foizli nuqta, nisbiy o‘sish esa 25%.

### Google Sheets’da ham shu formulami?

Ha, bo‘lish va ayirish bir xil ishlaydi, IFERROR ham mavjud. Ajratuvchi belgi tilga bog‘liq.

## Xulosa

Zanjir uchun oldingi katakka, bazis uchun mustahkamlangan birinchi katakka bo‘ling, foiz formatini bering va manfiy bazani alohida tushuntiring. Marketing hisoblarini birga ko‘rish uchun [bepul audit](/ariza/) bor.

## Shu mavzuda yana

- [CAGR formulasi: o‘rtacha yillik o‘sish sur’atini hisoblash](/blog/ortacha-osish-surati-cagr-formulasi/)
- [Excelda absolyut va nisbiy manzil: farqi va $ belgisi](/blog/excel-da-absolyut-va-nisbiy-katak-manzili/)
- [Foiz hisoblash: formulalar, misollar va jadval](/blog/foiz-hisoblash/)
