---
title: Kredit foizini hisoblash: annuitet va differensial
description: Kredit foizini hisoblash: annuitet va differensial usul formulalari, so‘mda to‘liq jadval, ortiqcha to‘lov farqi, to‘liq kredit qiymati va Excel formulasi.
date: 2026-12-25
slug: kredit-foizini-hisoblash
type: article
tags: kredit, foiz, moliya, hisob-kitob, biznes
key: kredit-foizini-hisoblash
rubric: biznes
cohort: biz
---

Kredit foizini hisoblash uchun qolgan asosiy qarzni yillik stavkaga ko‘paytirib, 12 ga bo‘ling — bu bir oylik foiz. Differensial usulda asosiy qarz teng bo‘laklarda qaytariladi va to‘lov kamayib boradi; annuitet usulida har oy to‘lov bir xil, lekin boshida foiz ulushi katta bo‘ladi.

## Oylik foiz formulasi

**Oylik foiz = qoldiq qarz × yillik stavka ÷ 12.** Shartli misol: 12 000 000 so‘m, yillik 24%. Birinchi oy foizi 12 000 000 × 0,24 ÷ 12 = 240 000 so‘m. Banklar foizni kunlik ham hisoblashi mumkin (qoldiq × stavka ÷ 365 × kunlar), shuning uchun natija ozgina farq qiladi: shartnomangizdagi tartibni o‘qing.

## Differensial usul

Asosiy qarz har oy teng: 12 000 000 ÷ 12 = 1 000 000. Foiz qoldiqdan olinadi.

| Oy | Qoldiq | Foiz (2% oyiga) | To‘lov |
|---|---|---|---|
| 1 | 12 000 000 | 240 000 | 1 240 000 |
| 2 | 11 000 000 | 220 000 | 1 220 000 |
| 6 | 7 000 000 | 140 000 | 1 140 000 |
| 12 | 1 000 000 | 20 000 | 1 020 000 |

Yillik foiz jami 1 560 000 so‘m, jami to‘lov 13 560 000.

## Annuitet usul

Oylik to‘lov formulasi: **T = Q × r ÷ (1 − (1 + r)^−n)**, bunda Q — qarz, r — oylik stavka, n — oylar soni. 12 000 000, r = 0,02, n = 12 uchun T ≈ 1 134 715 so‘m. Jami to‘lov taxminan 13 616 582, foiz 1 616 582 so‘m — differensialdan 56 582 so‘m ko‘p.

Birinchi oyda 1 134 715 ning 240 000 si foiz, 894 715 i asosiy qarz. Oxirida foiz ulushi juda kichrayadi.

## Qaysi usulni tanlash

| Holat | Mosroq usul |
|---|---|
| Boshida daromad past, barqaror to‘lov kerak | Annuitet |
| Umumiy foizni kamaytirmoqchisiz, boshida to‘lay olasiz | Differensial |
| Muddatidan oldin yopish rejasi | Ikkalasi; shartnomada qayta hisobni tekshiring |

Usul shartnomada tomonlar kelishuvi bilan yoziladi ([Markaziy bank nizomi, 3030](https://lex.uz/docs/-3804290), 2026-yil dekabr holatiga).

## To‘liq kredit qiymati: stavkadan kattaroq raqam

Nominal stavka yetarli emas: komissiya va sug‘urta ham pul. Jismoniy shaxslar uchun kredit shartnomasida kreditning to‘liq qiymati birinchi sahifada ko‘rsatilishi shart ([o‘sha nizom](https://lex.uz/docs/-3804290)). Ikki taklifni shu raqam bo‘yicha solishtiring. YaTT yoki kompaniyaga kreditda shartlarni bankdan yozma oling. To‘lov jadvali shartnomaga ilova qilinishi kerak.

## Level Marketing tajribasi: kreditni reklamaga solishdan oldin

Level Marketing — Toshkentdagi 25 dan ortiq mutaxassisli marketing agentligi, biz 600 000 dollardan ortiq Meta reklama byudjetini boshqarganmiz. Ba’zi tadbirkor qarz pulini reklamaga tikishni o‘ylaydi. Maslahatimiz: avval kichik sinov byudjeti bilan ariza narxi va sotuvga o‘tish ulushini o‘lchang, keyingina kengaytiring.

Reklama kabinetlarimiz bo‘yicha o‘rtacha ariza mebel va interyerda $4,39, B2B va ishlab chiqarishda $1,89; bu sotuv narxi emas. Kreditning oylik to‘lovi sof marjadan kichik bo‘lishi kerak. Voronkangizni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Har bir loyihada boshlang‘ich nuqtani yozib, oylik hisobotda reja va faktni solishtiramiz. Qarz olgan biznesga ham shu odat foydali: kredit to‘lovi jadvalda alohida qator bo‘lsin va u reklama natijasi bilan yonma-yon ko‘rilsin.

## Qarz yukini tekshirish

Jismoniy shaxslar uchun Markaziy bank [qarz yuki ko‘rsatkichiga chegara](https://cbu.uz/uz/financial-stability/macroprudential-policy-tools/debt-service-to-income/) qo‘ygan — shartlarini o‘z holatingiz bo‘yicha bankdan aniqlang. Biznes uchun oylik to‘lovni eng past oydagi erkin pul bilan solishtiring. Kredit turlari va garov haqida [kichik biznes krediti](/blog/kichik-biznes-krediti/) maqolasida.

Shartli misol: oylik erkin pul 4 000 000 so‘m, yuqoridagi to‘lov 1 134 715 so‘m bo‘lsa, qarz yuki 28%. Erkin pul 30% kamayib 2 800 000 so‘m bo‘lsa, yuk 41% ga chiqadi.

## Excelda hisoblash

Annuitet: =PMT(24%/12; 12; -12000000) ≈ 1 134 715. Excel tili boshqa bo‘lsa, funksiya nomi ham boshqacha bo‘lishi mumkin, dasturingizdagi nomni tekshiring. Differensial: har qatorga foiz =qoldiq*24%/12, to‘lov =1000000+foiz.

## Kredit olishdan oldingi savollar

1. To‘liq kredit qiymati necha foiz?
2. Komissiya, sug‘urta va baholash haqi qancha?
3. Muddatidan oldin yopishda nima bo‘ladi?
4. Kechikishda qanday jarima hisoblanadi?
5. Stavka o‘zgaruvchanmi?

## Ikki taklifni taqqoslash: misol

Banklar taklifini faqat stavkaga qarab tanlamang. Shartli misol, 12 000 000 so‘m, 12 oy, differensial usul:

| Ko‘rsatkich | A taklif | B taklif |
|---|---|---|
| Yillik stavka | 24% | 22% |
| Foiz jami | 1 560 000 | 1 430 000 |
| Komissiya va sug‘urta | 0 | 300 000 |
| Umumiy qo‘shimcha xarajat | 1 560 000 | 1 730 000 |

Stavkasi past B taklif amalda 170 000 so‘mga qimmatroq chiqadi. Shuning uchun to‘liq kredit qiymatini va barcha to‘lovlar ro‘yxatini so‘rang.

Kredit muddatini ham solishtiring: muddat uzaysa oylik to‘lov kamayadi, ammo jami foiz ortadi. Pulni ishlatadigan narsa qancha vaqtda foyda keltirishiga qarab muddat tanlang. Tez aylanadigan tovarga uch yillik qarz keraksiz foiz to‘lashga olib keladi.

Muddatidan oldin qisman yopish imkonini ham so‘rang: ortiqcha pul paydo bo‘lsa, asosiy qarzni kamaytirib, keyingi oylar foizini qisqartirasiz. Bunda bank yangi to‘lov jadvalini berishi kerak.

## Savol-javob

### 10 000 000 so‘m, yillik 24%, bir oy foizi?

200 000 so‘m.

### Annuitet har doim qimmatmi?

Bir xil muddat va stavkada jami foiz odatda ko‘proq, lekin to‘lov boshida yengilroq.

### Muddatidan oldin yopsam, foiz qaytadimi?

Foiz qolgan qarzdan hisoblanadi, tartibni shartnomadan tekshiring.

### Yillik 24% oyiga 2% degani to‘g‘rimi?

Nominal hisobda ha, lekin ustama xarajatlar haqiqiy qiymatni oshiradi.

## Xulosa

Usulni tanlang, jadvalni so‘rang va to‘liq qiymatni solishtiring. Bu moliyaviy maslahat emas. Reklama rejasini [bepul auditda](/ariza/) tekshiramiz.

## Shu mavzuda yana

- [Kichik biznes uchun kredit: turlari, hujjatlar, hisob](/blog/kichik-biznes-krediti/)
- [Foiz hisoblash: formulalar, misollar va jadval](/blog/foiz-hisoblash/)
- [Pul oqimi hisoboti: foyda nega hisobdagi pul emas](/blog/pul-oqimi-hisoboti/)
