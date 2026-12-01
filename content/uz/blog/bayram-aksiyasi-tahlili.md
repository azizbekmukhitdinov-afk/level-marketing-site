---
title: Bayram aksiyasi tahlili: sotuv o‘sdi, foyda-chi?
description: Bayramdan keyin aksiyani qanday tahlil qilish: bazaviy sotuv, qo‘shimcha savdo, oldinga surilgan talab, chegirmadan keyingi marja, yangi va doimiy mijozlar.
date: 2026-12-02
slug: bayram-aksiyasi-tahlili
type: article
tags: aksiya tahlili, bayram savdosi, marja, inkrementallik, chegirma
key: bayram-aksiyasi-tahlili
rubric: biznes
---

Bayram aksiyasidan keyin ko‘pchilik bitta raqamga qaraydi: «haftalik tushum ikki baravar oshdi». Lekin tushumning o‘sishi foyda o‘sganini anglatmaydi. Aksiya haqiqatan nima bergani uchta savolga bog‘liq: chegirmasiz ham qancha sotilardi, keyingi haftalardagi sotuvdan qanchasi oldinga «tortib olindi» va chegirmadan keyin marjada nima qoldi. Bu maqolada shu savollarga javob beradigan oddiy tahlil tartibini va to‘ldirish uchun jadval shablonini beramiz.

## Nega «tushum oshdi» — yetarli javob emas

Aksiya paytidagi sotuv uch qismdan iborat:

- **Bazaviy sotuv** — aksiyasiz ham bo‘ladigan savdo. Doimiy mijozlar bayramda baribir xarid qilardi.
- **Qo‘shimcha (inkremental) sotuv** — faqat aksiya tufayli paydo bo‘lgan savdo.
- **Oldinga surilgan talab** — keyingi haftalarda bo‘ladigan xarid, mijoz uni chegirma uchun ertaroq qildi.

Faqat ikkinchi qism aksiyaning haqiqiy natijasi. Birinchi qismga chegirma berib, siz marjani bekorga yo‘qotasiz; uchinchi qism esa aksiyadan keyingi «sukunat» bilan qaytadi. Bu mantiq [inkrementallik va lift test](/blog/inkrementallik-lift-test/) bilan bir xil: «sotuv reklamasiz ham bo‘larmidi?» degan savol aksiyaga ham tegishli.

## 1-qadam. Bazaviy sotuvni aniqlang

Bazaviy sotuvni hisoblashning uchta usuli bor, aniqligi bo‘yicha o‘sib boradi:

| Usul | Qanday hisoblanadi | Qachon mos |
|---|---|---|
| Oldingi haftalar o‘rtachasi | Aksiyadan oldingi 4–6 hafta o‘rtachasi, anomaliyalarsiz | Mavsumiylik kuchsiz bo‘lsa |
| O‘tgan yil × o‘sish | O‘tgan yil shu davr sotuvi × yillik o‘sish koeffitsiyenti | Bayram har yili bir vaqtda bo‘lsa |
| Nazorat guruhi | Aksiya bo‘lmagan filial, hudud yoki tovar guruhi bilan taqqoslash | Bir nechta filial yoki kategoriya bo‘lsa |

Muhim: bayram o‘zi talabni oshiradi. 8-mart yoki Yangi yil oldidan sovg‘a do‘koni aksiyasiz ham ko‘proq sotadi. Shuning uchun oddiy haftani emas, o‘tgan yilgi bayram haftasini asos qilib olish ko‘pincha aniqroq. Oylik koeffitsiyentlarni olish uchun mavsumiylik indeksidan foydalaning.

## 2-qadam. Oldinga surilgan talabni o‘lchang

Aksiyadan keyingi 2–4 hafta sotuvni ham bazaviy daraja bilan solishtiring. Agar keyingi haftalar bazadan past bo‘lsa, bu farq aksiyaning «narxi»: mijozlar keyinroq qilishi kerak bo‘lgan xaridni oldinroq qildi.

Shuningdek aksiyadan oldingi haftaga qarang. Aksiyani erta e’lon qilsangiz, odamlar xaridni kechiktiradi va aksiyadan oldin ham pasayish bo‘ladi. Shuning uchun tahlil oynasi kamida «aksiyadan oldin 1 hafta + aksiya + keyin 2–4 hafta» bo‘lishi kerak. Uzoq muddatli tovarlarda (texnika, mebel) bu oyna uzunroq: oldinga surilgan talab bir necha oy keyin ham sezilishi mumkin.

## 3-qadam. Chegirmadan keyingi marjani hisoblang

Bu eng ko‘p unutiladigan qadam. Chegirma tushumdan emas, marjadan olinadi. Agar marjangiz 35% bo‘lsa, 20% chegirma marjaning yarmidan ko‘pini yeydi.

Formula: chegirmadan keyingi marja = (1 − chegirma − tannarx ulushi) / (1 − chegirma). Tannarx ulushi 65%, chegirma 20% bo‘lsa: (1 − 0,20 − 0,65) / 0,80 = 18,75%. Ya’ni har 100 so‘m tushumdan foyda 35 so‘mdan 18,75 so‘mga tushdi.

Foydani saqlab qolish uchun sotuv hajmi qancha o‘sishi kerak? Birlik foydasi 0,35 dan 0,15 ga (narxga nisbatan) tushgani uchun sotilgan dona 0,35 / 0,15 = 2,33 baravar oshishi kerak. Tushum bo‘yicha bu 2,33 × 0,8 = 1,87 baravar demak. Agar aksiya tushumni 1,8 baravar oshirgan bo‘lsa, siz hali ham zarardasiz. Marja va ustama farqini [marja va ustama](/blog/marja-va-ustama/) maqolasida batafsil ko‘rsatganmiz.

## Shartli misol: tushum +40 mln, foyda −23 mln

Shartli misol. Kiyim do‘koni odatda haftasiga 100 mln so‘m sotadi, yalpi marja 35%. Bayram haftasida 20% chegirma qilindi va qo‘shimcha 8 mln so‘m reklama sarflandi.

| Hafta | Tushum, mln so‘m | Baza, mln so‘m | Farq | Yalpi foyda, mln so‘m |
|---|---|---|---|---|
| Aksiya haftasi | 180 | 100 | +80 | 33,75 (18,75% marja) |
| Keyingi hafta | 70 | 100 | −30 | 24,5 |
| Undan keyingi hafta | 90 | 100 | −10 | 31,5 |
| **3 hafta jami** | 340 | 300 | +40 | 89,75 |
| Qo‘shimcha reklama | | | | −8 |
| **Natija** | | | | 81,75 |

Aksiyasiz 3 haftada yalpi foyda 300 × 35% = 105 mln bo‘lardi. Aksiya bilan — 81,75 mln. Tushum 40 mln oshdi, lekin foyda 23,25 mln kamaydi. Hisobotda «sotuv 80% o‘sdi» deb yozilgan bo‘lardi.

Bu aksiya behuda degani emas. Agar u yangi mijozlar olib kelgan bo‘lsa va ular qaytsa, yo‘qotish keyinroq qoplanishi mumkin. Buni 4-qadamda tekshiramiz.

## 4-qadam. Yangi va doimiy mijozlarni ajrating

Chekni telefon raqami, sodiqlik kartasi yoki CRM orqali mijozga bog‘lasangiz, aksiyani ikki qismga bo‘lasiz:

- **Doimiy mijozlar** chegirmani olgan bo‘lsa, ularning katta qismi baribir xarid qilardi. Bu sof marja yo‘qotishi.
- **Yangi mijozlar** — aksiyaning asosiy foydasi bo‘lishi mumkin. Lekin faqat ular qaytib kelsa.

Misolni davom ettiramiz. Aksiyada 400 ta yangi mijoz keldi. Agar 90 kun ichida 20% i qayta xarid qilsa va har qayta xariddan o‘rtacha 120 ming so‘m yalpi foyda qolsa: 400 × 0,2 × 120 000 = 9,6 mln so‘m. Bu 23,25 mln yo‘qotishni qoplamaydi. Aksiya foydaga chiqishi uchun yoki qayta xarid ancha yuqori bo‘lishi, yoki chegirma kichikroq bo‘lishi kerak edi.

Yangi mijozlarning qaytishini kuzatish uchun [kogorta tahlili](/blog/kogorta-tahlili/) jadvalini oching: aksiya oyida kelganlarni alohida qator qilib, 30, 60, 90 kundagi qaytishini oddiy oy mijozlari bilan solishtiring. Ko‘pincha chegirma bilan kelgan mijoz kamroq qaytadi — buni bilish keyingi aksiyani rejalashtirishda muhim.

## 5-qadam. Qaysi kanal va qaysi tovar ishladi

Umumiy natijadan tashqari ikkita kesimga qarang:

- **Kanallar bo‘yicha.** Har bir kanal uchun alohida [promokod](/blog/promokod-marketing/) yoki UTM belgilasangiz, qaysi reklama yangi mijoz, qaysi biri faqat doimiy mijozlarni olib kelganini ko‘rasiz.
- **Tovarlar bo‘yicha.** Chegirmali tovar bilan birga to‘liq narxda nima sotildi? Agar mijoz chegirmali ko‘ylak bilan to‘liq narxdagi poyabzal olgan bo‘lsa, savatcha marjasi yaxshiroq. Qaysi tovar tugab qolgani va qaysi biri qoldiq bo‘lib qolganini ham yozing.

## Tahlil shabloni

Har bir aksiyadan keyin shu jadvalni to‘ldiring va jamoa bilan muhokama qiling:

| Ko‘rsatkich | Formula yoki manba | Qiymat |
|---|---|---|
| Bazaviy sotuv (tahlil oynasi) | Oldingi haftalar, o‘tgan yil yoki nazorat guruhi | |
| Haqiqiy sotuv (oyna) | Kassa yoki CRM | |
| Qo‘shimcha tushum | Haqiqiy − baza | |
| Oldinga surilgan talab | Aksiyadan keyingi haftalardagi bazadan past qism | |
| O‘rtacha chegirma | Chegirma summasi / to‘liq narxdagi tushum | |
| Yalpi foyda (oyna) | Tushum − tannarx | |
| Bazaviy yalpi foyda | Baza × odatiy marja | |
| Aksiya xarajatlari | Reklama, chop etish, bonuslar | |
| Sof natija | Yalpi foyda − xarajatlar − bazaviy foyda | |
| Yangi mijozlar soni va ulushi | CRM yoki sodiqlik tizimi | |
| 90 kunlik qayta xarid | Kogorta jadvali | |
| O‘rtacha chek: aksiya vs oddiy | Tushum / cheklar soni | |
| Tugab qolgan / qolgan tovarlar | Ombor hisoboti | |

Rejani oldindan yozib qo‘ysangiz, tahlil osonlashadi: aksiyadan oldin «qancha qo‘shimcha tushum va qancha yangi mijoz kutamiz» deb yozing, keyin [plan-fakt tahlili](/blog/plan-fakt-tahlili/) qiling.

## Ko‘p uchraydigan xatolar

- Bazani oddiy haftadan olish, bayram ta’sirini aksiyaga yozib yuborish.
- Aksiyadan keyingi pasayishni «mavsum tushdi» deb tushuntirish.
- Tushumni chegirmadan oldingi narxda hisoblash.
- Doimiy mijozlarga berilgan chegirmani «sodiqlikka investitsiya» deb, raqamsiz oqlash.
- Har yili bir xil aksiyani takrorlab, mijozlarni faqat chegirmada xarid qilishga o‘rgatish — bu [chegirma tuzog‘i](/blog/chegirma-tuzogi/).

## Savol-javob

### Tahlilni qachon qilish kerak?

Birinchi ko‘rinishni aksiyadan bir hafta keyin qiling, lekin yakuniy xulosani 4 haftadan keyin chiqaring: oldinga surilgan talab shu vaqtda ko‘rinadi. Yangi mijozlarning qaytishi bo‘yicha xulosa uchun 90 kun kuting.

### Nazorat guruhi bo‘lmasa nima qilish kerak?

O‘tgan yilgi shu bayram haftasini yillik o‘sish koeffitsiyenti bilan asos qiling. Keyingi aksiyada esa bitta filial, hudud yoki tovar guruhini ataylab aksiyasiz qoldiring — bu eng arzon va eng aniq test.

### Aksiya zarar bersa, umuman qilmaslik kerakmi?

Yo‘q, uni boshqacha qurish kerak. Chegirma o‘rniga sovg‘a, to‘plam, keyingi xaridga bonus yoki faqat yangi mijozlar uchun taklif marjani kamroq yeydi. Doimiy mijozlarga esa chegirma emas, imtiyoz bering.

### Qaysi ko‘rsatkich eng muhim?

Aksiya oynasidagi sof natija: yalpi foyda minus xarajatlar minus bazaviy foyda. Tushum, cheklar soni va obunachilar o‘sishi — yordamchi ko‘rsatkichlar.

## Xulosa

Bayram aksiyasini to‘g‘ri baholash uchun tushumga emas, qo‘shimcha foydaga qarang: bazani to‘g‘ri tanlang, oldinga surilgan talabni hisoblang, chegirmadan keyingi marjani ko‘ring va yangi mijozlarning qaytishini kuzating. Bir sahifalik shablon keyingi aksiyani foydali qiladi. Agar bayram natijalaringizni reklama va CRM ma’lumotlari bilan birga ko‘rib chiqmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Inkrementallik va lift test: sotuv reklamasiz ham bo‘larmidi?](/blog/inkrementallik-lift-test/)
- [Chegirma tuzog‘i: aksiyasiz sotishni qanday o‘rganish](/blog/chegirma-tuzogi/)
- [Qora juma (Black Friday) aksiyasi: marjani yo‘qotmasdan sotish](/blog/qora-juma-aksiya/)
