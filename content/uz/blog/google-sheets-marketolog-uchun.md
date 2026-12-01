---
title: Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita
description: SUMIFS, pivot jadval, QUERY, IMPORTRANGE, ma’lumot tekshiruvi va shartli formatlash — hammasi bitta lidlar jadvali ustida, formulalar va oylik hisobot misoli bilan.
date: 2026-12-01
slug: google-sheets-marketolog-uchun
type: article
tags: Google Sheets, marketing analitika, lidlar, hisobot, formulalar
key: google-sheets-marketolog-uchun
rubric: biznes
---

O‘zbekistondagi kichik bizneslarning ko‘pchiligi lidlarni allaqachon jadvalda yuritadi, lekin bu jadval savollarga javob bermaydi. U shunchaki ismlar va telefon raqamlari ro‘yxati, har oy kimdir sotuvlarni qo‘lda sanab chiqadi. Buni tuzatish uchun ellikta funksiya kerak emas. To‘g‘ri tuzilgan bitta lidlar jadvali atrofidagi oltita vosita marketolog va biznes egasi ko‘rishi kerak bo‘lgan deyarli hamma narsani qamrab oladi.

## O‘nta varaq emas, bitta jadvaldan boshlang

Quyidagi barcha formulalar bitta qoidaga tayanadi: bitta qator — bitta lid, va barcha lidlar bitta varaqda turadi. Har oy yoki har menejer uchun alohida varaq chiroyli ko‘rinadi, lekin oylar kesimidagi har qanday umumiy hisobotni qo‘l mehnatiga aylantiradi.

«Lidlar» varag‘ining minimal tuzilmasi:

| Ustun | Maydon | Format | Nega kerak |
|---|---|---|---|
| A | Sana | Matn emas, sana | Oy va hafta bo‘yicha guruhlash |
| B | Lid ID | Takrorlanmas raqam | Dublsiz sanash |
| C | Ism | Matn | Aloqa |
| D | Telefon | Matn, bitta formatda | Qayta murojaat qilganlarni topish |
| E | Manba | Ochiladigan ro‘yxat | Kanal bo‘yicha lid va sotuv |
| F | Kampaniya | Matn yoki UTM qiymati | Kanal ichida reklamalarni solishtirish |
| G | Menejer | Ochiladigan ro‘yxat | Yuklama va menejer konversiyasi |
| H | Status | Ochiladigan ro‘yxat | Voronka bosqichlari |
| I | Bitim summasi | Raqam, valyuta so‘zisiz | Tushum |
| J | Yopilish sanasi | Sana | Sotuv sikli va kogortalar |

Jadvalni yaroqli saqlaydigan uchta odat: bitta sarlavha qatori, birlashtirilgan katakchalar yo‘q, ma’lumot ichida oraliq jamlar yo‘q. Jamlar alohida varaqda bo‘ladi. Statuslarni aniqlashda yordam kerak bo‘lsa, [CRM’da lid statuslari](/blog/crm-lid-statuslari/) maqolasini ko‘ring.

## 1-vosita. Ma’lumot tekshiruvi: tartibsizlikni kiritishda to‘xtatish

Oylik hisobot noto‘g‘ri chiqishining eng ko‘p uchraydigan sababi buzilgan formula emas. Sababi — manba ustunida «Instagram», «instagram», «Insta», «IG» va «inst reklama» yonma-yon turgani. «Instagram» so‘zini sanaydigan formula qolgan to‘rttasini o‘tkazib yuboradi.

Ma’lumot tekshiruvi (Data → Data validation) ustunni ochiladigan ro‘yxatga aylantiradi. Ruxsat etilgan qiymatlarni alohida «Ro‘yxatlar» varag‘ida saqlang, qoidani shu diapazonga bog‘lang va «Reject the input» variantini tanlang — shunda hech kim yangi yozilishni kirita olmaydi. Kamida Manba, Menejer va Status ustunlari uchun shunday qiling.

Manba qiymatlari UTM belgilarida ishlatadigan nomlaringiz bilan bir xil bo‘lishi kerak — shunda sayt, reklama kabineti va jadval bir tilda gapiradi. Bu haqida batafsil: [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/).

## 2-vosita. COUNTIFS va SUMIFS: manbalar bo‘yicha oylik jadval

«Hisobot» varag‘ini yarating. A ustuniga manbalarni (o‘sha «Ro‘yxatlar» varag‘idan), 1-qatorga har oyning birinchi kunini yozing (B1 = 01.11.2026, C1 = 01.12.2026 va hokazo). Keyin:

- oy bo‘yicha manbadagi lidlar: `=COUNTIFS(Leads!$E:$E, $A2, Leads!$A:$A, ">="&B$1, Leads!$A:$A, "<"&EDATE(B$1,1))`
- sotuvlar: `Leads!$H:$H, "Sale"` shartini qo‘shing (statusingiz qanday nomlangan bo‘lsa, shuni yozing)
- tushum: `=SUMIFS(Leads!$I:$I, Leads!$E:$E, $A2, Leads!$H:$H, "Sale", Leads!$J:$J, ">="&B$1, Leads!$J:$J, "<"&EDATE(B$1,1))`

E’tibor bering: tushum yopilish sanasi bo‘yicha, lidlar esa lid sanasi bo‘yicha filtrlanadi. Ularni aralashtirib yuborish — hisobot «o‘tgan oydan ko‘proq sotuv» ko‘rsatishining klassik sababi, holbuki jamoa shunchaki eski lidlarni yopgan bo‘ladi.

Alohida qatorlar blokiga har bir manba bo‘yicha reklama xarajatini qo‘shing — shunda CPL va CAC’ni to‘g‘ridan-to‘g‘ri hisobotda hisoblash mumkin.

### Ishlangan misol (shartli misol)

| Manba | Xarajat, so‘m | Lidlar | Sotuvlar | Tushum, so‘m | CPL | CAC | Bir lidga tushum |
|---|---|---|---|---|---|---|---|
| Instagram reklama | 18 900 000 | 420 | 38 | 136 800 000 | 45 000 | 497 368 | 325 714 |
| Google qidiruv | 9 600 000 | 120 | 19 | 85 500 000 | 80 000 | 505 263 | 712 500 |
| Telegram kanal | 4 000 000 | 50 | 3 | 9 000 000 | 80 000 | 1 333 333 | 180 000 |

Faqat CPL’ga qarasangiz, Instagram aniq g‘olib. Bir lidga tushumga qarasangiz, Google qidiruv har bir liddan ikki baravar ko‘p pul olib keladi, CAC esa deyarli bir xil. Telegram kanal ikkala ko‘rsatkichda ham yutqazadi. Manbalar bo‘yicha jadval aynan shunday xulosani yaqqol ko‘rsatadi, ismlar ro‘yxati esa uni yashiradi. Bu ko‘rsatkichlar formulalari: [Mijoz jalb qilish narxi (CAC): qanday hisoblash va qanday kamaytirish](/blog/mijoz-jalb-qilish-narxi-cac/).

## 3-vosita. Pivot jadval: savol hali noma’lum bo‘lganda

COUNTIFS qat’iy oylik hisobot uchun yaxshi. Biznes egasi yangi savol bersa — «Google lidlarini qaysi menejer yaxshiroq yopadi?» — pivot jadval bir daqiqada javob beradi.

«Lidlar» varag‘ining A:J ustunlarini belgilang, Insert → Pivot table ni tanlang, keyin:

- Rows: Manba; Columns: Menejer;
- Values: Lid ID, COUNTA bo‘yicha jamlangan;
- Filter: ikkinchi pivotda Status = Sotuv, so‘ng ikkalasini solishtiring.

Ikkita amaliy maslahat. A1:J500 kabi qat’iy diapazon emas, butun ustunlarni (A:J) oling — shunda yangi qatorlar avtomatik qo‘shiladi. Oy bo‘yicha guruhlash uchun pivot qatoridagi sanaga sichqonchaning o‘ng tugmasi bilan bosing va «yil-oy» kabi sana guruhini tanlang.

## 4-vosita. QUERY: bitta formula bilan jonli filtrlangan ko‘rinish

QUERY katakcha ichida kichik ma’lumotlar bazasi so‘rovini yozish imkonini beradi. Sintaksis `QUERY(data, query, [headers])` — [Google Docs yordamidagi QUERY sahifasida](https://support.google.com/docs/answer/3093343) tavsiflangan.

Odatiy marketing xulosasi bitta formulaga sig‘adi:

`=QUERY(Leads!A:J, "select E, count(B), sum(I) where H = 'Sale' group by E order by sum(I) desc", 1)`

Bu manbalar, sotuvlar soni va tushumni qaytaradi, tushum bo‘yicha saralangan holda. Matn qiymatlari bitta qo‘shtirnoqqa olinadi, ustun harflari esa manba diapazoniga ishora qiladi.

Bitta tuzoqni bilish kerak. Google yordamiga ko‘ra, ustunda aralash turdagi qiymatlar bo‘lsa, ko‘pchilik turi ustun turini belgilaydi, qolgan qiymatlar esa bo‘sh (null) deb hisoblanadi. Agar bir nechta bitim summasi 1200000 o‘rniga «1,2 mln» deb yozilgan bo‘lsa, QUERY ularni jimgina e’tiborsiz qoldiradi. I ustunidagi ma’lumot tekshiruvi (faqat raqamlar) bunga yo‘l qo‘ymaydi.

## 5-vosita. IMPORTRANGE: bitta egalik fayli, bir nechta ishchi fayl

Amalda marketolog reklama xarajatini bitta faylda yuritadi, sotuv menejerlari boshqasida ishlaydi, biznes egasi esa bitta umumiy hisobot istaydi. IMPORTRANGE boshqa jadvaldan diapazonni tortib oladi: `=IMPORTRANGE("fayl URL", "Spend!A:D")`.

[IMPORTRANGE yordam sahifasiga](https://support.google.com/docs/answer/3093340) ko‘ra bilish kerak bo‘lgan narsalar:

- birinchi marta qabul qiluvchi jadval varaqlarni ulashni so‘raydigan xato ko‘rsatadi, siz «Allow access» tugmasini bosasiz;
- har bir so‘rovda qabul qilinadigan ma’lumot 10 MB bilan cheklangan, shuning uchun imkon qadar xom tarixni emas, xulosalarni import qiling;
- hujjat ochiq turganda import yangilanishlarni har soatda tekshiradi.

Yaxshi usul — uni QUERY ichiga o‘rash: `=QUERY(IMPORTRANGE(url, "Spend!A:D"), "select Col1, sum(Col4) group by Col1", 1)`. Import qilingan diapazon ichida ustunlarga Col1, Col2 va hokazo deb murojaat qilinadi.

## 6-vosita. Shartli formatlash: muammolarni ko‘rinadigan qilish

Hech kim qaramaydigan hisobot foyda bermaydi. Shartli formatlash (Format → Conditional formatting) harakat talab qiladigan katakchalarni bo‘yaydi. «Custom formula is» orqali qo‘yishga arziydigan uchta qoida:

- bir kundan ortiq aloqasiz qolgan yangi lid: `=AND($H2="New", TODAY()-$A2>1)` → qizil;
- manbasi bo‘sh lid: `=AND($B2<>"", $E2="")` → sariq;
- hisobotda CPL chegaradan yuqori, masalan 70 000 so‘mdan oshsa → to‘q sariq.

Birinchi qoidaning o‘zi ko‘pincha butun ishning xarajatini qoplaydi: qizil qator — sovib borayotgan lid. Tezlik nega muhimligi haqida: [Arizaga javob berish tezligi sotuvga qanday ta'sir qiladi](/blog/arizaga-javob-tezligi/).

## Ko‘p uchraydigan xatolar

| Xato | Belgisi | Yechim |
|---|---|---|
| Sanalar matn sifatida yozilgan | Oylar guruhlanmaydi, COUNTIFS 0 qaytaradi | A ustunini sana formatiga o‘tkazing, matnli sanalarni qayta kiriting |
| Manba erkin matnda | «Boshqa» har oy o‘sadi | «Reject the input» bilan ochiladigan ro‘yxat |
| Summalar so‘z bilan | Tushum haqiqatdan past | I ustunida faqat raqamlar |
| Har oyga alohida varaq | Yillik xulosa bir kun oladi | Bitta «Lidlar» varag‘i, sana bo‘yicha filtr |
| Formulalarni hamma tahrirlay oladi | Hisobot jimgina buziladi | «Hisobot» varag‘ini himoyalang |

Formulalarni yordamchi bilan yozishni afzal ko‘rsangiz, [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) maqolasini ko‘ring, lekin har bir formulani qo‘lda sanash mumkin bo‘lgan bir necha qatorda tekshiring.

## Savol-javob

### Jadval yetarlimi yoki CRM kerakmi?

Oyiga bir necha yuz lid va ikki-uch menejergacha yaxshi tuzilgan jadval ishlaydi. Menejerlar vazifa va eslatmalarni yo‘qota boshlasa yoki qo‘ng‘iroq yozuvlari kerak bo‘lsa, keyingi qadam — CRM. Maydonlar o‘sha-o‘sha qoladi, shuning uchun jadval ustidagi mehnat behuda ketmaydi — [CRM’dagi marketing hisobotlari](/blog/crm-marketing-hisobotlari/) maqolasini ko‘ring.

### Jadvalni kim tahrirlashi mumkin?

Menejerlar faqat o‘z ishchi ustunlarini (status, summa, yopilish sanasi) tahrirlaydi. Marketolog «Ro‘yxatlar» varag‘i va xarajat ma’lumotlari uchun javob beradi. «Hisobot» varag‘i himoyalangan, formulalarni faqat bitta odam o‘zgartiradi.

### Hisobotni qanchalik tez-tez yangilash kerak?

Formulalar butun ustunlarga ishora qilsa, hisobot o‘zi yangilanadi. Inson qismi haftalik: har bir lidda manba va status borligini tekshirish va qizil qatorlarga qarash.

### Buni biznes egasiga dashboard sifatida ko‘rsatsa bo‘ladimi?

Ha. Grafiklar bilan xulosa varag‘ini yarating yoki jadvalni Looker Studio’ga ulang — [Looker Studio’da hisobot](/blog/looker-studio-hisobot/) maqolasini ko‘ring.

## Xulosa

Oltita vosita yetarli: toza kiritish uchun ma’lumot tekshiruvi, oylik jadval uchun COUNTIFS va SUMIFS, yangi savollar uchun pivot jadval, filtrlangan ko‘rinish uchun QUERY, fayllarni birlashtirish uchun IMPORTRANGE va harakat talab qiladigan joyni ko‘rish uchun shartli formatlash. Ularning hammasi faqat lidlar bitta tuzilgan jadvalda yashasa ishlaydi. Lidlaringiz va reklama xarajatingiz qanday hisobga olinayotganiga ikkinchi nazar kerak bo‘lsa, Level Marketing bepul audit taklif qiladi.

## Shu mavzuda yana

- [Marketing dashboard: biznes egasi uchun bir sahifalik panel](/blog/marketing-dashboard/)
- [Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish](/blog/kogorta-tahlili/)
- [RFM tahlil: Google Sheets’da mijozlarni 1–5 ball bilan baholash](/blog/rfm-tahlil/)
