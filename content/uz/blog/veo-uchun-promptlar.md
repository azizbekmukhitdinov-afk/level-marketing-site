---
title: Veo uchun promptlar: formula va 20 ta tayyor reklama prompti
description: Veo uchun promptlar: video prompt formulasi (sahna, harakat, kamera, yorug‘lik, ovoz), kichik biznes reklamasi uchun 20 ta tayyor prompt, tipik xatolar va Gemini Omni holati.
date: 2026-12-11
slug: veo-uchun-promptlar
type: article
tags: veo uchun promptlar, ai video, video prompt, gemini omni, reklama videosi
key: veo-uchun-promptlar
rubric: video
---

Veo uchun promptlar — bu Google’ning video modeliga beriladigan tavsiflar: sahna, harakat, kamera, yorug‘lik, uslub va ovoz. Yaxshi prompt bitta jumla emas, shu 6–7 qismdan iborat qisqa ssenariy. 2026-yil dekabr holatiga Google’ning o‘z sahifasida Gemini ilovasida Veo o‘rniga Gemini Omni keladi, shuning uchun formulani saqlab, vositani tekshirib turing.

## Veo hozir qaysi holatda: Veo 3.1 va Gemini Omni

Veo 3.1 Google’ning oldingi video modeli edi: matn yoki suratdan ovozli qisqa klip. Google’ning rasmiy [Gemini video sahifasida](https://gemini.google/overview/video-generation/) aytilishicha, Gemini Omni Gemini ilovasida Veo o‘rnini egallaydi: u matn, surat (5 tagacha) va videodan video yaratadi, ovozni o‘zi chiqaradi, sahnani davom ettiradi, tayyor videoni tahrirlaydi, klip 10 soniyagacha. Obuna kerak, imkoniyatlar tarif va mintaqaga qarab farq qiladi, yosh 18+.

Dasturchilar uchun: Gemini API hujjatida Veo 3.1 Preview o‘chirilgani va `gemini-omni-1.2-flash` tavsiya etilgani yozilgan ([hujjat](https://ai.google.dev/gemini-api/docs/video)). Narx, o‘zbek tilida ishlashi va O‘zbekistondan foydalanish tafsilotlari: [Veo 3.1 endi Gemini Omni](/blog/veo-biznes-uchun/). Google’ning alohida video studiyasi haqida: [Google Flow AI](/blog/google-flow-ai-biznes-uchun/). O‘zingizning hisobingizda video tugmasi borligini va tarif shartini to‘lashdan oldin tekshiring: O‘zbekistonda ishlashi kafolatlanmagan.

## Veo prompt formulasi: 7 qism

Video prompt rasm promptidan farqli ravishda **vaqt** haqida ham gapiradi. Formula: **sahna + harakat + kamera + yorug‘lik + uslub + ovoz + davomiylik va format.** Bir klipga bitta harakat bering: ikkita voqea 8–10 soniyaga sig‘maydi.

| Qism | Nimani yozasiz | Misol |
|---|---|---|
| Sahna | Kim yoki nima, qayerda | Toshkentdagi kichik qahvaxona, stolda keramika chashka |
| Harakat | Bitta aniq harakat | barista choynakdan qahva quyadi |
| Kamera | Kadr, harakat | yaqin plan, sekin yaqinlashish |
| Yorug‘lik | Manba, vaqt | derazadan tushgan yumshoq tong nuri |
| Uslub | Janr, ranglar | real reklama, iliq ranglar |
| Ovoz | Fon, dialog | qahva quyilgan tovush, yengil musiqa |
| Format | Davomiylik, nisbat | 8 soniya, 9:16 |

Ovoz uchun dialog yozmoqchi bo‘lsangiz, uni aniq belgilang: kim, qanday ohangda, nima deydi. Ko‘p video vositalari ingliz tilidagi tavsifni aniqroq bajaradi; o‘zbekcha yoki ruscha promptni ham sinab ko‘ring, natija zaif bo‘lsa inglizchaga o‘tkazing. Umumiy qoidalar: [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/), boshqa video vositalari uchun to‘plam: [video uchun promptlar](/blog/video-uchun-promptlar/).

## Reklama uchun tayyor Veo promptlari

Qavsdagi so‘zlarni o‘zingiznikiga almashtiring. Har bir prompt oxirida inson nimani tekshirishi yozilgan.

### Mahsulot uchun promptlar

- **1. Mahsulot yaqin planda.** *«[Mahsulot] yog‘och stolda, yumshoq yon yorug‘lik, kamera mahsulot atrofida sekin aylanadi, 8 soniya, 9:16, real reklama uslubi, yozuvsiz.»* Tekshiring: mahsulot shakli va rangi asl nusxaga mosmi.
- **2. Ochilish (unboxing).** *«[Qadoq] qo‘llar bilan ochiladi, ichidan [mahsulot] chiqadi, kamera yuqoridan, oq fon, tabiiy yorug‘lik, 8 soniya, yengil qadam tovushlari.»* Tekshiring: qo‘l barmoqlari va qadoqdagi yozuvlar buzilmaganmi.
- **3. Mahsulot ishlatilmoqda.** *«[Kim] [mahsulot]dan foydalanadi: [harakat]. O‘rta plan, tabiiy yorug‘lik, uy muhiti, 8 soniya.»*
- **4. Tushuntiruvchi kadr (B-roll).** *«[Mahsulot] detali: [material, tugma, tikuv]. Makro kadr, qalin fokus siljishi, oq fon, 6 soniya.»* B-roll haqida: [B-roll nima](/blog/b-roll-nima/).
- **5. Oldin/keyin.** *«Bir kadrda: oldin [muammo holati], keyin [natija]. Kamera qimirlamaydi, o‘tish yengil tutilish bilan, 8 soniya.»* Tekshiring: haqiqatda bo‘lmagan natijani ko‘rsatib, mijozni aldamang.
- **6. Mahsulot rasmidan klip.** *«Ilova qilingan [mahsulot] suratini jonlantir: kamera sekin yaqinlashadi, orqa fonda yengil harakat, mahsulot o‘zgarmaydi, 5 soniya.»* Fotodan video haqida: [fotodan video](/blog/fotodan-video-neyroset/).

### Xizmat va mahalliy biznes uchun promptlar

- **7. Salon, klinika, o‘quv markazi kirishi.** *«[Joy] ichiga kirish: iliq yorug‘lik, kutish zonasi, administrator tabassum bilan salomlashadi, kamera orqadan kuzatadi, 8 soniya, kirish musiqasi.»* Tekshiring: haqiqiy joyingizga o‘xshamaydi, tavsif sifatida «namunaviy» deb belgilang.
- **8. Jarayon (qo‘llar ishda).** *«[Usta] [ish]ni bajaradi, qo‘llar yaqin planda, kamera yelkadan, ish joyi yorug‘, 8 soniya, ish tovushlari.»*
- **9. Mijoz tuyg‘usi.** *«[Mijoz turi] [natijadan] mamnun: tabassum, bosh irg‘ash, yarim plan, kun yorug‘ligi, 6 soniya. Gap yo‘q, faqat fon tovushi.»* Tekshiring: haqiqiy mijoz sharhi sifatida ko‘rsatmang.
- **10. Chaqiriq (CTA) kadri.** *«Oxirgi kadr: toza fon, o‘rtada bo‘sh joy, kamera tinch, 3 soniya.»* Matn va tugmani montajda qo‘shasiz, modelga yozdirmang.

### Dialog va ovoz uchun promptlar

- **11. Qisqa dialog.** *«Ikki odam kafeda. Birinchi ayol: «[1 jumla]». Ikkinchi erkak jilmayib: «[1 jumla]». Yaqin plan, tabiiy ovoz, fonda kafe shovqini, 8 soniya.»* Tekshiring: talaffuz va lablar mosligini, o‘zbek tilida natija beqaror, kerak bo‘lsa ovozni montajda qo‘ying ([AI ovoz va dublyaj](/blog/ai-ovoz-reklamada/)).
- **12. Diktor ovozi uchun sahna.** *«Dialog yo‘q. Sahna: [tavsif]. Ovoz: faqat atrof tovushlari va yumshoq musiqa.»* Matnni keyin diktor o‘qiydi.
- **13. Fon tovushlari.** *«[Joy] tovushlari: [masalan, bozor shovqini, qadam, uzoqdagi suhbat]. Musiqa yo‘q.»*
- **14. Musiqa kayfiyati.** *«Yengil, optimistik, tez sur’atli musiqa, baraban zarbi har 2 soniyada kadr o‘zgarishi bilan.»*

### Kamera va o‘tish uchun promptlar

- **15. Kamera harakati.** *«[Sahna]. Kamera: sekin dolly in (yaqinlashish), keyin yengil pan o‘ngga, 8 soniya.»*
- **16. Birinchi soniya (hook).** *«Birinchi soniyada keskin harakat: [masalan, qopqoq ochilishi, sachrash]. Keyin sekinlashadi, 6 soniya, 9:16.»* Reels hooklari haqida: [Reels uchun hooklar](/blog/reels-uchun-hooklar/).
- **17. Ikki kadr uslubi.** *«1-kadr: umumiy plan [joy], 3 soniya. 2-kadr: yaqin plan [detal], 3 soniya. Bir xil yorug‘lik va ranglar.»* Tekshiring: ikkinchi kadrda sahna o‘zgarib ketmaganmi.

### Surat va tahrir uchun promptlar

- **18. Surat bo‘yicha sahna.** *«Ilova qilingan surat — bosh qahramon. Uni [joy]ga qo‘y, [harakat] qilsin, yuz o‘zgarmasin, 8 soniya.»* Tekshiring: odam suratini faqat roziligi bilan yuklang.
- **19. Sahnani davom ettirish.** *«Oldingi kadrdan davom et: [keyingi harakat]. Yorug‘lik, kiyim va joy o‘zgarmasin, 8 soniya.»*
- **20. Tayyor videoni tahrirlash.** *«Ilova qilingan videodagi [element]ni [yangisi]ga almashtir, qolgan hamma narsa o‘zgarmasin.»* Tekshiring: boshqa kadrlar buzilmaganini ko‘rib chiqing.

## Level Marketing tajribasi: video reklamada nima ishlaydi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet boshqarilgan. Reels’ni 48 soatda tayyorlaymiz, arizaga 30 daqiqa ichida javob beramiz.

Video bo‘yicha bizning asosiy amaliy fikrimiz o‘lchovga tayanadi: o‘z reklama videolarimizdan taxminan 3 000 tasini matnga aylantirib, hook rate, hold rate va ariza narxini solishtirganmiz, birinchi soniya va uzunlik qoidalarimiz shundan chiqqan. Bundan chiqadigan maslahat: Veo’dan chiqqan klipga «tayyor reklama» emas, **xomashyo** deb qarang: hook, taklif va chaqiriqni inson yozadi, model esa kadr beradi. Klipni reklamaga qo‘yishdan oldin kichik byudjetda sinab ko‘rish va qarorni raqamga qarab qabul qilish — oddiy qoida.

Ikkinchi amaliy xulosa: AI klip ssenariyni almashtirmaydi. Ish bizda 6 qadamda boradi: brif va A nuqta, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqta. AI klipni shu tartibga qo‘ysangiz, Veo’ga prompt «kontent» qadamiga to‘g‘ri keladi, lekin undan oldin mijozga kim va nima uchun sotilayotganini bilishingiz kerak. Aks holda chiroyli, ammo hech kimni harakatga chorlamaydigan klip chiqadi. Shu sabab maslahatimiz: avval birinchi soniya va taklifni belgilang, kadr g‘oyasini keyin tanlang.

Uchinchisi: hisobot. Oylik hisobotni mijozning ofisida shaxsan taqdim etamiz. Shu amaliyotdan maslahat: klipni «chiroyli» ekaniga qarab emas, «o‘lchangan» natijaga qarab baholang — ko‘rish, ushlab turish va ariza narxi.

Reklama bo‘yicha o‘rtacha ariza narxi (Meta lid-forma reklamasi, reklama kabinetlarimiz bo‘yicha):

| Soha | O‘rtacha ariza narxi |
|---|---|
| Elektronika va asbob-uskuna do‘konlari | $0,39 |
| Ta’lim | $1,59 |
| Mebel va interyer | $4,39 |

Bu reklama raqamlari, sotuv emas. Organik videoga misol: [iTOPS keysi: 3 oyda 6 million organik ko‘rish](/blog/keys-itops/). Videoni qayerdan boshlashni bilmasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Veo promptidagi tipik xatolar

| Xato | Nima bo‘ladi | Yechim |
|---|---|---|
| Kadrda yozuv va logotip | Harflar buziladi | Matnni montajda qo‘shing |
| Qo‘l va barmoqlar | Soni yoki shakli noto‘g‘ri | Qo‘lni yaqin planda kamroq ko‘rsating |
| Bitta klipda 2–3 voqea | Sahna chalkashadi | Har klipga bitta harakat |
| Haqiqiy mahsulot | Model shaklni o‘zgartiradi | Suratdan jonlantirish, natijani asl bilan solishtirish |
| O‘zbekcha nutq | Talaffuz beqaror | Ovozni alohida yozing |
| Haqiqiy odam | Yuz o‘zgaradi | Faqat roziligi bilan, o‘xshatish bilan aldamang |

Google’ning aytishicha, Gemini ilovasida yaratilgan videolarga SynthID ko‘rinmas belgisi qo‘shiladi. Ya’ni video sun’iy ekani aniqlanishi mumkin, shuning uchun reklamada ham buni yashirishga urinmang.

## Vazifa, vosita va inson nimani tekshiradi

| Vazifa | Vosita turi | Inson nimani tekshiradi |
|---|---|---|
| Mahsulot kadri | Video model | Shakl, rang, yozuv |
| Atmosfera, B-roll | Video model | Haqiqiy joyga mos kelishi |
| Dialog | Video model + ovoz vositasi | Talaffuz, ma’no |
| Taklif va chaqiriq | Inson + matn yordamchisi | Narx, muddat, havola |
| Yakuniy montaj | Video muharrir | Uzunlik, subtitr, xavfsiz zona |

## Amaliy misol: bitta klip qancha turadi

Shartli misol, haqiqiy narx emas: tarif oyiga 240 000 so‘m, 30 ta yaroqli klip kerak. Har 3 urinishdan 1 tasi yaroqli bo‘lsa, taxminan 90 urinish qilasiz.

- Bitta yaroqli klip: 240 000 ÷ 30 = **8 000 so‘m**.
- Faqat 15 tasi yaroqli bo‘lsa: 16 000 so‘m, ya’ni ikki baravar qimmat.
- Qoida: tarif narxini **urinishga** emas, **yaroqli klipga** bo‘ling.

Joriy tarif narxi va oylik limitni Google’ning rasmiy sahifasidan tekshiring. Ko‘pincha Veo mahsulot kadrini arzonlashtiradi, lekin hook, taklif va narx montajda insondan chiqadi. Boshqa video vositasini solishtirish uchun: [Kling uchun promptlar](/blog/kling-uchun-promptlar/).

## Savol-javob

### Veo 3 va Veo 3.1 uchun promptlar farq qiladimi?

Formula bir xil: sahna, harakat, kamera, yorug‘lik, uslub, ovoz. Farq vosita imkoniyatlarida: davomiylik, surat soni, ovoz sifati. Gemini ilovasida Veo o‘rniga hozir Gemini Omni ishlaydi, shuning uchun joriy imkoniyatlarni rasmiy sahifadan ko‘ring.

### Veo O‘zbekistonda ishlaydimi?

Gemini sahifasida imkoniyatlar mintaqaga qarab farq qilishi yozilgan. Ishlashini faqat o‘z hisobingizda video tugmasi bor-yo‘qligini ko‘rib bilasiz: oldindan va’da bera olmaymiz.

### Promptni o‘zbek tilida yozish mumkinmi?

Sinab ko‘ring, lekin rasmiy manbalarda o‘zbek tili sifati haqida ma’lumot yo‘q. Natija zaif chiqsa, prompt tavsifini inglizcha, dialog va diktor matnini esa alohida o‘zbekcha ishlang.

### Reklama uchun nechta urinish kerak?

Bir yaroqli klipga o‘rtacha bir necha urinish ketadi. Uni oldindan hisoblab bo‘lmaydi, shuning uchun 3–5 urinishni rejalashtiring va yuqoridagi formuladan foydalaning.

## Xulosa

Veo uchun yaxshi prompt — 7 qismli qisqa ssenariy: sahna, bitta harakat, kamera, yorug‘lik, uslub, ovoz va format. Model kadr beradi, hook, narx va chaqiriqni inson yozadi, natijani esa mahsulot asliga solishtirib tekshiradi. Vosita tez o‘zgaradi, shuning uchun Google’ning rasmiy sahifasini oldindan ko‘rib chiqing. Video reklamangiz nega ariza keltirmayotganini aniqlashni xohlasangiz, Level Marketing’ning bepul auditiga ariza qoldiring.

## Shu mavzuda yana

- [Veo 3.1 endi Gemini Omni: biznes uchun narx va imkoniyat](/blog/veo-biznes-uchun/)
- [Video uchun promptlar: Veo, Kling va Gemini uchun 20 shablon](/blog/video-uchun-promptlar/)
- [Sun’iy intellekt orqali video yasash: 6 qadamli yo‘riqnoma](/blog/suniy-intellekt-orqali-video-yasash/)
