---
title: 1C nima: O‘zbekiston dasturlari, bulut va CRM bilan aloqa
description: 1C nima, O‘zbekiston uchun qaysi konfiguratsiyalar bor, quti va bulut farqi, ombor va ish haqi, CRM bilan almashinuv. Reklama hisobi bilan solishtirish namunasi.
date: 2026-12-12
slug: 1c-biznes-uchun
type: article
tags: 1C, buxgalteriya, ombor hisobi, ERP, CRM
key: 1c-biznes-uchun
rubric: biznes
---

1C (1C:Enterprise) — bu buxgalteriya, ombor, savdo va ish haqi hisobini yuritish uchun mo‘ljallangan dasturlar platformasi; ustiga turli tayyor dasturlar (konfiguratsiyalar) o‘rnatiladi. O‘zbekiston uchun alohida versiyalari bor, ya’ni mahalliy qonunlarga moslashtirilgan. 1C — hisob tizimi, reklama va mijozlar bilan ishlash uchun CRM emas.

## 1C nima va nima emas

1C kompaniyasining O‘zbekistondagi rasmiy saytiga (1c.uz) ko‘ra, uning tayyor yechimlari «hisob yuritish, birlamchi hujjatlar va hisobotlarni milliy qonunchilik talablariga muvofiq shakllantirish» uchun mo‘ljallangan. Ya’ni 1C — ichki hisob: pul, tovar, soliq, xodimlar.

1C nima qilmaydi: u Instagram’dan kelgan lidni ushlamaydi, menejerning qo‘ng‘iroqlarini nazorat qilmaydi, reklama kampaniyasini boshqarmaydi. Buning uchun CRM kerak ([CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/)). Ikkalasi bir-birini to‘ldiradi: CRM sotuvgacha, 1C — sotuvdan keyingi hisob. Katta tizimlar haqida — [ERP nima: CRM va 1C’dan farqi, modullar, talablar shabloni](/blog/erp-nima/).

## O‘zbekiston uchun 1C konfiguratsiyalari

1c.uz «Tipik mahsulotlar» sahifasida O‘zbekiston uchun quyidagi tayyor yechimlar sanalgan:

| Konfiguratsiya | Nima uchun |
|---|---|
| 1C:Accounting 8 for Uzbekistan | buxgalteriya va soliq hisobi, hisobotlar |
| 1C:Accounting 8 CORP IFRS for Uzbekistan | yirik kompaniyalar, xalqaro standart (MSFO) |
| 1C:Trade Management 8 for Uzbekistan | savdo, ombor, narxlar, xaridlar |
| 1C:Company Management 8 for Uzbekistan | boshqaruv va moliyaviy hisob birga |
| 1C:Payroll and HR 8 PROF / CORP for Uzbekistan | ish haqi, kadrlar |
| 1C:Retail 8 for Uzbekistan | chakana savdo, kassa |

Alohida katta yechim ham bor — 1C:ERP Enterprise Management; saytda uni ishlab chiqarish va yirik biznes uchun deb tavsiflaydi. Nomlarni o‘zingiz 1c.uz/v8/generic_products/ sahifasida tekshiring: ro‘yxat yangilanib turadi. Bizning tavsiya: «umumiy 1C» sotib olmang, konfiguratsiyani vazifaga qarab tanlang — masalan, kichik do‘kon uchun Retail, ulgurji uchun Trade Management.

## Quti va bulut: litsenziya qanday ishlaydi

Rasmiy litsenziya savollari sahifasiga ko‘ra, asosiy yetkazib berish platforma, konfiguratsiya va bitta ish joyiga litsenziyani o‘z ichiga oladi. Qo‘shimcha ish joylari uchun «klient litsenziyalari», server uchun alohida litsenziya bor. Fayl rejimida ishlash bir necha foydalanuvchi uchun yetadi; ko‘p foydalanuvchi bo‘lsa, klient-server varianti kerak.

Bulut variant: 1c.uz «bulutda 1C:Enterprise sotib olish» havolasini beradi (clobus.uz hamkor platformasi). Rossiya xizmati 1C:Fresh (1cfresh.com) ham mavjud, lekin O‘zbekiston konfiguratsiyalari u yerda mavjudligini rasmiy saytdan tasdiqlay olmadik — sotuvchidan yozma so‘rang. Bulutda server va zaxira nusxa sotuvchi zimmasida, quti variantda — sizda.

Narxlar: 1c.ru saytida 2027-yil uchun narxlar e’lon qilinganligi haqida yangilik bor, lekin O‘zbekiston narxlari 1c.uz/prices/ va franchayzi hamkorlarda. Rasmiy narxni o‘qiy olmaganimiz sababli bu yerda raqam keltirmaymiz: kamida 2–3 hamkordan yozma taklif oling.

## 1C’da sun’iy intellekt: nima tasdiqlangan

1c.uz yangiliklarida O‘zbekiston uchun «Compatible!» sertifikatini olgan ikkita uchinchi tomon qo‘shimchasi ko‘rinadi: «SDQ: AI accountant» (2026-yil 5-noyabr) va «BuhGPT: AI accountant assistant» (21-oktabr), ikkalasi 1C:Accounting for Uzbekistan kengaytmasi. Ya’ni AI 1C ichida emas, qo‘shimcha mahsulot sifatida keladi. 1C:Napartnik kabi rasmiy yordamchining O‘zbekiston konfiguratsiyalarida ishlashini ham rasmiy sahifalardan tasdiqlay olmadik, shuning uchun va’da qilmaymiz.

Tashqi AI (ChatGPT, Claude, Gemini) bilan quyidagicha ishlash mumkin: hisobotni tushunish, hujjat matnini yozish, ma’lumot almashish qoidasini tavsiflash. Shartnoma raqamlari, STIR va mijoz ro‘yxatini AI’ga yubormang.

## 1C bilan 3 ta amaliy ish

### 1. Buxgalteriya va soliq hisobotlari

Birlamchi hujjatlar, kassa, bank, QQS va boshqa soliqlar bo‘yicha hisob. Elektron hisob-fakturalar uchun operator bilan integratsiya haqida [Elektron hisob-faktura: kim, qachon va qanday rasmiylashtiradi](/blog/elektron-hisob-faktura/) maqolasini ko‘ring. Qoida: buxgalter 1C’da, rahbar esa oyiga bir marta daromad va xarajat bo‘yicha qisqa hisobotni ko‘rsin.

### 2. Ombor hisobi

Kirim, chiqim, qoldiq, partiya. Ombor to‘g‘ri yuritilmasa, reklama «sotib yuboradi», lekin tovar yo‘q. Reklama kampaniyasidan oldin eng ko‘p sotiladigan tovarlarning qoldig‘ini 1C’dan oling va qoldiq 2 haftalik savdodan kam bo‘lsa, shu tovarni reklamadan olib tashlang. Oddiy ombor dasturi yetarli bo‘lsa — [MoySklad nima: O‘zbekistonda narxlar, kassa va ombor hisobi](/blog/moysklad-biznes-uchun/).

### 3. Ish haqi va kadrlar

Ish haqi hisobi, soliqlar, ta’tillar, xodimlar kartochkasi. Sotuvchilar uchun KPI bonusini marketing ko‘rsatkichlariga bog‘lasangiz, bonus hisob-kitobi uchun CRM hisobotini 1C’ga oyiga bir marta o‘tkazish yetarli ([KPI nima](/blog/kpi-nima/) maqolasida formulalar bor).

## Marketing ma’lumotlari 1C bilan qanday bog‘lanadi

CRM va 1C o‘rtasidagi almashinuv — marketing uchun eng muhim joy. Reklama menejeri 1C’ga kirmaydi, lekin undagi bir nechta raqam reklamaning haqiqiy natijasini aniqlaydi: to‘langan summa, qaytarilgan tovar va takroriy xaridlar.

Tavsiya qilingan almashinuv ikki tomonlama, lekin juda tor bo‘lishi kerak:

| Yo‘nalish | Nimani uzatish |
|---|---|
| CRM → 1C | yutilgan bitim: mijoz, tovar, summa, sana |
| 1C → CRM | to‘lov tasdig‘i, yetkazib berilgan sana, qoldiq |

Shartli misol: oyda reklamaga 5 000 000 so‘m, CRMda 12 ta «yutilgan» bitim. 1C’dagi to‘lovlar bo‘yicha ulardan faqat 9 tasi to‘langan. Demak real narx: 5 000 000 / 9 ≈ 555 000 so‘m, 12 ta bo‘yicha hisoblagandagi 416 000 so‘m emas. Farq 33 %. Reklama hisobotini shu «1C to‘lovi» bilan yopmasangiz, har bir kanalning narxi chiroyli, lekin noto‘g‘ri ko‘rinadi.

## 1C, bulutli ombor dasturlari va ERP: solishtirish

| Mezon | 1C | Bulutli ombor/kassa dasturi | ERP (katta tizim) |
|---|---|---|---|
| Asosiy vazifa | hisob va soliq | savdo, ombor, kassa | hamma jarayon |
| Sozlash | hamkor (franchayzi) | o‘zingiz yoki oddiy | uzoq loyiha |
| Mahalliy hisobot | O‘zbekiston konfiguratsiyalari bor | dasturga bog‘liq | modulga bog‘liq |
| Moslashuvchanlik | yuqori, dasturchi kerak | past | juda yuqori |
| Kimga | buxgalteriya, ulgurji, ishlab chiqarish | kichik do‘kon | o‘rta va yirik biznes |

## Level Marketing tajribasi: hisob tizimi reklamaning halol ko‘zgusi

Biz Toshkent marketing agentligimiz: 3 yil, 25 dan ortiq mutaxassis, 50 dan ortiq loyiha va Meta kabinetlarida $600 000 dan ortiq reklama byudjeti. Raqamlar — reklama kabinetlarimiz bo‘yicha o‘rtacha, lid-forma reklamalari uchun; bular reklama ko‘rsatkichlari, sotuv emas.

| Soha | O‘rtacha lid narxi |
|---|---|
| B2B va ishlab chiqarish | $1,89 (Toshkentda $2,18, viloyatlarda $1,33) |
| Elektronika va asbob do‘konlari | $0,39 |
| Mebel va interer | $4,39 |

Bundan ikki amaliy qoida kelib chiqadi. Birinchisi: lid narxi — oraliq raqam. Haqiqiy narx 1C’dagi to‘lovdan keyin chiqadi, shuning uchun rahbar hisobotida «lid» emas, «to‘langan bitim» ham bo‘lsin. Ikkinchisi: B2B va ulgurji sohada lid kam, bitim uzoq, shuning uchun CRM va 1C o‘rtasidagi almashinuv shartnoma va to‘lov sanasini ham o‘z ichiga olishi kerak. Ulgurji savdoda onlayn reklama qanday ishlaganini [TEH keysi: elektr asboblari ulgurjichisi onlayn savdoga chiqdi — $0,51 dan 18 661 ta murojaat](/blog/keys-teh-elektr-asboblar/) maqolasida o‘qing.

Agentlik sifatida 1C’ni franchayzi hamkorlar o‘rnatadi, bizning ishimiz — reklama. Biz oyiga bir marta hisobotni mijoz ofisida shaxsan taqdim qilamiz, mutaxassislarimizning bonusi esa mijoz hamkorlikni davom ettirishiga bog‘liq. Shuning uchun reklama hisobotini real to‘lovlar bilan yopish bizga ham foydali. Reklamangizni sotuv raqamlari bilan bog‘lashni xohlasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Joriy etishdagi xatolar va hamkorni tanlash

1c.uz saytida franchayzi hamkorlar shahar bo‘yicha ro‘yxatlangan (Toshkent, Samarqand, Buxoro, Andijon, Nukus, Urganch, Farg‘ona) va ISO 9001 sertifikati borlarini filtrlash mumkin. Tekshiruv ro‘yxati:

- Shartnomada konfiguratsiya nomi va talab (TZ) yozilgan bo‘lsin.
- Eski ma’lumotlarni ko‘chirish va xodimlarni o‘qitish narxga kiradimi?
- Yangilanish (ITS) va qo‘llab-quvvatlash narxi alohida ko‘rsatilganmi?
- Dasturchi ketsa, kodga kirish huquqi sizda qoladimi?
- «Qalbaki» (piratskiy) 1C yuklamang: litsenziyasiz dastur yangilanmaydi, soliq hisoboti xavfsizligi yo‘q, rasmiy demo — 1c.uz «Online demo» sahifasida.

## 1C ni tanlashdan oldin 5 savol

1. Sizga faqat buxgalteriya kerakmi yoki ombor va savdo ham? Javobga qarab konfiguratsiya o‘zgaradi.
2. Nechta foydalanuvchi bir vaqtda ishlaydi? Bu klient litsenziyalar sonini belgilaydi.
3. Quti yoki bulut? Serverga o‘zingiz qarashga tayyormisiz?
4. CRM bilan almashinuv bormi? Kerak bo‘lsa, buni shartnomaga alohida band qilib yozing.
5. Kim yangilaydi? Qonun o‘zgarsa konfiguratsiya yangilanadi, buning narxi (ITS) oldindan ma’lum bo‘lsin.

## Savol-javob

### 1C dasturi nima uchun ishlatiladi?

Buxgalteriya, ombor, savdo, ish haqi va kadrlar hisobini yuritish uchun. U CRM yoki reklama vositasi emas.

### 1C yuklab olish mumkinmi?

Rasmiy demo versiyani 1c.uz saytidan ko‘rish mumkin. To‘liq dastur litsenziya bilan franchayzi hamkorlar orqali sotiladi; internetdagi «bepul» yuklamalar litsenziyasiz va xavfli.

### 1C bulutda ishlaydimi?

Ha, 1c.uz bulutda sotib olish havolasini beradi. O‘zbekiston konfiguratsiyasi bulutda mavjudligini sotuvchidan yozma tasdiqlating.

### 1C o‘rniga CRM yetadimi?

Agar sizga faqat mijoz va bitim kerak bo‘lsa — ha. Soliq hisoboti, ombor qoldig‘i va ish haqi kerak bo‘lganda hisob tizimi (1C yoki shu turdagi) kerak bo‘ladi.

## Xulosa

1C — ishonchli hisob tizimi, lekin marketing vositasi emas. Konfiguratsiyani vazifaga qarab tanlang, hamkorni shartnoma va TZ bilan oling va CRM bilan faqat zarur ma’lumotni almashtiring. Reklama natijangizni 1C’dagi to‘lovlar bilan solishtirishni boshlashni xohlasangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [ERP nima: CRM va 1C’dan farqi, modullar, talablar shabloni](/blog/erp-nima/)
- [Elektron hisob-faktura: kim, qachon va qanday rasmiylashtiradi](/blog/elektron-hisob-faktura/)
- [MoySklad nima: O‘zbekistonda narxlar, kassa va ombor hisobi](/blog/moysklad-biznes-uchun/)
