---
title: Excel da katakchalarni birlashtirib matn qo‘shish: 5 usul
description: Excel da katakchalarni birlashtirib matn qo‘shish: & belgisi, TEXTJOIN, CONCAT, TEXT formati va Ctrl+E. Mijozga xabar tayyorlash misoli.
date: 2026-12-27
slug: excel-da-katakchalarni-birlashtirib-matn-qoshish
type: article
tags: excel, matn birlashtirish, textjoin, formulalar
key: excel-da-katakchalarni-birlashtirib-matn-qoshish
rubric: biznes
cohort: biz3
---

Excel da katakchalarni birlashtirib matn qo‘shishning eng oddiy yo‘li — & belgisi: =A2&" "&B2 ikki katakdagi matnni oraga probel qo‘yib ulaydi. Ko‘p katak va ajratuvchi kerak bo‘lsa, TEXTJOIN qulay. Home menyusidagi Merge Cells esa boshqa amal: u matnni ulamaydi, kataklarni birlashtiradi.

## & belgisi bilan ulash

Qo‘shtirnoq ichidagi har qanday matn natijaga o‘zgarishsiz tushadi. Shartli jadval (A1:D4):

| Ism | Familiya | Mahsulot | Summa |
|---|---|---|---|
| Dilnoza | Karimova | Divan | 4200000 |
| Sardor | Aliyev | Stol | 1350000 |
| Malika | Rahimova | Shkaf | 3100000 |

- To‘liq ism: `=A2&" "&B2` → Dilnoza Karimova
- Qo‘shimcha so‘z bilan: `="Mijoz: "&A2&" "&B2`
- Bir nechta qatorli katak: `=A2&CHAR(10)&C2` (Wrap Text yoqilgan bo‘lsin)

## TEXTJOIN va CONCAT farqi

TEXTJOIN(ajratuvchi; bo‘shlarni o‘tkazish; diapazon) bitta belgini barcha qiymatlar orasiga qo‘yadi: `=TEXTJOIN(", ";TRUE;C2:C4)` → «Divan, Stol, Shkaf». TRUE bo‘sh kataklarni tashlab ketadi.

CONCAT ham diapazon qabul qiladi, lekin ajratuvchi qo‘ymaydi: `=CONCAT(A2:B2)` → DilnozaKarimova. Eski CONCATENATE ham ishlaydi, ammo kataklarni bittalab yozishni talab qiladi. Rasmiy tavsif: [matnni birlashtirish bo‘yicha qo‘llanma](https://support.microsoft.com/en-us/excel/get-started/combine-text-from-two-or-more-cells-into-one-cell-in-microsoft-excel) va [CONCAT funksiyasi](https://support.microsoft.com/en-us/excel/functions/concat-function).

O‘zbekistondagi ko‘p kompyuterlarda argumentlar ; bilan, ingliz sozlamasida vergul bilan ajratiladi.

## Son va sana formati yo‘qolmasligi uchun

Ulashda son «yalang‘och» holda chiqadi: 4200000, sana esa 46000 atrofidagi raqamga aylanadi. TEXT funksiyasi ko‘rinishni saqlaydi:

- `=C2&" — "&TEXT(D2;"# ##0")&" so‘m"` → Divan — 4 200 000 so‘m
- `="Sana: "&TEXT(E2;"dd.mm.yyyy")`
- `=TEXT(F2;"0%")&" chegirma"`

Format kodi mintaqa sozlamasiga bog‘liq: ayrim kompyuterlarda mingliklar uchun "#,##0" yoziladi.

## Ctrl+E: formulasiz usul

Qo‘shni ustunning birinchi katagiga kerakli natijani qo‘lda yozing, ikkinchi qatorda Ctrl+E bosing yoki Data → Flash Fill. Excel namunadan qoidani topib, qolganini to‘ldiradi ([Flash Fill](https://support.microsoft.com/en-us/office/using-flash-fill-in-excel-3f9bcf1e-db93-4890-94a0-1578341f73f7)). Natija formula emas: manba o‘zgarsa, yangilanmaydi.

## Level Marketing tajribasi: arizalarni tartibli ko‘rinishga keltirish

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz va 200 dan ortiq loyihada qatnashganmiz. Reklama formasidan kelgan arizalarda ism, telefon, shahar alohida ustunlarda turadi, menejerga esa bitta aniq qator kerak bo‘ladi: kim, qayerdan, nima so‘ragan.

`=A2&", "&B2&", "&C2` kabi yig‘ma ustunni chatga yuborish uchun tayyorlab qo‘ysangiz, qo‘ng‘iroq tezlashadi. Biz lidga 30 daqiqa ichida javob berishni me’yor qilamiz. Mebel nishasida reklama kabinetlarimiz bo‘yicha lid formasidagi bitta lid o‘rtacha 4,39 dollar turadi, shuning uchun yo‘qolgan yoki chalkash yozilgan ariza sezilarli zarar.

Maslahat: telefon raqamini matn formatida saqlang, aks holda boshidagi belgilar yo‘qoladi. Arizalar bilan ishlash tartibingizni tekshirib ko‘rish uchun [bepul auditga yoziling](/ariza/).

Yig‘ma qator tayyor bo‘lsa, menejer matn terishga emas, suhbatga vaqt ajratadi.

## Misol: mijozga tayyor xabar

Menejer har bir mijozga bir xil tuzilmadagi xabar yuborishi uchun E2 ga:

`="Assalomu alaykum, "&A2&"! "&C2&" buyurtmangiz summasi "&TEXT(D2;"# ##0")&" so‘m. Yetkazib berish kunini tasdiqlaysizmi?"`

Natija: «Assalomu alaykum, Dilnoza! Divan buyurtmangiz summasi 4 200 000 so‘m. Yetkazib berish kunini tasdiqlaysizmi?» Formulani pastga torting, keyin nusxalab yuboring.

## Teskari amal: matnni bo‘lish

Bitta katakdagi «Karimova Dilnoza»ni ajratish kerakmi? Data → Text to Columns, ajratuvchi sifatida Space. Microsoft 365 va Excel 2024 da TEXTBEFORE va TEXTAFTER ham bor: `=TEXTBEFORE(A2;" ")`.

## Qaysi usulni tanlash

| Holat | Usul |
|---|---|
| 2–3 katak | & |
| Ko‘p katak, vergul bilan | TEXTJOIN |
| Bir martalik tozalash | Ctrl+E |
| Eski Excel | & yoki CONCATENATE |
| Sarlavhani markazlash | Center Across Selection |

Oxirgi qator muhim: Merge Cells faqat chap yuqori katakdagi qiymatni qoldiradi va saralashni buzadi. Ro‘yxatlarda uni ishlatmang — [filtr va saralash](/blog/excel-da-filtr-va-saralash/) to‘g‘ri ishlashi uchun har bir qiymat o‘z katagida tursin.

## SKU va fayl nomlarini yig‘ish

Ombor yoki katalog uchun kodni bir nechta belgidan tuzish mumkin: =UPPER(LEFT(C2;3))&"-"&TEXT(ROW()-1;"000") → «DIV-001». LEFT boshidan belgi oladi, UPPER bosh harfga o‘tkazadi, TEXT raqamni uch xonali qiladi. Qatorlarni saralasangiz, ROW o‘zgaradi, shuning uchun kod tayyor bo‘lgach, Paste Special → Values qiling.

## Bo‘sh kataklar bilan ishlash

Otasining ismi ba’zi qatorlarda yo‘q bo‘lsa, & bilan ulaganda ikki probel paydo bo‘ladi. TEXTJOIN buni o‘zi hal qiladi: =TEXTJOIN(" ";TRUE;A2:C2). Eski versiyada =TRIM(A2&" "&B2&" "&C2) yozing.

Shartli matn kerak bo‘lsa, IF qo‘shing: =A2&", "&IF(D2>3000000;"yirik buyurtma";"oddiy buyurtma"). Shunday belgi menejerga kimga birinchi qo‘ng‘iroq qilishni ko‘rsatadi.

## Manzilni yig‘ish

Yetkazib berish uchun: =TEXTJOIN(", ";TRUE;C2;D2;"uy "&E2). Uy raqami bo‘sh bo‘lsa, «uy» so‘zi baribir qoladi, shuning uchun =TEXTJOIN(", ";TRUE;C2;D2;IF(E2="";"";"uy "&E2)) variantini ishlating. Haydovchiga yuboriladigan ro‘yxatda telefonni ham shu qatorga qo‘shish qulay: CHAR(10) bilan ikkinchi qatorga tushiring.

## Havola yasash

Ulash yordamida bosiladigan havola ham tuziladi. Masalan, telefon raqami D2 da raqamlar bilan yozilgan bo‘lsa: =HYPERLINK("tel:+"&D2;"Qo‘ng‘iroq qilish"). Bunday havola faqat qurilmada qo‘ng‘iroq dasturi sozlangan bo‘lsa ochiladi, avval bitta qatorda sinab ko‘ring. Buyurtma raqami bo‘yicha fayl nomini =A2&"_"&TEXT(B2;"yyyy-mm-dd") ko‘rinishida tuzsangiz, hujjatlar papkada sana bo‘yicha tartibli turadi.

## Natija uzun bo‘lsa

Bir katakka 32 767 belgidan ortiq matn sig‘maydi. Juda uzun ro‘yxatni TEXTJOIN bilan bitta katakka yig‘ish o‘rniga guruhlarga bo‘ling.

Natijani yuborishdan oldin bir-ikki qatorni ko‘z bilan tekshiring.

Summani matnga qo‘shishda so‘z bilan yozish ham kerak bo‘lsa, [tayyor VBA funksiyasi](/blog/excel-da-raqamni-soz-bilan-yozish/) bor.

## Savol-javob

### Nega natija o‘rniga formulaning o‘zi ko‘rinyapti?

Katak Text formatida. General qilib, formulani qayta kiriting.

### Ortiqcha probellarni qanday yo‘qotaman?

Natijani TRIM bilan o‘rang: =TRIM(A2&" "&B2).

### Birlashtirilgan matnni qiymat sifatida saqlash mumkinmi?

Ustunni nusxalab, Paste Special → Values qiling. Shundan keyin manba ustunlarni o‘chirsangiz ham matn qoladi.

### TEXTJOIN mening Excelimda yo‘q. Nima qilaman?

U yangi versiyalarda bor. Eski dasturda & bilan ketma-ket ulang.

## Xulosa

Oz katak uchun &, ko‘p katak uchun TEXTJOIN, son va sana uchun TEXT. Merge Cells’ni faqat bezak uchun qoldiring.

## Shu mavzuda yana

- [Excel da filtr va saralash: qadamlar va tayyor misol](/blog/excel-da-filtr-va-saralash/)
- [Excel da valyuta kursi bilan qayta hisoblash: formulalar](/blog/excel-da-valyuta-kursi-bilan-qayta-hisoblash/)
- [Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi](/blog/excel-uchun-promptlar/)
