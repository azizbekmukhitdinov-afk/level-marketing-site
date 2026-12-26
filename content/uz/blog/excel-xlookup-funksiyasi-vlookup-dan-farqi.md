---
title: Excel XLOOKUP funksiyasi: VLOOKUP dan farqi va tanlash
description: XLOOKUP funksiyasi nima, sintaksisi, VLOOKUP dan asosiy farqlari, filiallar bo‘yicha misol va qaysi Excel versiyasida ishlashi.
date: 2026-12-27
slug: excel-xlookup-funksiyasi-vlookup-dan-farqi
type: article
tags: excel, xlookup, vlookup, formulalar
key: excel-xlookup-funksiyasi-vlookup-dan-farqi
rubric: biznes
cohort: biz3
---

XLOOKUP — bu qiymatni bir ustundan izlab, javobni istalgan boshqa ustundan qaytaradigan Excel funksiyasi. VLOOKUP dan farqi: chapga ham qaraydi, ustun raqami kerak emas, odatda aniq moslikni izlaydi va topilmasa o‘z matningizni chiqaradi. Excel 2016 va 2019 da u yo‘q, shuning uchun hamkorlaringiz versiyasini oldindan so‘rang.

## XLOOKUP sintaksisi

Majburiy argumentlar uchta: nimani izlash, qayerdan izlash va qayerdan qaytarish.

`=XLOOKUP(lookup_value; lookup_array; return_array; [if_not_found]; [match_mode]; [search_mode])`

`if_not_found` — topilmaganda chiqadigan matn. `match_mode` da 0 aniq moslik (standart holat), -1 aniq yoki keyingi kichik, 1 aniq yoki keyingi katta, 2 esa `*` va `?` belgili qidiruv. `search_mode` -1 bo‘lsa, izlash oxiridan boshlanadi. Rasmiy ta’rif [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/functions/xlookup-function).

## XLOOKUP va VLOOKUP farqi: jadval

Asosiy farq shundaki, XLOOKUP ikkita alohida ustun bilan ishlaydi, VLOOKUP esa bitta blok va ustun raqami bilan.

| Belgi | VLOOKUP | XLOOKUP |
|---|---|---|
| Qidiruv yo‘nalishi | faqat o‘ngga | chapga va o‘ngga |
| Standart moslik | taxminiy | aniq |
| Topilmasa | #N/A | o‘z matningiz |
| Ustun qo‘shilsa | raqam buzilishi mumkin | diapazon o‘zi siljiydi |
| Oxirgi yozuvni olish | yo‘q | search_mode -1 |
| Eski Excel | ishlaydi | 2016 va 2019 da yo‘q |

## Misol: filial kodini chapdagi ustundan topish

Shartli jadval A1:C4 da turibdi, bizga menejer nomi bo‘yicha filial kodi kerak.

| Kod (A) | Filial (B) | Menejer (C) |
|---|---|---|
| T-01 | Chilonzor | Dilnoza |
| T-02 | Yunusobod | Sardor |
| S-01 | Samarqand | Madina |

E2 ga “Sardor” deb yozamiz. Kod chap tomonda, VLOOKUP buni qila olmaydi:

`=XLOOKUP(E2;C2:C4;A2:A4;"Menejer topilmadi")`

Natija: T-02. Bir yo‘la ikki ustunni qaytarish ham mumkin: `=XLOOKUP(E2;C2:C4;A2:B4)` kod va filialni yonma-yon to‘ldiradi. Ruscha sozlamadagi kompyuterda ajratgich `;`, inglizchada `,`; ruscha interfeysda funksiya nomi tarjima qilingan.

## Mijozning oxirgi buyurtmasini topish

Buyurtmalar sana tartibida yozilsa, `search_mode` -1 eng so‘nggi yozuvni beradi. A ustunda mijoz telefoni, B ustunda summa bo‘lsa:

`=XLOOKUP(E2;A2:A500;B2:B500;"Buyurtma yo'q";0;-1)`

VLOOKUP bunday holda birinchi, ya’ni eng eski buyurtmani qaytaradi. Qayta sotuv uchun bu juda muhim farq: menejer mijozga eski chekni emas, oxirgi xaridni aytadi.

## Level Marketing tajribasi: oxirgi holat va birinchi javob

Biz Toshkentdagi marketing agentlikmiz va ariza tushgandan keyin 30 daqiqa ichida javob berishni o‘zimizga qoida qilganmiz. Buning uchun menejer mijozning eng so‘nggi holatini bir qarashda ko‘rishi kerak: oxirgi qo‘ng‘iroq, oxirgi taklif, oxirgi to‘lov.

Jadvalda buni yuqoridagi teskari qidiruv bilan qilish mumkin. Arizalar soni ko‘payganda esa jadval yetmay qoladi: bizning o‘z CRM tizimimizda AI yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi. Maslahatimiz: avval bitta ustunda holatlar nomini kelishib oling, keyin formulani yozing. “Qayta aloqa”, “qayta aloqa qilindi” va “qayta” uch xil yozilsa, hech qaysi funksiya yordam bermaydi.

Arizadan sotuvgacha bo‘lgan yo‘lingizni tekshirishni xohlasangiz, [bepul auditga yoziling](/ariza/).

Yana bir amaliy maslahat: menejerlar uchun alohida “qidiruv oynasi” qiling. Bitta katakka telefon yoziladi, yonidagi formulalar oxirgi holat, sana va mas’ul xodimni chiqaradi, asosiy jadvalga esa hech kim tegmaydi.

Tekshirib ko‘rish uchun menejerga bitta savol bering: mijozning oxirgi holatini necha soniyada topadi?

## Qaysi birini tanlash kerak

Faylni faqat yangi Excel yoki Google Sheets’da ochsangiz, XLOOKUP qulayroq. Fayl eski kompyuterlarga borsa, VLOOKUP yoki [INDEX va MATCH](/blog/excel-da-index-match-formulasi/) qoldiring. Google Sheets ham XLOOKUP funksiyasini qo‘llaydi, argument nomlari biroz boshqacha, tartib esa o‘xshash.

Ishlayotgan eski formulalarni shoshib almashtirish shart emas. Qo‘lda ustun qo‘shiladigan, ko‘p odam tahrirlaydigan jadvallardan boshlang. Eski usul qoidalari [VLOOKUP qo‘llanmasida](/blog/excel-vlookup-funksiyasi-qanday-ishlatiladi/) bor.

## Ko‘p uchraydigan xatolar

Izlash va qaytarish diapazonlari bir xil balandlikda bo‘lishi shart: `C2:C4` va `A2:A10` birga berilsa, #VALUE! chiqadi. Formulani pastga tortsangiz, `$C$2:$C$4` ko‘rinishida mahkamlang. Raqam va matn aralash bo‘lsa, XLOOKUP ham topolmaydi: kodlar ustunini bitta formatga keltiring.

## Taxminiy moslik: chegirma va bonus shkalasi

`match_mode` -1 shartli shkalada qulay. H ustunda summa chegaralari (0; 1 000 000; 3 000 000), I ustunda foizlar tursa:

`=XLOOKUP(F2;H2:H4;I2:I4;0;-1)`

F2 da 2 400 000 bo‘lsa, aniq qiymat yo‘q, shuning uchun funksiya keyingi kichik chegarani, ya’ni 1 000 000 qatorini oladi. VLOOKUP dan farqi: shkalani oldindan saralash sharti qat’iy emas, lekin tartibli jadval o‘qishga baribir osonroq.

## Yulduzcha bilan qisman qidiruv

Mijoz nomini to‘liq eslamasangiz, `match_mode` 2 va yulduzcha ishlating:

`=XLOOKUP("*"&E2&"*";B2:B500;A2:A500;"Topilmadi";2)`

E2 ga “Yunus” yozilsa, nomida shu bo‘lak bor birinchi yozuv qaytadi. Bir nechta mos yozuv bo‘lishi mumkin, shuning uchun natijani ko‘z bilan tekshiring.

## Eski formulani XLOOKUP ga o‘tkazish

`=VLOOKUP(E2;A2:C100;3;FALSE)` yangi ko‘rinishda `=XLOOKUP(E2;A2:A100;C2:C100;"Yo'q")` bo‘ladi. Uch narsa o‘zgaradi: jadval ikki ustunga bo‘linadi, ustun raqami yo‘qoladi va FALSE yozish shart emas. O‘tkazgandan keyin o‘nta tasodifiy qatorda eski va yangi natijani yonma-yon solishtiring, farq chiqqan qatorda odatda takror kod yoki ortiqcha bo‘shliq bo‘ladi.

## Fayl eski Excel’da ochilsa nima bo‘ladi

Hamkor yoki filial kompyuterida Excel 2016 yoki 2019 bo‘lsa, XLOOKUP formulasi u yerda qayta hisoblanmaydi. Microsoft ta’kidlashicha, yangi versiyada yaratilgan bunday faylni eski dasturda uchratish mumkin, lekin funksiyaning o‘zi mavjud emas. Shuning uchun faylni yuborishdan oldin uch savolni bering: qabul qiluvchida qaysi versiya, u ma’lumotni faqat o‘qiydimi yoki o‘zgartiradimi, va natija qiymat sifatida yetarlimi. Faqat o‘qish kerak bo‘lsa, formulalar o‘rniga qiymat qo‘yilgan nusxa yuboring. O‘zgartirishi kerak bo‘lsa, shablonni INDEX va MATCH asosida yozing. Jamoa Google Sheets’da ishlasa, bu muammo deyarli yo‘qoladi, chunki hamma bir xil veb-versiyani ochadi.

## Savol-javob

### XLOOKUP Excel 2019 da ishlaydimi?

Yo‘q. Microsoft ma’lumotiga ko‘ra u Excel 2016 va 2019 da mavjud emas; Microsoft 365, Excel 2021, 2024 va veb versiyada ishlaydi.

### Ikki shart bilan qidirsa bo‘ladimi?

Ha, ko‘paytma usuli bilan: `=XLOOKUP(1;(A2:A9=E2)*(B2:B9=F2);C2:C9)`.

### #N/A o‘rniga bo‘sh katak chiqsa bo‘ladimi?

To‘rtinchi argumentga `""` yozing. Lekin sinov paytida matn qoldirgan ma’qul.

### XLOOKUP gorizontal jadvalda ishlaydimi?

Ha, diapazon sifatida qatorlarni bersangiz, HLOOKUP o‘rnini bosadi.

## Xulosa

XLOOKUP qisqaroq va xavfsizroq, ammo faylni ochadigan hamma odamning dasturi uni bilishi kerak. Ariza va sotuv hisobini tartibga solishda yordam kerak bo‘lsa, [bepul audit](/ariza/) bilan boshlang.

## Shu mavzuda yana

- [Excel VLOOKUP funksiyasi qanday ishlatiladi: misol](/blog/excel-vlookup-funksiyasi-qanday-ishlatiladi/)
- [Excel da INDEX MATCH formulasi: misol va tushuntirish](/blog/excel-da-index-match-formulasi/)
- [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/)
