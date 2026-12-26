---
title: Excel fayl juda sekin ochilsa nima qilish kerak
description: Excel fayl juda sekin ochilsa nima qilish kerak: sabablarni aniqlash, ortiqcha format va o‘zgaruvchan formulalarni tozalash, .xlsb va tekshiruv jadvali.
date: 2026-12-27
slug: excel-fayl-juda-sekin-ochilsa-nima-qilish-kerak
type: article
tags: excel, sekin fayl, optimallashtirish, formulalar
key: excel-fayl-juda-sekin-ochilsa-nima-qilish-kerak
rubric: biznes
cohort: biz3
---

Excel fayl juda sekin ochilsa, avval uning nusxasini oling, so‘ng to‘rt narsani tekshiring: ma’lumotdan ancha uzoqqa cho‘zilgan format, har safar qayta hisoblanadigan formulalar, boshqa fayllarga havolalar va og‘ir rasmlar. Vaqtincha yordam sifatida hisoblashni Manual rejimga o‘tkazish va faylni .xlsb formatida saqlash mumkin.

## Sababni 5 daqiqada toping

Har bir varaqda Ctrl+End bosing. Kursor ma’lumot tugagan joydan minglab qator pastga sakrasa, Excel o‘sha bo‘sh maydonni ham «ishlatilgan» deb hisoblaydi. Keyin fayl hajmini va varaqlar sonini ko‘ring.

| Belgi | Ehtimoliy sabab | Birinchi qadam |
|---|---|---|
| Har bir kiritishdan keyin qotadi | O‘zgaruvchan funksiyalar | TODAY, NOW, OFFSET, INDIRECT ni kamaytirish |
| Ochilishi uzoq | Tashqi havolalar, katta hajm | Havolalarni qiymatga aylantirish |
| Aylantirish sekin | Shartli formatlar, rasmlar | Qoidalarni tozalash, rasmni siqish |
| Ctrl+End juda uzoqqa boradi | Ortiqcha format | Bo‘sh qator va ustunlarni o‘chirish |
| Hisoblash tugamaydi | Aylana havola | Formulas → Error Checking |

## Ortiqcha formatni olib tashlash

Ma’lumot tugagan qatordan keyingi birinchi qatorni belgilang, Ctrl+Shift+↓ bosing, o‘ng tugma → Delete. Ustunlar bilan ham xuddi shunday qiling va faylni saqlab, qayta oching. Shartli formatlar uchun Home → Conditional Formatting → Manage Rules: bir xil qoida nusxalash natijasida o‘nlab marta takrorlanib ketgan bo‘lishi mumkin.

## Formulalarni yengillashtirish

Microsoft [hisoblash tezligi bo‘yicha qo‘llanmasida](https://learn.microsoft.com/en-us/office/vba/excel/concepts/excel-performance/excel-improving-calculation-performance) RAND, NOW, TODAY, OFFSET, INDIRECT, CELL, INFO kabi o‘zgaruvchan funksiyalar har bir qayta hisoblashda ishlashini yozadi. Amaliy choralar:

- =TODAY() ni bitta katakka yozib, qolganlari shu katakka havola qilsin;
- o‘zgarmaydigan eski oylar natijasini Paste Special → Values bilan qiymatga aylantiring;
- A:A kabi butun ustun o‘rniga aniq diapazon yoki Table ishlating;
- bir xil qidiruvni har ustunda takrorlamang, yordamchi ustun qo‘ying.

Boshqa fayllarga havolalar ham [sekinlashtiradi va buziladi](https://learn.microsoft.com/en-us/office/vba/excel/concepts/excel-performance/excel-tips-for-optimizing-performance-obstructions). Data → Workbook Links (yoki Edit Links) orqali ko‘rib chiqing.

## Vaqtincha rejim va fayl formati

Formulas → Calculation Options → Manual qilsangiz, Excel faqat F9 bosilganda hisoblaydi. Ishingiz tugagach, Automatic’ga qaytaring, aks holda eskirgan raqamlar bilan hisobot yuborib qo‘yishingiz mumkin. File → Save As → Excel Binary Workbook (.xlsb) ko‘pincha katta faylni kichikroq va tezroq qiladi. Excel umuman ochilmasa, Win+R oynasida `excel /safe` yozib, qo‘shimchalarsiz ishga tushiring.

## Level Marketing tajribasi: ma’lumot qayerda yashashi kerak

Level Marketing Toshkentda 3 yildan beri ishlayotgan marketing agentligi; 30 dan ortiq brend bizga ishonadi. Arizalar, reklama sarfi va sotuvlar bitta Excel faylida yillab yig‘ilsa, u albatta og‘irlashadi. Bizning o‘z CRM tizimimiz bor: undagi AI yordamchi qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadi.

Raqamlar ko‘lami tez o‘sadi. Reklama kabinetlarimiz bo‘yicha tibbiyotda lid formasidagi lid o‘rtacha 0,49 dollar, ya’ni kichik byudjet ham oyiga ko‘p qator beradi. Maslahatimiz: xom arizalarni CRM yoki alohida faylda saqlang, hisobot faylida esa faqat oylik jamlanmani qoldiring.

Arizalar hisobini tartibga solish bo‘yicha birga fikrlashish uchun [bepul auditga yoziling](/ariza/).

Hisobot fayli kichik bo‘lsa, uni ochish va muhokama qilish ham osonlashadi.

## Tozalashdan keyin tekshirish

Eski va yangi faylda uchta jami summani solishtiring: tushum, buyurtmalar soni, qoldiq. Farq bo‘lsa, qiymatga aylantirishda yoki o‘chirishda nimadir yo‘qolgan. Keyin fayl hajmi va ochilish vaqtini yozib qo‘ying.

Katta ma’lumot bilan ishlasangiz, [Power Query](/blog/power-query-nima-va-qanday-ishlatiladi/) manbalarni ulab, faqat natijani varaqqa chiqaradi.

## Qidiruv formulalarini yengillashtirish

Sekinlikning keng tarqalgan sababi — minglab qatorda takrorlanadigan qidiruv. Masalan, «Sotuv» varag‘ining har bir qatorida narx, nom va toifani uchta alohida VLOOKUP qidiradi. Yengil variant: avval qator raqamini bir marta toping, =MATCH(B2;Narxlar!$A$2:$A$2000;0), keyin uchala qiymatni =INDEX(Narxlar!$B$2:$B$2000;G2) kabi oling.

SUMIFS va COUNTIFS’da ham butun ustun o‘rniga aniq diapazon bering. Massiv formulalari va SUMPRODUCT minglab qatorda og‘ir ishlaydi: ko‘pincha yordamchi ustun va oddiy SUMIFS tezroq.

## Faylni bo‘lish: arxiv tartibi

Bir necha yillik ma’lumot bitta faylda tursa, uni yil bo‘yicha ajrating:

1. Eski yil uchun alohida «Arxiv_2025» fayli yarating.
2. Unga qiymat sifatida ko‘chiring, formulalarsiz.
3. Ish faylida faqat joriy yil va o‘tgan yil jamlanmasini qoldiring.
4. Ikkala fayl jami summalarini solishtirib, keyin eskisini o‘chiring.

Shunda kundalik fayl kichik bo‘ladi, tarix esa yo‘qolmaydi. Arxiv faylga har kungi formulalar bilan havola qilmang, aks holda sekinlik qaytadi.

## Fayl emas, kompyuter yoki tarmoq sababchi bo‘lsa

Faylning nusxasini kompyuterning o‘z diskiga ko‘chirib oching. U yerda tez ochilsa, muammo tarmoq papkasi yoki bulut sinxronizatsiyasida. Bo‘sh yangi kitob ham sekin ochilsa, sabab faylda emas: qo‘shimchalar (File → Options → Add-ins), antivirus tekshiruvi yoki disk to‘lib qolgani. Qo‘shimchalarni bittalab o‘chirib, qaysi biri xalaqit berayotganini toping. Office yangilanishlari o‘rnatilganini ham File → Account bo‘limidan tekshiring.

## Kelgusida og‘irlashmasligi uchun

Oyiga bir marta Ctrl+End va fayl hajmini tekshirib qo‘ying. Boshqa joydan nusxalayotganda Paste Special → Values ishlating: shunda begona formatlar va nomlar kirib kelmaydi. Yangi shartli format qo‘shishdan oldin mavjud qoidalarni ko‘rib chiqing.

Hamkasblar bilan ham shu qoidalarni kelishib oling, aks holda bitta odamning nusxalashi faylni yana og‘irlashtiradi.

Tozalash paytida fayl yopilib qolsa, [saqlanmagan faylni tiklash](/blog/excel-da-saqlanmagan-faylni-tiklash/) yo‘llarini sinang.

## Savol-javob

### Faylni yangi kitobga ko‘chirish yordam beradimi?

Ko‘pincha ha: faqat kerakli diapazonni yangi faylga qiymat va formula bilan ko‘chirsangiz, yashirin format va nomlar qolib ketadi.

### Internetdagi «tezlashtiruvchi» dasturlarni o‘rnatish kerakmi?

Yo‘q, noma’lum manbadan dastur yuklamang va maxfiy fayllarni notanish saytlarga yuklamang.

### Kompyuterni almashtirish shartmi?

Avval faylni tozalang. 32-bitli Excel juda katta fayllarda xotira yetishmasligiga duch keladi, 64-bit versiyani tekshirib ko‘ring.

### Rasmlar ko‘p bo‘lsa-chi?

Rasmni tanlab, Picture Format → Compress Pictures bandidan sifatini kamaytiring yoki rasmlarni papkada saqlab, havolasini yozing.

## Xulosa

Nusxa oling, Ctrl+End bilan tekshiring, format va o‘zgaruvchan formulalarni tozalang, kerak bo‘lsa .xlsb qiling. Xom ma’lumot bilan hisobotni ajratsangiz, muammo qaytmaydi.

## Shu mavzuda yana

- [Excel da saqlanmagan faylni tiklash: qadamlar](/blog/excel-da-saqlanmagan-faylni-tiklash/)
- [Excel ishlamayapti: nusxalash, formula va protyagivaniye](/blog/excel-ishlamayapti/)
- [Power Query nima va qanday ishlatiladi: Excel’da qo‘llanma](/blog/power-query-nima-va-qanday-ishlatiladi/)
