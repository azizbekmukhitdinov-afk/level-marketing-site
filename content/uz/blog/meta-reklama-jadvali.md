---
title: Meta reklama jadvali: tunda reklamani o‘chirish kerakmi
description: Meta’da reklamani soat bo‘yicha ko‘rsatish: lifetime byudjet sharti, jadval sozlash, operator ish vaqtiga qarab tunda reklamani qachon o‘chirish va qachon qoldirish.
date: 2026-12-01
slug: meta-reklama-jadvali
type: article
tags: meta ads, target reklama, reklama byudjeti, lidlar
key: meta-reklama-jadvali
rubric: target
---

Ko‘p tadbirkorlar bir xil savolni beradi: «Operatorlar 9:00 dan 19:00 gacha ishlaydi, tunda reklamaga pul to‘lashning nima keragi bor?» Meta’da reklamani faqat tanlangan soatlarda ko‘rsatish imkoni bor, lekin u har doim ham foyda bermaydi. Quyida jadval qanday ishlashi, qanday cheklovlari borligi va tunda reklamani qachon o‘chirish kerakligini raqamlar bilan ko‘rib chiqamiz.

## Reklama jadvali nima

Reklama jadvali (dayparting) — ad set’ni haftaning ma’lum kunlari va soatlarida ko‘rsatish sozlamasi. Masalan, faqat dushanbadan shanbagacha, 08:00 dan 22:00 gacha. Qolgan vaqtda reklama ko‘rsatilmaydi va pul sarflanmaydi.

Meta’ning texnik hujjatlarida uchta muhim qoida bor ([Meta for Developers: pacing and scheduling](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/pacing-and-scheduling)):

- jadval **faqat lifetime (butun davr uchun) byudjet** bilan ishlaydi, kunlik byudjet bilan emas;
- vaqt bloklari butun soatlardan iborat va kamida bir soat bo‘ladi;
- jadval reklama kabinetining emas, **auditoriyaning vaqt zonasi** bo‘yicha qo‘llanadi.

O‘zbekiston bitta vaqt zonasida, shuning uchun ichki auditoriya uchun oxirgi qoida muammo tug‘dirmaydi. Lekin Rossiya yoki Koreyadagi vatandoshlarga reklama qilsangiz, «09:00» har bir mamlakatda mahalliy vaqt bo‘yicha boshlanadi va operatorlaringiz ish vaqtiga to‘g‘ri kelmasligi mumkin.

## Qanday sozlanadi

1. Ad set darajasida byudjet turini «Lifetime» (butun davr) qilib tanlang va boshlanish hamda tugash sanasini belgilang.
2. «Budget scheduling» yoki «Ad scheduling» bo‘limida «Reklamani jadval bo‘yicha ko‘rsatish» variantini yoqing.
3. Jadvalda kunlar va soatlarni belgilang.
4. Vaqt zonasi tanlovini tekshiring: auditoriya vaqti yoki kabinet vaqti.

Interfeys nomlari tez-tez o‘zgaradi, shuning uchun aniq menyu yo‘lini Ads Manager’ning o‘zida tekshiring. Muhimi — kunlik byudjetli ad set’da bu tanlov umuman ko‘rinmaydi.

## Nega tunda o‘chirish har doim ham to‘g‘ri emas

Tunda reklamani o‘chirish mantiqiy tuyuladi: «hech kim javob bermaydi, demak pul behuda». Ammo uchta narsa hisobga olinmaydi.

**Kechqurun — eng faol vaqt.** Ko‘p odam ish va oilaviy ishlardan keyin, 21:00 dan 00:00 gacha telefonda o‘tiradi. Agar reklama 19:00 da o‘chsa, aynan shu soatlarni yo‘qotasiz.

**Lid forma kutib tura oladi.** Forma to‘ldirgan odam darhol javob kutmaydi, ertalab qo‘ng‘iroq qilish ko‘pincha normal. Xabar yozgan odam esa jonli suhbat kutadi — ikki format uchun qaror turlicha.

**Kamroq soat — kamroq ma’lumot.** Jadval ko‘rsatish vaqtini qisqartiradi, algoritm esa natijalar soni bilan o‘rganadi. Kichik byudjetda bu ad set’ni [Learning limited nima: Meta reklamasi nega beqaror ishlaydi](/blog/learning-limited-meta/) holatiga tushirishi mumkin. Bundan tashqari, cheklangan soatlarda auksionda raqobat kuchliroq bo‘lib, ko‘rsatish narxi oshishi mumkin.

## Qaror jadvali: format va operator ish vaqti

| Reklama formati | Operator faqat kunduzi | Operator kechgacha (22:00–23:00) | Kecha-kunduz javob (bot + navbatchi) |
|---|---|---|---|
| Lid forma | 01:00–07:00 ni sinov sifatida o‘chirish, qolganini qoldirish | 24/7 qoldirish | 24/7 |
| Direct / WhatsApp xabar | 23:00–08:00 ni o‘chirish yoki avtojavob bilan qoldirish | 00:00–08:00 ni o‘chirish | 24/7 |
| Qo‘ng‘iroq tugmasi | Faqat ish vaqtida | Faqat ish vaqtida | Faqat ish vaqtida |
| Sayt orqali buyurtma | 24/7 | 24/7 | 24/7 |

Qo‘ng‘iroq tugmasi — yagona holat, unda jadval deyarli har doim kerak: hech kim ko‘tarmagan qo‘ng‘iroq — yo‘qotilgan pul va asabiylashgan mijoz. Sayt orqali onlayn buyurtmada esa tungi xarid ham xarid, uni o‘chirishga sabab yo‘q.

## Ma’lumot bilan qaror qilish

Taxmin o‘rniga o‘z raqamlaringizga qarang. Ads Manager’da «Breakdown» menyusida vaqt bo‘yicha bo‘lish (soat bo‘yicha, ko‘ruvchining vaqt zonasida) bor. Lekin u faqat kabinetdagi lidlarni ko‘rsatadi. Asosiy savol esa boshqa: **tungi lidlar sotuvga qanchalik aylanadi?** Buning uchun CRM’da lid kelgan vaqtni saqlang va oy oxirida uch guruhga bo‘ling: kunduzgi, kechki va tungi.

### Shartli misol

Quyidagi raqamlar — shartli misol. O‘quv markazi lid formaga oyiga 6 000 000 so‘m sarflaydi, menejerlar 09:00–19:00 ishlaydi.

| Vaqt oralig‘i | Byudjet, so‘m | Lidlar | Lid narxi, so‘m | Sinov darsiga kelganlar | Sotuvlar | Bitta sotuv narxi, so‘m |
|---|---|---|---|---|---|---|
| 07:00–19:00 | 3 000 000 | 100 | 30 000 | 30 | 12 | 250 000 |
| 19:00–01:00 | 2 100 000 | 84 | 25 000 | 21 | 8 | 262 500 |
| 01:00–07:00 | 900 000 | 30 | 30 000 | 3 | 1 | 900 000 |

Xulosa: kechki lidlar arzonroq va sotuv narxi deyarli kunduzgidek — ularni o‘chirish xato bo‘lardi. Tungi 01:00–07:00 dagi lidlar esa sotuvni uch barobardan ko‘proq qimmatlashtiradi. Bu soatlarni o‘chirib, 900 000 so‘mni kunduzgi va kechki soatlarga taqsimlash mantiqiy. Bitta oyning raqamiga tayanmang: qarorni kamida 4–6 haftalik ma’lumot bilan qabul qiling.

Agar tungi soatlarni o‘chirgandan keyin umumiy sotuv narxi pasaymasa, avvalgi sozlamaga qayting: demak, algoritm o‘sha odamlarni boshqa vaqtga ko‘chirgan, tejash esa bo‘lmagan. Bunday qaytish — testning normal qismi, xato emas.

Muhim: tungi lidlarning yomon natijasi ba’zan reklamaning emas, javobning muammosi. Agar tungi lidga ertalab 11:00 da qo‘ng‘iroq qilinsa, odam allaqachon boshqa joyga yozgan bo‘ladi. Avval qo‘ng‘iroqni 09:00 ga ko‘chiring, keyin yana o‘lchang. Javob tezligi sotuvga qanday ta’sir qilishi haqida — [Arizaga javob berish tezligi sotuvga qanday ta'sir qiladi](/blog/arizaga-javob-tezligi/).

## Jadvalning kamchiliklari va muqobillari

Lifetime byudjet talabi har kimga ham qulay emas. Byudjetni har kuni o‘zgartirib bo‘lmaydi, kampaniyaning tugash sanasi bo‘lishi kerak, oy o‘rtasida o‘zgartirishlar esa sarf tezligini buzadi. Shuning uchun uchta muqobil bor.

**1. Reklamani 24/7 qoldirib, tungi oqimni boshqarish.** Kechasi avtomatik salomlashuv yozing: «Rahmat! Menejerimiz ertalab 09:00 da bog‘lanadi». Ertalab birinchi soatni tungi lidlarga ajrating. Avtomatik javoblarni sozlash — [Meta Business Suite’da avtomatik javoblar: biznes uchun sozlash](/blog/meta-business-suite-avtomatik-javoblar/).

**2. Avtomatik qoidalar.** Ads Manager’dagi qoidalar o‘z jadvali bo‘yicha ishga tushishi va ad set’larni to‘xtatishi mumkin; Meta API hujjatlarida qoidalarni maxsus jadval bo‘yicha ishga tushirish va «PAUSE» amali tasvirlangan ([Meta for Developers: schedule based rules](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-rules/guides/scheduled-based-rules)). Bu yo‘l kunlik byudjetni saqlaydi, lekin har kuni yoqish-o‘chirish natijalarni beqaror qilishi mumkin — avval bitta ad set’da sinab ko‘ring.

**3. Formatni almashtirish.** Kunduzi xabar kampaniyasi, kechasi lid forma. Shunda tungi qiziqish yo‘qolmaydi, operator esa ertalab tayyor ro‘yxat bilan ishlaydi.

## Ko‘p uchraydigan xatolar

- **Reklamani qo‘lda yoqib-o‘chirish.** Har kuni kechqurun pauza va ertalab qayta yoqish — unutish oson, algoritm esa beqaror ishlaydi.
- **Kechki soatlarni ham kesib tashlash.** 19:00 da o‘chirilgan reklama eng faol auditoriyani yo‘qotadi.
- **Kabinetdagi lid narxiga qarab qaror qilish.** Tungi lidlar arzon bo‘lishi mumkin, lekin sotuvga aylanmasa, ular qimmat.
- **Jadvalni juda tor qilish.** Kuniga 4–5 soat ko‘rsatiladigan kichik byudjetli ad set ko‘pincha umuman sarflanmaydi. Bunday holatda sabablarni [Reklama byudjeti sarflanmayapti: 6 sabab va tekshiruv ro‘yxati](/blog/reklama-byudjeti-sarflanmayapti/) maqolasidan tekshiring.
- **Kech javob berilgan lidlarni tashlab yuborish.** Ularni qaytarish mumkin — [Kech javob berilgan mijozni qaytarish: uzr va 3 shablon](/blog/kech-javob-berilgan-mijozni-qaytarish/).

## Savol-javob

### Kunlik byudjet bilan jadval qo‘yish mumkinmi?

Ads Manager’ning standart jadval funksiyasi faqat lifetime byudjet bilan ishlaydi. Kunlik byudjetda avtomatik qoidalar orqali ad set’ni ma’lum soatlarda to‘xtatish mumkin, lekin bu boshqa mexanizm.

### Jadval learning bosqichini qayta boshlaydimi?

Jadvalni o‘zgartirish ad set sozlamasini o‘zgartirish hisoblanadi, shuning uchun uni tez-tez almashtirmang. Jadvalni kampaniya boshida bir marta to‘g‘ri qo‘ygan ma’qul.

### Dam olish kunlari reklamani o‘chirish kerakmi?

Faqat menejerlar umuman ishlamasa va siz xabar yoki qo‘ng‘iroq formatini ishlatsangiz. Lid forma va sayt orqali buyurtmalar uchun dam olish kunlari ko‘pincha yaxshi natija beradi — CRM’dagi raqamlaringizga qarang.

### Qancha vaqt sinash kerak?

Kamida 4 hafta, har bir vaqt oralig‘ida kamida 20–30 ta lid to‘planguncha. Undan kam ma’lumot bilan qilingan xulosa tasodifiy bo‘ladi.

## Xulosa

Tunda reklamani o‘chirish — kabinet sozlamasi emas, biznes qarori. Kechki soatlarni deyarli har doim qoldiring, chuqur tunni esa faqat CRM’dagi sotuv ma’lumoti yomon natija ko‘rsatsa o‘chiring. Qo‘ng‘iroq tugmasi — jadval aniq kerak bo‘lgan yagona format. Reklamangiz qaysi soatlarda pul ishlab, qaysi soatlarda yo‘qotayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Arizaga javob berish tezligi sotuvga qanday ta'sir qiladi](/blog/arizaga-javob-tezligi/)
- [Learning limited nima: Meta reklamasi nega beqaror ishlaydi](/blog/learning-limited-meta/)
- [Reklama byudjeti sarflanmayapti: 6 sabab va tekshiruv ro‘yxati](/blog/reklama-byudjeti-sarflanmayapti/)
