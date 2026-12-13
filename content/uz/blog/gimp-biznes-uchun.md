---
title: GIMP nima: bepul muharrir, banner 1080×1350, fonni olib tashlash
description: GIMP nima va Photoshop’dan farqi, 3.2 versiyasi (2026-yil dekabr), banner 1080×1350, fonni olib tashlash va rasmlar o‘lchamini o‘zgartirish bo‘yicha qadamlar.
date: 2026-12-13
slug: gimp-biznes-uchun
type: article
tags: GIMP, rasm muharriri, banner, fonni olib tashlash, bepul dastur
key: gimp-biznes-uchun
rubric: brend
---

GIMP — bu bepul, ochiq kodli rasm muharriri: unda foto retush qilinadi, banner yig‘iladi, fon olib tashlanadi va rasm o‘lchami o‘zgartiriladi. Rasmiy sayt gimp.org, litsenziya — GNU GPL, shuning uchun uni tijorat maqsadida ham to‘lovsiz ishlatish mumkin. Kichik biznes uchun u Photoshop’ga bepul muqobil, lekin o‘rganish uchun vaqt kerak.

## GIMP nima va kim ishlab chiqaradi

GIMP so‘zi GNU Image Manipulation Program degan ma’noni bildiradi. Rasmiy sayt uni foto retush, rasm kompozitsiyasi va rasm yaratish uchun bepul tarqatiladigan dastur deb ataydi. Uni bitta kompaniya emas, hamjamiyat ishlab chiqaradi, shuning uchun obuna yoki litsenziya to‘lovi yo‘q.

Bu biznes uchun uch narsani anglatadi. Birinchidan, dastur butun jamoada kompyuter soniga qarab pul talab qilmaydi. Ikkinchidan, funksiyalar to‘plami pullik dasturlardan farq qiladi: kerakli vositalarni oldindan tekshiring. Uchinchidan, o‘quv materiallarini o‘zingiz topishingiz kerak: rasmiy qo‘llanma bor, lekin “bir tugma bilan” kabi tayyor yechimlar kam.

Brend uchun muharrir faqat vosita: asosiy ishni logotip, ranglar va shrift tanlovi bajaradi. Bu haqda [brend nima](/blog/brend-nima/) maqolasida yozganmiz.

## GIMP yuklab olish: qaysi versiya hozirgi

Rasmiy yuklab olish sahifasida (gimp.org/downloads) barqaror versiya sifatida GIMP 3.2.8 ko‘rsatilgan, chiqarilgan sana 2026-yil 2-noyabr. Shu holatga ko‘ra, “2026-yil dekabr” uchun joriy versiya 3.2 turkumi.

Tizim talablari sahifada shunday: Windows uchun o‘rnatgich Windows 10 (1903) yoki yangisini talab qiladi, Microsoft Store versiyasi esa Windows 11 yoki Windows Server 2022 dan boshlanadi; macOS uchun Intel va Apple Silicon versiyalari bor, macOS 11 yoki yangisi kerak; Linux uchun AppImage, Flathub va Snap bor.

Muhim ogohlantirish: sahifaga ko‘ra GIMP Apple App Store’da yo‘q, u yerdagi ro‘yxatlar uchinchi tomondan. Dasturni faqat gimp.org orqali yuklang, “crack”li yoki noma’lum saytlardagi o‘rnatgichlar zararli bo‘lishi mumkin.

## GIMP online: brauzerda ishlaydimi

GIMP o‘zi kompyuterga o‘rnatiladigan dastur, rasmiy sahifada brauzer ichida ishlaydigan variant ko‘rsatilmagan. “GIMP online” deb qidirganlar ko‘pincha brauzerda ishlaydigan boshqa muharrirni topadi. Brauzerda PSD faylni ochmoqchi bo‘lsangiz, [Photopea nima](/blog/photopea-biznes-uchun/) maqolasidagi usulni ko‘ring, u yerda bannerdagi narxni Photoshop’siz almashtirish yozilgan.

## GIMP va Photoshop: neytral taqqoslash

Tanlovni “yaxshi–yomon” bilan emas, mezon bilan qiling. Photoshop haqida narx va PSD talablari [Photoshop nima](/blog/adobe-photoshop-biznes-uchun/) maqolasida yozilgan.

| Mezon | GIMP | Adobe Photoshop |
|---|---|---|
| Narx | bepul | obuna (narxni Adobe saytida ko‘ring) |
| Litsenziya | ochiq kodli, GPL | yopiq kod |
| Qatlamlar va niqoblar | bor | bor |
| Qayta tahrirlanadigan filtrlar | GIMP 3.0 dan boshlab asosiy filtrlar faol qoladi | bor |
| CMYK | 3.0 JPEG, TIFF, PSD’da CMYK’ni import/eksport qiladi; to‘liq CMYK rejimi hali yo‘q | bor |
| Tayyor shablon va AI | rasmiy sahifalarda yo‘q | Adobe saytida ko‘ring |

CMYK qatori bosmaxona uchun muhim: GIMP 3.0 relizi to‘liq CMYK rejimlari “keyingi bosqich uchun poydevor” ekanini yozadi. Bosmaga maket tayyorlayotgan bo‘lsangiz, bosmaxonadan qaysi format va rang profili kerakligini oldindan so‘rang.

## GIMP’da sun’iy intellekt bormi

Rasmiy gimp.org “About” sahifasi va 3.0 reliz xabarlarida o‘rnatilgan generativ sun’iy intellekt funksiyasi tasvirlanmagan. Shuning uchun GIMP’da “matndan rasm” yoki bir tugmali AI-fon olib tashlash bor deb va’da bermaymiz.

AI yonida yordam beradi. ChatGPT, Claude yoki Gemini bannerdagi matn variantlarini, sarlavhalarni va rasm tavsifini yozib beradi, siz esa ularni GIMP’da joylashtirasiz. Fon olib tashlashning AI usullari [rasm fonini olib tashlash neyroset](/blog/fonni-olib-tashlash-neyroset/) maqolasida. Maxfiylik qoidasi: mijoz hujjati yoki pasport rasmini begona AI xizmatiga yuklamang.

## Vazifa 1: 1080×1350 reklama banneri

1080×1350 piksel — 4:5 vertikal format, Instagram lentasi uchun ko‘p ishlatiladi. Qadamlar:

1. File → New: kenglik 1080, balandlik 1350 piksel.
2. Fon rangini brend rangiga to‘ldiring.
3. File → Open as Layers bilan mahsulot rasmini qo‘shing, kerak bo‘lsa Scale tool bilan o‘lchamini moslang.
4. Text tool bilan sarlavha yozing: bitta fikr, 6–8 so‘z. Matn va fon kontrasti yetarli bo‘lsin, telefonda tekshiring ([dizayn kontrasti](/blog/dizayn-kontrasti-oqilishi/)).
5. Yuqori va pastdan 100–150 piksel bo‘sh joy qoldiring: platforma interfeysi matnni yopib qo‘yishi mumkin.
6. File → Export As: JPEG yoki PNG. Nomini aniq yozing: “banner_aksiya_1080x1350_v1”.

Kreativni brend bilan bog‘lash uchun ranglar va shriftlarni oldindan belgilang ([brend ranglari](/blog/brend-ranglari/) maqolasi).

## Vazifa 2: fonni olib tashlash

Kataloq uchun mahsulotni oq yoki shaffof fonda ko‘rsatish kerak bo‘ladi. GIMP’da:

1. Rasmni oching, Layer → Transparency → Add Alpha Channel.
2. Fon bir xil bo‘lsa, Fuzzy Select tool bilan fonni bosing; murakkab chegarada Foreground Select tool bilan mahsulotni belgilang.
3. Select → Shrink (1 piksel) va Feather (1–2 piksel): shunda chekka toza chiqadi.
4. Fon tanlangan bo‘lsa Delete, mahsulot tanlangan bo‘lsa avval Select → Invert bosing.
5. File → Export As: shaffoflik kerak bo‘lsa PNG.

Soyali yoki mayda detalli (mo‘yna, soch) rasmlarda qo‘lda ishlash uzoq davom etadi; bunday rasmlar uchun maxsus xizmat yoki retusher tejamliroq bo‘lishi mumkin.

## Vazifa 3: rasmlar o‘lchamini birdaniga o‘zgartirish

Shartli misol: 40 ta mahsulot fotosi 4000×3000 pikselda, ularni kataloq uchun 1080×1350 qilish kerak. Qo‘lda bu Image → Scale Image va Export As, har bir fayl uchun taxminan 1 daqiqa: jami ≈ 40 daqiqa.

Uzoq muddatli variantlar:

- 5–10 rasm bo‘lsa qo‘lda qiling, nomlarni tartibli yozing;
- yuzlab rasm bo‘lsa, GIMP uchun ommabop uchinchi tomon plaginlar yoki Script-Fu/Python skriptlari bor; plagin sizning GIMP versiyangizni qo‘llab-quvvatlashini tekshiring;
- GIMP 3.0 reliz xabarlari plagin va skript API yangilanganini yozadi, shuning uchun eski GIMP 2 uchun yozilgan plaginlar ishlamasligi mumkin.

Asl fayllarni alohida papkada saqlang: o‘lchami o‘zgargan nusxani asl fayl ustiga yozmang.

## Level Marketing tajribasi: banner — reklamaning bir qismi

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, 25 dan ortiq mutaxassis, 30 dan ortiq brend ishonchi va $600 000 dan ziyod reklama byudjeti bilan. Banner o‘zi sotmaydi: uni taklif, aniq maqsad va tezkor javob quvvatlaydi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha ko‘rsatkich (lid-forma reklamasi, 2026-yil noyabrgacha): elektronika va asbob-uskuna do‘konlarida lid o‘rtacha $0,39 turadi (taxminan $12 000 sarf, ≈ 30 000 lid). Bo‘lib to‘lash taklifi bo‘lganda lid narxi $0,16–0,47 oralig‘iga tushadi. Bu raqamlar reklama natijasi, sotuv emas. Xulosa: bannerga qulay dizayn emas, aniq taklif qo‘ying, masalan to‘lov sharti yoki bepul birinchi qadam.

3 000 ga yaqin o‘z reklama videomizni yozib olib, hook rate, hold rate va lid narxini solishtirganmiz; video hook va davomiyligi bo‘yicha qoidalarimiz shundan chiqqan. Bannerda ham bir xil fikr: avval diqqatni tortadigan bitta so‘z yoki raqam, so‘ng taklif.

Ish tartibimiz 6 qadam: brif va A nuqta, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqta. Oylik hisobotni mijoz ofisida shaxsan taqdim etamiz. Reels’ni 48 soatda tayyorlaymiz, lidga 30 daqiqa ichida javob beramiz.

Sizga amaliy maslahat: bannerning uch varianti uchun uchta fayl tayyorlang, nomlarini versiya bilan yozing va bir vaqtda sinab ko‘ring. Reklama hisobingizni bepul auditdan o‘tkazish uchun [/ariza/](/ariza/) sahifasida ariza qoldiring.

## Jamoa uchun fayllar tartibi

Dastur bepul bo‘lsa ham tartibsizlik pul yeydi. Har bir loyiha uchun uchta papka oching: “asl”, “ishchi (XCF)” va “tayyor”. XCF — GIMP’ning o‘z formati bo‘lib, qatlamlarni saqlaydi; tayyor JPEG yoki PNG’dan matnni keyin o‘zgartirib bo‘lmaydi. Fayl nomiga mijoz, maqsad, o‘lcham va versiya yozing: “mebel_aksiya_1080x1350_v2.xcf”. Shu qoida bilan yangi xodim ham bannerdagi narxni bir daqiqada almashtira oladi.

Shriftlarga ham e’tibor bering: o‘zbek lotin harflari (o‘, g‘) va kirill belgilari har bir shriftda bo‘lmaydi, shuning uchun [brend shriftlari](/blog/brend-shriftlari/) maqolasidagi tekshiruvni qilib oling, aks holda bannerda “kvadratchalar” chiqib qolishi mumkin.

## Birinchi hafta rejasi

Kunlik 30–40 daqiqa yetadi. Birinchi kun: interfeys, qatlamlar va fayl ochish. Ikkinchi: Text va Scale tool. Uchinchi: tanlash vositalari va niqob. To‘rtinchi: fonni olib tashlash. Beshinchi: banner shabloni (XCF) tayyorlash. Yakunda sizda ikkita ish shabloni bo‘ladi: bitta banner va bitta mahsulot fotosi uchun fon. Shartli hisob: hafta oxirigacha jami 3 soat atrofida vaqt ketadi, shundan keyin har bir banner 10–15 daqiqa oladi.

## Qachon GIMP, qachon Canva yoki dizayner

| Vaziyat | Tanlov |
|---|---|
| Foto retush, fon, mayda tuzatish, byudjet nol | GIMP |
| Haftada bir nechta post, jamoa shablon bilan ishlaydi | [Canva](/blog/canva-biznes-uchun/) |
| PSD maket, ish oqimi Photoshop’da | Photoshop yoki Photopea |
| Logotip va firma uslubi | dizayner |

GIMP kuchli, lekin interfeysi murakkab. Agar jamoada dizayner yo‘q va siz oyiga 10–20 post qilsangiz, shablonli xizmat vaqtni tejaydi. Kuchli retush kerak bo‘lsa, GIMP’ni o‘rganishga arziydi.

## Savol-javob

### GIMP bepulmi?
Ha, GIMP GNU GPL ostida tarqatiladigan erkin dastur, rasmiy saytdan to‘lovsiz yuklanadi.

### GIMP’ni O‘zbekistonda yuklab olsa bo‘ladimi?
Rasmiy sahifa Windows, macOS va Linux uchun o‘rnatgichlarni beradi. Yuklashdan oldin faqat gimp.org’dan oling; mintaqa cheklovi sahifada ko‘rsatilmagan.

### GIMP PSD faylni ochadimi?
Ha, odatda ochadi, lekin murakkab qatlam effektlari to‘liq saqlanmasligi mumkin. Muhim maketda avval nusxani sinab ko‘ring.

### GIMP o‘zbek tilida bormi?
Rasmiy sahifada o‘zbek interfeysi ko‘rsatilmagan. Tillar ro‘yxatini o‘rnatilgan dastur sozlamalarida tekshiring.

## Xulosa

GIMP biznes uchun tanlov, agar sizga retush, fon va banner uchun to‘lovsiz dastur kerak bo‘lsa va o‘rganishga vaqt ajrata olsangiz. Birinchi navbatda 1080×1350 banner va fon olib tashlash shablonini yarating, keyin jamoaga qadamlar ro‘yxatini bering. Reklama bannerlaringiz qancha lid keltirayotganini bilish uchun Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Photoshop nima: narxi, bepul variantlar va dizayner topshirig‘i](/blog/adobe-photoshop-biznes-uchun/)
- [Photopea nima: PSD bannerda narxni Photoshop’siz almashtirish](/blog/photopea-biznes-uchun/)
- [Canva biznes uchun: Brand Kit, shablonlar va jamoa tartibi](/blog/canva-biznes-uchun/)
