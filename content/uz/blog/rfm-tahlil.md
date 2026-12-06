---
title: RFM tahlil: Google Sheets’da mijozlarni 1–5 ball bilan baholash
description: RFM tahlil qanday qilinadi: Recency, Frequency, Monetary bo‘yicha 1–5 ball, segment nomlari, har segmentga qanday xabar yuborish va Google Sheets’da misol jadval.
date: 2026-12-01
slug: rfm-tahlil
type: article
tags: RFM tahlil, mijozlar bazasi, segmentatsiya, Google Sheets, takroriy xarid
key: rfm-tahlil
rubric: biznes
---

**RFM tahlil** — mijozlar bazasini uchta oddiy savol bo‘yicha saralash usuli: mijoz oxirgi marta qachon sotib oldi (Recency), qanchalik tez-tez sotib oladi (Frequency) va jami qancha pul qoldirdi (Monetary). Har bir savolga 1 dan 5 gacha ball beriladi va bazangiz bir xil «hammaga bir xil xabar» ro‘yxatidan aniq guruhlarga aylanadi. Bu maqolada RFM’ni Google Sheets’da noldan qurish, segmentlarni nomlash va har bir segmentga nima yuborishni ko‘rib chiqamiz.

## Nega aynan shu uchta ko‘rsatkich

Har bir harf mijoz haqida alohida narsani aytadi va ular bir-birini almashtirmaydi.

- **Recency (yaqinlik)** — kelajakdagi xaridni eng yaxshi bashorat qiladigan ko‘rsatkich. Kecha sotib olgan odam bir yil oldin sotib olgan odamdan ko‘ra sizni eslaydi va qaytishga tayyorroq.
- **Frequency (chastota)** — odat. Besh marta kelgan mijoz uchun siz «tasodif» emas, tanlov.
- **Monetary (pul)** — qiymat. U kimga ko‘proq e’tibor va xarajat sarflash mumkinligini ko‘rsatadi.

Faqat summaga qarasangiz, bir marta katta xarid qilib yo‘qolgan mijozni «eng yaxshi» deb hisoblaysiz. Faqat oxirgi xaridga qarasangiz, kecha birinchi marta kelgan va o‘n yildan beri kelayotgan mijozni bir xil ko‘rasiz. Uchala ko‘rsatkich birgalikda haqiqiy rasmni beradi. Qaytish dinamikasini oylar kesimida ko‘rish uchun RFM’ni [kogorta tahlili](/blog/kogorta-tahlili/) bilan birga ishlatish foydali.

## Qanday ma’lumot kerak

RFM uchun murakkab tizim shart emas. Kassa yoki CRM’dan bitta eksport yetarli, unda har bir qator — bitta buyurtma.

| Ustun | Nima | Izoh |
|---|---|---|
| Mijoz ID | Telefon raqami yoki CRM ID | Bitta mijoz — bitta ID, dubllarni oldin birlashtiring |
| Sana | Buyurtma sanasi | Format bir xil bo‘lsin |
| Summa | Buyurtma summasi, so‘m | Qaytarilgan buyurtmalarni olib tashlang |

Eng ko‘p uchraydigan muammo — bitta mijozning ikki xil yozilgan raqami (+998 bilan va usiz). Tahlildan oldin raqamlarni bitta formatga keltiring, aks holda Frequency sun’iy ravishda past chiqadi. Agar ma’lumotlar hali tartibsiz bo‘lsa, avval [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/) maqolasidagi asoslarni ko‘rib chiqing.

## Google Sheets’da 7 qadam

«Sotuv» varag‘iga eksportni qo‘ying: A — mijoz ID, B — sana, C — summa. Keyin «RFM» degan yangi varaq oching va H1 katagiga tahlil sanasini yozing.

1. A ustuni — noyob mijozlar ro‘yxati: `=UNIQUE(Sotuv!A2:A)`.
2. B ustuni — oxirgi xarid sanasi: `=MAXIFS(Sotuv!B:B,Sotuv!A:A,A2)`.
3. C ustuni — oxirgi xariddan beri o‘tgan kunlar: `=$H$1-B2`.
4. D ustuni — buyurtmalar soni: `=COUNTIFS(Sotuv!A:A,A2)`. Agar eksportda bitta chekning har bir mahsuloti alohida qator bo‘lsa, avval chek raqami bo‘yicha birlashtiring.
5. E ustuni — jami summa: `=SUMIFS(Sotuv!C:C,Sotuv!A:A,A2)`.
6. F, G, H ustunlari — R, F va M ballari (quyida).
7. I ustuni — RFM kodi: `=F2&G2&H2`, masalan «545».

### Ballarni qanday berish

Ikki yo‘l bor. Birinchisi — **kvintillar**: mijozlar teng beshta guruhga bo‘linadi, eng yaxshi 20% — 5 ball. Google Sheets’da buni [PERCENTRANK.INC](https://support.google.com/docs/answer/3267360) funksiyasi bilan qilish mumkin: `=MIN(5,1+INT(PERCENTRANK.INC($E$2:$E$2401,E2)*5))`. Ikkinchisi — **qat’iy chegaralar**: siz o‘zingiz «30 kungacha — 5 ball» deb belgilaysiz.

Amaliy qoida: Recency uchun qat’iy chegaralarni oling va ularni mahsulotingizning tabiiy xarid sikliga bog‘lang. Kosmetika har 1–2 oyda olinadi, mebel — bir necha yilda bir marta, shuning uchun «60 kun» ikkalasi uchun butunlay boshqa ma’noga ega. Frequency uchun ham qat’iy chegaralar yaxshi, chunki ko‘p bazalarda mijozlarning yarmidan ko‘pi bitta xarid qilgan va kvintillar ishlamaydi. Monetary uchun kvintillar qulay.

| Ball | Recency (kun) | Frequency (xarid) | Monetary (ming so‘m) |
|---|---|---|---|
| 5 | 0–30 | 8+ | 3 000 dan ko‘p |
| 4 | 31–60 | 5–7 | 1 500–3 000 |
| 3 | 61–120 | 3–4 | 700–1 500 |
| 2 | 121–240 | 2 | 300–700 |
| 1 | 240 dan ko‘p | 1 | 300 dan kam |

Bu jadval — shartli misol, kosmetika do‘koni uchun. O‘z chegaralaringizni o‘z ma’lumotingizdan oling.

## Segmentlar: 125 kombinatsiyadan 8 guruhga

Uchta 1–5 ball 125 ta kombinatsiya beradi, bu bilan ishlash qiyin. Amalda ularni 8 ta tushunarli segmentga yig‘ishadi. Asosiy o‘qlar — R va F, M esa ustuvorlikni belgilaydi.

| Segment | Qoida (R, F) | Ma’nosi | Nima yuborish |
|---|---|---|---|
| Chempionlar | R 4–5, F 4–5 | Yaqinda va tez-tez xarid qiladi | Yangiliklarga erta kirish, tavsiya so‘rash, chegirmasiz |
| Sodiqlar | R 3–5, F 3–5 (qolganlari) | Muntazam qaytadi | Qo‘shimcha mahsulot, sodiqlik bonusi |
| Istiqbolli | R 4–5, F 2 | Ikkinchi xaridni qildi | Uchinchi xaridga sabab, to‘plam taklifi |
| Yangi | R 5, F 1 | Birinchi xarid yaqinda | Foydalanish bo‘yicha maslahat, ikkinchi xarid taklifi |
| E’tibor kerak | R 3, F 1–2 | Sovib boryapti | Eslatma, yangi mahsulot |
| Xavf ostida | R 1–2, F 3–5 | Yaxshi mijoz edi, yo‘qoldi | Shaxsiy xabar yoki qo‘ng‘iroq, sababni so‘rash |
| Yo‘qotib bo‘lmaydi | R 1–2, F 5, M 5 | Eng qimmatli, lekin ketyapti | Menejer qo‘ng‘irog‘i, maxsus taklif |
| Uxlayotgan | R 1–2, F 1–2 | Bir-ikki marta kelgan va unutgan | Kam chastotali qaytarish kampaniyasi yoki tinch qo‘yish |

Bu nomlar universal standart emas, ularni o‘z jamoangiz tilida o‘zgartirsangiz bo‘ladi. Muhimi — har bir segment uchun bitta aniq maqsad bo‘lsin.

## Har bir segmentga nima va qanday yuborish

Bu yerda eng katta xato — hammaga bir xil chegirma yuborish. Chempionlar chegirmasiz ham sotib oladi, ularga chegirma berish — marjani tashlab yuborish. Ularga ko‘proq e’tibor kerak: yangi kolleksiyani birinchi ko‘rish, yopiq tadbirga taklif, do‘stini olib kelish imkoniyati. Eng katta mijozlar bilan alohida ishlash haqida — [VIP mijozlar: kimni tanlash, shaxsiy menejer va imtiyozlar](/blog/vip-mijozlar/).

«Xavf ostida» va «Yo‘qotib bo‘lmaydi» segmentlari — eng tez pul qaytaradigan joy. Bu odamlar sizni biladi va ishonadi, ular faqat nimadir sababli to‘xtagan: narx, xizmat, raqib yoki shunchaki unutish. Ularga avval savol bering, keyin taklif qiling. Qayta faollashtirish bo‘yicha batafsil reja — [Mijozlarni qayta faollashtirish: eski lidlar va ketgan xaridorlar](/blog/mijozlarni-qayta-faollashtirish/).

«Yangi» va «Istiqbolli» segmentlarda asosiy vazifa — ikkinchi va uchinchi xarid. Birinchi xariddan keyin ikkinchisiga o‘tish odatda eng qiyin bosqich, shuning uchun bu yerdagi xabar chegirma emas, foyda bo‘lishi kerak: mahsulotdan qanday foydalanish, qachon yangilash kerakligi.

«Uxlayotgan» segment ko‘pincha bazaning eng katta qismi. Unga tez-tez yozish — bloklar va shikoyatlar sababi. Bu segmentga oyiga ko‘pi bilan bitta xabar yuboring, ikki kampaniyadan keyin javob bermaganlarni faol ro‘yxatdan chiqaring. Bot orqali yozish qoidalari — [Telegram botda rassilka: mijoz bloklamasligi uchun 7 qoida](/blog/telegram-bot-rassilka-qoidalari/).

## Ishlangan misol

Shartli misol: kosmetika do‘koni, bazada 2 400 mijoz, tahlil sanasi 1-dekabr. Yuqoridagi chegaralar bo‘yicha 8 ta mijoz shunday ball oladi:

| Mijoz | Oxirgi xarid (kun) | Xaridlar | Summa (ming so‘m) | R-F-M | Segment |
|---|---|---|---|---|---|
| A | 12 | 9 | 4 200 | 5-5-5 | Chempion |
| B | 45 | 2 | 1 100 | 4-2-3 | Istiqbolli |
| C | 150 | 6 | 2 400 | 2-4-4 | Xavf ostida |
| D | 20 | 1 | 250 | 5-1-1 | Yangi |
| E | 300 | 1 | 180 | 1-1-1 | Uxlayotgan |
| F | 95 | 2 | 600 | 3-2-2 | E’tibor kerak |
| G | 210 | 10 | 5 100 | 2-5-5 | Yo‘qotib bo‘lmaydi |
| H | 35 | 3 | 900 | 4-3-3 | Sodiq |

Butun bazada taqsimot shunday chiqdi (shartli misol): chempionlar 6%, sodiqlar 14%, istiqbolli 12%, yangi 10%, e’tibor kerak 15%, xavf ostida 11%, yo‘qotib bo‘lmaydi 2%, uxlayotgan 30%.

Endi hisob. «Xavf ostida» segmentida 264 kishi (2 400 × 11%). Ularga shaxsiy xabar yuborildi: «Sizni ancha vaqtdan beri ko‘rmadik, nima o‘zgardi?» va keyingi xarid uchun kichik sovg‘a. Agar 15% qaytsa, bu 40 ta xarid. O‘rtacha chek 450 ming so‘m bo‘lsa, 40 × 450 000 = **18 mln so‘m** tushum, reklamaga bir so‘m ham sarflamasdan. Xuddi shu xabar butun bazaga yuborilganda esa javob ulushi ancha past bo‘lardi va «uxlayotgan» 720 kishining bir qismi botni bloklardi.

«Yo‘qotib bo‘lmaydi» segmentida esa atigi 48 kishi. Ular uchun rassilka emas, menejerning shaxsiy qo‘ng‘irog‘i to‘g‘ri: 48 ta qo‘ng‘iroq — bir kunlik ish, lekin har bir qaytgan mijoz yiliga millionlab so‘m olib keladi.

## Keng tarqalgan xatolar

- **Bir marta qilib, unutish.** RFM — surat, film emas. Uni har oy yangilang, aks holda «yangi» mijoz uch oydan keyin ham «yangi» bo‘lib qoladi.
- **Barcha nishalar uchun bir xil chegaralar.** Recency chegarasi xarid siklidan kelib chiqishi kerak.
- **Segmentni ko‘rib, harakat qilmaslik.** Har bir segment uchun egasi, xabar va o‘lchov bo‘lishi kerak, aks holda jadval chiroyli hisobotligicha qoladi.
- **Natijani o‘lchamaslik.** Har kampaniyada nazorat guruhini qoldiring: segmentning 10% iga hech narsa yubormang va qaytish ulushini taqqoslang. Shunda xabar haqiqatan ishladimi yoki odamlar baribir qaytardimi — bilasiz.
- **Faqat summaga qarash.** Katta, lekin bir martalik B2B buyurtma bitta mijozni chempion qilib ko‘rsatishi mumkin. Bunday holatlarni alohida belgilang.

## Savol-javob

### RFM uchun bazada kamida nechta mijoz bo‘lishi kerak?

Qat’iy chegara yo‘q, lekin bir necha yuz mijozdan kam bo‘lsa, segmentlar juda kichik chiqadi va har bir mijozni qo‘lda ko‘rib chiqish osonroq. Bir necha yuzdan boshlab RFM vaqtni tejaydi, minglab mijozda esa usiz ishlash qiyin.

### Xizmat biznesi (klinika, salon) uchun ham ishlaydimi?

Ha, buyurtma o‘rniga tashrif yoki to‘lov olinadi. Faqat Recency chegaralarini xizmat sikliga moslang: soch turmagi uchun 30–45 kun, stomatologik ko‘rik uchun yarim yil.

### RFM va kogorta tahlilining farqi nima?

Kogorta tahlili mijozlar guruhi vaqt o‘tishi bilan qanday qaytishini ko‘rsatadi, ya’ni biznes darajasidagi savolga javob beradi. RFM esa har bir mijozni hozirgi holatiga qarab guruhlaydi, ya’ni «bugun kimga nima yozaman» degan savolga javob beradi.

### Qaysi xabar kanalini tanlash kerak?

Mijoz rozilik bergan va javob beradigan kanalni. Ko‘p bizneslarda bu Telegram bot va qo‘ng‘iroq. Qimmatli segmentlar uchun shaxsiy aloqa, katta va arzon segmentlar uchun avtomatik xabar mos.

## Xulosa

RFM tahlil bazangizni bitta ro‘yxatdan bir nechta aniq guruhga aylantiradi va har biriga o‘z xabarini berish imkonini beradi. Uni Google Sheets’da bir kechada qurish mumkin, keyin esa har oy yangilash kifoya. Eng tez natija odatda «xavf ostida» va «yo‘qotib bo‘lmaydi» segmentlaridan keladi. Agar bazangiz ichida qancha pul yotganini ko‘rmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — raqamlaringizni birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Mijozlar bazasini segmentlash: CRM maydonlari va 6 segment](/blog/mijozlar-bazasini-segmentlash/)
- [Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish](/blog/kogorta-tahlili/)
- [Takroriy sotuv va LTV: mavjud mijozlardan ko‘proq daromad](/blog/takroriy-sotuv-ltv/)
