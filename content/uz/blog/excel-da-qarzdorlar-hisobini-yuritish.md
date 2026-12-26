---
title: Excel da qarzdorlar hisobini yuritish: jadval va formula
description: Excel da qarzdorlar hisobini yuritish: mijoz jadvali, qoldiq va kechikish kunlari formulalari, qarz yoshi bo‘yicha tahlil, eslatma matnlari va nazorat tartibi.
date: 2026-12-27
slug: excel-da-qarzdorlar-hisobini-yuritish
type: article
tags: qarzdorlar, debitorlik, Excel, mijozlar
key: excel-da-qarzdorlar-hisobini-yuritish
rubric: biznes
cohort: biz3
---

Excel da qarzdorlar hisobini yuritish uchun har bir qarzga bitta qator ochasiz: mijoz, hujjat, sana, summa, to‘lash muddati, to‘langani va qoldiq. Qoldiq = summa − to‘langan; kechikkan kun = bugungi sana − muddat. Shu ikki formula kimga birinchi qo‘ng‘iroq qilish kerakligini ko‘rsatadi.

## Jadval ustunlari

| Ustun | Nomi | Nima yoziladi |
|---|---|---|
| A | Mijoz | ism yoki kompaniya |
| B | Telefon | aloqa raqami |
| C | Hujjat | faktura yoki shartnoma raqami |
| D | Berilgan sana | qarz paydo bo‘lgan kun |
| E | Muddat | to‘lash sanasi |
| F | Summa | so‘m |
| G | To‘langan | qisman to‘lovlar yig‘indisi |
| H | Qoldiq | formula |
| I | Kechikkan kun | formula |
| J | Holat / keyingi qadam | izoh |

Mijozning telefon va boshqa shaxsiy ma’lumotlarini kirish huquqi cheklangan faylda saqlang; qoidalar haqida [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasi.

## Formulalar

H2: =F2-G2. I2: =IF(AND(H2>0; TODAY()>E2); TODAY()-E2; 0). Rus tilidagi Excel da funksiya nomlari tarjima qilingan bo‘ladi, ajratgich ; yoki , bo‘lishi mumkin. Kechikkanlarni qizil qilish uchun «Home → Conditional Formatting → New Rule → Use a formula» va =$I2>0 shartini yozing.

Mijoz bo‘yicha jami qarz: =SUMIFS(H:H; A:A; "Sardor Savdo"). Alohida hisobot varag‘ida mijozlarni Pivot Table bilan ham guruhlash mumkin.

## To‘ldirilgan misol (bugun 27.12.2026)

| Mijoz | Muddat | Summa | To‘langan | Qoldiq | Kechikkan kun |
|---|---|---|---|---|---|
| Sardor Savdo | 30.11.2026 | 8 000 000 | 3 000 000 | 5 000 000 | 27 |
| «Lola» salon | 20.12.2026 | 2 400 000 | 0 | 2 400 000 | 7 |
| Umid qurilish | 05.01.2027 | 15 000 000 | 5 000 000 | 10 000 000 | 0 |
| Nodira opa | 10.11.2026 | 1 200 000 | 1 200 000 | 0 | 0 |

Bu shartli misol. Jami ochiq qarz 17 400 000 so‘m, shundan muddati o‘tgani 7 400 000 so‘m.

## Qarz yoshi bo‘yicha tahlil

Qarzni yoshiga qarab guruhlang: 0 kun (muddati kelmagan), 1–7, 8–30, 30 dan ortiq. K2: =IF(H2=0;"Yopilgan";IF(I2=0;"Muddatda";IF(I2<=7;"1-7";IF(I2<=30;"8-30";"30+")))). Guruhlar bo‘yicha yig‘indi SUMIFS bilan olinadi. 30 kundan oshgan qarz o‘sib borsa, yangi qarzga berishni to‘xtatish yoki avans olish haqida qaror qilish kerak.

## Eslatma matnlari

> Assalomu alaykum, [ism]! [sana]dagi [summa] so‘mlik to‘lov muddati yaqinlashmoqda. Savol bo‘lsa, yozing.

> Assalomu alaykum, [ism]. [summa] so‘m to‘lov [kun] kunga kechikdi. Qachon to‘lashingiz mumkin? Aniq sanani yozib bersangiz, qayd qilib qo‘yamiz.

Kelishilgan sanani J ustuniga yozing: «va’da qildi 29.12». Nizo bo‘lsa, huquqshunos bilan maslahatlashing.

## Level Marketing tajribasi: javob tezligi eslatma uchun ham muhim

Level Marketing — Toshkentdagi marketing agentligi; arizaga 30 daqiqa ichida javob berish bizning xizmat tamoyillarimizdan biri. O‘z CRM tizimimizdagi AI-yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan arizalarni jamoaga eslatadi. Qarzdorlar jadvalida ham shu mantiq foydali: kim bilan qachon gaplashilgani yozilmasa, qarz unutiladi.

Maslahatimiz: har bir kechikkan qarzga mas’ul xodim va keyingi qo‘ng‘iroq sanasini belgilang; J ustuni bo‘sh qolgan qarz haftalik yig‘ilishda birinchi ko‘rib chiqilsin. Sotuv jarayonida arizalar yo‘qolayotgan joyni topish uchun [bepul auditga](/ariza/) yozing.

Arizalar bilan ishlashdagi yana bir qoida qarz uchun ham o‘rinli: har bir suhbat oxirida keyingi aniq qadam yozilsin — «29-dekabrda qo‘ng‘iroq», «yangi hisob yuborish», «shartnomani qayta ko‘rish». Qadamsiz yozuv keyingi haftaga sababsiz ko‘chadi.

## Nazorat tartibi

Har dushanba 15 daqiqa: yangi to‘lovlarni G ustuniga kiriting, kechikkanlarni saralang, eng katta 5 tasiga mas’ul belgilang. Oy oxirida ochiq qarzni [Debitor qarz nima, kreditor qarz nima: jadval, shablon](/blog/debitor-va-kreditor-qarz/) hisobi bilan solishtiring. To‘lov rejasi uchun [To‘lov kalendari nima va qanday tuziladi: jadval namunasi](/blog/tolov-kalendari-nima-va-qanday-tuziladi/) ni oching.

## Qarzga sotishdan oldin qoida

Jadval qarzni hisoblaydi, lekin uni kamaytiradigan narsa — oldindan kelishilgan shartlar. Sotuvchilarga bir varaqlik qoida bering:

| Holat | Qaror namunasi |
|---|---|
| Yangi mijoz | qarzsiz yoki 50% avans |
| Doimiy, kechikishsiz | limit doirasida qarz |
| 8–30 kun kechikkan | yangi yuk rahbar ruxsati bilan |
| 30 kundan oshgan | qarzga berilmaydi |

Raqamlar shartli, o‘zingizning marja va aylanma pulingizga moslang. Har doimiy mijoz uchun qarz limitini alohida varaqda yozing va asosiy jadvalda =SUMIFS(H:H; A:A; A2) bilan joriy qarzni solishtiring: limitdan oshsa, katak qizarsin.

Limitni hisoblashda oddiy savol bering: shu mijoz umuman to‘lamasa, biznes bu summani ko‘tara oladimi? Javob «yo‘q» bo‘lsa, limit katta.

## Haftalik hisobot rahbar uchun

Rahbarga butun jadval emas, qisqa xulosa kerak. Uni alohida varaqda to‘rt qator qilib chiqaring: ochiq qarz jami, muddati o‘tgan qarz, 30 kundan oshgan qism va eng katta beshta qarzdor. Formulalar: ochiq qarz =SUM(H:H), muddati o‘tgani =SUMIFS(H:H; I:I; ">0"), 30 kundan oshgani =SUMIFS(H:H; I:I; ">30").

Foydali bitta ko‘rsatkich — muddati o‘tgan qarzning ulushi. Misolimizda 7 400 000 ÷ 17 400 000 ≈ 43%. Har hafta shu raqamni yozib borsangiz, holat yaxshilanyaptimi yoki yo‘qmi, ko‘rinadi. Ulush o‘sayotgan bo‘lsa, sababini qidiring: sotuvchi shartni kelishmayaptimi, hisob kech yuborilyaptimi yoki bitta yirik mijoz hammasini tortyaptimi.

## Nimalarni unutmaslik kerak

Har bir qarzning asosi bo‘lsin: shartnoma, faktura yoki qabul qilingani haqida imzo. Og‘zaki kelishuvni keyin isbotlash qiyin. Qarz beruvchi ham, qabul qiluvchi ham summani va sanani yozma tasdiqlasa, tortishuv kamayadi.

## Qarzdor bilan suhbat

Ish vaqtida qo‘ng‘iroq qiling, summa, sana va hujjatni ayting, mijozning shaxsiyatiga o‘tmang. Ikki variant taklif qiling: butun summani aniq sanada yoki ikki qismga bo‘lib. Suhbatdan keyin kelishilganini qisqa xabar bilan yuboring va sanani J ustuniga yozing. Mijoz ikki marta va’dasini buzsa, to‘lov tushmaguncha yangi yukni qarzga bermang.

## Savol-javob

### Qisman to‘lovlarni qanday yozaman?

G ustuniga jami summani yozing yoki alohida «To‘lovlar» varag‘ida har to‘lovni qator qilib, SUMIFS bilan tortib oling: bu tarix saqlaydi.

### To‘liq to‘langan qarzni o‘chirish kerakmi?

Yo‘q, filtr bilan yashiring. Tarix mijozga keyin qarzga berishda yordam beradi.

### Nechta mijozgacha jadval yetadi?

Aniq chegara yo‘q; bir necha odam bir vaqtda tahrirlab, yozuvlar chalkashsa, CRM yoki hisob dasturiga o‘ting.

## Xulosa

Qoldiq va kechikish formulasi, qarz yoshi guruhlari va haftalik 15 daqiqa — qarzdorlarni nazorat qilishning eng sodda yo‘li.

## Shu mavzuda yana

- [Debitor qarz nima, kreditor qarz nima: jadval, shablon](/blog/debitor-va-kreditor-qarz/)
- [Excel da kassa daftari yuritish: shablon va formulalar](/blog/excel-da-kassa-daftari-yuritish/)
- [To‘lov kalendari nima va qanday tuziladi: jadval namunasi](/blog/tolov-kalendari-nima-va-qanday-tuziladi/)
