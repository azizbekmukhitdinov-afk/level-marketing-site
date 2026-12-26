---
title: Excel da shartli formatlash: muddatlarni rang bilan
description: Excel’da shartli formatlash qanday qilinadi: to‘lov muddati o‘tgan va yaqinlashgan qatorlarni bo‘yash formulalari, Google Sheets usuli.
date: 2026-12-27
slug: excel-da-shartli-formatlash-qanday-qilinadi
type: article
tags: excel, shartli formatlash, to‘lov muddati, google sheets
key: excel-da-shartli-formatlash-qanday-qilinadi
rubric: biznes
cohort: biz3
---

Shartli formatlash — katak shartga mos kelsa, Excel uni avtomatik bo‘yaydi. Qilish uchun diapazonni belgilang, Home → Conditional Formatting → New Rule → “Use a formula to determine which cells to format” ni tanlang, formulani yozing va rang bering. To‘lov muddati nazoratida kechikkanlar qizil, yaqinlashganlar sariq bo‘lib turadi.

## Tayyor shartlar bilan bo‘yash

Oddiy holatlar uchun formula ham kerak emas: Highlight Cells Rules bo‘limida “Greater Than”, “Between”, “Text that Contains”, “A Date Occurring” va “Duplicate Values” tayyor turadi. Masalan, 5 mln so‘mdan katta qarzni ajratish uchun summa ustunini tanlab, Greater Than ga 5000000 yozasiz.

## To‘lov muddati uchun formulalar

Butun qatorni bo‘yash kerak bo‘lsa, formulali qoida ishlatiladi. Shartli jadval:

| Mijoz (A) | Summa, so‘m (B) | Muddat (C) | To‘landi (D) |
|---|---|---|---|
| “Ravshan” do‘koni | 3 200 000 | 20.12.2026 | Yo‘q |
| “Nur” MChJ | 7 500 000 | 30.12.2026 | Yo‘q |
| “Oila” kafesi | 1 100 000 | 15.12.2026 | Ha |

A2:D100 ni A2 dan boshlab belgilang va ikki qoida qo‘shing:

| Holat | Formula | Rang |
|---|---|---|
| Muddati o‘tgan | `=AND($C2<>"";$C2<TODAY();$D2<>"Ha")` | qizil |
| 7 kun ichida | `=AND($C2>=TODAY();$C2<=TODAY()+7;$D2<>"Ha")` | sariq |

27.12.2026 sanasida “Ravshan” qatori qizil, “Nur” sariq bo‘ladi, “Oila” rangsiz qoladi. `$C2` dagi dollar ustunni mahkamlaydi, qator raqami esa erkin — shu sabab butun qator bo‘yaladi. Ajratgich ruscha sozlamada `;`, inglizchada `,`. Usul [Microsoft yordam sahifasida](https://support.microsoft.com/en-us/excel/use-conditional-formatting-to-highlight-information-in-excel) tasvirlangan.

## Qoidalarni boshqarish va tartib

Home → Conditional Formatting → Manage Rules oynasida barcha qoidalar ko‘rinadi: tahrirlash, o‘chirish va tartibini o‘zgartirish mumkin. Ikki qoida bir katakka mos kelsa, ro‘yxatda yuqorida turgani ustun bo‘ladi. Qator nusxalab qo‘yilganda qoidalar ko‘payib ketadi, shuning uchun vaqti-vaqti bilan tozalang.

## Level Marketing tajribasi: rang harakatga aylansin

Biz Toshkentdagi marketing agentlikmiz, kiruvchi arizaga 30 daqiqa ichida javob berishga amal qilamiz. Bu g‘oyani jadvalda ham qo‘llash mumkin: faqat to‘lov emas, javobsiz qolgan ariza ham rang bilan “baqirsin”.

B2B va ishlab chiqarishda kabinetlarimiz bo‘yicha lid-forma arizasi o‘rtacha $1.89, va bunday mijozlar uchun formadan ko‘ra qo‘ng‘iroq tugmasi ko‘pincha yaxshiroq ishlaydi. Sotib olingan ariza kutib qolsa, pul behuda ketadi. Maslahatimiz: A ustunga ariza vaqti, B ustunga qo‘ng‘iroq vaqtini yozing va `=AND($B2="";$A2<>"";NOW()-$A2>TIME(0;30;0))` qoidasi bilan qizilga bo‘yang. Formula jadval qayta hisoblanganda yangilanadi.

Sotuvchi javob tezligini birga tekshirish uchun [bepul audit](/ariza/) so‘rang.

Yana bir tavsiya: har bir rangga bitta aniq harakat va mas’ul odam biriktiring. “Qizil — bugun qo‘ng‘iroq, sariq — shu hafta eslatma” degan qoida varaqning yuqorisida yozib qo‘yilsin.

Har dushanba qizil qatorlar sonini yozib borish ham foydali.

Qoidalar ro‘yxatini varaqdagi izohda yozib qo‘ying.

Qoidani har chorakda ko‘rib chiqing.

## Google Sheets’da shartli formatlash

Kataklarni tanlang, Format → Conditional formatting ni oching, “Format cells if” ro‘yxatidan “Custom formula is” ni tanlab formulani yozing. Boshqa varaqqa murojaat qilish kerak bo‘lsa, [Google yordami](https://support.google.com/docs/answer/78413?hl=en) INDIRECT funksiyasini ko‘rsatadi.

## Qoida ishlamasa

Sana matn ko‘rinishida kiritilgan bo‘lsa, taqqoslash natija bermaydi: katakni umumiy formatga o‘tkazsangiz, haqiqiy sana songa aylanadi, matn esa o‘zgarmaydi. Formuladagi boshlang‘ich qator belgilangan diapazonning birinchi qatoriga mos bo‘lsin. Muddatgacha kunlarni alohida ko‘rsatish uchun [ikki sana orasidagi kunlarni hisoblash](/blog/excel-da-ikki-sana-orasidagi-kunlar/) formulasi qulay.

## Holat ustuni: rangni matn bilan birga yuriting

Rang chiroyli, lekin uni sanab yoki filtrlab bo‘lmaydigan holatlar bor. Shuning uchun yonida matnli ustun ham tuting. E2 ga:

`=IF(D2="Ha";"Yopilgan";IF(C2<TODAY();"Muddati o'tgan "&(TODAY()-C2)&" kun";C2-TODAY()&" kun qoldi"))`

27.12.2026 da yuqoridagi jadvalda “Ravshan” uchun “Muddati o‘tgan 7 kun”, “Nur” uchun “3 kun qoldi”, “Oila” uchun “Yopilgan” chiqadi. Endi kechikkan summani bitta formula bilan yig‘ish mumkin: `=SUMIFS(B2:B100;C2:C100;"<"&TODAY();D2:D100;"Yo'q")` — misolda 3 200 000 so‘m.

## Uch bosqichli eslatma tartibi

| Holat | Rang | Harakat |
|---|---|---|
| 7 kun qoldi | sariq | muloyim eslatma xabari |
| Muddat bugun | to‘q sariq | qo‘ng‘iroq |
| Muddati o‘tgan | qizil | rahbarga ko‘rsatish va kelishuv |

“Muddat bugun” uchun formula `=AND($C2=TODAY();$D2<>"Ha")`. Bu qoidani ro‘yxatda sariqdan yuqoriga qo‘ying, aks holda keng shart uni bosib ketadi. “Stop If True” belgisi ham pastki qoidalar ishlamasligi uchun ishlatiladi.

## Butun jadval sekinlashsa

Minglab qatorga qo‘yilgan va TODAY ishlatadigan qoidalar faylni og‘irlashtirishi mumkin. Qoidani butun ustunga emas, haqiqatan ishlatiladigan diapazonga bering va yopilgan eski yozuvlarni arxiv varag‘iga ko‘chiring.

## Qoidani sinab ko‘rish tartibi

Yangi qoidani darrov butun jadvalga qo‘ymang. Avval besh qatorli sinov varag‘ida tekshiring: bitta o‘tgan sana, bugungi sana, uch kundan keyingi sana, o‘n kundan keyingi sana va bo‘sh katak. Har biriga kutilgan rangni oldindan yozib qo‘ying.

| Sinov sanasi (bugun 27.12.2026) | Kutilgan rang |
|---|---|
| 20.12.2026 | qizil |
| 27.12.2026 | sariq (uchinchi qoida qo‘shilgan bo‘lsa, to‘q sariq) |
| 30.12.2026 | sariq |
| 06.01.2027 | rangsiz |
| bo‘sh | rangsiz |

Bo‘sh katakning qizarib qolishi eng ko‘p uchraydigan xato: Excel bo‘sh katakni nol, ya’ni juda eski sana deb hisoblaydi. Shuning uchun formulada `$C2<>""` sharti turibdi. Barcha beshta holat to‘g‘ri chiqqach, qoidani asosiy varaqqa ko‘chiring va diapazonni tekshiring. Sinov varag‘ini o‘chirmang, keyingi o‘zgarishlarda yana kerak bo‘ladi.

## Yangi xodim uchun izoh

Jadval boshiga uch qatorlik tushuntirish yozing: qizil nima, sariq nima va qator qachon rangsiz bo‘ladi. Shunda yangi odam ranglarni taxmin qilmaydi.

## Arxiv

To‘langan qatorlarni oy oxirida arxiv varag‘iga ko‘chirsangiz, asosiy jadval yengil va o‘qishli qoladi.

## Savol-javob

### Rang bo‘yicha saralasa bo‘ladimi?

Ha, filtr menyusida “Sort by Color” bor.

### Juda ko‘p rang ishlatsam bo‘ladimi?

Ikki-uch rang yetarli: qizil — hozir, sariq — tez orada, rangsiz — tinch.

### Qoida chop etishda ham chiqadimi?

Ha, rangli chop etishda ko‘rinadi; oq-qora bosmada matnli holat ustunini ham qoldiring.

### Formatni boshqa diapazonga ko‘chirish mumkinmi?

Format Painter bilan mumkin, keyin formuladagi manzillarni tekshiring.

## Xulosa

Bir necha qoida jadvalni eslatuvchiga aylantiradi. Qarz va arizalar nazorati jadvalga sig‘may qolgan bo‘lsa, [bepul auditda](/ariza/) yechim tanlaymiz.

## Shu mavzuda yana

- [Excel da IF funksiyasi: shartli hisoblash va misollar](/blog/excel-da-if-funksiyasi-bilan-shartli-hisoblash/)
- [Excel da ikki sana orasidagi kunlarni hisoblash](/blog/excel-da-ikki-sana-orasidagi-kunlar/)
- [Debitor qarz nima, kreditor qarz nima: jadval, shablon](/blog/debitor-va-kreditor-qarz/)
