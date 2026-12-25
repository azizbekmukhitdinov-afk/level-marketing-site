---
title: RGB va CMYK nima: farqi va qachon qaysi biri
description: RGB va CMYK nima: ranglar qanday hosil bo‘ladi, ekran va bosma farqi, rang kodlari jadvali, bosmaxonaga fayl topshirish shabloni va ko‘p uchraydigan xatolar.
date: 2026-12-25
slug: rgb-va-cmyk-nima
type: article
tags: RGB, CMYK, rang, bosma
key: rgb-va-cmyk-nima
rubric: brend
cohort: biz
---

RGB va CMYK — rangni ifodalashning ikki usuli. RGB (qizil, yashil, ko‘k) ekranlar uchun: yorug‘lik qo‘shilib rang hosil qiladi. CMYK (moviy, to‘q pushti, sariq va qora) bosma uchun: qog‘ozga bo‘yoq surilib, yorug‘likning bir qismini yutadi. Shuning uchun ekrandagi yorqin rang chop etilganda xiraroq chiqishi mumkin.

## RGB va CMYK farqi

| Ko‘rsatkich | RGB | CMYK |
|---|---|---|
| Tamoyil | qo‘shiluvchi (yorug‘lik) | ayiruvchi (bo‘yoq) |
| Qayerda | telefon, sayt, reklama | qog‘oz, qadoq, buklet |
| Kanallar | 3 ta, 0–255 | 4 ta, 0–100% |
| Oq rang | uch kanal maksimal | qog‘ozning o‘zi |
| Qora rang | kanallar nolda | qora bo‘yoq |
| Ranglar diapazoni | kengroq | torroq |

## HEX kodi nima

HEX — RGB rangining o‘n oltilik sanoqdagi qisqa yozuvi. Masalan, #FF0000 toza qizil, #000000 qora, #FFFFFF oq. Sayt va ijtimoiy tarmoq dizaynida aynan shu kod ishlatiladi.

## Misol: brend rangining pasporti

Bitta rang barcha joyda bir xil ko‘rinishi uchun uni bir necha kodda yozing. Shartli misol:

| Nomi | HEX | RGB | CMYK (taxminiy) |
|---|---|---|---|
| Asosiy ko‘k | #1E4FD8 | 30, 79, 216 | 86, 63, 0, 15 |
| Aksent sariq | #FFC400 | 255, 196, 0 | 0, 23, 100, 0 |
| To‘q matn | #101828 | 16, 24, 40 | 60, 40, 0, 84 |

CMYK qiymatlari oddiy formula bilan hisoblangan taxmin: haqiqiy natija bosmaxona profili, qog‘oz va bo‘yoqqa bog‘liq. Yakuniy qiymatni sinov namunasidan keyin tasdiqlang. Palitra tanlash bo‘yicha [brend ranglari](/blog/brend-ranglari/) maqolasiga qarang.

## Qanday aylantiriladi

Formula soddalashtirilgan ko‘rinishda: avval RGB qiymatlari 255 ga bo‘linadi, **K = 1 − eng katta qiymat**, keyin **C = (1 − R − K) ÷ (1 − K)**, M va Y ham shunday. Dizayn dasturlari buni ICC rang profili yordamida aniqroq qiladi. Bosmaxonadan qaysi profil kerakligini oldindan so‘rang va faylni topshirishdan oldin o‘sha rejimda ko‘rib chiqing.

### Nima uchun ranglar farq qiladi

Har bir qurilma va material ma’lum ranglar to‘plamini ko‘rsata oladi, uni rang diapazoni (gamut) deyiladi. Ekran yorug‘likni o‘zi chiqaradi, shuning uchun juda yorqin yashil, to‘q ko‘k va neon ranglarni ko‘rsatadi. Qog‘oz esa faqat yorug‘likni qaytaradi: bo‘yoq bu ranglarning bir qismini hosil qila olmaydi.

Natijaga qog‘oz ham ta’sir qiladi. Yaltiroq qog‘ozda rang to‘yingan, g‘adir-budur yoki qayta ishlangan qog‘ozda xiraroq chiqadi. Karton, mato va plastikda yana boshqacha. Shuning uchun bitta CMYK kodi turli materialda bir xil ko‘rinishiga kafolat yo‘q.

## Level Marketing tajribasi: rang reklamada va qog‘ozda

Level Marketing — Toshkentdagi marketing agentligi: reklama byudjetlarida 600 000 dollardan ortiq mablag‘ni boshqarganmiz va jamoamizda 25 dan ortiq mutaxassis ishlaydi. Raqamli reklama ekranda ko‘rinadi, shuning uchun u RGB muhitida yashaydi. Lekin mijoz reklamadan keyin do‘konga kelib, qadoq yoki peshlavhada boshqacha rangni ko‘rsa, brend ikki xil bo‘lib tuyuladi.

Maslahatimiz: rang pasportini bir marta tuzib, SMM, dizayner va bosmaxonaga bir xil faylni bering. Reklama kreativini esa turli telefonlarda, yorug‘lik past va baland holatda ko‘rib chiqing, chunki har bir ekran rangni biroz boshqacha ko‘rsatadi. Ranglarni did bo‘yicha emas, o‘qiladigan kontrast bo‘yicha tanlang: taklif va narx fondan ajralib tursin.

Brendingiz kanallarda qanday ko‘rinayotganini tekshirishni xohlasangiz, [bepul audit](/ariza/) so‘rang.

Rang pasportiga logotipning oq va qora variantini, shuningdek ruxsat etilmagan fonlarni ham qo‘shib qo‘ying: shunda har bir ijrochi o‘zicha rang tanlamaydi va kampaniya bir butun ko‘rinadi.

## Bosmaxonaga topshirishdan oldin shablon

Buyurtmaga quyidagini nusxalab yozing:

1. Format va o‘lcham: masalan, A5, 148 × 210 mm.
2. Rang rejimi: CMYK, bosmaxona ko‘rsatgan profil bilan.
3. Chetdan zaxira (bleed): bosmaxona talabi bo‘yicha.
4. Rasm sifati: kerakli DPI.
5. Matn egri chiziqlarga aylantirilgan.
6. Katta tirajdan oldin sinov nusxasi.

Peshlavha, etiketka va qadoqda [qadoq dizayni](/blog/qadoq-dizayni-peshtaxta/) talablari ham bor. Fayl turlari haqida [vektor va rastr grafika](/blog/vektor-va-rastr-grafika-nima/) maqolasida yozganmiz.

### Ko‘p uchraydigan xatolar

Ekranga mo‘ljallangan neon rangni o‘zgartirmasdan chop etishga berish. Qora matnni to‘rtta bo‘yoqdan terish: mayda harflar chetida rangli soya paydo bo‘lishi mumkin. Telefonda tasdiqlangan rangni qog‘ozda xuddi shunday kutish. Har bir xato sinov nusxasi bilan arzon ushlanadi.

### Qaysi holatda qaysi rejim: qaror jadvali

| Buyurtma | Rejim | Eslatma |
|---|---|---|
| Instagram va Telegram posti | RGB | PNG yoki JPG eksport |
| Sayt bannerlari | RGB va HEX | fayl hajmini kuzating |
| Flayer, buklet, menyu | CMYK | sinov nusxasi oling |
| Qadoq va etiketka | CMYK yoki maxsus bo‘yoq | bosmaxona bilan kelishing |
| Peshlavha va plyonka | bosmaxona katalogi bo‘yicha | material namunasini ko‘ring |
| Taqdimot ekranda | RGB | proyektorda oldindan tekshiring |

Bitta maket ham ekran, ham bosma uchun kerak bo‘lsa, ikki alohida eksport tayyorlang va fayl nomida rejimni yozing: masalan, «menyu_CMYK_bosma» va «menyu_RGB_telegram». Bu eng oddiy, ammo eng ko‘p unutiladigan tartib.

### Bosmaxonaga beriladigan savollar

Buyurtmadan oldin quyidagilarni yozma so‘rang: qaysi rang profili ishlatiladi, chetdan qancha zaxira kerak, qaysi fayl formati qabul qilinadi, sinov nusxasi bepulmi yoki pullik, rang farqi qaysi holatda qayta chop etishga asos bo‘ladi. Oxirgi savol ko‘pincha tushirib qoldiriladi, keyin esa nizo chiqadi. Javoblarni buyurtma bilan birga saqlab qo‘ying: keyingi tirajda rang oldingisiga mos kelishi osonlashadi. Iloji bo‘lsa, takroriy buyurtmalarni bir xil qog‘oz va bir xil ustaxonada bering.

## Savol-javob

### Instagram uchun CMYK faylni yuklash mumkinmi?
Yuklash mumkin bo‘lsa ham, ranglar o‘zgarib ketishi mumkin. Ijtimoiy tarmoqlar uchun RGB eksport qiling.

### Pantone bu CMYK bilan bir xilmi?
Yo‘q. Pantone — tayyor aralashtirilgan maxsus bo‘yoqlar katalogi; u brend rangini aniqroq saqlashga yordam beradi, lekin odatda qimmatroq.

### Nega chop etilgan ko‘k binafshaga o‘xshaydi?
Ekrandagi to‘q ko‘k ko‘pincha CMYK diapazonidan tashqarida. Bosmaxona bilan tuzatib, sinov nusxasini ko‘ring.

### Kichik biznesga ikkala kod ham kerakmi?
Ha, agar sizda ham sahifa, ham qog‘oz mahsulot bo‘lsa.

## Xulosa

Ekran uchun RGB va HEX, bosma uchun CMYK. Brend rangini kodlarda yozib, katta tirajdan oldin sinov qiling. Reklama materiallaringiz bir xil brenddek ishlashini [bepul audit](/ariza/) bilan tekshiring.

## Shu mavzuda yana

- [Brend ranglari: palitra tuzish, kontrast va bosma](/blog/brend-ranglari/)
- [Bosmaxona marketingi: korporativ mijozlar va takroriy buyurtmalar](/blog/bosmaxona-marketing/)
- [Peshtaxta uchun qadoq dizayni: 3 soniya testi va yorliq](/blog/qadoq-dizayni-peshtaxta/)
