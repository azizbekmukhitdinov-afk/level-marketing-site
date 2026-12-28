---
title: Excel da buyurtmalar jadvali yuritish: tayyor ustunlar
description: Excel da buyurtmalar jadvali yuritish: kerakli ustunlar, holat ro‘yxati, kechikkan buyurtmani ajratish, qarz va oylik hisobot formulalari.
date: 2026-12-27
slug: excel-da-buyurtmalar-jadvali-yuritish
type: article
tags: excel, buyurtmalar, hisob, jadval
key: excel-da-buyurtmalar-jadvali-yuritish
rubric: biznes
cohort: biz3
---

Excel da buyurtmalar jadvali yuritish uchun har bir buyurtmaga bitta qator ajrating: raqam, sana, mijoz, telefon, mahsulot, summa, to‘langan, qarz, yetkazish muddati, holat va mas’ul. Holat ochiladigan ro‘yxatdan tanlanadi, qarz formula bilan hisoblanadi, kechikkan qatorlar esa shartli format bilan o‘zi ajralib turadi.

## Tayyor ustunlar

| Ustun | Nom | Nima yoziladi |
|---|---|---|
| A | № | Takrorlanmas raqam |
| B | Sana | Qabul qilingan kun |
| C | Mijoz | Ism yoki kompaniya |
| D | Telefon | Matn formatida |
| E | Mahsulot | Qisqa tavsif |
| F | Summa | So‘mda |
| G | To‘langan | Oldindan to‘lov |
| H | Qarz | =F2-G2 |
| I | Muddat | Yetkazish sanasi |
| J | Holat | Ro‘yxatdan |
| K | Manba | Reklama, tanish, do‘kon |
| L | Mas’ul | Menejer |

Jadvalni tanlab Ctrl+T bosing: yangi qator qo‘shilsa, formulalar va formatlar o‘zi davom etadi.

## Holat ro‘yxati va raqamlash

J ustuniga Data → Data Validation → List: `Yangi,Tasdiqlandi,Ishlab chiqarishda,Yetkazildi,Yopildi,Bekor` ([ochiladigan ro‘yxat](https://support.microsoft.com/en-us/excel/get-started/create-a-drop-down-list)). Ingliz bo‘lmagan sozlamada ajratuvchi ; bo‘lishi mumkin. Erkin matn yozilsa, hisobot buziladi.

## Kechikkan buyurtmani ajratish

A2:L500 ni belgilab, Home → Conditional Formatting → New Rule → Use a formula:

`=AND($I2<>"";$I2<TODAY();$J2<>"Yopildi";$J2<>"Bekor";$J2<>"Yetkazildi")`

Fon rangini tanlang. Ertalab ochganingizda muddati o‘tganlar ko‘zga tashlanadi. View → Freeze Panes bilan sarlavhani qotiring.

## Hisobot formulalari

Alohida varaqda:

- Oylik summa: =SUMIFS(F:F;B:B;">="&DATE(2026;12;1);B:B;"<"&DATE(2027;1;1);J:J;"<>Bekor")
- Umumiy qarz: =SUMIFS(H:H;J:J;"<>Bekor")
- Ishlab chiqarishdagilar soni: =COUNTIF(J:J;"Ishlab chiqarishda")
- Manba bo‘yicha: =COUNTIF(K:K;"Reklama")

Shartli misol: oyda 40 buyurtma, jami 96 000 000 so‘m, to‘langan 71 000 000 — qarz 25 000 000 so‘m.

## Level Marketing tajribasi: «Manba» ustuni nega shart

Level Marketing — Toshkentdagi marketing agentligi; 3 yildan beri ishlaymiz, 200 dan ortiq loyihada qatnashganmiz. Reklama kabineti faqat ariza va uning narxini ko‘rsatadi: buyurtma bo‘ldimi, buni sizning jadvalingiz aytadi. Shuning uchun «Manba» ustunini birinchi kundan to‘ldirishni maslahat beramiz.

Arzon ariza bilan foydali ariza farq qilishi mumkin. Reklama kabinetlarimiz bo‘yicha mebelda lid formasidagi bitta lid o‘rtacha 4,39 dollar, direktga yozgan xabar esa taxminan 1,2 dollar. Qaysi biri ko‘proq buyurtma berayotganini faqat jadval ko‘rsatadi. Biz arizaga 30 daqiqa ichida javob berishni ham me’yor qilamiz.

Reklama va buyurtmalarni birga tahlil qilish uchun [bepul auditga yoziling](/ariza/).

Oy oxirida har bir manba bo‘yicha arizalar soni bilan buyurtmalar sonini yonma-yon qo‘ying: qaysi kanal ko‘p yozadi-yu kam sotib olishi shunda ko‘rinadi.

## Kunlik tartib

1. Ertalab rangli (kechikkan) qatorlarni ko‘ring.
2. «Yangi» holatidagilarga qo‘ng‘iroq qiling.
3. Kun oxirida to‘lovlarni G ustuniga kiriting.
4. Haftada bir marta yopilgan oy nusxasini saqlang.

Mijozlar qaytib kelayotgan bo‘lsa, shu ma’lumotdan [RFM tahlil](/blog/rfm-tahlil/) qilish mumkin. Bir necha xodim birga ishlasa, Google Sheets’da [huquqlarni sozlang](/blog/google-sheets-da-jadvalni-birgalikda-tahrirlash-huquqlari/). Jarayon murakkablashsa (eslatma, qo‘ng‘iroq yozuvi, bir necha bosqich), CRM haqida o‘ylang.

## To‘ldirilgan misol

Shartli uchta qator:

| № | Sana | Mijoz | Summa | To‘langan | Qarz | Muddat | Holat | Manba |
|---|---|---|---|---|---|---|---|---|
| 101 | 01.12 | Alisher | 3 200 000 | 1 000 000 | 2 200 000 | 10.12 | Yetkazildi | Reklama |
| 102 | 03.12 | Nodira | 1 450 000 | 1 450 000 | 0 | 08.12 | Yopildi | Tanish |
| 103 | 05.12 | Sherzod | 5 600 000 | 2 000 000 | 3 600 000 | 20.12 | Ishlab chiqarishda | Reklama |

103-qatorda muddat 20-dekabr, holat esa hali ishlab chiqarishda: bugun 27-dekabr bo‘lsa, shartli format uni qizil qiladi. 101-buyurtma yetkazilgan, lekin 2 200 000 so‘m qarz turibdi, demak u alohida qo‘ng‘iroq ro‘yxatiga kiradi.

## Qarzdorlar ro‘yxati

Microsoft 365 da bitta formula: =FILTER(A2:L500;(H2:H500>0)*(J2:J500<>"Bekor");"qarz yo‘q"). Natija alohida varaqda o‘zi yangilanadi. Eski versiyada H ustuniga filtr qo‘yib, 0 dan kattalarni ko‘ring.

## Manbalar bo‘yicha natija

| Manba | Buyurtma soni | Summa |
|---|---|---|
| Reklama | =COUNTIF(K:K;A2) | =SUMIFS(F:F;K:K;A2) |
| Tanish | =COUNTIF(K:K;A3) | =SUMIFS(F:F;K:K;A3) |
| Do‘kon | =COUNTIF(K:K;A4) | =SUMIFS(F:F;K:K;A4) |

Reklama sarfini shu jadvaldagi reklama buyurtmalari soniga bo‘lsangiz, bitta buyurtma qanchaga tushayotganini bilasiz. Sarf dollarda bo‘lsa, so‘mga bir xil kurs bilan o‘tkazing.

## Jadvalni buzmaydigan qoidalar

Qatorni o‘chirmang, «Bekor» holatini qo‘ying. Bitta katakka ikki ma’lumot yozmang. Sanani har doim bir formatda kiriting. Yangi ustun kerak bo‘lsa, jadval oxiriga qo‘shing va formulalarni tekshiring.

## Haftalik yig‘ilish uchun to‘rt savol

Jadval faqat yozib borish uchun emas. Haftada bir marta 20 daqiqa ajrating va to‘rt savolga javob bering: qaysi buyurtma muddatdan o‘tdi va nega; qancha pul qarzda turibdi va kim qo‘ng‘iroq qiladi; qaysi manbadan buyurtma ko‘paydi yoki kamaydi; qaysi holatda buyurtmalar eng uzoq turib qolyapti. Har savolga bitta mas’ul va sana yozing. Keyingi yig‘ilishni shu ro‘yxatdan boshlang. Uch-to‘rt haftada takrorlanadigan muammo ko‘rinadi: masalan, bir bosqichda hujjat kutilayotgani yoki bir mahsulot doim kechikayotgani.

Jadvalni joriy etishda jamoaga bir marta ko‘rsatib bering va birinchi hafta har kuni to‘ldirilganini tekshiring.

Ishlatilmaydigan ustunlarni olib tashlang: qator qancha qisqa bo‘lsa, shuncha toza yuritiladi.

## Savol-javob

### Bir buyurtmada bir nechta mahsulot bo‘lsa?

Ikkinchi «Buyurtma qatorlari» varag‘ini oching: buyurtma raqami, mahsulot, soni, narx. Asosiy jadvaldagi summa =SUMIFS bilan yig‘iladi.

### Takroriy raqam kiritilishini qanday to‘xtataman?

A ustuniga Data Validation → Custom: =COUNTIF($A:$A;A2)=1.

### Mijoz telefonini qanday saqlayman?

Ustunga Text formatini oldindan bering, shunda boshidagi + va nollar yo‘qolmaydi.

### Oylik fayl ochgan yaxshimi yoki bitta?

Bitta fayl va sana bo‘yicha filtr qulayroq. Juda kattalashsa, o‘tgan yilni arxivga oling.

## Xulosa

Bir qator — bir buyurtma, holat — ro‘yxatdan, qarz va kechikish — formuladan. Manba ustuni reklama pulining natijasini ko‘rsatadi.

## Shu mavzuda yana

- [Google Sheets’da CRM shablon: ustunlar, formulalar va tartib](/blog/google-sheetsda-crm-shablon/)
- [Excel da hisob-faktura shakli tayyorlash: formulalar](/blog/excel-da-hisob-faktura-shakli-tayyorlash/)
- [Excel da filtr va saralash: qadamlar va tayyor misol](/blog/excel-da-filtr-va-saralash/)
