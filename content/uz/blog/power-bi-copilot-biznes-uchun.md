---
title: Power BI Copilot nima: talablar, narx va 3 ta biznes vazifa
description: Power BI Copilot nima, 2026-yil dekabr narxlari, qaysi litsenziya va sig‘im kerak, til cheklovi; savdo dashboardi, reklama va CRM hisoboti, ma’lumot modeli minimumi va namuna.
date: 2026-12-12
slug: power-bi-copilot-biznes-uchun
type: article
tags: power bi, copilot, dashboard, hisobot, ai vositalari
key: power-bi-copilot-biznes-uchun
rubric: biznes
---

Power BI Copilot — bu Microsoft Power BI ichidagi sun’iy intellekt yordamchisi: u hisobot sahifasini yaratadi, hisobot bo‘yicha savollarga javob beradi, qisqacha xulosa yozadi va DAX formulasini tuzishga yordam beradi. Muhim shart: Copilot faqat to‘lanadigan Fabric sig‘imi (F2 va undan yuqori) yoki Power BI Premium (P1 va undan yuqori) bilan ishlaydi, Pro litsenziya o‘zi yetmaydi. Narxlar 2026-yil dekabr holatiga keltirilgan.

## Power BI nima va Copilot unga nimani qo‘shadi

Power BI — Excel, CRM va boshqa manbalardagi raqamlarni diagramma va jadvallarga aylantiradigan Microsoft dasturi. Windows uchun Power BI Desktop bepul yuklab olinadi: unda hisobotni o‘zingiz tuzasiz, so‘ng Power BI xizmatida (onlayn) boshqalar bilan ulashasiz.

Copilot — shu dasturdagi AI qismi. Microsoft hujjatiga (learn.microsoft.com, “Copilot for Power BI overview”) ko‘ra u quyidagilarni qila oladi:

- hisobot panelida (Copilot pane) ochiq hisobot bo‘yicha savolga javob berish va xulosa chiqarish;
- hisobotni yaratish va tahrirlash, hisobotga xulosa matni (narrative) qo‘shish;
- DAX so‘rovlarini yozish va o‘lchovlarga tavsif qo‘shish;
- ma’lumot modeli muallifi uchun: nomlash va tuzilmadagi muammolarni topish (bu qism hozircha preview).

Bir muhim yangilik: Microsoft hujjatida mustaqil (standalone) Copilot va ilovalardagi (app-scoped) Copilot to‘xtatilishi haqida e’lon bor; hisobot ichidagi Copilot bu o‘zgarishga tegmaydi. Shuning uchun maqolada asosan hisobot ichidagi Copilot haqida yozamiz.

## Power BI Copilot talablari: qaysi litsenziya va sig‘im kerak

Bu savolga ko‘p odam adashadi. Microsoft hujjatidagi talablar:

| Talab | Tafsilot |
|---|---|
| Sig‘im | to‘lanadigan Fabric sig‘imi (F2 yoki yuqori) yoki Power BI Premium (P1 yoki yuqori); sinov (trial) sig‘imi qo‘llab-quvvatlanmaydi |
| Litsenziya | Pro yoki Premium Per User (PPU) o‘zi yetarli emas, tashkilot sig‘imi kerak |
| Admin sozlamasi | “Users can use Copilot and other features powered by Azure OpenAI” yoqilgan bo‘lishi kerak (odatda yoqilgan, admin o‘chirishi mumkin) |
| Hudud | sig‘im qo‘llab-quvvatlanadigan hududda bo‘lishi kerak |
| Maxsus bulutlar | qo‘llab-quvvatlanmaydi |

Yana bir shart: agar sig‘imingiz AQSH yoki Yevropa ma’lumot chegarasidan tashqarida bo‘lsa, Copilot odatda o‘chiq turadi va Fabric administratori ma’lumotni Azure OpenAI uchun boshqa hududda qayta ishlashga ruxsat berishi kerak. Yangi sig‘im sotib olgach, Copilot uni tanishi uchun 24 soatgacha vaqt ketishi mumkin.

Til haqida: hujjatda boshqa tillardagi so‘rovlar ba’zan o‘rinli javob qaytarishi mumkinligi, ammo ko‘p tillilik rasman qo‘llab-quvvatlanmasligi aytilgan. Demak, o‘zbekcha savol berishdan oldin uni sinab ko‘rish kerak, inglizcha so‘rov ishonchliroq.

O‘zbekistondan Fabric sig‘imi sotib olish va to‘lash imkoniyatini tasdiqlay olmadik. Va’da bermaymiz: Microsoft hisobi, to‘lov usuli va hudud mavjudligini shartnoma tuzishdan oldin tekshiring.

## Power BI narxi: Desktop, Pro, PPU va Fabric (2026-yil dekabr)

Narxlar Microsoft’ning Power BI narx sahifasidan olingan; sahifada narxlar hudud va valyutaga qarab farq qilishi mumkinligi yozilgan.

| Variant | Narx | Copilot |
|---|---|---|
| Power BI Desktop | bepul | yo‘q (sig‘im kerak) |
| Power BI Pro | $14 / foydalanuvchi / oy, yillik to‘lov | yo‘q |
| Premium Per User | $24 / foydalanuvchi / oy, yillik to‘lov | yo‘q |
| Fabric sig‘imi | o‘zgaruvchan, rasmiy kalkulyatorda hisoblanadi | bor (F2 va yuqori) |

Fabric sig‘imining aniq narxini (F2 va boshqalar) biz sahifadan ola olmadik: Azure sahifasida narx ko‘rinmadi. Hisob-kitobni Azure narx kalkulyatorida o‘z hududingiz uchun qiling.

Shartli misol, 12 oylik narx (Copilotsiz): 5 kishilik jamoa Pro olsa, $14 × 5 × 12 = $840. Copilot kerak bo‘lsa, buning ustiga Fabric sig‘imi qo‘shiladi va u odatda kichik biznes uchun sezilarli xarajat bo‘ladi. Qoida: agar sizga bir yoki ikki hisobot kerak bo‘lsa va jamoa kichik bo‘lsa, Copilot uchun alohida sig‘im sotib olish o‘zini oqlamasligi mumkin; Desktop va oddiy filtrlar yetadi.

## Power BI ma’lumot modeli: minimum, usiz Copilot adashadi

Microsoft hujjatida Copilot’dan oldin semantik modelni tayyorlash tavsiya etiladi: tayyorlanmagan modelda Copilot ma’lumotni noto‘g‘ri tushunib, umumiy yoki noaniq natija berishi mumkin. Kichik biznes uchun minimal tuzilma:

1. **Bitta fakt jadvali.** Har qator bitta voqea: lid, buyurtma yoki sotuv.
2. **Sana jadvali.** Kunlar ro‘yxati (yil, oy, hafta ustunlari bilan) va fakt jadvaliga sana ustuni orqali bog‘lanadi.
3. **Bir-ikkita ma’lumotnoma.** Masalan, “Manba” (Instagram, Google, tavsiya) va “Menejer”.
4. **Aniq nomlar.** “Summa” o‘rniga “Sotuv summasi, so‘m”, “Lid soni” o‘rniga “Yangi lidlar”.

Namuna fakt jadvali (shartli misol):

| Sana | Manba | Menejer | Holat | Xarajat, so‘m | Sotuv summasi, so‘m |
|---|---|---|---|---|---|
| 2026-12-01 | Instagram | Madina | Yangi lid | 35 000 | 0 |
| 2026-12-02 | Instagram | Madina | Sotuv | 0 | 4 800 000 |
| 2026-12-02 | Google | Jasur | Yangi lid | 52 000 | 0 |

## Level Marketing tajribasi: dashboardga qaysi raqamlar kiradi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis (targetolog, SMM, video, analitika) bor. Meta reklama kabinetlarida $600 000 dan ortiq byudjetni boshqarganmiz. Quyidagilar dashboard va hisobot tuzishda amaliy maslahatlar.

1. **Dashboardni sotuvdan emas, savoldan boshlang.** “Xarajat qancha, lid qancha, har lid qancha turdi, qo‘ng‘iroq qilindimi, kim sotuvga aylandi?” Shu zanjir uzilmasa, hisobot ishlaydi.
2. **Reklamani CRM bilan bitta jadvalda birlashtiring.** Reklama kabinetidagi lid va CRMdagi lid soni farq qilsa, birinchi bo‘lib shuni topasiz. O‘z CRM’imizdagi AI yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi; sizda ham “qo‘ng‘iroqsiz lid” ustuni bo‘lsin.
3. **Lid narxini nisha bo‘yicha o‘qing.** Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lid-forma reklamasi, sotuv emas): tibbiyotda $0,49, ta’limda $1,59, mebel va interyerda $4,39. Dashboardda “o‘rtacha lid narxi” bitta raqam bo‘lmasin: sohangiz va hudud bo‘yicha ajrating (Toshkent ta’limda $1,27, viloyatlar $2,13).
4. **Oylik hisobotni shaxsan ko‘rsating.** Biz oylik hisobotni mijoz ofisida taqdim etamiz. Dashboard hisobotni almashtirmaydi: raqam orqasidagi qarorni ham aytish kerak.

Reklama hisoboti raqamlari ro‘yxati uchun [reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/) maqolasiga qarang. Sizning dashboardingizda nima yetishmasligini bepul auditda ko‘rib chiqamiz: [ariza qoldiring](/ariza/).

## Power BI Copilot bilan 3 ta biznes vazifa

### 1. 1C yoki Excel eksportidan savdo dashboardi

Dasturingizdan savdo ro‘yxatini Excel’ga eksport qiling, Power BI Desktop’da shu faylni oching, ustun nomlarini yuqoridagi modelga moslang. Birinchi sahifa: oylik sotuv summasi, o‘rtacha chek, top 10 mahsulot, sotuvchilar kesimi. Copilot bo‘lsa, “hisobot sahifasini yarat” so‘rovi bilan boshlang va natijani qo‘lda tuzating. Qaysi ko‘rsatkichlar kerakligi uchun [tadbirkor dashbordi: butun biznes uchun 15 ko‘rsatkich](/blog/tadbirkor-dashbordi/) maqolasiga qarang.

### 2. Reklama xarajati va CRM lidlari hisoboti

Meta va Google kabinetidan kunlik xarajat va lid eksportini, CRMdan lid holatlarini oling, ikkisini sana va manba bo‘yicha bog‘lang. Natija: bir ekranda xarajat, lid, lid narxi va sotuvga aylanish. Konversiya hisobi uchun [lid nima](/blog/lid-nima/) maqolasidagi formulalardan foydalaning.

### 3. Tabiiy tilda savol berish

Hisobot panelida shunday savol berish mumkin (inglizcha ishonchliroq): “Which source brought the most sales in November, and what was the cost per lead?”. Copilot javobni hisobot modelidan oladi; agar savol modelga aloqador bo‘lmasa, u umumiy bilim asosida javob beradi, shuning uchun raqamni modelga qarab tekshiring. Bir xil savol, bir xil model va bir xil ma’lumotda 24 soat ichida keshdan qaytadi.

## Power BI Copilot best practices: 6 qoida

- So‘rovda davr, ko‘rsatkich va kesimni yozing (“noyabrda manba bo‘yicha lid soni”). So‘rov 10 000 belgigacha bo‘lishi mumkin, lekin qisqa va aniq so‘rov yaxshi ishlaydi.
- Mavzu almashganda chatni tozalang (Clear chat).
- Jadval va ustun nomlarini tushunarli qiling.
- Muhim hisobot raqamini Copilot javobiga emas, o‘lchovning formulasiga qarab tasdiqlang.
- Maxfiy ma’lumotlarni (xodim maoshlari, shartnomalar) modelga qo‘shishdan oldin kimga ko‘rinishini hal qiling.
- Privacy va xavfsizlik haqida Microsoft’ning “Privacy, security, and responsible use for Copilot in Power BI” sahifasini o‘qing.

## Qachon Looker Studio yoki Excel yetarli

| Holat | Tavsiya |
|---|---|
| Reklama hisoboti, 1–2 manba, jamoa 1–3 kishi | [Looker Studio](/blog/looker-studio-hisobot/) bepul va tez |
| Bir marta ko‘rib chiqiladigan savdo tahlili | Excel va [Copilot in Excel](/blog/excel-copilot-biznes-uchun/) |
| Ko‘p manba, katta hajm, rol bo‘yicha ruxsat | Power BI |
| Tabiiy tilda savol berish (Copilot) | Power BI + to‘lanadigan sig‘im |

Umumiy g‘oya uchun [marketing dashboard: biznes egasi uchun bir sahifalik panel](/blog/marketing-dashboard/) maqolasini ham ko‘ring.

## Savol-javob

### Power BI Copilot bepulmi?

Yo‘q. Power BI Desktop bepul, ammo Copilot to‘lanadigan Fabric sig‘imi (F2 va yuqori) yoki Premium (P1 va yuqori) talab qiladi. Pro yoki PPU litsenziyasi o‘zi yetarli emas.

### Power BI Copilot qaysi tillarda ishlaydi?

Microsoft hujjatida ko‘p tillilik rasman qo‘llab-quvvatlanmasligi, boshqa tildagi so‘rovlar esa ba’zan ishlashi aytilgan. O‘zbekcha so‘rovni oldin sinab ko‘ring; ishonchli natija uchun inglizcha yozing.

### Power BI Copilot demo qaerda ko‘rish mumkin?

Rasmiy Microsoft Learn sahifasida stsenariylar va skrinshotlar bor. O‘z ma’lumotingizda sinash uchun esa to‘lanadigan sig‘im kerak: sinov sig‘imlari Copilot uchun qo‘llab-quvvatlanmaydi.

### Power BI Copilot agent nima?

Hujjatda “report agent” (hisobotning o‘ng tomonidagi Copilot paneli) va “Power BI agent” (to‘liq ekranli, preview) tilga olinadi. Bu atamalar o‘zgarib turadi, shuning uchun joriy holatni Microsoft hujjatidan tekshiring.

## Xulosa

Power BI Copilot sifatli ma’lumot modeli va to‘lanadigan sig‘imi bor jamoalar uchun foydali; kichik biznesda ko‘pincha Looker Studio yoki Excel yetadi. Avval ma’lumot modelini (fakt jadvali va sana jadvali) tartibga keltiring, keyin Copilot haqida o‘ylang. Hisobot va dashboard bo‘yicha fikr olish uchun Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Marketing dashboard: biznes egasi uchun bir sahifalik panel](/blog/marketing-dashboard/)
- [Microsoft Copilot Excel: tarif, til va 3 ta biznes vazifa](/blog/excel-copilot-biznes-uchun/)
- [Looker Studio’da biznes egasi uchun hisobot: qadamma-qadam](/blog/looker-studio-hisobot/)
