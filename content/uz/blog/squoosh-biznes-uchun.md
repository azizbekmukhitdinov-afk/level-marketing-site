---
title: Squoosh nima: rasmni brauzerda siqish, WebP va AVIF, 6 qadam
description: Squoosh nima, rasm qanday siqiladi, WebP va AVIF farqi, landing banneri uchun 6 qadamli ko‘rsatma va TinyPNG bilan neytral taqqoslash — 2026-yil dekabr holatiga.
date: 2026-12-13
slug: squoosh-biznes-uchun
type: article
tags: squoosh, rasm siqish, webp, avif, sayt tezligi
key: squoosh-biznes-uchun
rubric: biznes
---

Squoosh — Google Chrome Labs loyihasi bo‘lgan bepul veb-ilova: rasmni brauzerning o‘zida siqadi, fayl serverga yuborilmaydi. U WebP, AVIF va MozJPEG kabi formatlarga o‘tkazadi, o‘lchamni o‘zgartiradi va "oldin/keyin" ko‘rsatadi. Reklama landingining bannerini 2–3 MB dan 100–200 KB gacha kichraytirish uchun qulay.

## Squoosh nima va kim yaratgan

Squoosh (squoosh.app) — rasm siqish uchun veb-ilova. Rasmiy GitHub sahifasida (GoogleChromeLabs/squoosh) u "rasmni turli formatlar orqali kichraytiradigan ilova" deb ta’riflanadi, ochiq manbali loyiha sifatida e’lon qilingan.

Muhim ikki narsa rasmiy tavsifdan kelib chiqadi:

- Rasm qurilmangizdan chiqmaydi: siqish jarayoni brauzerning o‘zida bajariladi. Maxfiy yoki hali e’lon qilinmagan material uchun bu qulay.
- Loyiha analitikadan foydalanadi: Google Analytics orqali umumiy tashrif ma’lumotlari va fayl hajmlari yig‘iladi, rasmning o‘zi emas.

Ilovaning o‘zida qaysi kodeklar borligini ochilgan oynadagi ro‘yxatdan ko‘rasiz: odatda MozJPEG, WebP, AVIF, OxiPNG kabilar uchraydi, lekin ro‘yxat versiyaga qarab o‘zgaradi.

## Squoosh app: qanday ishlaydi

Ish tartibi oddiy: rasmni sahifaga tashlaysiz, ekran ikkiga bo‘linadi — chapda asl rasm, o‘ngda siqilgani. O‘rtadagi chiziqni siljitib ikkala holatni solishtirasiz. Pastda fayl hajmi va asldan necha foiz kamayganligi ko‘rinadi.

Asosiy boshqaruvlar:

| Boshqaruv | Nima qiladi |
|---|---|
| Format (kodek) | JPEG, WebP, AVIF yoki PNG ga o‘tkazish |
| Quality (sifat) slayderi | Past qiymat — kichik fayl, ko‘proq yo‘qotish |
| Resize | Eni va bo‘yini o‘zgartirish |
| Before/after | Ikki variantni yonma-yon ko‘rish |
| Download | Natijani yuklab olish |

"Squoosh image compressor" deb qidirganlar uchun aniqlik: veb-ilova bir vaqtda bitta rasm bilan ishlaydi. Yuzlab fayl uchun u qulay emas — bunday holda ommaviy ishlov beradigan boshqa vosita kerak. Rasmiy repozitoriydagi buyruq satri imkoniyatlari bu maqolada tavsiflanmaydi: faqat veb-ilova haqida gapiramiz; hozirgi holatini GitHub sahifasidan tekshiring.

## Squoosh AI: sun’iy intellekt bormi

Yo‘q, rasmiy tavsifda Squoosh’ning sun’iy intellekt funksiyalari ko‘rsatilmagan: u klassik siqish kodeklaridan foydalanadi. "Squoosh ai" so‘rovi ko‘pincha siqish "aqlli" degan taassurotdan chiqadi. Agar sizga rasm uchun matn (alt-tekst, banner sarlavhasi) kerak bo‘lsa, ChatGPT, Claude yoki Gemini’dan foydalaning, Squoosh’ni esa faqat hajmni kichraytirish uchun ishlating.

Alt-tekst uchun namuna so‘rov:

> Rasm tavsifi: [masalan, "Toshkentdagi o‘quv markazi sinfxonasi, 8 o‘quvchi"]. Sahifa mavzusi: [xizmat]. 125 belgigacha o‘zbekcha alt-matn yoz, "rasm" so‘zini ishlatma, tabiiy yoz.

## Landing banneri uchun 6 qadamli ko‘rsatma

Shartli misol: reklama landingida bosh banner JPEG, 4000×2250 piksel, 3,2 MB. Ekranda u 1280 piksel enida ko‘rinadi.

1. squoosh.app sahifasini oching va banner faylini tashlang.
2. O‘ng tarafda Resize’ni yoqing va enini 1600 pikselga tushiring (ekrandagi 1280 pikselga bir oz zaxira bilan; qalin ekranlar uchun 2x kerak bo‘lsa, alohida variant tayyorlang).
3. Formatni WebP’ga o‘zgartiring, sifatni 75 atrofidan boshlang.
4. Chiziqni siljitib yuz, yozuv va tovar chetlarini tekshiring. Artefakt ko‘rinsa, sifatni 80–85 ga ko‘taring.
5. Hajmni ko‘ring: shartli misolda 3,2 MB dan taxminan 150–250 KB ga tushishi odatiy diapazon, aniq qiymat rasmga bog‘liq.
6. Faylni `banner-1600.webp` nomi bilan saqlang; eskisini sayt fayllaridan olib tashlang.

Fayl nomi va alt-matn — SEO uchun: `banner.webp` o‘rniga mazmunli nom bering. AVIF odatda WebP’dan ham kichik, lekin eski brauzerlarda qo‘llab-quvvatlash cheklangan bo‘lishi mumkin — sayt statistikasi eski qurilmalarni ko‘rsatsa, WebP xavfsizroq.

## Nima uchun rasm hajmi reklama lidlariga ta’sir qiladi

Reklamadan kelgan tashrifchi sahifani sekin ochilganda ketib qoladi, siz esa bosish uchun allaqachon pul to‘lagansiz. Og‘ir banner — tez-tez uchraydigan sabab. To‘liq tahlil: [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/). Hisobotni o‘qishni [PageSpeed Insights nima: hisobotni o‘qish va 5 tuzatish](/blog/pagespeed-insights-biznes-uchun/) maqolasidan o‘rganing.

Mobil trafik ko‘p bo‘lgan O‘zbekistonda og‘ir rasm yana bir narsani anglatadi: mobil internet ulanishida yuklash sekinroq. Shu sababli bosh ekrandagi bitta rasmni kichraytirish ko‘pincha eng arzon tuzatish bo‘ladi.

## Level Marketing tajribasi: sahifa tezligi va reklama byudjeti

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis (target, SMM, video, analitik), 200 dan ortiq loyiha va Meta reklama kabinetlarida 700 000 dollardan ko‘p byudjet. Bu raqamlar reklama byudjetiga tegishli, sotuvga emas.

Landing rasmlariga qiziqish bejiz emas: reklama pulini to‘laganingizdan keyin lid narxi sahifadan boshlab shakllanadi. Reklama kabinetlarimiz bo‘yicha o‘rtacha, ta’lim sohasida lid formali reklamada bitta lid taxminan 1,59 dollar turadi. Shartli misol: 100 ta lid uchun 159 dollar ketadi; agar og‘ir sahifa tufayli tashrifchilarning bir qismi formaga yetib bormasa, har bir yo‘qotilgan lid shu pulni behuda sarflaydi. Shuning uchun nashrdan oldin sahifani telefondan, mobil internetda oching.

Amaliy qoidalar:

- bosh ekrandagi rasm 300 KB dan oshmasin (reklama landingi uchun shaxsiy tavsiya, qat’iy norma emas);
- formadan oldin bitta og‘ir fon rasm yoki video qoldirmang;
- lidga 30 daqiqa ichida javob bering — tez sahifa lidni olib keladi, tez javob uni ushlab qoladi.

Jarayon ham muhim: ishimizni 6 bosqichda olib boramiz — brif va A nuqtasi, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqtasi. Landing rasmlarini qolgan kontent bilan birga tayyorlang, sahifa tezligi va forma ko‘rsatkichlarini esa har bir o‘zgarishdan keyin qayta o‘lchang. Oylik hisobotni mijoz ofisida shaxsan taqdim etamiz. Sahifa va reklama natijalarini siz ham bir joyda ko‘ring. Egasi sifatida: reklamani yoqishdan oldin sahifaning mobil tezligini yozib qo‘ying, o‘zgartirishdan keyin yana o‘lchang.

Elektronika do‘konida reklama va sahifa birgalikda qanday ishlaganini [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/) maqolasida o‘qing. Landingingizni bepul auditdan o‘tkazishni xohlasangiz, [ariza qoldiring](/ariza/).

## Qaysi rasmga qaysi format: qaror jadvali

| Rasm turi | Tavsiya | Izoh |
|---|---|---|
| Fotosurat (banner, mahsulot) | WebP yoki AVIF, sifat 70–85 | Eng katta tejash shu yerda |
| Logotip, ikonka | SVG yoki PNG | Aniq chekka kerak |
| Skrinshot, matnli rasm | PNG yoki yuqori sifatli WebP | JPEG yozuvni xiralashtiradi |
| Shaffof fon kerak | PNG, WebP yoki AVIF | JPEG shaffoflikni qo‘llamaydi |
| Kichik ikonka | Siqish shart emas | Hajmi allaqachon kichik |

## Misol: 5 rasmli sahifa byudjeti

Shartli misol: landingda 5 ta rasm bor — bosh banner 3,2 MB, mijoz fikrlari uchun 3 ta surat 1,1 MB dan va logotip 0,1 MB. Jami taxminan 6,6 MB. Bosh banner 200 KB ga, uchta suratning har biri 120 KB ga tushsa, jami 200 + 360 + 100 = 660 KB bo‘ladi: sahifa taxminan 10 baravar yengillashadi. Natija rasmga bog‘liq, shuning uchun har bir faylni ko‘z bilan tekshiring.

Eng ko‘p xato qilinadigan joylar: rasmni 4000 piksel enida qoldirish, galereya rasmlarini sifat nazoratisiz siqish, siqilgan faylni asl fayl o‘rniga yozib yuborish.

## Squoosh va TinyPNG: neytral taqqoslash

| Mezon | Squoosh | TinyPNG |
|---|---|---|
| Qayerda ishlaydi | Brauzerda, qurilmada | Onlayn xizmat, fayl serverga yuboriladi |
| Sozlash | Sifat, format, o‘lcham qo‘lda | Asosan avtomatik |
| Bir vaqtda fayllar | Bitta rasm | Bir necha fayl (limitlar rasmiy sahifada) |
| Formatlar | MozJPEG, WebP, AVIF, PNG va boshqalar | JPEG, PNG, WebP, AVIF |
| Narx | Bepul | Bepul limit va pullik tariflar |

Qoida: kam rasm va qo‘lda nazorat kerak bo‘lsa — Squoosh; ko‘p fayl va tezlik kerak bo‘lsa — ommaviy xizmat. TinyPNG’ning bepul limitlari va 18 MB dan 2 MB gacha misoli: [TinyPNG nima: bepul limit, WebP va 18 MB dan 2 MB gacha misol](/blog/tinypng-biznes-uchun/).

## Squooshems, squooshies, squooshy: bular boshqa narsa

"Squooshems", "squooshies" va "squooshy" so‘rovlari odatda yumshoq o‘yinchoqlar va shunga o‘xshash mahsulotlar haqida. Ular rasm siqish xizmatiga aloqador emas. Rasm siqish uchun adres — squoosh.app, rasmiy kod — GitHub’dagi GoogleChromeLabs/squoosh. Noma’lum domen yoki "yuklab oling" ilovalaridan ehtiyot bo‘ling.

## Squoosh’ni xavfsiz va foydali ishlatish ro‘yxati

- Asl rasmni saqlang, siqilganini alohida nom bilan yozing.
- Mahsulot rangi muhim bo‘lsa (kiyim, mebel), oldin/keyin ni to‘liq ekranda tekshiring.
- Yuzlari bor suratlarda sifatni juda pasaytirmang.
- Logotip va yozuvli rasmlar uchun PNG yoki yuqori sifatli WebP.
- Natijani saytga qo‘ygach PageSpeed bilan tekshiring.

## Kimga kerak

Squoosh landing yoki internet-do‘kon muallifi, SMM menejeri, tadbirkorning o‘zi uchun: bir nechta muhim rasmni qo‘lda, sifatni nazorat qilib kichraytirish kerak bo‘lganda. 300 ta mahsulot rasmi bo‘lgan katalog uchun esa ommaviy vosita yoki saytning avtomatik optimallashi qulayroq.

## Savol-javob

### Squoosh bepulmi?

Rasmiy sahifalarda ilova bepul va ochiq manbali loyiha sifatida ko‘rsatilgan. Narx yoki obuna talab qilinmaydi.

### Rasmim serverga yuklanadimi?

Rasmiy maxfiylik bandiga ko‘ra, rasm serverga yuborilmaydi va siqish mahalliy bajariladi. Analitika faqat umumiy tashrif va hajm ma’lumotlarini yig‘adi.

### WebP yoki AVIF tanlash kerakmi?

Odatda AVIF kichikroq natija beradi, WebP esa ko‘proq qurilmada ochiladi. Qaysi brauzerlar sizning auditoriyangizda ko‘p ekanligini sayt statistikasidan ko‘ring va ikkala variantni Squoosh’da solishtiring.

### Ko‘p rasmni birdaniga siqsa bo‘ladimi?

Veb-ilova bitta rasm bilan ishlaydi. Ko‘p fayl uchun ommaviy ishlov beradigan boshqa xizmatdan foydalaning.

## Xulosa

Squoosh — landingdagi bir nechta og‘ir rasmni tez va nazorat bilan kichraytirish uchun ajoyib bepul vosita. Reklamaga pul sarflashdan oldin bosh ekrandagi rasmni siqing va sahifani telefonda tekshiring. Landing va reklamangizni birga tahlil qilish uchun Level Marketing’ning bepul auditidan foydalaning: [ariza qoldiring](/ariza/).

## Shu mavzuda yana

- [TinyPNG nima: bepul limit, WebP va 18 MB dan 2 MB gacha misol](/blog/tinypng-biznes-uchun/)
- [PageSpeed Insights nima: hisobotni o‘qish va 5 tuzatish](/blog/pagespeed-insights-biznes-uchun/)
- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
