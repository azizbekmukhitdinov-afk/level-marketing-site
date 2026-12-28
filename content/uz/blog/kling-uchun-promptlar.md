---
title: Kling uchun promptlar: formula va 20 ta tayyor prompt
description: Kling uchun promptlar: 6 qismli formula, kamera harakatlari lug‘ati, negative prompt, mahsulot, taom, ko‘chmas mulk va kiyim uchun 20 ta tayyor prompt hamda tipik xatolar.
date: 2026-12-11
slug: kling-uchun-promptlar
type: article
tags: Kling promptlar, Kling AI, AI video, image to video, reklama videosi
key: kling-uchun-promptlar
rubric: video
---

Kling uchun prompt — bu videoni matn yoki rasm asosida yasaydigan Kling AI’ga beriladigan tavsif. Ishlaydigan prompt oltita qismdan tuziladi: obyekt, harakat, kamera, yorug‘lik, uslub va davomiylik/format. Quyida shu formula, kamera so‘zlari lug‘ati, negative prompt va 20 ta nusxalanadigan prompt bor.

## Kling uchun prompt formulasi: 6 qism

Kling’ga “chiroyli video yasa” deb yozsangiz, u har safar boshqa narsa chizadi. Aniq so‘rov esa bir xil natijaga yaqinlashtiradi. Formula:

**[obyekt] + [harakat] + [kamera] + [yorug‘lik] + [uslub] + [davomiylik va format]**

| Qism | Savol | Yaxshi misol | Yomon misol |
|---|---|---|---|
| Obyekt | Kadrda nima turibdi | qora charm sumka, oq stolda | chiroyli narsa |
| Harakat | U nima qiladi | sumka sekin 45° ga buriladi | harakatlanadi |
| Kamera | Kamera qanday yuradi | sekin yaqinlashish (slow dolly-in) | zo‘r kamera |
| Yorug‘lik | Nur qayerdan | derazadan yumshoq kunduzgi nur | yorqin |
| Uslub | Qanday ko‘rinish | reklama suratiga o‘xshash, toza fon | kinoday |
| Davomiylik, format | Necha soniya, qaysi tomon | 5 soniya, 9:16 | uzun |

Bitta promptga bitta asosiy harakat yozing. “Sumka buriladi, qo‘l uni oladi, odam kuladi” — uchta voqea; Kling ularni aralashtirib yuboradi. Model versiyalari va imkoniyatlar tez o‘zgaradi, shuning uchun ishni boshlashdan oldin [Kling’ning tarif sahifasini](https://kling.ai/app/membership/membership-plan) ochib qarang. Narxlar va kreditlar haqida batafsil [Kling AI: narxlar, kreditlar va biznes uchun video](/blog/kling-ai-biznes-uchun/) maqolasida.

## Kling kamera harakatlari: so‘zlar lug‘ati

Promptda kamera so‘zi bo‘lmasa, Kling uni o‘zi tanlaydi. Ko‘p ishlatiladigan iboralar (inglizcha ham yozilgan, chunki ularni Kling’ga shunday berish aniqroq chiqadi):

| Iboralar | Nima qiladi | Qachon kerak |
|---|---|---|
| slow dolly-in / yaqinlashish | kamera mahsulotga yaqinlashadi | mahsulot reklamasi |
| orbit / aylanib o‘tish | mahsulot atrofida yarim aylana | sumka, soat, taqinchoq |
| pan left/right | kamera yonga buriladi | xona, ko‘cha |
| tilt up | pastdan tepaga | bino, ko‘p qavatli uy |
| tracking shot | odam bilan birga yuradi | kiyim, yurish |
| top-down | tepadan ko‘rinish | taom, stol |
| static shot | kamera qo‘zg‘almaydi | bug‘, nur, suyuqlik |

## Negative prompt: nimani qo‘shmaslikni ayting

Negative prompt — videoda bo‘lmasligi kerak narsalar ro‘yxati. Kling’ning rasmiy API hujjatida (Motion Control 3.0 bo‘limi) matnli prompt’da ijobiy va salbiy tavsif bo‘lishi mumkinligi va uzunligi 2500 belgidan oshmasligi yozilgan ([hujjat](https://kling.ai/document-api/api/video/motion-control)). Ilovada alohida “negative” maydoni bormi, yo‘qmi, versiyaga qarab farq qilishi mumkin, shuning uchun interfeysga qarab tekshiring. Amalda ishlatiladigan ro‘yxat:

> matn, logotip, suv belgisi, qo‘shimcha barmoqlar, deformatsiya, miltillash, tez harakat, g‘alati yuz

Mahsulot videosida “matn va logotip” ni salbiy ro‘yxatga qo‘shing: Kling harflarni ko‘pincha xato chizadi. Logotip va yozuvni keyin montajda qo‘ying.

## Kling uchun tayyor promptlar: 20 ta shablon

Hammasi o‘zbek tilida, [o‘zgaruvchilar] bilan. Natija yomon chiqsa, aynan shu promptni inglizchaga o‘girib sinang: tajribada inglizcha prompt aniqroq bo‘ladi, o‘zbekcha qo‘llab-quvvatlash haqida rasmiy ma’lumot topmadik. Rasmdan video (image-to-video) rejimida avval o‘z suratingizni yuklang, promptda esa faqat harakatni yozing.

### A. Mahsulot reklamasi (1–6)

| № | Prompt | Tekshiruv |
|---|---|---|
| 1 | Rasmdagi [mahsulot] oq stolda turibdi. Kamera sekin yaqinlashadi, yumshoq kunduzgi nur, toza fon, 5 soniya, 9:16. | Mahsulot shakli va rangi suratdagidek qoldimi |
| 2 | [mahsulot] atrofida kamera yarim doira bo‘ylab aylanadi, yorug‘lik metall sirtda yaltiraydi, studiya uslubi, 5 soniya. | Shakl aylanish paytida buzilmaganmi |
| 3 | Qo‘l [mahsulot] ni stoldan oladi va kameraga ko‘rsatadi. Statik kamera, issiq uy yorug‘ligi, 5 soniya. | Qo‘l va barmoqlar tabiiymi |
| 4 | [mahsulot] qadoqdan sekin chiqadi, atrofida engil chang zarralari, qorong‘i fon, tepadan yumshoq nur, 5 soniya. | Qadoqdagi yozuv buzilmaganmi |
| 5 | Kadr yuqorisidan 3 ta [mahsulot] navbat bilan tushadi va stolga yumshoq qo‘nadi, kamera qo‘zg‘almaydi, 5 soniya. | Mahsulot soni 3 taligi |
| 6 | Mahsulot yonida [rang] fon asta o‘zgaradi, mahsulot joyida turadi, minimal uslub, 5 soniya, 1:1. | Mahsulotga fon rangi yuqmaganmi |

### B. Taom va ichimlik (7–11)

| № | Prompt | Tekshiruv |
|---|---|---|
| 7 | Kamera tepadan: stoldagi [taom] ustidan bug‘ ko‘tariladi, qo‘l choyni quyadi, issiq oshxona yorug‘ligi, 5 soniya. | Taom haqiqiy menyudagiga o‘xshashmi |
| 8 | Yaqin plan: [ichimlik] stakanga sekin quyiladi, tomchilar yaltiraydi, sekin harakat, 5 soniya, 9:16. | Suyuqlik fizikasi tabiiyligi |
| 9 | Pishirilgan [taom] ni pichoq ikkiga kesadi, ichidan bug‘ chiqadi, makro kadr, 4 soniya. | Ichki qismi haqiqiy tarkibga mosligi |
| 10 | Stolda [taom], mehmon qo‘li vilkani oladi, orqada xira kafe, issiq nur, kamera sekin yaqinlashadi, 5 soniya. | Vilka va qo‘l shakli |
| 11 | Tandirdan [non yoki somsa] olinadi, tutun va bug‘, sekin yaqinlashish, qizg‘ish nur, 5 soniya. | Mahsulot sizning pishirgan ko‘rinishingizga yaqinmi |

### C. Ko‘chmas mulk va interyer (12–15)

| № | Prompt | Tekshiruv |
|---|---|---|
| 12 | Rasmdagi mehmonxona xonasida kamera sekin oldinga yuradi, parda ozgina tebranadi, kunduzgi nur, 6 soniya. | Xona tuzilishi va oyna soni o‘zgarmaganmi |
| 13 | Tashqaridan ko‘p qavatli bino: kamera pastdan tepaga ko‘tariladi (tilt up), tiniq osmon, tong nuri, 5 soniya. | Qavat va oynalar soni haqiqiy loyihaga mosligi |
| 14 | Oshxona rasmidan: kamera chapdan o‘ngga sekin siljiydi, stol ustidagi choy bug‘lanadi, yorug‘ interyer, 5 soniya. | Mebel o‘rni va o‘lchami |
| 15 | Hovli rasmidan: shamolda daraxt barglari tebranadi, kamera qo‘zg‘almaydi, kech kuz nuri, 5 soniya. | Hududni bo‘rttirmaganmi |

### D. Kiyim va moda (16–18)

| № | Prompt | Tekshiruv |
|---|---|---|
| 16 | Rasmdagi [kiyim] kiygan model sekin yuradi, kamera orqasidan ergashadi (tracking), shahar ko‘chasi, yumshoq nur, 5 soniya, 9:16. | Matoning rangi va andozasi |
| 17 | Kiyim ilgichda turibdi, shamoldan mato ozgina tebranadi, yaqin plan, to‘q fon, 4 soniya. | Mato to‘qimasi haqiqiyga mosligi |
| 18 | Model burilib, kamera tomon qaraydi va jilmayadi, medium plan, studiya nuri, 5 soniya. | Yuz va qo‘llar; modelni haqiqiy odamga o‘xshatmang |

### E. Harakat nazorati va ketma-ketlik (19–20)

| № | Prompt | Tekshiruv |
|---|---|---|
| 19 | Motion control: rasmdagi [obyekt] namuna videodagi harakatni takrorlaydi. Fon va kiyim o‘zgarmaydi, 5 soniya. | Namuna video huquqi sizdami |
| 20 | 1-kadr: [mahsulot] yaqin plan; 2-kadr: [mahsulot] qo‘lda. Har kadr 3 soniya, bir xil nur va rang. | Kadrlar bir mahsulotga o‘xshashmi |

Motion control — Kling’ning rasmiy hujjatiga ko‘ra, matn bilan birga rasm va namuna video qabul qiladigan rejim. Qo‘l, yuz va raqs kabi harakatlarni takrorlashda ishlatiladi; namuna videoning mualliflik huquqiga e’tibor bering.

## Level Marketing tajribasi: AI klip — material, reklama emas

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25 dan ortiq mutaxassis (targetolog, SMM, video, analitik), 30 dan ortiq brend, 200 dan ortiq loyiha va Meta kabinetlarida $700 000 dan ortiq reklama byudjeti. Kling kabi generatorlar ishlab chiqarishni tezlashtiradi, lekin reklamani klipning o‘zi emas, uning birinchi soniyasi va taklifi sotadi. Buni biz o‘lchov bilan bilamiz: o‘zimizning taxminan 3 000 ta reklama videomizni matnga o‘girib, hook rate, hold rate va lid narxini solishtirdik. Shu tahlil hook va video uzunligi qoidalarimizning asosi.

Kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lead-form reklamalari, 2026-yil noyabrgacha) video ko‘p ishlatiladigan nishalarda quyidagicha:

| Nisha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asboblar do‘konlari | $0,39 |
| Ko‘chmas mulk va qurilish | $2,02 |
| Mebel va interyer | $4,39 |

Bular reklama raqamlari, sotuv emas. Xulosa: eng qimmat nishalarda (interyer) klip sifati emas, taklif va forma muhim, shuning uchun 20 ta promptdan klip yasab bo‘lgach, uni haqiqiy taklif bilan to‘ldiring. Uch narsani tekshiring: birinchi soniyada nima ko‘rinadi, foyda aytilganmi va tugma qayerga olib boradi. Shulardan biri bo‘lmasa, klip chiroyli xomaki holida qoladi, uni ishga tushirishdan oldin yakunlang.

Biz Reels’ni 48 soatda tayyorlaymiz, lidga 30 daqiqa ichida javob beramiz, CRM’imizdagi AI yordamchi esa qo‘ng‘iroqsiz lidlarni eslatadi. Elektronika sohasidagi natijani [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/) maqolasida ko‘ring, ko‘chmas mulk uchun esa [Global Avenue keysi: 6 oyda 100 ta kvartira sotuvi](/blog/keys-global-avenue/) bor. Videolaringizni birga tahlil qilish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Hisob-kitob: 20 ta kadr uchun taxminiy sarf

Shartli misol (raqamlar rasmiy emas, ilovadagi narxga qarab tekshiring): do‘kon 20 ta kadr tayyorlamoqchi. 5 soniyalik klip 60 kredit turadi, har uchinchi urinish yaroqli chiqadi deb faraz qilamiz.

- Urinishlar: 20 × 3 = 60.
- Kreditlar: 60 × 60 = 3 600.
- Natija: 20 ta yaroqli kadr, ya’ni 100 soniya xom material.

Montajda 100 soniyadan 30 soniyalik reklama chiqadi. Asosiy xulosa: sarfni belgilaydigan narsa — urinishlar soni, shuning uchun prompt qanchalik aniq bo‘lsa, kredit shunchalik kam ketadi. Oylik tarif kreditlari haqida [Kling AI narxlari](/blog/kling-ai-biznes-uchun/) maqolasida yozilgan.

## Kling’ning tipik xatolari va ularni tuzatish

| Xato | Nega bo‘ladi | Nima qilish |
|---|---|---|
| Matn va logotip buziladi | model harflarni rasm sifatida chizadi | matnni montajda qo‘ying, negative’ga “matn” yozing |
| Mahsulot shakli o‘zgaradi | obyekt harakat paytida “oqib ketadi” | image-to-video, sekin va oddiy harakat |
| Qo‘l va barmoqlar noto‘g‘ri | murakkab qo‘l harakati | qo‘lsiz kadr yoki 1 ta oddiy harakat |
| Miltillash | yorug‘lik va uslub ko‘p tavsif | 1 ta yorug‘lik manbayi yozing |
| Fizika buziladi (suyuqlik, mato) | model fizikani taxmin qiladi | qisqa klip, sekin harakat |
| Ko‘chmas mulkda “yo‘q xona” | model xonani to‘ldirib chizadi | faqat haqiqiy surat bilan ishlang |

Muhim qoida: kvartira, ofis yoki o‘lchamlar haqiqatni ko‘rsatishi kerak. AI yasagan “namuna interyer”ni sotuvdagi xona sifatida ko‘rsatmang; sarlavhada “vizualizatsiya” deb yozing. Kadrdagi tovush va ovoz haqida — [AI ovoz va dublyaj reklamada](/blog/ai-ovoz-reklamada/); video bilan ishlashning umumiy ketma-ketligi — [sun’iy intellekt orqali video yasash](/blog/suniy-intellekt-orqali-video-yasash/). Mahsulot videosining xatolari [mahsulot videosi: 7 xato](/blog/mahsulot-videosi/) maqolasida.

## Kling O‘zbekistondan ishlaydimi

Kling’ning rasmiy sahifalarida O‘zbekiston haqida alohida ma’lumot topmadik: xizmat ochilishi va to‘lov kartasi o‘tishini o‘zingiz tekshiring, ishlaydi deb va’da bermaymiz. Maxfiylik: mijozlar surati, hujjat va shaxsiy ma’lumotlarni yuklamang ([AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/)). Google’ning video modeli haqida: [Veo 3.1 endi Gemini Omni: narx va imkoniyatlar](/blog/veo-biznes-uchun/).

## Savol-javob

### Kling uchun prompt qanday yoziladi?

Obyekt, harakat, kamera, yorug‘lik, uslub va davomiylikni bir gapda yozing, bitta promptga bitta asosiy harakat bering. Kamera so‘zlari lug‘atidan (dolly-in, orbit, tilt up) foydalaning.

### Kling uchun tayyor promptlarni qayerdan olsam bo‘ladi?

Yuqoridagi 20 ta shablon mahsulot, taom, ko‘chmas mulk va kiyim uchun. [Mahsulot] kabi qavslarni o‘zingiznikiga almashtiring va dastlab 5 soniyalik klipda sinab ko‘ring.

### Kling’da matn va logotip nega buziladi?

Model harflarni rasm sifatida chizadi, shuning uchun ular noto‘g‘ri chiqadi. Matn va logotipni montajda qo‘shing, promptda esa uni negative ro‘yxatga yozing.

### Motion control nima?

Kling’ning rasmiy hujjatida motion control rasm, namuna video va matn prompt’ni birga qabul qiladigan rejim sifatida tasvirlangan. Uni qo‘llashda namuna video huquqiga e’tibor bering.

## Xulosa

Kling uchun yaxshi prompt — aniq obyekt, bitta harakat, kamera so‘zi va yorug‘lik. Avval 1, 7 va 12-promptdan boshlang, har birini 5 soniyada sinang va natijani haqiqiy mahsulotingiz bilan solishtiring. Klip tayyor bo‘lgach, uni taklif va ariza havolasi bilan birlashtirish uchun Level Marketing’dan bepul audit so‘rang.

## Shu mavzuda yana

- [Kling AI: narxlar, kreditlar va biznes uchun video](/blog/kling-ai-biznes-uchun/)
- [Video uchun promptlar: Veo, Kling va Gemini uchun 20 shablon](/blog/video-uchun-promptlar/)
- [Fotodan video: neyroset bilan mahsulot suratini jonlantirish](/blog/fotodan-video-neyroset/)
