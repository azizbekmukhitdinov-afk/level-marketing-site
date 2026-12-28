---
title: Rasmdan matn olish: neyroset, tekshiruv va jadvalga o‘tkazish
description: Rasmdan matn olish uchun neyroset: foto, skan va PDF’ni matn yoki jadvalga aylantirish, o‘zbekcha lotin va kirill sifati, raqamlarni tekshirish qoidasi.
date: 2026-12-12
slug: rasmdan-matn-olish-neyroset
type: article
tags: neyroset, OCR, matn aniqlash, skaner, hujjatlar
key: rasmdan-matn-olish-neyroset
rubric: biznes
---

Rasmdan matn olish — bu foto, skan yoki PDF ichidagi yozuvni tahrirlanadigan matn yoki jadvalga aylantirish; texnik nomi OCR. Buning uchun ikki yo‘l bor: maxsus OCR dasturi yoki rasm qabul qiladigan chat-yordamchi. Matnni ko‘chirgach, ayniqsa raqamlarni, albatta, asl nusxa bilan solishtiring.

## Rasmdan matn olish uchun neyroset turlari

«Rasmdan matn olish» qidiruvi ostida bir necha xil vosita yashiringan. Vazifaga qarab tanlang.

| Vosita turi | Nimaga yaxshi | Cheklov |
|---|---|---|
| Klassik OCR dasturi | Toza skan, bosma matn, ommaviy ishlov | Qo‘lyozma va chalkash maket yomon chiqadi |
| Rasm qabul qiladigan chat-yordamchi | Foto, jadval, savollar bilan ishlash | Uzun hujjatda qatorni tashlab ketishi mumkin |
| Telefon kamerasi/skaner ilovasi | Tez foto → matn | Sifat yorug‘likka bog‘liq |
| Hujjat bilan suhbat vositasi | Katta PDF’dan javob olish | Matn qatlami bo‘lmasa, avval OCR kerak |

Ochiq OCR dvigatellaridan biri — Tesseract: uning rasmiy hujjatida `uzb` (o‘zbek, lotin) va `uzb_cyrl` (o‘zbek, kirill) til fayllari ko‘rsatilgan ([Tesseract til fayllari](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html)). Bu til fayli bor degani — sifat har doim yaxshi degani emas; o‘z hujjatingizda sinab ko‘ring. Boshqa xizmatlarda o‘zbek tilini qo‘llash va narxni xizmatning o‘z saytida tekshiring, va’da qilmang.

## Rasmdan matn olish: 7 qadam

1. **Sifatli foto/skan oling.** Hujjatni tekis qo‘ying, soyasiz, matn butun kadrda. Skan uchun taxminan 300 dpi yetarli.
2. **Rasmni to‘g‘rilang.** Aylantiring, qirqing, kontrastni oshiring.
3. **Tilni ko‘rsating.** «Matn o‘zbek tilida (lotin), ba’zi so‘zlar ruscha» deb yozing.
4. **Maketni so‘rang.** «Jadvalni jadval ko‘rinishida, qolgan matnni abzatslarda ber».
5. **Noaniq joylarni belgilatning.** «O‘qib bo‘lmagan joyga [?] qo‘y, taxmin qilma».
6. **Raqamlarni tekshiring.** Narx, sana, telefon, hisob raqami — asl nusxa bilan ko‘z bilan solishtiring.
7. **Natijani saqlang.** Matn yoki jadval ko‘rinishida; asl rasmni arxivda qoldiring.

Eng muhimi 5-qadam: «taxmin qilma» demasangiz, model o‘qiy olmagan so‘zni «ehtimol shu» deb o‘zi to‘ldiradi — bu xuddi [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/) maqolasida tushuntirilgan holat.

## Rasmdan matn olish uchun promptlar

Nusxalab ishlating, qavs ichini almashtiring.

1. «Rasmdagi matnni so‘zma-so‘z yoz. O‘qib bo‘lmagan joyga [?] qo‘y. Hech narsa qo‘shma, tuzatma.»
2. «Rasmdagi jadvalni CSV ko‘rinishida ber: ustunlar — nomi, miqdori, narxi. Raqamlarni o‘zgartirma.»
3. «Bu hisob-fakturadan sana, kontragent nomi, STIR, jami summani ajrat. Topilmasa — «yo‘q».»
4. «Vizitka rasmidan ism, lavozim, kompaniya, telefon, e-pochtani jadval qatori qilib yoz.»
5. «Matn kirill alifbosida. Mazmunini o‘zgartirmasdan lotin alifbosiga o‘gir va o‘zbekcha o‘, g‘ harflarini to‘g‘ri qo‘y.»
6. «Natijani asl matn bilan solishtir: qaysi raqam yoki so‘z o‘zgargan bo‘lishi mumkin? Ro‘yxat qil.»

Umumiy yozish qoidalari: [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/).

## Rasmdan matn o‘qish: qo‘lyozma va kirill/lotin

Qo‘lyozma — eng zaif joy. Bosma matn odatda aniq o‘qiladi, chiroyli qo‘lyozma qisman, shoshilib yozilgani esa ko‘pincha xato bilan. Qoida: qo‘lyozmani «qoralama» deb hisoblang va tasdiqlovchi odam o‘qib chiqsin. Ayniqsa familiyalar, manzillar va raqamlar xavfli: 1 va 7, 0 va 6, 4 va 9 belgilari adashadi.

O‘zbek tilida qo‘shimcha murakkablik bor: o‘ va g‘ harflari, tutuq belgisi (’), ruscha va o‘zbekcha so‘zlar aralashuvi, eski kirill va lotin nusxalar. Shuning uchun hujjatning birinchi sahifasini sinab ko‘ring: 50 ta so‘zdan nechtasi xato ekanini sanang. Xato 3–5 tadan oshsa, ommaviy ishlovga o‘tmang.

## Level Marketing tajribasi: hujjatdan CRM’gacha

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz; 25 dan ortiq mutaxassis, 200 dan ortiq loyiha va 700 000 dollardan ortiq boshqarilgan reklama byudjeti.

Amaliy xulosa birinchi: vizitka yoki anketa suratini matnga aylantirishdan maqsad — kontaktni tizimga kiritib, tezda javob berish. Biz lidga 30 daqiqa ichida javob berishni qoida qilganmiz. Agar vizitkadan olingan telefon raqamida bitta raqam xato bo‘lsa, bu 30 daqiqalik qoidaning hammasi bekor: lid yo‘qoladi. Shu sabab telefon va e-pochtani har doim ikki marta tekshiring.

Ikkinchi: o‘z CRM’imizdagi AI-yordamchi qo‘ng‘iroqsiz qolgan lidlarni eslatadi va sotuv qo‘ng‘iroqlari sifatini tekshiradi. Bundan o‘quvchi uchun qoida: OCR’dan keyingi har bir yangi kontakt tizimda «qo‘ng‘iroq qilinmagan» holatida paydo bo‘lsin, shunda xato yoki unutilgan qator ko‘rinib turadi.

Uchinchi: reklama bo‘yicha raqamlar bilan ishlaganda ham xuddi shu tamoyil ishlaydi — oy oxiridagi hisobotni mijoz ofisida taqdim etamiz va unga tushadigan har bir raqam manbadan tekshirilgan bo‘lishi shart. Foto yoki skrin-shotdan o‘qilgan raqam faqat qoralama, manba — asl hujjat.

| Hujjat turi | OCR’dan keyin nimani tekshirish |
|---|---|
| Vizitka | Telefon, e-pochta, ism imlosi |
| Narx ro‘yxati | Har qatorning narxi va birligi |
| Hisob-faktura | Sana, STIR, jami summa |
| Anketa | Telefon va qo‘lyozma so‘zlar |

Bepul audit uchun [ariza qoldiring](/ariza/) — mijoz oqimingizdagi yo‘qotishlarni birga ko‘ramiz.

## Rasmdan jadvalga: narx ro‘yxati va hisob-faktura

Eng ko‘p foyda beradigan holat — ta’minotchining narx ro‘yxati yoki hisob-fakturasini jadvalga aylantirish. Tartib: foto → chat-yordamchiga CSV so‘rovi → Excel yoki Google Sheets’ga qo‘yish → yig‘indi tekshiruvi. Yig‘indi tekshiruvi — oltin qoida: hujjatdagi «Jami» summa jadvaldagi qatorlar yig‘indisiga teng bo‘lishi kerak. Teng bo‘lmasa, kamida bitta raqam noto‘g‘ri o‘qilgan. Jadvalni keyingi tahlil qilish: [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/).

Shartli misol: 40 qatorli narx ro‘yxatini qo‘lda kiritish ~60 daqiqa. OCR bilan: 3 daqiqa foto va prompt, 2 daqiqa jadvalga qo‘yish, 10 daqiqa tekshiruv — jami ~15 daqiqa. Agar tekshiruvda 40 qatordan 2 tasida xato topilsa ham, hali ham ~40 daqiqa tejaysiz.

## Rasmdan matn skanerlash: foto sifatini oshirishning 6 qoidasi

Natija 80% foto sifatiga bog‘liq; model kuchsizligi ko‘pincha ikkinchi darajali sabab.

- **Yorug‘lik:** kunduzgi tarqoq yorug‘lik; chiroq aksi matnni yo‘q qiladi.
- **Burchak:** telefonni hujjatga parallel tuting, «trapetsiya» bo‘lib qolmasin.
- **Yaqinlik:** matn kadrning kamida 70 foizini egallasin.
- **Fon:** hujjat ostiga bir xil, quyuq fon qo‘ying.
- **Katta hujjat:** bir sahifa — bir foto; ikkita sahifani bitta kadrga sig‘dirmang.
- **Qayta urinish:** birinchi natija yomon bo‘lsa, modelni emas, avval fotoni almashtiring.

## Rasmdan matnni tarjima qilish va qayta ishlash

OCR’dan keyin matnni boshqa tilga o‘girish yoki qisqartirish mumkin, lekin bu ikki qadamni bir promptga aralashtirmang. Avval matnni so‘zma-so‘z oling va tekshiring, keyin tarjima qiling. Sababi oddiy: xato birinchi qadamda paydo bo‘lsa, tarjima uni yanada yashiradi. Ikkinchi prompt misoli: «Quyidagi tekshirilgan matnni ruscha tarjima qil, raqam va nomlarni o‘zgartirma, atamalarni asl holida qoldir».

Raqamlarni tekshirish uchun alohida prompt ham bor: «Quyidagi jadvalda har qator narxi × miqdori = summa tengligini tekshir va mos kelmaydigan qatorlarni chiqar». Bu AI’ning kuchli tomoni: u hisobni tez tekshiradi. Lekin ishonch uchun jami summani kalkulyatorda ham ko‘rib chiqing.

## Qadam → vosita → inson nimani tekshiradi

| Qadam | Vosita turi | Inson tekshiradi |
|---|---|---|
| Foto/skan | Kamera, skaner | Yorug‘lik, butun sahifa |
| Matnni olish | OCR yoki chat-yordamchi | [?] belgilangan joylar |
| Jadvalga o‘tkazish | Chat-yordamchi → Sheets | Yig‘indi asl hujjat bilan mos |
| Tarjima/transliteratsiya | Chat-yordamchi | o‘, g‘, tutuq belgisi |
| CRM’ga kiritish | Qo‘lda yoki integratsiya | Telefon, STIR, sana |

## Neyroset nimada xato qiladi

- **O‘qimagan joyni o‘ylab topadi.** Shuning uchun «[?] qo‘y, taxmin qilma» prompt’i.
- **Qatorni tashlab ketadi** yoki ikki qatorni birlashtiradi, ayniqsa uzun jadvalda.
- **Raqamlar:** nol va 6, bir va 7, vergul va nuqta (1,500 va 1.500) adashadi.
- **Maket:** ikki ustunli matnni bitta oqim qilib aralashtiradi.
- **O‘zbekcha belgilar:** o‘ va g‘ oddiy o va g bo‘lib qoladi, ma’no o‘zgaradi.

## Maxfiy hujjatlar

Pasport, shartnoma, bank hisobi, xodimlar ma’lumoti bo‘lgan rasmni oddiy bepul chatga yuklamang: xizmat shartlariga ko‘ra ma’lumot saqlanishi yoki o‘qitishda ishlatilishi mumkin. Imkon bo‘lsa, shaxsiy ma’lumotni yopib (qora to‘rtburchak bilan) yuklang yoki kompyuteringizda ishlaydigan OCR’dan foydalaning. Qoidalar: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/). Katta PDF bilan ishlash: [ChatPDF nima: PDF bilan suhbat, bepul limit va shartnoma uchun](/blog/chatpdf-biznes-uchun/).

## Mutaxassis qachon kerak

Yuridik yoki buxgalteriya arxivi (yuzlab sahifa), tarixiy qo‘lyozmalar, rasmiy tarjima talab qiladigan hujjatlar uchun — mutaxassis yoki sertifikatlangan xizmat. AI bunday joyda faqat qoralama beradi.

## Savol-javob

### Rasmdan matn olish uchun qaysi neyroset yaxshi?

Bosma matn va toza skan uchun OCR dasturi, aralash maket va savol-javob uchun rasm qabul qiladigan chat-yordamchi. Hujjatingizning 1 sahifasida ikkalasini sinab ko‘ring.

### O‘zbekcha matnni to‘g‘ri o‘qiydimi?

Bu xizmatga bog‘liq. Ba’zilarida o‘zbek tili alohida ko‘rsatilgan, boshqalarida yo‘q. Va’dalarga ishonmay, o‘z hujjatingizda 50 so‘z sinovini o‘tkazing.

### Qo‘lyozmani matnga aylantirish mumkinmi?

Qisman. Aniq yozilgan matn yaxshi o‘qiladi, shoshilib yozilgani xato bilan. Natijani yozgan odam yoki ikkinchi inson tekshirsin.

### Hisob-fakturani Excel’ga o‘tkazish xavfsizmi?

Texnik jihatdan oson, lekin hujjat maxfiy ma’lumot saqlaydi. Xizmat shartlarini o‘qing, kerak bo‘lmagan maydonlarni yopib yuklang va jami summani tekshiring.

## Xulosa

OCR vaqtni tejaydi, lekin javobgarlikni olib tashlamaydi. Foto sifati, «[?] qo‘y» qoidasi, yig‘indi tekshiruvi va maxfiylik — to‘rt asosiy narsa. Mijoz oqimi va lidlar bilan ishlash jarayoningizni tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Audioni matnga aylantirish: neyroset, prompt va tekshiruv](/blog/audioni-matnga-aylantirish-neyroset/)
- [ChatPDF nima: PDF bilan suhbat, bepul limit va shartnoma uchun](/blog/chatpdf-biznes-uchun/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
