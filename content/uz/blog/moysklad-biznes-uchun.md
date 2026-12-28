---
title: MoySklad nima: O‘zbekistonda narxlar, kassa va ombor hisobi
description: MoySklad nima, moysklad.uz tariflari so‘mda (2026-yil dekabr), E-POS kassa, integratsiyalar, sinov davrida 10 ta tekshiruv va Excel qachon yetadi.
date: 2026-12-12
slug: moysklad-biznes-uchun
type: article
tags: MoySklad, ombor hisobi, savdo dasturi, E-POS kassa, tovar hisobi
key: moysklad-biznes-uchun
rubric: sotuv
---

MoySklad — bulutli tovar va savdo hisobi tizimi: ombor, xaridlar, sotuvlar, kassa va hisobotlar brauzerda ishlaydi. O‘zbekiston uchun alohida sayt bor — moysklad.uz: unda o‘zbek va rus tillari, so‘mdagi tariflar, E-POS orqali fiskal kassa va Uzum bilan integratsiya ko‘rsatilgan (2026-yil dekabr holatiga). Sayt AI funksiyalarini tilga olmaydi.

## MoySklad nima va O‘zbekistonda rasmiy ishlaydimi

Aniq tasdiqlangan narsalar [moysklad.uz](https://moysklad.uz) saytidan: sayt O‘zbekiston uchun lokalizatsiya qilingan, +998 telefon va support@moysklad.uz manzili ko‘rsatilgan, kompaniya o‘zini IT PARK rezidenti deb ataydi. Til almashtirgichda RU va UZ bor. “Rasmiy vakil” degan so‘z saytda ishlatilmagan, shuning uchun shartnoma tuzishdan oldin yuridik shaxs va to‘lov usulini menejerdan so‘rang.

Saytda quyidagi imkoniyatlar sanalgan: tovar hisobi va inventarizatsiya, minimal qoldiqqacha avtomatik to‘ldirish, xaridlarni rejalashtirish, kassa, savdo bo‘yicha onlayn-nazorat, mijozlar hisobi, ulgurji va chakana savdo, ishlab chiqarish uchun alohida yechimlar.

## MoySklad narxi: tariflar so‘mda, 2026-yil dekabr

Tariflar [moysklad.uz/subscription](https://moysklad.uz/subscription/) sahifasida so‘mda keltirilgan. Sahifada yillik to‘lovga 25 % chegirma 29 dekabrgacha amal qilishi aytilgan; quyida oylik (chegirmasiz) narxlar.

| Tarif | Oyiga (so‘m) | Yillik aksiya narxi |
|---|---|---|
| Bepul | 0 | 0 |
| Start | sahifada ko‘rsatilmagan | 69 300 (faqat yillik to‘lov) |
| Bazoviy | 196 000 | 147 000 |
| Prof | 574 000 | 430 500 |
| Korp | 1 372 000 | 1 029 000 |

Sahifadagi yana bir nechta aniq gap: bepul tarif “doim bepul”, 5 foydalanuvchi, 100 tovar, 100 kontragent va 100 hujjat bilan cheklangan; pullik tariflarda tovar, kontragent va hujjat soni cheklanmagan deb yozilgan; shaxsiy huquqlar “Prof” va undan yuqorida, onlayn-do‘kon va shablonlar “Bazoviy”dan boshlanadi. Pullik tariflar uchun 14 kun sinov muddati ko‘rsatilgan. Bosh sahifada esa bepul tarif “2 savdo nuqtasi va 5 xodim, muddatsiz” deb tasvirlangan. Raqamlar sahifalar orasida farq qilishi mumkin, shuning uchun hisob-kitob qilishdan oldin joriy sahifani o‘zingiz oching. Qo‘shimcha modullar (CRM, ishlab chiqarish, moliya) alohida oylik to‘lov bilan ulanadi — tarif jadvalida qaysi biri qaysi tarifga kirishi bizga ishonchli o‘qilmadi, shuning uchun uni demoda aniqlang.

## Fiskal kassa va integratsiyalar: nima tasdiqlangan

Bosh sahifada aytilishicha, E-POS onlayn-kassa savdoni O‘zbekiston soliq organi bilan ro‘yxatdan o‘tkazadi, QR-kodli fiskal chek beradi, X-print qurilmalarida chop etadi va oflayn rejimda ishlaydi. Integratsiyalar sifatida Uzum (tovar, qoldiq, buyurtma, hisob-faktura), Wildberries, Didox (elektron hisob-faktura), Telegram-bot, onlayn-do‘kon, Click, Payme, Anor va Uzum to‘lov QR kodlari, shuningdek AslBelgisi (tovarni markirovka qilish) ko‘rsatilgan.

AI haqida: moysklad.uz va moysklad.ru bosh sahifalarida sun’iy intellekt funksiyalari tilga olinmagan. Demak, tahlilni eksport qilingan jadvalda tashqi AI bilan qilasiz — masalan, [xaridlar va ombor uchun sun’iy intellekt](/blog/xaridlar-va-ombor-uchun-suniy-intellekt/) maqolasidagi promptlar bilan.

Amaliy prompt: «Quyida 90 kunlik jadval: tovar, sotilgan soni, qoldiq, tannarx, narx. Har bir tovar uchun kunlik o‘rtacha sotuvni, qoldiq necha kunga yetishini va marjani hisoblang. Qoldig‘i 14 kundan kam, lekin marjasi yuqori 10 tovarni alohida ro‘yxat qiling.» Mijozlar ismi va telefonini jadvaldan oldin olib tashlang; natijadagi 2–3 qatorni Excel’da qo‘lda tekshiring.

## MoySklad’da 3 amaliy vazifa

**1. Ombor bo‘yicha qoldiq.** Har bir omborni (do‘kon, markaziy, qaytarilganlar) alohida yuriting. Bir tovar uchta joyda turgan bo‘lsa, reklamada “mavjud” deb yozishdan oldin umumiy emas, sotiladigan ombor qoldig‘ini ko‘ring.

**2. Qayta buyurtma nuqtasi bo‘yicha xarid.** Formula: nuqta = kunlik sotuv × yetkazib berish kunlari + zaxira. Shartli misol: kuniga 6 dona sotiladi, yetkazib berish 10 kun, zaxira 4 kunlik (24 dona). Nuqta = 6 × 10 + 24 = 84 dona. Qoldiq 84 ga tushsa, buyurtma beriladi. Saytda minimal qoldiqqa avtomatik to‘ldirish va xaridlarni rejalashtirish tilga olingan; sozlash tafsilotini sinov davrida tekshiring. Formulaning batafsil izohi — [tovar zaxirasini rejalashtirish](/blog/tovar-zaxirasini-rejalashtirish/) maqolasida.

**3. Tovar bo‘yicha foyda.** Foyda = sotuv narxi − tannarx. Tannarx to‘g‘ri bo‘lishi uchun kirim hujjatlarida haqiqiy narxni kiriting. Shartli misol: tovar 120 000 so‘mga olingan, 168 000 so‘mga sotiladi, marja = 48 000 so‘m (28,6 % narxdan). Reklamaga faqat marjasi yetarli tovarlarni qo‘ying.

## Level Marketing tajribasi: ulgurji va B2B savdoda ombor hisobi reklama bilan qanday bog‘lanadi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri bozorda, Meta kabinetlarida $700 000 dan ortiq reklama byudjetini boshqarganmiz, 200 dan ortiq loyiha. B2B va ishlab chiqarish bo‘yicha 10 dan ortiq loyihamiz bor: reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi $1,89 (taxminan $37 000 xarajat, 20 000 ga yaqin lid), viloyatlarda $1,33, Toshkentda $2,18. Elektronika va asbob do‘konlarida esa $0,39. Bular reklama raqamlari, sotuv emas.

B2B uchun amaliy qoida: ulgurji xaridor formani to‘ldirishdan ko‘ra ko‘pincha qo‘ng‘iroq qiladi, shuning uchun “qo‘ng‘iroq” tugmasi formadan yaxshi ishlashi mumkin. Lekin qo‘ng‘iroqqa javob beruvchi menejer ombor qoldig‘ini bilmasa, lid yo‘qoladi. Shu sababli tizimda qoldiq va narx ro‘yxatini menejer telefonida ochiladigan qilib qo‘ying: mijoz so‘ragan zahoti “bor, narxi shu, ertaga yetkazamiz” deyilsin. Biz lidga 30 daqiqa ichida javob berishni talab qilamiz, lekin tezlik faqat to‘g‘ri qoldiq ma’lumoti bilan ma’noga ega.

Ikkinchi qoida: reklama hisobotida lid soniga emas, ombor tizimidagi hujjatga (buyurtma, hisob-faktura) yetgan lid soniga qarang. Ulgurji asboblar savdosining bizdagi ommaviy keysi — [TEH keysi: elektr asboblari ulgurjichisi onlayn savdoga chiqdi](/blog/keys-teh-elektr-asboblar/). O‘z omboringiz va reklamangizni birga ko‘rib chiqishni xohlasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## MoySklad ma’lumotlari marketing qarorlariga qanday ulanadi

Ombor dasturi marketologga uchta qaror uchun kerak. Birinchisi — nimani reklama qilish: sotuvi yaxshi, marjasi yetarli va qoldig‘i bor tovarlar ro‘yxatini oyiga bir marta eksport qiling va reklama shu ro‘yxatdan tuzilsin. Ikkinchisi — qachon to‘xtatish: tovar qoldig‘i qayta buyurtma nuqtasiga yetganda reklamani pasaytiring yoki almashtiring, aks holda mijoz “yo‘q” javobini oladi. Uchinchisi — aksiyani baholash: aksiya davridagi sotuv, o‘rtacha chek va marjani oldingi davr bilan solishtiring.

Mijozlar bilan ishlaganda hujjatlarda kontragent kartochkasi bo‘lishi kerak: telefon, xarid sanasi, summa. Shu uch ustun bo‘lsa, [RFM tahlil](/blog/rfm-tahlil/) yoki oddiy segmentlash qilish mumkin. Kartochkasiz “naqd mijoz” sifatida sotilgan har bir chek marketing uchun yo‘qolgan ma’lumotdir. Kassirga qoida bering: telefon raqamini so‘rash va kiritish, buning evaziga kichik bonus yoki chegirma.

## Bepul sinov davrida 10 ta tekshiruv

1. Tovar bazasini Excel’dan yuklash: nom, artikul, shtrixkod, tannarx to‘g‘ri tushdimi?
2. Kirim hujjati kiritilganda tannarx yangilanadimi?
3. Ikkita ombor o‘rtasida ko‘chirish qoldiqni to‘g‘ri o‘zgartiradimi?
4. E-POS orqali test chek chiqarib ko‘ring, internet uzilganda ham.
5. Sotuvchi tannarx va foydani ko‘rmasligi uchun huquqlarni sozlab ko‘ring (bu “Prof” tarifdan bo‘lishi mumkin).
6. “Tovar bo‘yicha foyda” hisobotini haqiqiy 10 ta sotuv bilan Excel’da solishtiring.
7. Qoldiq tugaganda ogohlantirish yoki avtomatik buyurtma ishlaydimi?
8. Uzum yoki onlayn-do‘kon bilan integratsiya real tovarda qoldiqni yangilaydimi?
9. Hisobotlarni Excel/CSV’ga yuklab olish mumkinmi?
10. Tarifni pasaytirsangiz yoki to‘xtatsangiz, ma’lumot nima bo‘ladi?

## Excel qachon yetadi, tizim qachon kerak

| Holat | Excel yetadi | Tizim kerak |
|---|---|---|
| Tovar soni | 100–200 gacha | 500 dan ortiq |
| Ombor | bitta | 2 va undan ko‘p |
| Kassa | yo‘q yoki oddiy | fiskal chek majburiy |
| Xodimlar | 1–2 kishi | 3 va undan ko‘p, huquqlar kerak |
| Marketplace | yo‘q | Uzum yoki saytda qoldiq sinxronlanishi kerak |

Agar siz faqat ulgurji hisob-faktura yuritsangiz va kuniga 10 dan kam hujjat bo‘lsa, Excel bilan boshlash mumkin. Qoldiq xatosi reklamadagi sotuvni to‘xtatsa — vaqti keldi. Katta tizimlar haqida [ERP nima](/blog/erp-nima/) maqolasida, lidlar va bitimlar uchun [CRM tanlash](/blog/crm-tanlash/) bo‘yicha qo‘llanma bor.

## Savol-javob

### MoySklad O‘zbekistonda ishlaydimi?

moysklad.uz sayti O‘zbekiston uchun tayyorlangan: so‘mdagi tariflar, E-POS kassa, Uzum, Didox va AslBelgisi integratsiyalari ko‘rsatilgan. Yuridik tafsilotlarni menejerdan aniqlang.

### MoySklad bepulmi?

Bepul tarif bor, lekin cheklovlari bilan. Saytda 5 foydalanuvchi va tovar/hujjat limiti ko‘rsatilgan; cheklovlarni joriy sahifada tekshiring.

### MoySklad API bormi?

Saytda dasturchilar uchun dev.moysklad.ru havolasi keltirilgan. Imkoniyatlar kengligini hujjatlarda tekshiring.

### MoySklad’da AI bormi?

Rasmiy saytlarning bosh sahifalarida AI funksiyalari tilga olinmagan. Yangi imkoniyatlar chiqqan bo‘lishi mumkin.

## Xulosa

MoySklad — tovar hisobini Excel’dan chiqarib, kassa va omborni bitta joyga yig‘moqchi bo‘lgan savdo uchun real variant; o‘zbek va rus tillari, so‘mdagi tarif va E-POS tasdiqlangan. Sinov davrida yuqoridagi 10 ta tekshiruvni o‘tkazing, keyin qoldiq va foydani reklama qarorlariga ulang. Reklamangizni ombor ma’lumotlari bilan birga ko‘rib chiqish uchun Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/)
- [ERP nima: CRM va 1C’dan farqi, modullar, talablar shabloni](/blog/erp-nima/)
- [Xaridlar va ombor uchun sun’iy intellekt: 5 vazifa va promptlar](/blog/xaridlar-va-ombor-uchun-suniy-intellekt/)
