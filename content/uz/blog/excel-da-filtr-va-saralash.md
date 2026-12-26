---
title: Excel da filtr va saralash: qadamlar va tayyor misol
description: Excel da filtr va saralash: Data → Filter tugmasi, bir nechta ustun bo‘yicha tartiblash, FILTER va SORT formulalari hamda buyurtmalar jadvalida misol.
date: 2026-12-27
slug: excel-da-filtr-va-saralash
type: article
tags: excel, filtr, saralash, jadval
key: excel-da-filtr-va-saralash
rubric: biznes
cohort: biz3
---

Excel da filtr — kerakli qatorlarni ko‘rsatib, qolganini vaqtincha yashiradigan vosita, saralash esa qatorlarni tanlangan ustun bo‘yicha qayta tartiblaydi. Ikkalasi ham jadval ichidagi istalgan katakni belgilab, Data (Ma’lumotlar) menyusidan yoqiladi: filtr uchun Filter, tartiblash uchun Sort tugmasi.

## Excel da filtr qanday qo‘yiladi

Jadval ichida bitta katakni tanlang va Data → Filter ni bosing: har bir sarlavha yonida strelka paydo bo‘ladi. Microsoftning [filtrlash bo‘yicha qo‘llanmasi](https://support.microsoft.com/en-us/office/filter-data-in-a-range-or-table-01832226-31b5-4568-8806-38c37dcc180e) bo‘yicha strelka bosilganda ro‘yxatdan qiymatlarni belgilash yoki Text Filters va Number Filters orqali shart berish mumkin, masalan Between (oraliq).

Quyidagi shartli jadvalni mashq uchun ko‘chirib oling (A1:E6):

| Sana | Mijoz | Shahar | Summa (so‘m) | Holat |
|---|---|---|---|---|
| 02.12.2026 | Aliyev | Toshkent | 1 250 000 | To‘landi |
| 03.12.2026 | Karimova | Samarqand | 480 000 | Kutilmoqda |
| 03.12.2026 | Rahimov | Toshkent | 2 100 000 | Kutilmoqda |
| 05.12.2026 | Yusupova | Buxoro | 760 000 | To‘landi |
| 06.12.2026 | Tursunov | Toshkent | 390 000 | Bekor |

«Toshkentdagi, hali to‘lanmagan buyurtmalar» kerak bo‘lsa, Shahar ustunida Toshkent, Holat ustunida Kutilmoqda belgilanadi. Filtrlar bir-biriga qo‘shiladi, shuning uchun ekranda faqat Rahimov qatori qoladi. Yashirilgan qatorlar o‘chmaydi. Filtrni olib tashlash uchun Data → Clear bosiladi.

## Saralash: A dan Z gacha va bir nechta ustun bo‘yicha

Bitta ustun bo‘yicha tartiblash uchun shu ustundagi katakni tanlab, A→Z yoki Z→A tugmasini bosing. Ikki va undan ortiq mezon kerak bo‘lsa, Data → Sort oynasini oching va Add Level bilan daraja qo‘shing: masalan, avval Shahar (A→Z), keyin Summa (kattadan kichikka). Matn, son, sana, hatto katak rangi bo‘yicha ham saralash mumkin ([Microsoft: Sort data](https://support.microsoft.com/en-us/office/sort-data-in-a-range-or-table-62d0b95d-2a90-4610-a6ae-2e545c4a4654)).

Muhim qoida: bitta ustunni alohida belgilab saralamang. Excel «Expand the selection» deb so‘rasa, shuni tanlang, aks holda summalar boshqa mijozlarga «ko‘chib» ketadi.

## FILTER va SORT formulalari

Natijani asl jadvalga tegmasdan alohida joyda olish uchun formula ishlating. FILTER va SORT Microsoft 365, Excel 2021 va Excel 2024 da ishlaydi.

- To‘lanmagan buyurtmalar: `=FILTER(A2:E6;E2:E6="Kutilmoqda";"topilmadi")`
- Toshkent va 1 000 000 dan katta: `=FILTER(A2:E6;(C2:C6="Toshkent")*(D2:D6>1000000);"topilmadi")`
- Summa bo‘yicha kamayish tartibida: `=SORT(A2:E6;4;-1)`
- Kutilayotganlarni summaga qarab tartiblash: `=SORT(FILTER(A2:E6;E2:E6="Kutilmoqda");4;-1)`

O‘zbekistonda ko‘p kompyuterlarda ajratuvchi nuqtali vergul (;), ingliz mintaqa sozlamasida esa vergul (,). Formula xato bersa, avval shu belgini almashtirib ko‘ring. FILTER’da `*` «va» shartini, `+` «yoki» shartini bildiradi. Uchinchi argument bo‘lmasa, natija topilmaganda #CALC! xatosi chiqadi ([FILTER funksiyasi](https://support.microsoft.com/en-us/office/filter-function-f4f7cb66-82eb-4767-8f7c-4877ad80c759)).

## Level Marketing tajribasi: lidlar jadvalini nima bo‘yicha saralash kerak

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis bor. Reklama arizalari bilan ishlashda filtr eng oddiy, lekin foydali vosita. Bizning me’yorimiz — lidga 30 daqiqa ichida javob berish, shuning uchun jadvalda «Kelgan vaqt» va «Holat» ustunlari bo‘lsa, javobsiz arizalarni bitta filtr bilan yig‘ish mumkin.

Reklama kabinetlarimiz bo‘yicha ta’lim sohasida lid formasidagi bitta lid o‘rtacha 1,59 dollar tushadi: Toshkentda 1,27, hududlarda 2,13. Bunday farqni o‘z jadvalingizda ham ko‘rish uchun «Shahar» ustunini filtrlab, har bir hududdagi arizadan sotuvga o‘tish ulushini alohida hisoblang. Arzon lid har doim yaxshi mijoz degani emas, shuni jadval ko‘rsatadi.

Maslahat: holatlarni erkin yozdirmang, ochiladigan ro‘yxat qiling — «to‘landi» va «tolandi» ikki xil qiymat bo‘lib chiqadi. Reklama va arizalar bog‘lanishini birga tekshirmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

## Filtr noto‘g‘ri ishlasa: tekshirish ro‘yxati

| Belgi | Sabab | Yechim |
|---|---|---|
| Ro‘yxatda ba’zi qatorlar yo‘q | Jadvalda bo‘sh qator bor | Bo‘sh qatorni o‘chiring yoki butun diapazonni belgilab filtr qo‘ying |
| Sonlar noto‘g‘ri tartiblanadi | Son matn sifatida yozilgan | Data → Text to Columns yoki =VALUE() |
| Sana oylar bo‘yicha guruhlanmaydi | Sana matn holida | Sana formatida qayta kiriting |
| Bir shahar ikki marta chiqadi | Ortiqcha probel | =TRIM() bilan tozalang |
| Filtrlangan summa o‘zgarmaydi | SUM yashirinlarni ham qo‘shadi | =SUBTOTAL(109;D2:D6) |

SUBTOTAL ayniqsa kerakli: 109 kodi faqat ko‘rinib turgan qatorlarni qo‘shadi, shuning uchun filtr o‘zgarsa, jami ham o‘zgaradi. Bizning misolda barcha qatorlar jami 4 980 000 so‘m, «Toshkent» filtri bilan esa 3 740 000 so‘m.

Tozalash ishi ko‘p bo‘lsa, [AI bilan ma’lumotlar jadvalini tozalash](/blog/ai-bilan-malumotlar-jadvalini-tozalash/) qo‘llanmasiga qarang.

## Haftalik tekshiruv uchun tayyor tartib

Filtr bir martalik amal emas, uni kichik odatga aylantirish mumkin. Dushanba kuni buyurtmalar faylida quyidagi to‘rt ko‘rinishni ketma-ket oching va har birida nima qilish kerakligini yozib qo‘ying:

1. Holat = «Kutilmoqda», summa bo‘yicha kattadan kichikka: avval qaysi mijozga qo‘ng‘iroq qilinadi.
2. Sana bo‘yicha eskidan yangiga: qaysi buyurtma eng uzoq kutyapti.
3. Holat = «Bekor»: sabab yozilganmi, takrorlanayotgan shahar yoki mahsulot bormi.
4. Shahar bo‘yicha: qayerdan buyurtma kelmay qoldi.

Shu ko‘rinishlarni har safar qo‘lda sozlamaslik uchun ularni alohida varaqlarda FILTER formulasi bilan bir marta yozib qo‘ying.

Saralangan natijani qog‘ozga chiqarish kerak bo‘lsa, [jadvalni bir sahifaga sig‘dirish](/blog/excel-jadvalni-bir-sahifaga-sigdirib-chop-etish/) sozlamalari yordam beradi.

## Savol-javob

### Excel da filtr qaysi klaviatura tugmalari bilan yoqiladi?

Windows’da Ctrl+Shift+L kombinatsiyasi filtrni yoqadi va o‘chiradi. Jadval ichidagi katak tanlangan bo‘lishi kifoya.

### Rang bo‘yicha filtrlash mumkinmi?

Ha. Ustun strelkasidagi Filter by Color bandi katak yoki shrift rangi bo‘yicha qatorlarni ajratadi.

### Hamkasbimga ko‘rinishni buzmasdan filtr qo‘ysam bo‘ladimi?

Umumiy faylda oddiy filtr boshqalarga ham ta’sir qilishi mumkin. FILTER formulasi bilan alohida varaqda o‘z ko‘rinishingizni yarating, asl jadval o‘zgarmaydi.

### Saralashni ortga qaytarish mumkinmi?

Darhol Ctrl+Z bosing. Keyin qaytarish uchun jadvalda tartib raqami ustuni bo‘lgani ma’qul: shu ustun bo‘yicha qayta saralaysiz.

## Xulosa

Tez ko‘rish uchun — Data → Filter, tartib uchun — Sort, doimiy hisobot uchun — FILTER va SORT formulalari. Jadvalga bo‘sh qator va erkin yozilgan holatlar tushmasa, natija ishonchli bo‘ladi.

## Shu mavzuda yana

- [Excel da diagramma va grafik yasash: tur tanlash va misol](/blog/excel-da-diagramma-va-grafik-yasash/)
- [Excel qanday ishlatiladi: formulalar, jadval va namuna](/blog/excel-qanday-ishlatiladi/)
- [Google Sheets’da CRM shablon: ustunlar, formulalar va tartib](/blog/google-sheetsda-crm-shablon/)
