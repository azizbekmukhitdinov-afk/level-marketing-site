---
title: Grok qanday ishlatiladi: qadamlar, shablon va biznes misol
description: Grok qanday ishlatiladi: kirish, so‘rov yozish shabloni, fayl va ovozli rejim, rasm yaratish, tariflar so‘mda va natijani tekshirish. To‘ldirilgan misol bilan.
date: 2026-12-24
slug: grok-qanday-ishlatiladi
type: article
tags: Grok, sun’iy intellekt, promptlar, qo‘llanma, biznes
key: grok-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Grok — SpaceXSI (xAI) kompaniyasining sun’iy intellekt yordamchisi. Ishlatish uchun [grok.com](https://grok.com/) saytini yoki rasmiy ilovani oching, akkauntga kiring va vazifani holat, maqsad va javob shakli bilan yozing. Javobni tekshiring, kerak bo‘lsa shu suhbatda aniqlik kiriting.

Bu Level Marketing agentligining mustaqil qo‘llanmasi, Grok’ning o‘z sahifasi emas. Ma’lumotlar 2026-yil 24-dekabr holatiga; tugma nomlari va imkoniyatlar yangilanishlardan keyin o‘zgarishi mumkin.

## Grok qanday sun’iy intellekt va nima qila oladi

[Rasmiy tavsifga](https://docs.grok.com/grok/overview) ko‘ra, Grok vebda, iOS va Android ilovalarida ishlaydi, suhbat tarixi va obuna bitta akkaunt orqali bog‘lanadi. Asosiy imkoniyatlar:

- savol-javob, g‘oya yig‘ish, matn yozish va muammoni bosqichma-bosqich tahlil qilish;
- PDF, jadval, rasm, kod, audio va boshqa fayllarni o‘qib, qisqacha mazmun yoki ma’lumot chiqarish;
- ovozli suhbat;
- chat ichida rasm va video yaratish;
- ulagichlar (connectors) orqali pochta, disk va boshqa xizmatlardan qidirish.

Kod yozadigan Grok Build va alohida «bulutdagi xodim» bo‘lgan Grok Bot — boshqa mahsulotlar. Ushbu maqola oddiy Grok chat haqida. Narxi va biznes uchun imkoniyatlari bo‘yicha umumiy tahlil [Grok biznes uchun](/blog/grok-biznes-uchun/) maqolasida.

## Grok’dan foydalanishni boshlash: 5 qadam

1. **Rasmiy manzilni oching.** Brauzerda grok.com deb o‘zingiz yozing yoki ilovani rasmiy do‘kondan oling: [Grok yuklab olish](/blog/grok-yuklab-olish/).
2. **Kiring.** Google, Apple, X yoki pochta orqali. Qaysi usulda ochgan bo‘lsangiz, shu usulni tanlang. Batafsil: [Grok kirish](/blog/grok-kirish/).
3. **Yangi suhbat oching.** Har bir yangi mavzu uchun alohida chat yaxshi: eski gaplar javobga aralashmaydi.
4. **Vazifani yozing.** Kim so‘rayapti, nima kerak va javob qanday ko‘rinishda bo‘lishini bir xabarda bering.
5. **Javobni tekshirib, aniqlik kiriting.** «Qisqaroq», «jadval qilib ber», «3 ta boshqa variant» kabi qo‘shimchalar shu suhbatda ishlaydi.

Ekranda rejim tanlash (masalan, tez yoki chuqurroq o‘ylaydigan javob) ko‘rinsa, oddiy savollarda tez rejimni, hisob-kitob va uzun hujjat tahlilida chuqur rejimni sinang. Rejim nomlari va qaysi tarifda ochiqligi tez-tez o‘zgaradi, shuning uchun o‘z ekraningizga qarang.

## Ekrandagi asosiy vositalar

| Nima kerak | Qayerdan bosiladi | Nimaga e’tibor berish kerak |
|---|---|---|
| Fayl yuklash | xabar maydoni yonidagi **+** | maxfiy hujjat yubormang |
| Ovozli suhbat | chat qatoridagi to‘lqin belgisi | tugatgach **X** bilan yoping |
| Ovoz bilan yozdirish | xabar maydonidagi mikrofon | bu ovozli rejimdan alohida |
| Rasm yoki video | chatda oddiy so‘rov yozing | natijada Grok belgisi bo‘ladi |
| Tashqi xizmat ulash | grok.com/connectors | faqat kerakli ruxsatlarni bering |
| Limitni ko‘rish | Settings → Usage | pullik tarifda haftalik limit |

## Grok’ga so‘rov qanday yoziladi

Qisqa «reklama matni yoz» so‘rovi umumiy javob beradi. Besh bandli shablondan foydalaning — nusxa olib, qavs ichini to‘ldiring:

```
Rol: sen [kasb, masalan: kichik do‘kon marketologi] sifatida yordam ber.
Holat: biznesim — [nima sotaman], shahar — [shahar], xaridor — [kim], o‘rtacha chek — [summa] so‘m.
Vazifa: [bitta aniq ish].
Cheklov: [til, uzunlik, taqiqlangan va’dalar, faktlar faqat men berganidan].
Javob shakli: [jadval / 3 variant / qadamlar]. Bilmagan narsangni o‘ylab topma, «aniq emas» deb yoz.
```

Oxirgi jumla muhim: sun’iy intellekt bo‘shliqni ishonchli ohangda to‘ldirib yuborishi mumkin. Sababi va tekshiruv usuli [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/) maqolasida.

## To‘ldirilgan misol: mebel do‘koni uchun matn

Shartli misol — Toshkentdagi kichik oshxona mebeli ustaxonasi.

```
Rol: sen kichik mebel ustaxonasi uchun reklama matni yozuvchisan.
Holat: buyurtma asosida oshxona mebeli yasaymiz, Toshkent, xaridor — yangi uyga ko‘chayotgan oila, o‘rtacha chek 18 000 000 so‘m.
Vazifa: Instagram reklamasi uchun 3 xil birinchi jumla va har biriga 40 so‘zli matn yoz.
Cheklov: o‘zbek tilida, lotin yozuvida; «eng arzon», «100% kafolat» kabi va’dalar yo‘q; muddat va narxni o‘zing qo‘shma.
Javob shakli: jadval: burchak | birinchi jumla | matn. Har matn oxirida «Ariza qoldirish» tugmasiga chaqiriq bo‘lsin.
```

Kutiladigan javob shakli — uchta qator, masalan «o‘lchamga mos», «ko‘chishdan oldin ulgurish» va «byudjetni oldindan bilish» burchaklari. Keyin ikkinchi xabar yuboring: «Ikkinchi variantni sodda so‘zlar bilan qayta yoz, birinchi jumla 8 so‘zdan oshmasin». Uchinchisi: «Shu matnda men bermagan qanday faktlar bor? Sanab ber». Aynan uchinchi savol reklamaga noto‘g‘ri va’da kirib ketishining oldini oladi.

Oshxona mebelini sotayotganingizda narx, muddat va materialni faqat o‘zingiz tasdiqlaysiz.

## Grok’ga fayl yuklash

[Rasmiy FAQ](https://docs.grok.com/grok/faq) bo‘yicha PDF, DOCX, XLSX, CSV, PPTX, rasm, audio (MP3, WAV va boshqalar) hamda MP4 va MOV video qabul qilinadi. Ko‘pchilik fayllar 150 MB gacha, vebda bir xabarga taxminan 100 tagacha, Androidda 20 tagacha. Juda uzun fayl qismlab yoki qisqartirib o‘qilishi mumkin.

Foydali so‘rovlar:

- «Ushbu narxlar jadvalida bir xil tovar ikki xil narxda turgan qatorlarni top».
- «Shartnomaning to‘lov va bekor qilish bandlarini oddiy tilda tushuntir, bet raqamini ko‘rsat».
- «Sharhlar faylidan eng ko‘p takrorlangan 5 shikoyatni sanab, har biriga misol keltir».

Sonlarni asl fayldan qayta tekshiring. Mijozlar telefoni bor jadvalni yuklashdan oldin ism va raqamlarni o‘chiring.

## Level Marketing tajribasi: AI matnini lid narxi bilan baholang

Level Marketing — Toshkentdagi marketing agentligi: 3 yillik faoliyat, 25 dan ortiq mutaxassis, 200 dan ziyod loyiha, Meta reklama kabinetlarida 700 000 dollardan ko‘p byudjet boshqarilgan.

Biz o‘zimizning 3 000 ga yaqin reklama videomizni transkripsiya qilib, hook rate, hold rate va lid narxini solishtirganmiz. Shundan kelib chiqqan maslahatimiz: Grok bergan «chiroyli» matnni o‘qib tanlamang, reklamada sinang. Uch variantga teng byudjet bering va har birining lid narxini alohida yozib boring.

Nisha ham muhim. Reklama kabinetlarimiz bo‘yicha lid-forma orqali kelgan bitta lidning o‘rtacha narxi (2026-yil noyabrigacha):

| Nisha | O‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| Mebel va interyer | $4,39 |
| Elektronika va asbob do‘konlari | $0,39 |

Bular reklama raqamlari, sotuv emas. Mebelda lid qimmatroq, shuning uchun har bir ariza bilan tez gaplashish kerak: biz 30 daqiqa ichida javob berishga amal qilamiz. Matnni Grok yozsa ham, qo‘ng‘iroqni odam qiladi.

Ishimiz olti bosqichdan iborat: boshlang‘ich holatni aniqlash, reja, kontent, ishga tushirish, optimallashtirish va hisobot. Sun’iy intellekt asosan kontent bosqichida yordam beradi. Maqsad, taklif va byudjet esa undan oldin, birinchi ikki bosqichda egasi bilan kelishiladi. Taklifning o‘zi noaniq bo‘lsa, Grok’dan 10 ta variant so‘rash ham natija bermaydi. Shuning uchun so‘rovdan avval bir jumla yozib oling: kimga, nimani va nega aynan hozir sotyapsiz. Shu jumlani shablondagi «Holat» bandiga qo‘ying.

Amaliy tartib: dushanbada Grok bilan 3 variant tayyorlang, haftalik testga qo‘ying, juma kuni eng arzon va sifatli lid bergan burchakni saqlab qoling. Keyingi so‘rovda shu g‘olib matnni namuna sifatida bering. Reklamangizni birga ko‘rib chiqishni istasangiz, [bepul auditga yoziling](/ariza/).

## Ovozli rejim va mikrofon

Ovozli rejim — Grok bilan jonli gaplashish. Uni to‘lqin belgisi bilan boshlaysiz, **X** bilan tugatasiz. Sozlamalarda ovoz va tezlik (0,5x dan 2x gacha) tanlanadi, telefonda doimiy tinglash yoki bosib gapirish (Push to Talk) rejimini belgilash mumkin. Pullik tarifda ovoz vaqti umumiy haftalik limitdan sarflanadi, jim turgan vaqt ham hisoblanadi.

Biznes uchun qulay holat: mijoz bilan qiyin suhbatni mashq qilish. «Sen narx qimmat deb e’tiroz bildiradigan xaridor bo‘l» deb boshlang. O‘zbekcha talaffuz va tushunish sifatini o‘zingiz sinab ko‘ring: bu haqda rasmiy va’da topmadik.

## Rasm va video yaratish

Rasm yoki video uchun chatning o‘zida tasvirlab yozing yoki namuna rasm yuklang. Videoda grok.com’da 7 tagacha namuna rasm qo‘shsa bo‘ladi. Natijalarda Grok suv belgisi bor, uni olib tashlash qoidaga zid. O‘chirilgan rasm va video qaytmaydi, kerakligini darhol yuklab oling. Narx va biznes misollari: [Grok Imagine nima](/blog/grok-imagine-biznes-uchun/).

## Ulagichlar: pochta va fayllardan qidirish

Gmail va Google Calendar, Google Drive, OneDrive, Outlook, SharePoint kabi xizmatlarni [grok.com/connectors](https://grok.com/connectors) orqali ulash mumkin ([rasmiy tavsif](https://docs.grok.com/grok/connectors)). Grok savolingizga mos bo‘lsa, shu manbadan foydalanadi. Kompaniya hisobiga ulashdan oldin rahbar yoki IT mas’ulidan ruxsat oling, keraksiz ulagichni o‘chiring.

## Qaysi vazifaga qaysi usul

| Vazifa | Qanday ishlating | Kim tekshiradi |
|---|---|---|
| Post va reklama matni | shablon + 3 variant | marketolog |
| Mijoz savoliga javob loyihasi | narx va shartlarni o‘zingiz bering | sotuvchi |
| Hisobot yoki shartnomani o‘qish | fayl + bet raqamini so‘rash | rahbar yoki huquqshunos |
| Bozor haqida fikr | havolalarni so‘rang | har bir havolani ochib |
| Qonun va soliq savoli | faqat yo‘nalish olish | rasmiy manba (lex.uz) |

## Grok bepulmi va qancha turadi

Free tarif bor, lekin so‘rovlar cheklangan. [Narxlar sahifasida](https://grok.com/pricing) Plus $8, Premium $30, Super $100, Ultra $200 (oyiga, soliqsiz). Markaziy bankning 24.12.2026 kursi (1 dollar = 12 064,88 so‘m, [cbu.uz](https://cbu.uz/uz/arkhiv-kursov-valyut/)) bo‘yicha Plus taxminan 96 500 so‘m.

Shartli hisob: xodim vaqti soatiga 30 000 so‘mga tushsin. Grok haftasiga 1 soat tejasa, oyiga 4 soat — 120 000 so‘m, Plus narxidan 23 500 so‘m ko‘p. Haftasiga atigi yarim soat tejasa, 60 000 so‘m chiqadi va pul oqlanmaydi. O‘z raqamlaringizni qo‘yib ko‘ring. Tariflar tafsiloti: [Grok narxi](/blog/grok-narxi/), bepul imkoniyatlar: [Grok bepul](/blog/grok-bepul/).

## Maxfiylik: nimani yozmaslik kerak

Passport, karta raqami, parol, SMS kodi, mijozlar bazasi va e’lon qilinmagan moliyaviy ma’lumotni chatga kiritmang. Sozlamalarda ma’lumotlardan model o‘qitishda foydalanishni o‘chirish bandi bo‘lsa, holatini tekshiring (nomi va joyi o‘zgarishi mumkin). Jamoa uchun alohida ish maydonli Grok Business bor. To‘liqroq qoidalar: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## Cheklovlarni «aylanib o‘tish» haqida

Internetda Grok «senzurasini olib tashlash» usullari qidiriladi. Biz bunday usullarni bermaymiz: xizmat qoidalarini buzish akkauntni yo‘qotishga olib kelishi mumkin, biznes uchun esa bunday matn huquqiy va obro‘ xavfi tug‘diradi. Javob rad etilsa, maqsadingizni halol tushuntiring yoki vazifani o‘zgartiring.

O‘zbekistonda Grok’ning barcha imkoniyatlari ochiqligi haqida alohida rasmiy tasdiq topmadik, shuning uchun to‘lashdan oldin bepul tarifda sinab ko‘ring.

## Ko‘p uchraydigan xatolar

- **Bitta chatda hammasini so‘rash.** Mavzu almashsa, yangi suhbat oching.
- **Javobni tekshirmay joylash.** Narx, sana va iqtibosni manbadan solishtiring.
- **Havolani ochmaslik.** Ko‘rsatilgan sahifa mavjudligini va aytilgan gap unda borligini ko‘ring.
- **Yillik obunani darhol olish.** Avval bir oy bitta vazifada sinang.
- **Xizmat ishlamasa, qayta-qayta yuborish.** [Grok ishlamayapti](/blog/grok-ishlamayapti/) sahifasidagi tekshiruvlardan o‘ting.

## Savol-javob

### Grok qanday ishlaydi?

Yozgan so‘rovingiz va qo‘shgan fayllaringiz asosida til modeli javob tuzadi. Javob har doim ham to‘g‘ri bo‘lmaydi, shuning uchun muhim faktlarni tekshiring.

### Grok’da o‘zbek tilida yozsa bo‘ladimi?

O‘zbekcha yozib ko‘rishingiz mumkin, lekin sifatni rasmiy tasdiqlaydigan sahifa topmadik. Reklama matnini ona tili egasi o‘qib chiqsin.

### Grok’ni telefonda qanday ishlataman?

Rasmiy Grok ilovasini o‘rnating, akkauntga kiring va kompyuterdagi kabi so‘rov yozing; fayl uchun **+**, ovoz uchun to‘lqin belgisi.

## Xulosa

Boshlash uchun bitta haftalik vazifani tanlang, shablonni to‘ldiring va natijani odam tekshirsin. Grok qoralama tezligini oshiradi, qaror va javobgarlik sizda qoladi. Reklama va ariza oqimingizni tekshirib berishimizni istasangiz, [bepul audit](/ariza/) so‘rang.

## Shu mavzuda yana

- [Grok biznes uchun: nima qiladi, narxi va chegaralari](/blog/grok-biznes-uchun/)
- [Grok kirish: rasmiy sayt, ilova va akkauntga kirish](/blog/grok-kirish/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
