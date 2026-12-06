---
title: Debitor qarz nima, kreditor qarz nima: jadval, shablon
description: Debitor qarz nima, kreditor qarz nima, debet va kredit oddiy tilda. Qarzlar muddati jadvali, aylanish formulasi, nasiya qoidalari va tayyor eslatma xabarlari.
date: 2026-12-06
slug: debitor-va-kreditor-qarz
type: article
tags: debitor qarz, kreditor qarz, nasiya, debet va kredit, moliya
key: debitor-va-kreditor-qarz
rubric: biznes
---

Debitor qarz — bu sizga to‘lanishi kerak bo‘lgan pul: mijoz tovarni oldi, lekin hali to‘lamadi. Kreditor qarz esa siz to‘lashingiz kerak bo‘lgan pul: ta’minotchi tovar berdi, siz hali hisob-kitob qilmadingiz. Birinchisi bo‘yicha pul kutasiz, ikkinchisi bo‘yicha pul tayyorlaysiz, shuning uchun ikkalasi muddati bilan alohida yuritiladi.

## Debitor va kreditor qarz farqi

| Savol | Debitor qarz | Kreditor qarz |
|---|---|---|
| Kim qarzdor? | Mijoz sizga | Siz ta’minotchiga |
| Misol | Nasiyaga berilgan tovar, ta’minotchiga berilgan avans | Olingan tovar puli, mijozdan olingan oldindan to‘lov, maosh, soliq |
| Balansda | Aktiv | Passiv (majburiyat) |
| Ko‘paysa | Pulingiz boshqalarda, kassa ozayadi | Pul vaqtincha sizda, lekin muddat yaqinlashadi |
| Xavfi | Qaytmay qolishi | Jarima, yetkazib berish to‘xtashi |
| Asosiy ish | Eslatish va cheklash | Kalendar bo‘yicha to‘lash |

Bir odam ikkalasida ham bo‘lishi mumkin: do‘kon sizga 10 mln so‘m qarz, siz undan 3 mln so‘mlik qadoq olgansiz. Ularni xayolda emas, hujjat bilan o‘zaro yoping.

## Debet va kredit nima: oddiy tilda

Debet va kredit — hisob varag‘ining chap va o‘ng ustuni. Har bir voqea ikki joyga yoziladi: bir hisobning debetiga, boshqasining kreditiga, summa bir xil. Aktiv hisoblarda (pul, tovar, mijozlar qarzi) debet ko‘payish, kredit kamayish.

Do‘konga 10 mln so‘mlik tovarni nasiyaga berdingiz:

| Voqea | Debet | Kredit | Summa |
|---|---|---|---|
| Tovar sotildi | Xaridorlar qarzi (ko‘paydi) | Sotuv tushumi | 10 mln |
| Do‘kon to‘ladi | Bankdagi pul (ko‘paydi) | Xaridorlar qarzi (kamaydi) | 10 mln |

«Debitor» va «kreditor» so‘zlari ham shu ustunlardan: debitor — qarzdor, kreditor — qarz bergan tomon. Hisob raqamlarini buxgalter [21-son BHMS hisoblar rejasidan](https://lex.uz/docs/7282759) oladi, egasiga esa qoldiq va muddat yetadi.

## Debitor qarz jadvali: muddatlar bo‘yicha

Umumiy qarz summasi hech narsa aytmaydi. Uni muddatlarga bo‘lganda muammo ko‘rinadi. **Shartli misol:** Toshkentdagi ulgurji savdo, 6-dekabr, mln so‘m.

| Mijoz | Jami | Muddati kelmagan | 1–30 kun | 31–60 | 61–90 | 90+ |
|---|---|---|---|---|---|---|
| «A» do‘koni | 18 | 18 | | | | |
| «B» market | 25 | 10 | 15 | | | |
| «C» kafesi | 12 | | 4 | 8 | | |
| «D» do‘koni | 9 | | | | 9 | |
| «E» usta | 6 | | | | | 6 |
| **Jami** | **70** | **28** | **19** | **8** | **9** | **6** |

Daftarda 70 mln turibdi, lekin 42 mlnining, ya’ni 60%ining muddati o‘tgan. Endi har bir ustunga yo‘qotish ehtimolini qo‘yamiz (shartli: 1%, 5%, 20%, 40%, 80%): 0,28 + 0,95 + 1,6 + 3,6 + 4,8 = 11,23 mln. Demak, rejaga 70 emas, taxminan 58,8 mln so‘m yozish to‘g‘ri.

Google Sheets shabloni: A — mijoz, B — summa, C — to‘lash sanasi. D2 katakka:

`=IF(TODAY()<=C2;"Muddati kelmagan";IF(TODAY()-C2<=30;"1–30";IF(TODAY()-C2<=60;"31–60";IF(TODAY()-C2<=90;"61–90";"90+"))))`

Ustun yig‘indisi: `=SUMIF(D:D;"31–60";B:B)`. Jadvalingiz nuqtali vergulni qabul qilmasa, vergul qo‘ying.

## Debitor qarz aylanishi formulasi

Formula mijozlar o‘rtacha necha kunda to‘lashini ko‘rsatadi:

> To‘lash muddati, kun = o‘rtacha debitor qarz ÷ nasiyaga sotuv × davr kunlari

Shartli misol, chorak: nasiyaga sotuv 240 mln, debitor qarz boshida 50, oxirida 70, o‘rtacha 60 mln. 60 ÷ 240 × 90 = **22,5 kun**. Shartnomada 14 kun yozilgan bo‘lsa, mijozlar sizdan 8,5 kun bepul kredit olyapti.

Kreditor qarz uchun ham shunday: xarid 180 mln, o‘rtacha qarz 30 mln, 30 ÷ 180 × 90 = **15 kun**. Tovar omborda 25 kun tursa, pul aylanishi: 25 + 22,5 − 15 = **32,5 kun**. Shuncha vaqt biznesni o‘z pulingizdan boqasiz.

Foydasi shunda: kunlik nasiya sotuvi 240 ÷ 90 = 2,67 mln. To‘lash muddatini 5 kunga qisqartirsangiz, kassaga 13,3 mln so‘m qaytadi. Bu [kassa uzilishi](/blog/kassa-uzilishi/)ni yopishning kreditsiz yo‘li.

## Nasiyaga tovar berish qoidalari

Avval nasiyaning narxini biling. Marja 20%, 5 mln so‘mlik tovar qaytmadi: sizning tannarxingiz 4 mln edi. Uni qoplash uchun 4 ÷ 0,2 = **20 mln so‘mlik** yangi sotuv kerak. Bitta yomon qarz to‘rtta yaxshi buyurtmaning foydasini yeydi.

1. **Birinchi ikki xarid — naqd.** Nasiya ishonch tarixidan keyin. [Oldindan to‘lov olish](/blog/oldindan-tolov-olish/) bo‘yicha tayyor iboralar alohida maqolada.
2. **Limit formulasi.** O‘rtacha oylik xarid ÷ 30 × to‘lov kuni. Oyiga 12 mln oladigan mijozga 14 kunga: 12 ÷ 30 × 14 = 5,6 mln. Yangi mijozga yarmi, 2,8 mln.
3. **Muddati o‘tgan qarz turganda yangi tovar yo‘q.** Istisnoni faqat rahbar beradi, sotuvchi emas.
4. **Hujjat.** Shartnoma, hisob-faktura, qabul qilgan odam imzosi. Daftardagi yozuv sudda sust dalil.
5. **Bonus to‘langan puldan.** Sotuvchi foizini jo‘natilgan tovardan emas, tushgan puldan olsin. Bu bitta o‘zgarish eslatishni sotuvchining o‘z ishiga aylantiradi; qanday yozishni [KPI nima](/blog/kpi-nima/) maqolasidan oling.
6. **Har chorak solishtirma dalolatnoma.** Ikki tomon qarz summasini imzolaydi.
7. **Mijozlarni ajrating.** Hammaga bir xil shart bermang: [mijoz turlari](/blog/mijoz-turlari/) bo‘yicha doimiy va yangi mijozga limit har xil.

### Qonun nima deydi

2026-yil dekabr holatiga, tadbirkorlar o‘rtasidagi shartnomalar uchun:

- To‘lovni kechiktirgan xaridor har kun uchun kechikkan summaning **0,4%**i miqdorida penya to‘laydi, jami 50%dan oshmaydi ([670-I-son qonun](https://lex.uz/uz/docs/10872), 32-modda). Misol: 20 mln so‘m, 25 kun: 20 × 0,4% × 25 = 2 mln so‘m. Sud penyani kamaytirishi mumkin.
- Umumiy da’vo muddati **uch yil** ([Fuqarolik kodeksi](https://lex.uz/docs/111189), 150-modda). Qarzdor qarzni tan olganini bildiruvchi harakat qilsa, muddat qaytadan boshlanadi (157-modda). Imzolangan solishtirma dalolatnoma shuning uchun kerak.

Bu umumiy ma’lumot, o‘z ishingiz bo‘yicha yuristga murojaat qiling.

## Qarzni eslatish: tayyor xabarlar

Eslatma ayblov emas, jadval. Uni qarz paydo bo‘lishidan oldin kelishing va har doim bir xil kunda yuboring.

**3 kun oldin:**

> Assalomu alaykum, Jasur aka! 9-dekabr kuni 47-sonli faktura bo‘yicha 5 600 000 so‘m to‘lov sanasi. Rekvizitlar ilovada. Hujjatda savol bo‘lsa, bugun hal qilib beraman.

**To‘lov kuni:**

> Assalomu alaykum! Bugun 47-faktura bo‘yicha to‘lov kuni: 5 600 000 so‘m. To‘lov qilingan bo‘lsa, chekni yuborib qo‘ying, belgilab qo‘yaman.

**3 kun kechiksa:**

> Jasur aka, 47-faktura bo‘yicha 5 600 000 so‘m hali tushmadi. Qaysi kuni o‘tkazasiz? Sana yozsangiz, keyingi buyurtmangizni shunga qarab tayyorlab qo‘yamiz.

**10 kun kechiksa:**

> Jasur aka, to‘lov 10 kun kechikdi. Kelishuvimizga ko‘ra, yangi jo‘natma to‘xtatildi. Ikki yo‘l bor: bugun to‘liq to‘lash yoki ikkiga bo‘lish, yarmi bugun, yarmi 25-dekabrgacha. Qaysi biri qulay?

**30 kundan keyin:** yozma talabnoma, shartnoma raqami, summa, penya hisobi va javob muddati bilan. Guruhda yoki tanishlar oldida eslatmang: munosabat ham, dalil ham yo‘qoladi.

## Kreditor qarzni boshqarish

Kreditor qarz yomon emas: ta’minotchi sizga foizsiz kredit beryapti. Yomoni — uni unutish. Uch qoida yetadi:

- Barcha to‘lovlarni bitta kalendarga yozing: sana, kimga, summa.
- Tartib: soliq va maosh, keyin yagona ta’minotchi, keyin qolganlar.
- Kechiksangiz, oldindan ayting. Muddatdan uch kun oldin aytilgan kechikish muzokara, uch kun keyin aytilgani — ishonchsizlik.

## Savol-javob

### Debitor qarz aktivmi yoki passivmi?

Aktiv, chunki bu sizga tegishli pul, faqat hali boshqaning qo‘lida. Lekin u eng «yumshoq» aktivlardan: 90 kundan oshgan qarzni bank ham, investor ham to‘liq summada hisoblamaydi.

### Umidsiz qarz nima?

Qaytarib olib bo‘lmaydigan qarz. [Soliq kodeksining](https://lex.uz/docs/4674902) 313-moddasiga ko‘ra, bunga sud qarori bilan tugatilgan, qarzdor bankrot bo‘lgan, tugatilgan, vafot etgan yoki da’vo muddati o‘tgan qarz kiradi. Uni foyda solig‘i hisobidan chegirish shartlarini buxgalter bilan ko‘ring.

### Tanishga nasiya berishdan qanday bosh tortish mumkin?

Qoidani odamga emas, tizimga bog‘lang: «Bizda dastur muddati o‘tgan qarz turganda yangi faktura chiqarmaydi, mendan ham so‘ramaydi». O‘rniga tanlov bering: naqdga kichik chegirma yoki yarmi oldindan.

### Qarzlarni qanchada bir tekshirish kerak?

Debitor jadvalini haftada bir, dushanba ertalab 15 daqiqa. Yangi tushgan «31–60» ustunidagi har bir mijozga shu kuni qo‘ng‘iroq qilinadi.

## Xulosa

Debitor qarz — sizning pulingiz boshqalarda, kreditor — boshqalarning puli sizda. Bugun qarzlarni besh ustunli jadvalga yoying, limit va eslatma kunlarini belgilang. Yangi mijoz kelsin, lekin oldindan to‘laydigani kelsin desangiz, Level Marketing bepul auditda reklamangiz qanday mijozni olib kelayotganini ko‘rsatadi.

## Shu mavzuda yana

- [Kassa uzilishi: foydali biznesda pul nega tugaydi](/blog/kassa-uzilishi/)
- [Pul oqimi hisoboti: foyda nega hisobdagi pul emas](/blog/pul-oqimi-hisoboti/)
- [Oldindan to‘lov olish: qachon so‘rash va qanday aytish kerak](/blog/oldindan-tolov-olish/)
