---
title: Excel yoki Google Sheets farqi: biznesga qaysi biri
description: Excel va Google Sheets farqi: oflayn ishlash, birga tahrirlash, limitlar, narx va makro. Tanlov jadvali, lid jadvali namunasi va formulalar.
date: 2026-12-25
slug: excel-yoki-google-sheets-farqi
type: article
tags: Excel, Google Sheets, jadval, hisobot
key: excel-yoki-google-sheets-farqi
rubric: biznes
cohort: biz
---

Excel — Microsoft’ning kompyuter va onlayn uchun jadval dasturi, Google Sheets esa brauzerda ishlaydigan bepul onlayn jadval. Katta hisob-kitob, murakkab tahlil va oflayn ish uchun Excel, bir nechta odam bir vaqtda to‘ldiradigan jadval uchun Google Sheets qulay. Ko‘p kompaniya ikkalasini ham ishlatadi.

## Excel va Google Sheets farqi nimada

Asosiy farq ishlash joyi va hamkorlikda. Sheets havola orqali darhol ulashiladi va o‘zgarishlar avtomatik saqlanadi. Excel’da imkoniyatlar chuqurroq: katta hajm, Power Query va murakkab diagrammalar.

| Mezon | Excel | Google Sheets |
|---|---|---|
| Ishlash | kompyuter, veb, telefon | brauzer va telefon |
| Birga tahrirlash | bulutda | asosiy qulaylik |
| Oflayn | to‘liq | sozlash kerak |
| Katta ma’lumot | kuchliroq | cheklangan |
| Avtomatlashtirish | VBA, Office Scripts | Apps Script |

Limitlar: Excel varag‘ida [1 048 576 qator va 16 384 ustun](https://support.microsoft.com/en-us/office/excel-specifications-and-limits-1672b34d-7043-467e-8e27-269d656771c3), Google jadvalida esa [20 million yachaykagacha](https://support.google.com/drive/answer/37603) (2026-yil dekabr holatiga).

## Narxi qancha

Google Sheets shaxsiy Google akkaunt bilan bepul; kompaniya pochtasi va qo‘shimcha boshqaruv Google Workspace’da pullik. Excel Microsoft 365 obunasi yoki alohida litsenziya bilan beriladi, veb versiyasining bepul imkoniyatlari ham bor. Joriy narxni [microsoft.com](https://www.microsoft.com/microsoft-365/buy/compare-all-microsoft-365-products) sahifasidan tekshiring.

## Misol: lidlar jadvali

Shartli misol: o‘quv markazi arizalarni Google Sheets’da yuritadi, ustunlar: sana, ism, telefon, manba, holat, keyingi qo‘ng‘iroq. Uch administrator bir vaqtda to‘ldiradi. Oy oxirida rahbar manba bo‘yicha arizalarni sanaydi: =COUNTIF(D:D;"Instagram"). Har bir manbaga ketgan reklama xarajatini arizalar soniga bo‘lsangiz, lid narxi chiqadi: 1 500 000 so‘m / 60 ariza = 25 000 so‘m.

## Jadval tuzilmasi qoidalari

Dasturdan qat’i nazar, jadval quyidagi qoidalarga amal qilsa, tahlil oson bo‘ladi:

- Bitta qator — bitta yozuv, bitta ustun — bitta ma’lumot.
- Sarlavha qatorini birlashtirmang va bo‘sh qator qoldirmang.
- Telefon raqami matn sifatida yozilsin, aks holda boshidagi belgilar yo‘qoladi.
- Holatni erkin yozmang, ro‘yxatdan tanlang: “yangi”, “bog‘lanildi”, “sotildi”.
- Sana bir xil formatda bo‘lsin.

Shartli misol: menejer “sotildi”, “Sotildi” va “sotdik” deb yozsa, COUNTIF natijasi noto‘g‘ri chiqadi. Ro‘yxatdan tanlash shu muammoni yopadi.

## Level Marketing tajribasi: jadval javobsiz lidni ko‘rsatsin

Biz Toshkentdagi 3 yoshli agentligimiz, asoschimiz Aziz Muxitdinov 6 yillik marketing tajribasiga ega. 50 dan ortiq loyiha va Meta reklama kabinetlarida $600 000 dan ortiq byudjet bizning tajribamiz asosi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid-forma arizasi ta’limda taxminan $1,59, mebel va interyerda $4,39. Bu reklama raqamlari, sotuv emas. Shu sababli jadvalda lidning o‘zi emas, javob vaqti ham turishi kerak: biz lidga 30 daqiqa ichida javob berishni qoida qilganmiz. “Keyingi qadam” bo‘sh qatorlarni har kuni filtrlab ko‘ring. Jadval va reklama hisobingizni tekshirishimiz uchun [bepul audit so‘rang](/ariza/).

Oyda bir marta shu jadvaldan uch raqamni chiqaring: arizalar soni, sotuvlar soni va lid narxi.

Jadvalni haftalik ko‘rib chiqish uchun rahbarga bitta oddiy varaq tayyorlang: arizalar, javobsizlar va sotuvlar.

## Qaysi birini tanlash: qaror jadvali

| Vazifa | Tanlov |
|---|---|
| Jamoa bir vaqtda to‘ldiradi | Google Sheets |
| Internet zaif | Excel |
| Buxgalteriya va yuz ming qator | Excel |
| Forma javoblari avtomatik tushsin | Google Forms va Sheets |
| Mijoz faylni .xlsx so‘raydi | Excel |

Batafsil: [Google Sheets marketolog uchun](/blog/google-sheets-marketolog-uchun/), [Excel uchun promptlar](/blog/excel-uchun-promptlar/) va [sotuv hisobotlari](/blog/sotuv-hisobotlari/).

## Foydali formulalar

Ikkalasida ham ishlaydigan asosiylari:

- =SUM(C2:C100) — yig‘indi;
- =AVERAGE(C2:C100) — o‘rtacha;
- =COUNTIF(E:E;"sotildi") — holat bo‘yicha sanash;
- =SUMIF(D:D;"Telegram";C:C) — manba bo‘yicha yig‘indi.

Vergul yoki nuqtali vergul ishlatish mintaqa sozlamasiga bog‘liq: formula xato bersa, ajratkichni almashtiring.

## Xavfsizlik

Mijoz telefonlari bor jadvalni “havolasi borga ochiq” qilib qo‘ymang. Kirishni aniq xodimlarga bering, xodim ketganda o‘chiring. Muhim faylning haftalik nusxasini saqlang: kimdir ustunni o‘chirib yuborishi mumkin, versiyalar tarixi yordam beradi.

## Jadvaldan CRM’ga o‘tish belgilari

Agar bir arizaga bir nechta qo‘ng‘iroq tarixi yozish kerak bo‘lsa, eslatmalar unutilsa, menejerlar bir-birining mijoziga qo‘ng‘iroq qilsa yoki rahbar kunlik holatni bilolmasa — jadval yetmay qoldi. Shunda ma’lumotni tozalab CRM’ga ko‘chiring. Ko‘chirishdan oldin takrorlangan raqamlarni o‘chiring va manba nomlarini bir xillashtiring, aks holda eski tartibsizlik yangi tizimga o‘tadi.

## Hisobot varag‘ini qanday qurish

Birinchi varaqda xom ma’lumot tursin, ikkinchisida hisobot. Hisobot varag‘iga hech narsa qo‘lda yozilmaydi: u formulalar bilan birinchi varaqdan oladi. Shunda xato kamayadi va har hafta qayta yig‘ish kerak bo‘lmaydi. Pivot jadval yoki COUNTIFS yordamida manba va menejer kesimida ko‘ring.

## Katta fayllar bilan ishlash

Fayl sekinlashsa, eski yillarni alohida arxivga oling, keraksiz formulalar va bo‘sh formatlangan qatorlarni o‘chiring. Juda katta hajm bo‘lsa, jadval o‘rniga ma’lumotlar bazasi yoki CRM haqida o‘ylang.

Qaysi dasturni tanlasangiz ham, ustun nomlarini va holatlar ro‘yxatini bitta sahifada yozib qo‘ying.

## Savol-javob

### Excel faylini Sheets’da ochsa bo‘ladimi?

Ha, lekin ayrim murakkab formula va makrolar ishlamasligi mumkin.

### Qaysi biri boshlovchiga oson?

Asosiy amallar ikkalasida deyarli bir xil.

### CRM o‘rniga jadval yetadimi?

Boshida ha, arizalar ko‘paysa va eslatma kerak bo‘lsa CRM’ga o‘ting.

## Xulosa

Birga ishlash uchun Google Sheets, chuqur tahlil uchun Excel. Jadval tuzilmasini oldin o‘ylang: aniq ustunlar va bitta mas’ul dasturdan muhimroq.

## Shu mavzuda yana

- [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/)
- [Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi](/blog/excel-uchun-promptlar/)
- [Sotuv bo‘limi hisobotlari: kunlik, haftalik va oylik shablonlar](/blog/sotuv-hisobotlari/)
