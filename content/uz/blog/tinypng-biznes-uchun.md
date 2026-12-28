---
title: TinyPNG nima: bepul limit, WebP va 18 MB dan 2 MB gacha misol
description: TinyPNG nima: rasmiy bepul limitlar, 2026-yil dekabr holatiga pullik tariflar, WebP va API, shuningdek 12 rasmli sahifani 18 MB dan 2 MB gacha kichraytirish misoli.
date: 2026-12-13
slug: tinypng-biznes-uchun
type: article
tags: tinypng, rasm siqish, sayt tezligi, webp, reklama sahifasi
key: tinypng-biznes-uchun
rubric: biznes
---

TinyPNG — Tinify kompaniyasining rasmlarni siqadigan onlayn xizmati. U JPEG, PNG, WebP va AVIF fayllarini, odatda ko‘zga ko‘rinadigan sifat yo‘qotishsiz, kichraytiradi va sahifa tezroq ochiladi. Rasmiy saytda bepul veb-versiya bir sessiyada 20 tagacha rasmni, har biri 5 MB gacha, qabul qiladi.

## TinyPNG nima va kim chiqargan

TinyPNG (JPEG fayllar uchun TinyJPG ham deyiladi) — tinypng.com manzilidagi Tinify xizmatining veb-qismi. Rasmlarni brauzerga tashlaysiz, xizmat ularni qayta siqadi, siz kichikroq fayllarni yuklab olasiz. Rasmiy bosh sahifada AVIF, JPEG XL, WebP, PNG va JPEG qo‘llab-quvvatlanadigan formatlar sifatida ko‘rsatilgan, yana fon o‘chirgich va saytdagi rasmlarni tahlil qiladigan vosita bor.

Veb-vosita ortida dasturchilar uchun API, rasm CDN, WordPress plagini va Figma plagini ham mavjud. Kichik biznes uchun asosan veb-vosita, sayt WordPress’da bo‘lsa plagin muhim.

O‘zbekistondan to‘lov qilish mumkinmi, rasmiy sahifalarda aytilmagan: to‘lovlar bo‘limida kartalar, PayPal va ba’zi mintaqaviy usullar sanalgan. Pullik tarifni rejalashtirishdan oldin to‘lov bosqichini tekshiring. Bepul vosita to‘lovsiz ishlaydi.

## Rasm og‘irligi reklama va qidiruv uchun nega muhim

Fotosuratlar odatda sahifaning eng og‘ir qismi. Google’ning rasmlar bo‘yicha hujjatida aytilishicha, rasmlar ko‘pincha sahifa hajmiga eng katta hissa qo‘shadi, shu sabab sahifa sekin va qimmat yuklanadi ([Google Search Central, rasmlar](https://developers.google.com/search/docs/appearance/google-images)). web.dev qo‘llanmasi Largest Contentful Paint uchun yaxshi natija sifatida 2,5 soniya yoki undan kam vaqtni belgilaydi, bu tashrifchilarning 75-persentili bo‘yicha o‘lchanadi ([web.dev LCP](https://web.dev/articles/lcp)). Bosh sahifadagi katta rasm ko‘pincha aynan shu ko‘rsatkichni hal qiladi.

Pullik trafik uchun bu to‘g‘ridan-to‘g‘ri pul. Telefonda internet sust bo‘lganda Meta reklamasini bosgan odam og‘ir sahifa yuklanishini kutmay ketadi, siz esa bosish uchun to‘lab bo‘ldingiz. Mexanizmini [sayt tezligi haqidagi maqolada](/blog/sayt-tezligi/) yozganmiz, chek-list varianti esa [SEO audit chek-listida](/blog/seo-audit-chek-list/).

## TinyPNG’dan qadamma-qadam foydalanish

Bepul veb-vosita bir martalik ishlarning ko‘pini yopadi.

1. Fayllarni tayyorlang. Dublikatlarni o‘chiring va nomlarni oddiy lotin harflarida yozing (masalan, `oshxona-old-1.jpg`).
2. Avval o‘lchamni kichraytiring. Telefondan olingan foto ko‘pincha 4000 piksel enlikda, sahifada esa kamdan-kam 1600 pikseldan kengroq ko‘rsatiladi. Istalgan muharrirda o‘lchamni kichraytirish siqishdan ko‘ra ko‘proq natija beradi.
3. tinypng.com’ni oching va 20 tagacha fayl tashlang. Bepul tarifda har bir fayl 5 MB dan oshmasligi kerak.
4. Yashil natija chiziqlarini kuting, so‘ng fayllarni bittalab yoki ZIP qilib yuklab oling.
5. Asl va yangi faylni 100 % kattalashtirishda bitta detalda solishtiring: qadoqdagi yozuv, teri, mato cheti. Farq sezilmasa, kichik faylni qoldiring.
6. Kichik fayllarni saytga yuklang, originallarni alohida papkada saqlang. Siqish qaytmaydi.

Narxlar jadvaliga ko‘ra, bepul vosita formatni ham o‘zgartiradi: bepul tarifda bir sessiyada uchta konvertatsiya.

## Bepul limitlar va pullik tariflar (2026-yil dekabr holatiga)

Quyidagi raqamlar tinypng.com/pricing sahifasidan, 2026-yil dekabr holatiga. Narxlar AQSH dollarida, yillik to‘lov bilan, sotib olishdan oldin sahifani qayta tekshiring.

| Tarif | Narx | Siqish | Fayl hajmi | Konvertatsiya |
|---|---|---|---|---|
| Web Free | $0 | sessiyada 20 ta | 5 MB | sessiyada 3 ta |
| Web Pro | oyiga $3,25, yillik to‘lov | cheklovsiz | 75 MB | sessiyada 3 ta |
| Web Ultra | oyiga $12,42, yillik to‘lov | cheklovsiz | 150 MB | cheklovsiz |

Dasturchi API’si: har oyning dastlabki 500 ta siqishi bepul, undan keyin oyiga 10 000 tagacha har siqish uchun $0,009, obunasiz (tinypng.com/developers). WordPress plagini shu API’dan foydalanadi, shuning uchun katta katalog bepul limitdan chiqib ketadi.

Amaliy xulosa: oyiga bir necha o‘nlab rasm siqsangiz, bepul tarif yetadi. Mahsulot kataloglari, fotograf topshirig‘i va 5 MB dan katta fayllar sizni Pro’ga olib boradi.

## Misol: 12 ta rasm 18 MB dan 2 MB dan kamgacha

Bu shartli misol, o‘lchov natijasi emas.

Mebel salonining lending sahifasida 12 ta rasm bor. Har biri telefondan taxminan 1,5 MB, ya’ni faqat rasmlar 12 × 1,5 = 18 MB.

| Qadam | Bitta rasm | 12 ta uchun |
|---|---|---|
| Telefondagi asl, 4000 px | 1,5 MB | 18 MB |
| 1600 px enlikka kichraytirildi | taxminan 0,5 MB | taxminan 6 MB |
| TinyPNG’da siqildi, WebP’ga o‘tkazildi | taxminan 0,15 MB | taxminan 1,8 MB |

Natija: taxminan o‘n barobar kamayish, 2 MB dan kamgacha. Haqiqiy raqamlar suratga bog‘liq: murakkab interyer oq fondagi oddiy mahsulotdan yomonroq siqiladi. Avval bitta faylni sinab ko‘ring, keyin hammasiga tatbiq eting.

Tartib muhim. Katta yutuq o‘lchamni kichraytirishdan keladi, siqish qolganini oladi. O‘lchamni o‘tkazib yuborib 4000 px faylni siqsangiz, hech qachon kerak bo‘lmaydigan ekran uchun katta fayl qoladi.

## Level Marketing tajribasi: yengil sahifa lidda qanday qaytadi

Level Marketing — Toshkentdagi marketing agentligi. Uch yil ichida 200 dan ortiq loyihada ishlaganmiz, Meta reklama kabinetlarida $700 000 dan ortiq reklama byudjetini boshqarganmiz. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid-forma reklamasida ta’lim sohasida lid taxminan $1,59, elektronika va asboblar do‘konlarida taxminan $0,39 turadi. Bu reklama raqamlari, sotuv emas.

$0,39 yoki $1,59 lid narxida lid arzon, uni keltirgan bosish esa undan ham arzon. Aynan shu sababli og‘ir sahifa zarar qiladi: har bir bosish uchun to‘laysiz, sahifa esa ulardan nechtasi formaga yetishini hal qiladi. Reklama zanjirdagi eng arzon bo‘g‘in bo‘lsa, pul sahifada oqib ketadi.

Amaliyotchi qoidasi: byudjetni oshirishdan oldin reklama ortiga yengil sahifa qo‘ying. Tekshiruvni shu tartibda o‘tkazing.

- Bosh rasm taxminan 200 KB dan kam, qolgan rasmlar 150 KB dan kam.
- Rasm kengligi ko‘rsatiladigan kenglikka teng; 400 px joyda 4000 px foto bo‘lmasin.
- Birinchi ekrandagi rasmlar yig‘indisi 1 MB dan kam.
- Forma telefonda aylantirmasdan ko‘rinadi.

Xuddi shu mantiq byudjetga ham tegishli: arzon lid faqat sahifa tashrifchini formaga yetkazsagina arzon hisoblanadi.

| Soha | Lid-forma reklamasida o‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| Elektronika va asboblar do‘konlari | $0,39 |
| B2B va ishlab chiqarish | $1,89 |

Reklama va lending uchun bepul audit mavjud: [so‘rov qoldiring](/ariza/).

## Muqobillar: Squoosh, Photoshop va Figma eksporti

TinyPNG rasmni kichraytirishning yagona yo‘li emas. Halol taqqoslash g‘olib bo‘yicha emas, mezonlar bo‘yicha.

| Mezon | TinyPNG | Squoosh (brauzer vositasi) | Photoshop yoki Figma eksporti |
|---|---|---|---|
| Ko‘p fayl birdan | bepulda sessiyada 20 tagacha | bir vaqtda bitta rasm | paket eksport mumkin |
| Sifatni qo‘lda boshqarish | avtomatik | slayder va format tanlash | sifat slayderi |
| Akkaunt kerakmi | bepul vositada yo‘q | yo‘q | muharrirning o‘zi |
| WordPress plagini | bor, rasmiy | yo‘q | yo‘q |

Sifat slayderini o‘zingiz baholamoqchi bo‘lsangiz Squoosh, allaqachon Photoshop yoki Figma’da ishlasangiz ularning eksporti, ko‘p fayl va vaqt kam bo‘lsa TinyPNG. PSD bannerda faqat narxni almashtirish kerak bo‘lsa, avval [Photopea haqidagi maqolani](/blog/photopea-biznes-uchun/) ko‘ring, siqishni keyin qiling.

## Maxfiylik va cheklovlar

Istalgan onlayn siqish vositasiga tashlangan fayllar provayder serverlariga yuklanadi. Ochiq marketing fotosuratlari uchun bu odatiy. Shartnoma, pasport, skanerlangan hujjat yoki chiqmagan mahsulot dizayni uchun avval tinypng.com’dagi maxfiylik siyosatini o‘qing yoki oflayn siqing.

Yana bilish kerak bo‘lganlar:

- JPEG siqish yo‘qotishli, PNG’da esa ranglar soni kamayadi; gradiyentli logotiplarni tekshiring.
- Aniq matnli logotip yoki ikonka uchun SVG yaxshi, uni bunday siqish shart emas.
- Ijtimoiy tarmoqlar yuklangan rasmni baribir qayta siqadi. O‘z saytingiz uchun siqing, Instagram uchun esa oqilona o‘lchamdagi originalni yuklang.
- TinyPNG o‘z vositalari orasida AI matn yoki rasm generatsiyasini ko‘rsatmagan; sahifadagi sun’iy intellektga yaqin vosita — fon o‘chirgich. Izoh yoki alt-matn uchun alohida yordamchi, masalan ChatGPT, Claude yoki Gemini kerak bo‘ladi.

## TinyPNG yonida alt-matn uchun prompt

Google alt-matnni rasmning eng muhim metama’lumot atributi deb ataydi. Siqishdan keyin uni yozing. Rasm bilan birga yordamchiga tashlash mumkin bo‘lgan prompt:

`Toshkentdagi [biznes turi] sahifasidagi [mahsulot yoki joy] fotosi uchun alt-matn yoz. Bitta gap, 110 belgidan kam, ko‘ringanini tasvirla, kalit so‘zlarni to‘ldirma, "rasm" so‘zini ishlatma.`

Natijani doim o‘qib, qo‘lda to‘g‘rilang: yordamchilar material va o‘lcham kabi detallarda adashadi.

## TinyPNG kimga kerak

- Saytni yoki katalogni o‘zi yangilaydigan va telefondan foto yuboradigan egalar.
- Reklama uchun lending yig‘adigan va nashrdan oldin tezkor o‘tish kerak bo‘lgan marketologlar.
- Katta katalog uchun API yoki WordPress plagini kerak bo‘lgan dasturchilar.

Maxfiy hujjatlar bilan ishlasangiz, video siqish kerak bo‘lsa yoki bitta rasmni so‘nggi kilobaytgacha qo‘lda sozlamoqchi bo‘lsangiz, kamroq mos.

## Xulosa

Har bir reklama ishga tushishidan oldin rasmlarni siqing: o‘lchamni kichraytiring, siqing, telefonda tekshiring. Bu qadam o‘n daqiqa oladi va bosishlar uchun to‘layotgan pulingizni himoya qiladi. Lending va reklama kabinetingizga ikkinchi ko‘z kerak bo‘lsa, Level Marketing bepul audit taklif qiladi.

## Savol-javob

### TinyPNG bepulmi?

Ha, veb-vositada bepul tarif bor: sessiyada 20 ta rasm, har biri 5 MB gacha. Pullik Web Pro va Web Ultra fayl hajmini 75 MB va 150 MB gacha oshiradi, API esa oyiga 500 ta bepul siqish beradi.

### TinyPNG WebP fayl yaratadimi?

Ha. Rasmiy saytda WebP, AVIF va JPEG XL qo‘llab-quvvatlanadigan va konvertatsiya qilinadigan formatlar sifatida ko‘rsatilgan. Bepul foydalanuvchiga sessiyada uchta konvertatsiya beriladi.

### Siqish sifatni pasaytiradimi?

Siqish yo‘qotishli, ya’ni ma’lum ma’lumot olib tashlanadi, ammo TinyPNG maqsadi ko‘rinadigan yo‘qotishsiz ekanini ta’kidlaydi. Originalni almashtirishdan oldin 100 % kattalashtirishda detalni solishtiring.

### TinyPNG’ga muqobil bormi?

Ha: brauzerdagi Squoosh yoki Photoshop va Figma’dagi eksport oynalari. Fayllar soni va qo‘lda boshqaruv darajasiga qarab tanlang.

## Shu mavzuda yana

- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
- [Sayt SEO auditi: kichik biznes uchun bosqichma-bosqich chek-list](/blog/seo-audit-chek-list/)
- [Photopea nima: PSD bannerda narxni Photoshop’siz almashtirish](/blog/photopea-biznes-uchun/)
