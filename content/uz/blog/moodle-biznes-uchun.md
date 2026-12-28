---
title: Moodle nima: o‘quv markazi uchun narx, o‘rnatish, TZ namunasi
description: Moodle — bepul ochiq kodli LMS. O‘quv markazi uchun so‘mdagi yillik hisob, server talablari, o‘rnatish bosqichlari va tayyor texnik topshiriq namunasi.
date: 2026-12-12
slug: moodle-biznes-uchun
type: article
updated: 2026-12-23
cohort: quality
tags: Moodle, LMS, onlayn kurs, o‘quv markazi, masofaviy ta’lim
key: moodle-biznes-uchun
rubric: biznes
---

Moodle — bu ochiq kodli o‘quv platforma (LMS): dasturning o‘zi bepul, lekin server, o‘rnatish va yuritish pullik. O‘quv markazida u kurs, test, topshiriq va baholarni bir joyga yig‘adi. Pastdagi shartli hisobda 120 o‘quvchili markazga birinchi yil taxminan 23,6 million so‘m chiqadi.

Shuning uchun asosiy savol “Moodle bepulmi?” emas, balki “uni kim yuritadi va bu menga qancha turadi?”. Quyida javob: hisob, talablar, o‘rnatish tartibi va ijrochiga beriladigan topshiriq namunasi.

## Moodle nima va kim yaratgan

Moodle — Modular Object-Oriented Dynamic Learning Environment so‘zlarining qisqartmasi. Uni avstraliyalik Martin Dougiamas yaratgan, birinchi versiyalar 2000-yillar boshida chiqqan. Dastur GNU GPL litsenziyasi bilan tarqatiladi, ya’ni kodni yuklab olib, o‘z serveringizga qo‘yish uchun litsenziya haqi to‘lanmaydi. Rasmiy sayt: [moodle.org](https://moodle.org).

Moodle "tayyor sayt" emas, konstruktor ham emas. Bu sizning serveringizda ishlaydigan tizim: talabalar ro‘yxati, guruhlar, kurs bo‘limlari, test banki, sertifikat va hisobotlar. Shuning uchun ham u universitetlarda keng tarqalgan: ma’lumot o‘zingizda, qoidalarni o‘zingiz belgilaysiz.

## Moodle login: nega hamma "moodle uwed", "moodle tma" deb qidiradi

Moodle login — bu bitta umumiy sayt emas. Har bir tashkilotning o‘z Moodle manzili bor, shuning uchun talaba o‘z universitetining sahifasiga kiradi. Qidiruv takliflarida "moodle uwed", "moodle uwed uz", "moodle tma uz", "moodle bmu" kabi so‘zlar chiqishi shuni ko‘rsatadi: O‘zbekistonda Moodle ko‘pincha universitet nomi bilan birga qidiriladi. Bu bizning qidiruv takliflaridan olingan kuzatuv, rasmiy statistika emas.

Biznes uchun xulosa shunday: o‘quvchingiz sizning Moodle manzilingizni eslab qolishi kerak. Qisqa domen (masalan, `kurs.sizningmarka.uz`), login sahifasida yo‘riqnoma va Telegram’dagi yordam havolasi — bu kirish bilan bog‘liq murojaatlarning katta qismini yopadi.

Talaba sifatida universitet tizimiga kirmoqchi bo‘lsangiz, rasmiy manzillar va parolni tiklash tartibi [Moodle kirish](/blog/moodle-kirish/) maqolasida.

## Moodle bepulmi: narx qayerdan paydo bo‘ladi

Moodle’ning o‘zi bepul, lekin ishga tushirish xarajati bor. Xarajat uch qismdan iborat: server (hosting), birinchi sozlash, va keyingi yuritish (yangilash, zaxira nusxa, o‘quvchilarga yordam).

| Yo‘l | Boshlang‘ich xarajat | Oylik xarajat | Kim yuritadi |
|---|---|---|---|
| O‘z serveri (self-hosted) | sozlash uchun ish soatlari | hosting + administrator | siz yoki yollangan mutaxassis |
| MoodleCloud (rasmiy bulut) | kam | tarif bo‘yicha, foydalanuvchi soniga bog‘liq | Moodle jamoasi |
| Moodle hamkori (sertifikatli provayder) | kelishuv bo‘yicha | kelishuv bo‘yicha | provayder |
| Tayyor SaaS (GetCourse, Skillspace) | deyarli yo‘q | tarif | platforma |

MoodleCloud tariflari foydalanuvchi soniga qarab o‘zgaradi, joriy narxni faqat [moodle.com](https://moodle.com) rasmiy sahifasidan oling: uchinchi tomon saytlaridagi raqamlar bir-biridan farq qiladi va tez eskiradi.

### Hisob-kitob: 120 o‘quvchili markaz, bir yil (shartli misol)

Quyidagi raqamlar shartli misol, o‘z hisobingizni haqiqiy takliflar bilan tekshiring.

So‘mga Markaziy bankning 2026-yil 23-dekabrdagi [kursi](https://cbu.uz/uz/arkhiv-kursov-valyut/) bo‘yicha o‘tkazildi: 1 dollar = 12 058 so‘m.

| Xarajat | Hisob | Dollarda | So‘mda (taxminan) |
|---|---|---|---|
| Hosting | 30 $ × 12 oy | 360 | 4,34 mln |
| Birinchi sozlash va dizayn | 40 soat × 10 $ | 400 | 4,82 mln |
| Yuritish | 10 soat × 10 $ × 12 oy | 1 200 | 14,47 mln |
| **Birinchi yil jami** | | **1 960** | **23,63 mln** |

Oyiga bu taxminan 1,97 million so‘m. Tayyor platforma oyiga 100 dollar va sozlash 100 dollar bo‘lsa (shartli), yil 1 300 dollar, ya’ni taxminan 15,68 million so‘m chiqadi. Farq 7,96 million so‘mga yaqin, Moodle foydasiga emas.

Eng katta qator server emas, yuritayotgan odamning vaqti. O‘quvchi soni ham natijani o‘zgartiradi. Xarajat o‘zgarmaydi deb olsak (shartli):

| O‘quvchi soni | Bir o‘quvchiga yiliga | Bir o‘quvchiga oyiga |
|---|---|---|
| 30 | ≈ 788 ming so‘m | ≈ 66 ming so‘m |
| 120 | ≈ 197 ming so‘m | ≈ 16 ming so‘m |
| 500 | ≈ 47 ming so‘m | ≈ 4 ming so‘m |

Amalda katta oqim uchun kuchliroq server va ko‘proq yordam vaqti kerak bo‘ladi, shuning uchun oxirgi qator haqiqatda qimmatroq chiqadi.

Moodle qachon foydali? Platforma sizniki bo‘lishi, maxsus plaginlar va ma’lumot ustidan nazorat kerak bo‘lsa, yoki o‘quvchilar ko‘p va texnik odamingiz bor bo‘lsa.

## Moodle o‘rnatish: server talablari va 8 qadam

Rasmiy [Moodle 5.3 relizi](https://moodledev.io/general/releases/5.3) sahifasidagi minimal talablar:

| Komponent | Kamida |
|---|---|
| PHP | 8.3.0, faqat 64-bit; 8.4 ham mos |
| PHP sozlamalari | sodium kengaytmasi, max_input_vars 5000 yoki undan katta |
| Ma’lumotlar bazasi | PostgreSQL 17, MySQL 8.4, MariaDB 11.4 yoki SQL Server 2019 |
| Eski saytni yangilash | 4.4 yoki undan yangi versiyadan |

Arzon umumiy hosting bu talablarga javob bermasligi mumkin, shuning uchun to‘lashdan oldin PHP va baza versiyasini so‘rang. Tartib odatda shunday:

1. Domen oling va kurs uchun poddomen ajrating.
2. Talabga mos server tanlang.
3. LTS versiyani [rasmiy yuklab olish sahifasidan](https://download.moodle.org/releases/latest/) oling.
4. Baza va ma’lumotlar papkasini yarating, papka veb-ildizdan tashqarida bo‘lsin.
5. O‘rnatuvchini ishga tushiring va HTTPS yoqing.
6. Rejalashtirilgan vazifalarni (cron) va pochta yuborishni sozlang: ularsiz bildirishnomalar ishlamaydi.
7. O‘zbek va rus til paketlarini o‘rnating.
8. Zaxira nusxani yoqing va uni bir marta qayta tiklab sinang.

Aniq ekranlar versiyaga qarab farq qilishi mumkin. “Moodle yuklab olish” deganda ikki xil narsa nazarda tutiladi: server dasturi (yuqoridagi havola) va telefon uchun [Moodle ilovasi](https://download.moodle.org/mobile/).

## Ijrochiga tayyor texnik topshiriq (nusxa oling)

Quyidagi matnni to‘ldirib, 2–3 ta ijrochiga yuboring. Takliflarni bir xil shart bo‘yicha solishtirasiz.

- **Markaz:** nomi, yo‘nalishi, filiallar soni.
- **Foydalanuvchilar:** jami ___ o‘quvchi, bir vaqtda ___ kishi.
- **Kurslar:** birinchi bosqichda ___ ta, har birida video, topshiriq, test.
- **Tillar:** o‘zbek, rus.
- **To‘lov:** platforma ichida kerak / alohida qabul qilinadi.
- **Video:** qayerda saqlanadi (serverda yoki video xizmatida).
- **Egalik:** domen, server, administrator akkaunti markaz nomida.
- **Zaxira:** qanchada bir, qayerga, tiklash sinovi kim tomonidan.
- **Yordam:** javob berish muddati, oyiga ___ soat.
- **Topshirish:** yo‘riqnoma va bitta o‘qituvchi uchun 2 soatlik o‘rgatish.

Namuna to‘ldirilgan qator: “120 o‘quvchi, bir vaqtda 40 kishi, 4 kurs, to‘lov alohida, video alohida xizmatda, javob muddati bir ish kuni” (shartli).

## Moodle’da o‘zbek tili, mobil ilova va sun’iy intellekt

**O‘zbek tili.** Rasmiy til paketlari sahifasida o‘zbek tili (uz) bor va 2026-yil dekabr holatiga u taxminan 99 % tarjima qilingan ([download.moodle.org/langpack](https://download.moodle.org/langpack/4.5/)). Ruscha va inglizcha interfeys ham bor, foydalanuvchi tilni profilida o‘zi tanlaydi.

**Versiyalar.** Rasmiy [relizlar jadvaliga](https://moodledev.io/general/releases) ko‘ra, 2026-yil dekabrda eng so‘nggi uzoq muddat qo‘llab-quvvatlanadigan (LTS) versiya — Moodle 5.3, u 2026-yil 5-oktabrda chiqqan. Yangi o‘rnatishda LTS tanlash tinchroq: xavfsizlik yangilanishlari uzoq beriladi.

**Mobil ilova.** Moodle’ning rasmiy mobil ilovasi bor (Moodle App), uni sayt administratori yoqadi va sozlaydi. Kursingiz telefonda qulay ochilishini o‘zingiz sinab ko‘ring.

**AI.** Moodle 4.5 versiyasidan boshlab tizimda AI quyi tizimi bor: administrator sozlamalarda sun’iy intellekt provayderini ulaydi (rasmiy hujjatlarga ko‘ra boshlang‘ich provayderlar OpenAI va Azure AI), shundan keyin matn yaratish va kurs mazmunini qisqartirish kabi amallar yoqiladi ([AI subsystem — MoodleDocs](https://docs.moodle.org/405/en/AI_subsystem)). Ular odatda sozlamalardan yoqilgandagina ishlaydi va tashqi xizmat uchun alohida to‘lov, API kaliti kerak. O‘quvchi ma’lumotini tashqi xizmatga yuborishdan oldin shaxsiy ma’lumot siyosatingizni tekshiring. Aniq imkoniyatlar versiyaga bog‘liq, shuning uchun o‘z versiyangizning hujjatini o‘qing.

O‘zbekistondan ishlashi haqida: Moodle’ni o‘z serveringizga qo‘ysangiz, ish platformaning ruxsatiga emas, serveringizga bog‘liq. AI provayderlarining mintaqada ishlashini esa alohida tekshirish kerak.

## O‘quvchi ma’lumoti va qonun

[“Shaxsga doir ma’lumotlar to‘g‘risida”gi qonun](https://lex.uz/docs/4396419) o‘quvchi ma’lumotini yig‘adigan markazga ham tegishli. 2026-yil 26-martdagi o‘zgartirishdan keyin 27¹-moddaga ko‘ra O‘zbekistonda majburiy saqlanadigan ro‘yxatga biometrik, genetik va telekom xizmati foydalanuvchilari ma’lumotlari kiradi; boshqa ma’lumot chet elda muayyan shartlar bajarilsa saqlanishi mumkin. Server joyini tanlashdan oldin o‘z holatingizni yurist bilan tekshiring. Ortiqcha ma’lumot (masalan, pasport nusxasi) so‘ramang va voyaga yetmaganlar uchun ota-ona roziligini o‘ylab qo‘ying.

## Moodle’da 3 ta biznes stsenariy

### 1. O‘quv markazi: onlayn kurs va testlar

Dars videolari, uy vazifasi va yakuniy test bir kursda bo‘ladi. Moodle’ning "Test" faoliyati savollar bankidan tasodifiy savol tanlaydi: har bir o‘quvchiga biroz boshqa variant tushadi. Natija jadvalga tushadi, o‘qituvchi har haftada kim ortda qolganini ko‘radi. Onlayn kurs g‘oyasini oldin tekshirmoqchi bo‘lsangiz, [onlayn kurs yaratish uchun sun’iy intellekt: 6 bosqich](/blog/onlayn-kurs-yaratish-uchun-suniy-intellekt/) maqolasidagi rejadan boshlang.

### 2. Kompaniya ichida: yangi xodimlar akademiyasi

Birinchi hafta modullari: kompaniya qoidalari, mahsulot bilimi, sotuv skripti. Har modul oxirida test, o‘tish bali 80 %. Menejer hisobotda kim qaysi bosqichda turganini ko‘radi. Qoidani o‘zgartirsangiz, bitta joyda yangilaysiz va hammaga o‘sha variant ko‘rinadi.

### 3. Oflayn dars + onlayn uy vazifasi (aralash format)

Dars markazda o‘tadi, topshiriq va materiallar Moodle’da. O‘quvchi javob yuklaydi, o‘qituvchi izoh yozadi. O‘qituvchilar uchun tayyor test va dars rejalari kerak bo‘lsa, [o‘qituvchi uchun neyroset: dars rejasi, test va 7 ta prompt](/blog/oqituvchi-uchun-neyroset/) maqolasiga qarang.

## Level Marketing tajribasi: o‘quv loyihalarida onlayn platforma emas, birinchi qadam hal qiladi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 200 dan ortiq loyiha yuritganmiz va Meta reklama kabinetlarida 700 000 dollardan ko‘p byudjetni boshqarganmiz. Portfelimizda ta’lim sohasidan 25 dan ortiq loyiha bor: maktablar, o‘quv markazlari, kurslar va trenerlar.

Reklama kabinetlarimiz bo‘yicha o‘rtacha: ta’limda lid-forma orqali bitta lid taxminan 1,59 dollar turadi (taxminan 146 000 dollar sarf, 92 000 ga yaqin lid). Toshkent bo‘yicha o‘rtacha 1,27 dollar, viloyatlarda 2,13 dollar; til maktablarida odatda 2–4 dollar. Bular reklama raqamlari, sotuv emas.

| Ta’lim yo‘nalishi | Reklama kabinetlarimizda o‘rtacha lid narxi |
|---|---|
| Ta’lim, umumiy | 1,59 $ |
| Toshkent | 1,27 $ |
| Viloyatlar | 2,13 $ |
| Til maktablari | 2–4 $ |

Bundan amaliy qoida kelib chiqadi: platforma tanlashdan oldin birinchi bepul qadamni tayyorlang. Sinov darsi yoki ochiq master-klass lidni bir necha barobar arzonlashtiradi, shuning uchun uni Moodle’da ham "ochiq kurs"ga aylantirsangiz bo‘ladi: bitta kirish darsi, ro‘yxatdan o‘tish formasi va undan keyin pullik kursga havola. Platformaning o‘zi lidni olib kelmaydi, uni reklama va taklif olib keladi.

Ikkinchi qoida — ariza tezligi. O‘zimizda lidga 30 daqiqa ichida javob berishni me’yor qilganmiz. Markazda ham sinov darsiga yozilgan odam shu muddatda qo‘ng‘iroq yoki xabar olsin, platformaga login esa dars kunigacha yuborilsin. Aks holda reklamaga ketgan pul platforma eshigida yo‘qoladi.

Har hafta to‘rtta raqamni bitta jadvalda ko‘ring: ariza, sinov darsiga kelgan, Moodle’ga birinchi marta kirgan, to‘lagan. Qaysi bosqichda eng ko‘p odam yo‘qolsa, avval shuni tuzating. Platformani almashtirish odatda bu jadvaldan keyin o‘ylanadigan ish.

Telegram auditoriyasi bilan boshlangan onlayn kurslar bo‘yicha ochiq keysimiz: [Onlayn kurslar keysi: Telegram'da noldan 35 000 va 25 000 obunachi](/blog/keys-onlayn-kurs-telegram-auditoriya/).

Platformangiz tayyor bo‘lsa, kursga o‘quvchi olib keladigan tizimni birga ko‘rib chiqamiz: [bepul audit uchun ariza qoldiring](/ariza/).

## Moodle yoki GetCourse, Skillspace: qaysi biri kimga

| Mezon | Moodle | GetCourse / Skillspace |
|---|---|---|
| Dasturga to‘lov | yo‘q (o‘z serveri) | oylik tarif |
| Ishga tushirish tezligi | haftalar | kunlar |
| To‘lov va sotuv voronkasi | alohida plaginlar va sozlash | tayyor imkoniyatlar |
| Test va baholash | kuchli, chuqur sozlanadi | soddaroq |
| Texnik xodim kerakmi | ha | odatda yo‘q |
| Ma’lumot qayerda | sizning serveringizda | platforma serverida |

Qoida: kursni sotish va to‘lov kerak bo‘lsa — tayyor SaaS, masalan [GetCourse](/blog/getcourse-biznes-uchun/) yoki [Skillspace](/blog/skillspace-biznes-uchun/). O‘rgatish jarayoni, testlar, ichki akademiya va ma’lumot nazorati muhim bo‘lsa — Moodle. Agar sizga oddiygina uy vazifasi va ball kerak bo‘lsa, [Google Classroom](/blog/google-classroom-biznes-uchun/) yengilroq variant.

## Ko‘p uchraydigan xatolar va Moodle cheklovlari

- **Administratorsiz ishga tushirish.** Yangilanmagan sayt xavfsizlik teshigiga aylanadi.
- **Videoni serverga yuklash.** Disk va internet tez to‘ladi; video xizmatidan havola qo‘shish odatda yengilroq.
- **Zaxirani sinamaslik.** Tiklanmagan nusxa nusxa emas.
- **Kurslarni fayl omboriga aylantirish.** PDF to‘plami dars emas: har modulda qisqa test yoki topshiriq bo‘lsin.
- **Ko‘p plagin o‘rnatish.** Har biri yangilashni murakkablashtiradi.

Cheklovlar ham bor: tayyor sotuv voronkasi yo‘q, ko‘rinishni moslash vaqt oladi, o‘qituvchi interfeysga o‘rganishi kerak.

## Moodle’ni boshlashdan oldin 6 savol

1. Nechta o‘quvchi bir vaqtda kiradi (10, 100 yoki 1 000)?
2. Kim serverni yangilaydi va zaxira nusxa oladi?
3. To‘lovni qayerda qabul qilasiz: Moodle ichidami yoki alohida?
4. O‘quvchi ma’lumoti qayerda saqlanadi va kim ko‘ra oladi?
5. Kursdan keyin o‘quvchini nima qiladi: sertifikatmi, keyingi kursmi?
6. Birinchi 10 o‘quvchini qayerdan olasiz?

Oxirgi savolga javob bo‘lmasa, qolgan beshtasi mazmunsiz.

## Savol-javob

### Moodle bepulmi?

Dastur bepul va ochiq kodli, lekin server, sozlash va yuritish pullik. MoodleCloud’da esa tarif bo‘yicha to‘laysiz, joriy narxlarni moodle.com saytida tekshiring.

### Moodle login qayerdan qilinadi?

Har tashkilotning o‘z Moodle manzili bor, login shu manzilda amalga oshiriladi. Parolni unutsangiz, kirish sahifasidagi tiklash havolasidan yoki administratordan foydalaning.

### Moodle o‘zbek tilida ishlaydimi?

Ha, rasmiy til paketlarida o‘zbek tili bor, 2026-yil dekabr holatiga u taxminan 99 % tarjima qilingan. Foydalanuvchi tilni profilida tanlaydi.

### Kichik o‘quv markazi uchun Moodle kerakmi?

Odatda yo‘q. 100 o‘quvchigacha va texnik xodimsiz markaz uchun tayyor SaaS yoki Google Classroom osonroq. Moodle sizga maxsus sozlash, ichki akademiya yoki o‘z ma’lumotingiz ustidan nazorat kerak bo‘lganda mantiqli.

## Xulosa

Moodle kuchli, ammo "bepul" so‘zi uni arzon qilmaydi: pul serverga, sozlashga va odamga ketadi. Avval o‘quvchini qayerdan olishingizni hal qiling, keyin platforma tanlang. Level Marketing’ning bepul auditida reklama, birinchi qadam taklifi va o‘quvchi yo‘lini birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [GetCourse nima: tariflar, to‘lov, AI va kurs lansmani hisobi](/blog/getcourse-biznes-uchun/)
- [Skillspace nima: tariflar, kirish va birinchi mini-kurs rejasi](/blog/skillspace-biznes-uchun/)
- [Onlayn kurs yaratish uchun sun’iy intellekt: 6 bosqich](/blog/onlayn-kurs-yaratish-uchun-suniy-intellekt/)
