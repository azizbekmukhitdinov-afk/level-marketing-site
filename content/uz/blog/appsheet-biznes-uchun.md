---
title: AppSheet nima: Google Sheets’dan ilova yasash, narxi va qadamlar
description: AppSheet nima, 2026-yil dekabr narxlari, Workspace tarifiga nima kiradi va buyurtmalar jadvalini kuryer ilovasiga aylantirish bo‘yicha qadamma-qadam yo‘riqnoma.
date: 2026-12-12
slug: appsheet-biznes-uchun
type: article
tags: appsheet, google sheets, no-code, ichki ilova, google workspace
key: appsheet-biznes-uchun
rubric: biznes
---

AppSheet — bu Google’ning no-code xizmati: Google Sheets yoki boshqa jadvaldagi ma’lumotdan telefon uchun ishlaydigan ilova yasaydi, kod yozish shart emas. U ayniqsa xodimlar uchun ichki vositalarga mos: kuryer, ombor, savdo vakili. 2026-yil dekabr holatiga pullik tarif $5 dan boshlanadi, ba’zi Google Workspace tariflarida esa Core litsenziyasi allaqachon kiritilgan.

## AppSheet nima va nima uchun kerak

AppSheet jadvalingizdagi ustunlarni ilova maydonlariga aylantiradi: matn, raqam, sana, rasm, imzo, GPS. Xodim telefonda forma to‘ldiradi, ma’lumot jadvalga tushadi. Rasmiy sayt: [about.appsheet.com](https://about.appsheet.com/pricing).

Asosiy farqi mijozlar uchun «chiroyli ilova» yasaydigan [FlutterFlow](/blog/flutterflow-biznes-uchun/)dan: AppSheet dizayni sodda, lekin jadval bilan ishlashi va tez ishga tushishi bilan ajralib turadi. «AppSheet google» deb qidirganlarga: ha, xizmat Google Cloud tarkibida.

## AppSheet skachat qilish kerakmi va ruscha tilda ishlaydimi

PC uchun yuklab olinadigan dastur kerak emas: ilovani brauzerda yasaysiz, xodimlar telefonga AppSheet ilovasini o‘rnatib, sizning ilovangizni ochadi. Muharrir interfeysi ingliz tilida deb tushunamiz, rus yoki o‘zbek interfeysi rasmiy sahifada nomlanmagan. Sizning ilovangiz ichidagi yozuvlar esa istalgan tilda bo‘lishi mumkin. O‘zbekistondan to‘lov va akkaunt ochish imkoni uchun Google Workspace akkauntingizni tekshiring, biz va’da bermaymiz.

## AppSheet narxi 2026

[Rasmiy narx sahifasi](https://about.appsheet.com/pricing) bo‘yicha 2026-yil dekabr holatiga, bir foydalanuvchi uchun oyiga:

| Tarif | Narx | Nimasi bor |
|---|---|---|
| Starter | $5 | oddiy ilova va avtomatlashtirish, jadval va bulutli saqlash ulanishi, AppSheet bazasi (5 ta baza, har birida 2 500 qator) |
| Core | $10 | murakkabroq avtomatlashtirish, xavfsizlik boshqaruvi, email yordam, tabiiy tilda yordamchi (10 baza, 2 500 qatordan) |
| Enterprise Plus | $20 | bulutli bazalar, API, korporativ ulanishlar, mashinaviy o‘rganish, 200 baza, 200 000 qatordan |
| Publisher Pro | $50 ilova uchun/oy | kirish talab qilmaydigan ochiq ilova, cheksiz foydalanuvchi |

Muhim tafsilotlar sahifadan:

- Ilovani yaratish va sinash bepul: 10 tagacha sinov foydalanuvchisi bilan, vaqt cheklovi yozilmagan.
- Oflayn ishlash va keyin sinxronlash uchala pullik tarifda bor.
- Gemini nomi sahifada ko‘rsatilmagan. Ilovani AI yordamida yaratish pullik Google Workspace litsenziyasi bor foydalanuvchilarga ochiq deb yozilgan.

## Google Workspace tarifiga AppSheet kiradimi

Google yordam sahifasiga ([support.google.com](https://support.google.com/appsheet/answer/10105400)) ko‘ra, quyidagi tariflarda tashkilotning har bir tasdiqlangan foydalanuvchisiga Core litsenziyasi beriladi: Business (Starter, Standard, Plus), Enterprise (Starter, Standard, Plus), Frontline (Starter, Standard), Education (Standard, Plus), Enterprise Essentials Plus va nodavlat tashkilotlar tarifi. Demak, siz Workspace to‘lasangiz, Core uchun qo‘shimcha $10 to‘lamasligingiz mumkin. Aniq shartni o‘z tarifingiz bo‘yicha admin panelida tekshiring.

## Misol: buyurtmalar jadvalidan kuryer ilovasi

Bu qadamlarni 1–2 soatda qilsa bo‘ladi. Ma’lumotlar shartli.

1. Google Sheets’da «Buyurtmalar» varag‘ini oching. Ustunlar: ID, sana, mijoz, telefon, manzil, summa, holat (yangi/yo‘lda/yetkazildi), kuryer, izoh.
2. Sheets ichida «Kengaytmalar» menyusi orqali AppSheet’ni ulang yoki AppSheet’da yangi ilovani shu jadvaldan yarating.
3. AppSheet ustun turlarini taxmin qiladi: telefonni «Phone», holatni «Enum» (ro‘yxat), manzilni «Address» qiling. Telefon turi bosganda qo‘ng‘iroq qiladi.
4. Kuryer faqat o‘z buyurtmalarini ko‘rsin: ro‘yxatga filtr qo‘ying (kuryer ustuni = kirgan foydalanuvchi emaili).
5. «Yetkazildi» tugmasini qo‘shing: bosilganda holat o‘zgaradi va vaqt yoziladi.
6. 10 ta sinov foydalanuvchisini taklif qiling va bir kun sinab ko‘ring.

Natijada menejer jadvalda barcha buyurtmalar holatini jonli ko‘radi, kuryerga esa oddiy ilova beriladi.

## 3 ta amaliy ssenariy

| Ssenariy | Jadval ustunlari | Ilovada nima qilinadi |
|---|---|---|
| Ombor sanog‘i | tovar, qoldiq (jadvalda), sanalgan, farq | shtrix-kodni skanerlash, miqdorni kiritish |
| Tekshiruv chek-listi | ob’ekt, band, ha/yo‘q, rasm, imzo | rasmga olish, imzo qo‘yish |
| Dala buyurtmalari | mijoz, tovar, miqdor, narx, savdo vakili | do‘konda buyurtma kiritish, oflayn saqlash |

Qoida: har bir ssenariyda jadvalning birinchi ustuni noyob ID bo‘lsin, aks holda ilova ikki yozuvni aralashtiradi. Qoldiq kabi hisoblanadigan maydonlarni formula bilan jadvalda yuriting, ilovada faqat kiritish qoldiring.

## Level Marketing tajribasi: dala buyurtmasi va ariza bir jadvalda

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25+ mutaxassis, 30+ brend, 200 dan ortiq loyiha. Meta reklama kabinetlarimiz bo‘yicha o‘rtacha: B2B va ishlab chiqarish nishasida lead-forma arizasi ≈ $1,89 turadi (viloyatlarda $1,33, Toshkentda $2,18). B2B’da ariza narxi arzon emas, shuning uchun har bir ariza yo‘qolmasligi kerak.

Shu yerda AppSheet’ning o‘rni bor. Savdo vakili dalada olgan buyurtma ham, reklamadan kelgan ariza ham bitta jadvalga tushsa, rahbar kim qayerda qolganini ko‘radi. Qoidamiz: arizaga 30 daqiqa ichida javob berilsin, buning uchun jadvalda «qabul qilingan vaqt» va «birinchi javob vaqti» ustunlarini qo‘shing. Ular farqi 30 daqiqadan oshgan qatorlarni qizil rang bilan belgilang.

Ulgurji elektr asboblar sotadigan kompaniya bilan ishlagan tajribamizdan ma’lum: B2B’da forma o‘rniga qo‘ng‘iroq tugmasi ko‘pincha yaxshiroq ishlaydi. Ish jarayoni haqida to‘liq ma’lumot [TEH keysida](/blog/keys-teh-elektr-asboblar/).

Amaliy maslahat: dala buyurtmalari uchun jadvalga «manba» ustunini qo‘shing (reklama, qo‘ng‘iroq, tavsiya, tashrif). Oy oxirida qaysi manbadan qancha buyurtma kelganini bir qarashda ko‘rasiz va reklama byudjetini shunga qarab taqsimlaysiz.

Biz oy oxirida hisobotni mijoz ofisida shaxsan taqdim etamiz; ichki jadvalingizda ham shunday oylik ko‘rinish bo‘lsa, qaror tezroq qabul qilinadi. Ichki jarayonlarni va arizalar oqimini birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Birinchi ilovada ko‘p qilinadigan xatolar

- Hamma narsani bir ilovaga solish. Buyurtma, ombor va xodim hisobini alohida ilovalarga bo‘ling, ular bitta jadval varag‘idan ma’lumot olsa ham bo‘ladi.
- Jadval sarlavhalarini o‘zgartirish. Ilova ustun nomiga bog‘langan: sarlavha o‘zgarsa, ilova buziladi, shuning uchun nomlarni boshidan qisqa va aniq qo‘ying.
- Rollarni keyinga qoldirish. Kuryer boshqa kuryerning buyurtmasini ko‘rmasligi uchun filtrni birinchi kundan qo‘ying.
- Sinov o‘tkazmaslik. 10 ta bepul sinov foydalanuvchisi bilan bir kun haqiqiy ishda sinab ko‘ring, keyin hamma xodimga bering.
- Zaxira nusxa qilmaslik. Google Sheets’da jadvaldan haftalik nusxa oling.

Shartli misol: 12 kuryerli kompaniyada ilova kuniga 150 buyurtmani yuritadi. Har bir buyurtma holatini qo‘ng‘iroq bilan so‘rash 1 daqiqa vaqt olsa, bu kuniga 150 daqiqa, ya’ni 2,5 soat. Ilovada holat o‘zi yangilanadi, menejer shu 2,5 soatni mijozlar bilan ishlashga sarflaydi.

## AppSheet cheklovlari

- Starter va Core’da AppSheet bazasi 2 500 qatorgacha (har bir baza). Google Sheets’da qatorlar ko‘p bo‘lsa, ilova sekinlashishi mumkin; Enterprise Plus’da 200 000 qatorgacha bazalar bor.
- Dizayn cheklangan: brend uslubidagi ilova uchun AppSheet emas, [FlutterFlow](/blog/flutterflow-biznes-uchun/) kabi vositalar mos.
- Kirish huquqi: ilovaga kirish emailga bog‘lanadi, shuning uchun xodim ketganda uni darhol o‘chiring.
- Mijozga ochiq ilova ($50/ilova/oy Publisher Pro) odatda ichki ilovadan qimmat, avval ichki ilovadan boshlang.

## Ma’lumot xavfsizligi va kirish huquqi

Ilovadagi ma’lumot sizning Google Sheets jadvalingizda turadi, ya’ni egasi sizsiz. Jadvalga tahrirlash huquqini faqat 1–2 ta mas’ul odamga bering; kuryer va sotuvchilar ilova orqali ishlaydi, jadvalni to‘g‘ridan-to‘g‘ri ochmaydi. Mijoz telefoni va manzili shaxsiy ma’lumot, shuning uchun jadvalni «havolasi bor har kim» rejimida ochmang. Xodim ketganda ham jadvalga, ham ilovaga kirishni o‘chiring, aks holda mijozlar bazasi unda qoladi.

## AppSheet, FlutterFlow va Google Forms

| Mezon | AppSheet | FlutterFlow | Google Forms |
|---|---|---|---|
| Maqsad | xodimlar uchun ichki ilova | mijozlar uchun do‘kon ilovasi | oddiy forma, so‘rovnoma |
| Oflayn | bor (pullik tariflarda) | loyihaga bog‘liq | yo‘q |
| Ma’lumot joyi | Google Sheets va boshqa jadval | o‘z bazangiz | Google Sheets |
| Boshlang‘ich narx | bepul sinov, $5 dan | $29/oy (yillik) | bepul |
| Qiyinlik | past | o‘rta | juda past |

Qoida: faqat ma’lumot yig‘ish kerak bo‘lsa, [Google Forms](/blog/google-forms-biznes-uchun/) yetadi. Jadvaldagi mavjud yozuvni o‘zgartirish, rasm, GPS, oflayn kerak bo‘lsa, AppSheet. Jadval o‘zi ham yetarli bo‘lmasa, [Airtable](/blog/airtable-biznes-uchun/) va CRM haqida o‘ylang.

## Savol-javob

### AppSheet bepulmi?

Ilovani yasash va sinash bepul, 10 tagacha sinov foydalanuvchisi bilan. Haqiqiy xodimlarga tarqatish uchun pullik litsenziya yoki Workspace tarifidagi Core kerak.

### AppSheet Google Sheets bilan ishlaydimi?

Ha, jadval asosiy manba. Rasmiy sahifada jadval va bulutli saqlash ulanishlari Starter’dan boshlab nomlangan.

### AppSheet oflayn ishlaydimi?

Ha, rasmiy sahifaga ko‘ra oflayn ishlash va keyin sinxronlash uchala pullik tarifda bor. Kuryerlar uchun internet yo‘q joylarda foydali.

### Xodimlarga qancha litsenziya kerak?

Core litsenziyasi foydalanuvchi bo‘yicha. Ilovani kimlar ishlatishini sanang: 5 kuryer × $10 = oyiga $50 (yiliga $600), agar Workspace tarifingizga Core kirmagan bo‘lsa.

## Xulosa

AppSheet — jadvalga asoslangan ichki ilova uchun eng tez yo‘l. U mijozlar uchun brend ilova emas, xodimlar uchun ish vositasi. Avval bitta jarayonni (buyurtma, sanoq yoki chek-list) oling va 10 sinov foydalanuvchisi bilan tekshiring. Qaysi jarayon birinchi navbatda avtomatlashtirishga loyiq ekanini bepul audit paytida Level Marketing’da birga aniqlaymiz.

## Shu mavzuda yana

- [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/)
- [Google Forms nima: so‘rovnoma, test va Telegram’ga uzatish](/blog/google-forms-biznes-uchun/)
- [Airtable nima: biznes uchun narxi, AI imkoniyati va analoglari](/blog/airtable-biznes-uchun/)
