---
title: Logotip fayllari: dizaynerdan nimalarni olish shart
description: Dizaynerdan qaysi logotip fayllarini olish kerak: SVG, AI, EPS, PDF vektor, shaffof PNG, versiyalar, rang kodlari, favicon va manba fayllarga kim egalik qiladi.
date: 2026-12-01
slug: logotip-fayllari
type: article
tags: logotip, dizayn, fayl formatlari, brend
key: logotip-fayllari
rubric: brend
---

Logotip tayyor bo‘ldi, dizayner Telegram’ga bitta JPG yubordi va loyiha yopildi. Olti oydan keyin peshlavha uchun bosmaxona «vektor kerak» deydi, sayt dasturchisi «shaffof fon kerak» deydi, dizayner esa javob bermaydi. Bu juda ko‘p uchraydigan holat va uni oldini olish oson: ishni qabul qilishdan oldin to‘liq fayllar to‘plamini so‘rash kerak. Quyida — qaysi fayllar, qaysi versiyalar va manba fayllarga kim egalik qilishini qanday rasmiylashtirish.

## Vektor va rastr: asosiy farq

Hamma narsa shu farqdan boshlanadi.

- **Vektor** fayl rasmni matematik chiziqlar sifatida saqlaydi. Uni markadan bino devorigacha istalgan o‘lchamga sifat yo‘qotmasdan kattalashtirish mumkin. Formatlar: SVG, AI, EPS, PDF (vektor sifatida saqlangan bo‘lsa).
- **Rastr** fayl rasmni piksellar to‘plami sifatida saqlaydi. U ma’lum o‘lchamga ega, kattalashtirilsa xiralashadi va «zinapoya» bo‘lib ketadi. Formatlar: PNG, JPG, WEBP.

Qoida: **manba har doim vektor**. Rastr fayllar vektordan kerakli o‘lchamda eksport qilinadi. Agar sizda faqat PNG bo‘lsa, siz logotipga emas, uning surati egasiz.

## Majburiy fayllar ro‘yxati

| Format | Nima uchun kerak | Kim ishlatadi |
|---|---|---|
| AI yoki Figma manba fayli | Tahrirlash uchun asl ish fayli | Dizaynerlar |
| SVG | Sayt, ilovalar, istalgan o‘lchamga kattalashtirish | Dasturchilar, dizaynerlar |
| EPS yoki PDF (vektor) | Bosmaxona, peshlavha, kesish plotteri | Bosmaxona, reklama ishlab chiqaruvchilar |
| PNG shaffof fonda | Prezentatsiya, ijtimoiy tarmoqlar, hujjatlar | Xodimlar, SMM |
| JPG oq fonda | Shaffoflikni qo‘llamaydigan joylar | Pochta, ba’zi platformalar |
| Favicon to‘plami | Brauzer yorlig‘i, qidiruv natijalari | Sayt dasturchisi |

PNG fayllarni kamida ikki o‘lchamda so‘rang: kichik (masalan, kengligi 500 piksel) va katta (2000–3000 piksel). Shunda xodim katta faylni har safar o‘zi kichraytirmaydi.

## Logotip versiyalari

Bitta logotip barcha joyga sig‘maydi. Instagram avatari dumaloq, sayt sarlavhasi uzun va tor, peshlavha esa ko‘chadan uzoqdan ko‘rinadi. Shuning uchun dizayner bir nechta versiya tayyorlashi kerak:

- **Gorizontal** — belgi chapda, nom o‘ngda. Sayt sarlavhasi, blankalar, email imzosi uchun.
- **Vertikal** — belgi tepada, nom pastda. Kvadrat joylar, qadoq, plakatlar uchun.
- **Faqat belgi (ikonka)** — matnsiz. Avatar, favicon, ilova ikonkasi, kichik o‘lchamlar uchun.
- **Monoxrom qora** — bitta rangda. Faks, gazeta, muhr, gravyura uchun.
- **Oq (inversiya)** — to‘q fon va fotosuratlar ustiga.

Har bir versiya yuqoridagi formatlarning hammasida bo‘lishi kerak. Ya’ni 5 versiya × 4–5 format = 20–25 ta fayl. Bu ko‘p ko‘rinadi, lekin dizayner uchun bu eksportning bir soatlik ishi.

Avatar uchun belgini dumaloqqa moslashda chetlardan joy qoldiring: dumaloq kesim burchaklarni qirqadi. Kichik o‘lchamda o‘qilishini telefonda tekshiring.

## Rang kodlari: bitta rang, to‘rt yozuv

Ekran va qog‘oz ranglarni har xil hosil qiladi. Shuning uchun har bir brend rangi to‘rt tizimda yozilishi kerak:

| Tizim | Qayerda ishlatiladi | Misol yozuv |
|---|---|---|
| HEX | Sayt, Canva, Figma | #1E4FD8 |
| RGB | Ekran, video, prezentatsiya | 30, 79, 216 |
| CMYK | Ofset va raqamli bosma | 86, 64, 0, 15 |
| Pantone | Aniq rang talab qilinadigan bosma, mato, qadoq | Pantone katalogidagi raqam |

Jadvaldagi raqamlar shartli misol. Muhim nuqta: CMYK qiymatini HEX’dan avtomatik konvertatsiya qilish har doim ham to‘g‘ri natija bermaydi. Yorqin ko‘k yoki yashil ekranda chiroyli, qog‘ozda esa xira chiqishi mumkin. Dizayner CMYK qiymatini bosmaxona namunasida tekshirib tanlagani yaxshi. Ranglar mavzusini [vizual uslub va aydentika](/blog/vizual-uslub-aydentika/) maqolasida kengroq yoritganmiz.

## Favicon: sayt uchun kichik, lekin muhim

Favicon — brauzer yorlig‘idagi va qidiruv natijalaridagi kichik ikonka. Google talabiga ko‘ra, favicon kvadrat (1:1) bo‘lishi va kamida 8×8 piksel bo‘lishi kerak, lekin turli ekranlarda yaxshi ko‘rinishi uchun 48×48 pikseldan kattaroq rasm tavsiya etiladi ([Google Search Central](https://developers.google.com/search/docs/appearance/favicon-in-search)).

Amalda faviconga to‘liq logotip emas, faqat belgi yoki bosh harf qo‘yiladi: 16 pikselda yozuv o‘qilmaydi. Dizaynerdan favicon’ni bir nechta o‘lchamda va SVG’da so‘rang, qolganini dasturchi joylaydi.

## Fayllarni qanday nomlash va saqlash

Yaxshi to‘plam papka tuzilishidan ko‘rinadi:

- `01_manba` — AI, Figma havolasi, ishlatilgan shriftlar ro‘yxati
- `02_vektor` — SVG, EPS, PDF har bir versiya uchun
- `03_png` — shaffof fonda, ikki o‘lchamda
- `04_favicon`
- `05_qollanma` — rang kodlari, himoya maydoni, minimal o‘lcham, mumkin emas misollar

Fayl nomlari tushunarli bo‘lsin: `brend_gorizontal_oq.svg`, `brend_ikonka_rangli_2000.png`. «final_final2.png» emas.

To‘plamni ikki joyda saqlang: kompaniya Google Drive’ida (shaxsiy xodimning akkauntida emas) va zaxira nusxada. Xodim ketganda logotip u bilan birga ketmasligi kerak. `05_qollanma` papkasi aslida minimal brendbuk — u haqida [brendbuk nima](/blog/brendbuk-nima/) maqolasida yozganmiz.

## Manba fayllar va huquqlar kimniki

Bu qism ko‘pincha unutiladi, lekin eng qimmat oqibatga olib keladi. O‘zbekistonning «Mualliflik huquqi va turdosh huquqlar to‘g‘risida»gi qonuniga ko‘ra, mualliflik shartnomasi yozma shaklda tuzilishi kerak (qonunda nazarda tutilgan hollar bundan mustasno) — 42-modda ([lex.uz](https://lex.uz/acts/1023494)). Buyurtma asosida yaratilgan asarga shaxsiy nomulkiy huquqlar muallifda qoladi, mulkiy huquqlarni o‘tkazish esa shartnomada qonun talablariga muvofiq rasmiylashtiriladi — 41-modda. Shtatdagi xodim ish vazifasi doirasida yaratgan asarga mutlaq huquqlar, agar shartnomada boshqacha yozilmagan bo‘lsa, ish beruvchiga tegishli — 34-modda.

Amaliy xulosa: frilanser yoki studiya bilan ishlasangiz, shartnomada quyidagilar yozilgan bo‘lsin:

- logotipga mulkiy (mutlaq) huquqlar sizning kompaniyangizga o‘tadi;
- qanday foydalanish usullariga, qaysi hududda va qancha muddatga;
- manba fayllar (AI/Figma) topshiriladigan fayllar ro‘yxatiga kiradi;
- dizayner portfolioda ishni ko‘rsatishi mumkinmi.

Huquqiy tafsilotlar o‘zgarishi mumkin, shuning uchun muhim shartnomani yurist bilan tekshiring. Agar logotipni tovar belgisi sifatida ro‘yxatdan o‘tkazmoqchi bo‘lsangiz, huquqlar sizda ekani yanada muhim.

## Shartli misol: fayllar yo‘qligi qanchaga tushadi

Shartli misol. Kafe logotipni 2 mln so‘mga buyurtma qildi va faqat PNG oldi. Bir yildan keyin ikkinchi filial uchun peshlavha kerak bo‘ldi.

- Bosmaxona PNG’dan vektor chizishni so‘radi: 400 000 so‘m.
- Yangi vektor asl logotipdan biroz farq qildi — eski menyular va yangi peshlavha bir-biriga to‘liq mos kelmadi.
- Qadoq uchun CMYK kodlari yo‘q edi, bosmaxona rangni ko‘z bilan tanladi, birinchi partiya 1 000 ta stakan qayta bosildi: shartli hisobda yana 1,5 mln so‘m.

Jami taxminan 1,9 mln so‘m — logotipning deyarli o‘z narxi. To‘liq fayl to‘plamini boshidan so‘rash esa hech narsaga tushmasdi: bu ish narxiga kiradi.

## Qabul qilish chek-listi

Dizaynerga yakuniy to‘lovdan oldin tekshiring:

- Manba fayl (AI yoki Figma) sizning akkauntingizda yoki papkangizda
- SVG, EPS/PDF, PNG, JPG — har bir versiya uchun
- 5 versiya: gorizontal, vertikal, ikonka, qora, oq
- HEX, RGB, CMYK va kerak bo‘lsa Pantone kodlari
- Shriftlar nomi va litsenziyasi
- Favicon to‘plami
- Himoya maydoni va minimal o‘lcham ko‘rsatilgan
- Huquqlar o‘tkazilishi yozma shartnomada

## Logotipni qabul qilishdagi ko‘p uchraydigan xatolar

- **Ishni messenjerdagi prevyu bo‘yicha qabul qilish.** Telegram rasmlarni siqadi, telefonda notekis chiziqlar va ortiqcha nuqtalar ko‘rinmaydi. SVG yoki PDF’ni kompyuterda oching va 400% gacha kattalashtiring.
- **Logotipni real sharoitda tekshirmaslik.** Uni oddiy printerda vizitka o‘lchamida chop eting, oq versiyani zalingiz fotosi ustiga qo‘ying, sinov avatar qiling. Dizayner taqdimotida ko‘rinmagan muammolar aynan shu yerda chiqadi.
- **Manba faylni dizayner akkauntida qoldirish.** Begona akkauntdagi Figma havolasi — manba emas. Faylni o‘z akkauntingizga o‘tkazishni yoki kompaniya papkasiga eksport qilishni so‘rang.
- **Logotipdagi shrift haqida so‘ramaslik.** Agar yozuv egri chiziqlarga o‘tkazilmagan bo‘lsa, boshqa kompyuterda u boshqa shriftda ochiladi. Vektor fayllarda matn egri chiziqlarga o‘tkazilgan, shrift nomi esa alohida yozilgan bo‘lishi kerak.
- **Qorong‘i mavzu uchun versiyani unutish.** Ko‘pchilik sayt va Telegram’ni qorong‘i rejimda ko‘radi, u yerda shaffof fondagi to‘q logotip shunchaki yo‘qoladi.

Tekshiruv yarim soat oladi, peshlavha yoki qadoq tirajidan keyin topilgan xato esa bir necha barobar qimmatga tushadi.

## Savol-javob

### Faqat PNG bilan ishlasam bo‘ladimi?

Ijtimoiy tarmoqlar uchun vaqtincha bo‘ladi. Lekin bosma, peshlavha, kesish va katta formatlar uchun vektor kerak bo‘ladi. Undan keyin uni qayta chizish pul va aniqlik yo‘qotishiga olib keladi.

### Logotipni AI bilan yaratsam, fayllar qanday bo‘ladi?

Ko‘pchilik AI vositalari rastr rasm beradi. Uni vektorga o‘tkazish va versiyalarni tayyorlash uchun baribir dizayner kerak. Batafsil — [AI bilan logotip](/blog/ai-bilan-logotip/) maqolasida.

### Eski dizayner fayllarni bermasa nima qilish kerak?

Avval shartnomani tekshiring: fayllar topshirilishi yozilganmi. Agar yozilmagan bo‘lsa, alohida to‘lov evaziga so‘rash mumkin. Oxirgi chora — logotipni vektorga qayta chizdirish yoki [rebrending](/blog/rebrending-qachon-kerak/) haqida o‘ylash.

### Shriftlarni ham olish kerakmi?

Shrift nomi va litsenziya turi albatta kerak. Shrift faylining o‘zini dizayner har doim ham bera olmaydi — bu litsenziya shartiga bog‘liq. Pullik shrift bo‘lsa, kompaniya nomiga litsenziya xarid qiling.

## Xulosa

Logotip — bu bitta rasm emas, fayllar tizimi: vektor manba, versiyalar, rang kodlari, favicon va huquqlar bo‘yicha yozma shartnoma. Bularni ishni qabul qilishdan oldin so‘rang — keyin qidirish ancha qimmatga tushadi. Agar brendingiz reklama va ijtimoiy tarmoqlarda qanchalik izchil ko‘rinayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Brendbuk nima: kichik biznes uchun minimal brendbuk tarkibi](/blog/brendbuk-nima/)
- [Tovar belgisidan foydalanish: logotipni o‘zgartirsa nima bo‘ladi](/blog/tovar-belgisidan-foydalanish/)
- [Mavsumiy logotip: Yangi yil uchun brendni buzmasdan bezash](/blog/mavsumiy-logotip/)
