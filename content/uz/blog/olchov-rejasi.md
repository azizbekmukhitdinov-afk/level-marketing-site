---
title: O‘lchov rejasi: reklamani ishga tushirishdan oldin 1 sahifa
description: Maqsad, KPI, hodisalar, ma’lumot qayerda saqlanishi va kim tekshirishi. Sayt, Telegram va lid-formalar uchun bir sahifalik shablon hamda test ro‘yxati.
date: 2026-12-01
slug: olchov-rejasi
type: article
tags: analitika, GA4, UTM, Telegram, lid-forma
key: olchov-rejasi
rubric: target
---

Ko‘p kampaniyalar «avval ishga tushiramiz, keyin qaraymiz» tamoyili bilan boshlanadi. Bir oydan keyin ma’lum bo‘ladiki, saytdagi forma GA4’da hodisa sifatida yozilmagan, Telegram’dan kelgan arizalarning manbasi yo‘q, CRM’da esa yarim lidlarning kanali bo‘sh. O‘lchov rejasi — bu ishga tushirishdan oldin tuziladigan bir sahifalik hujjat: nimani o‘lchaymiz, qayerda, qanday nom bilan va kim tekshiradi. Uni tuzish bir-ikki soat oladi va bir oylik ma’lumotni saqlab qoladi.

## O‘lchov rejasi nima va nega ishga tushirishdan oldin

O‘lchov rejasi beshta qatlamdan iborat:

1. **Maqsad** — biznes nimaga erishmoqchi (masalan, kursga 60 ta yozilish).
2. **KPI** — maqsadga qanchalik yaqinlashayotganimizni ko‘rsatadigan raqamlar (sotuv soni, sotuv narxi, CPL, lid → sotuv konversiyasi).
3. **Hodisalar** — har bir KPI uchun qaysi harakatlar yoziladi (forma yuborildi, botda /start bosildi, qo‘ng‘iroq qilindi).
4. **Ma’lumot qayerda** — har bir hodisa qaysi tizimda saqlanadi (GA4, reklama kabineti, CRM, jadval).
5. **Kim tekshiradi** — har bir qatlam uchun mas’ul va tekshiruv chastotasi.

Nega oldindan? Chunki o‘lchanmagan ma’lumotni keyin tiklab bo‘lmaydi. Agar ishga tushirish kuni UTM qo‘yilmagan bo‘lsa, birinchi ikki haftadagi lidlarning manbasi abadiy yo‘qoladi. Agar CRM’da «manba» maydoni majburiy bo‘lmasa, menejerlar uni to‘ldirmaydi. Analitikani keyin «tuzatish» har doim qimmatroq va to‘liq bo‘lmaydi.

## Bir sahifalik shablon

Quyidagi jadvalni har bir kampaniya yoki yo‘nalish uchun to‘ldiring. Bu shablonning asosiy g‘oyasi — har bir qator maqsaddan to mas’ul odamgacha uzilmasdan o‘tishi.

| Maqsad | KPI | Hodisa (nomi) | Qayerda saqlanadi | Mas’ul | Tekshiruv |
|---|---|---|---|---|---|
| 60 ta yozilish | Sotuv soni, sotuv narxi | CRM’da «To‘lov qilindi» statusi | CRM | Sotuv rahbari | Haftalik |
| 600 ta lid | CPL, lidlar soni | `generate_lead` (sayt), botda /start, lid-forma | GA4, Meta kabineti, CRM | Targetolog | Kunlik |
| Lid sifati | Lid → uchrashuv % | «Maqsadli suhbat» statusi | CRM | Sotuv rahbari | Haftalik |
| Tez javob | Birinchi javob vaqti | Lid yaratilgan va birinchi qo‘ng‘iroq vaqti | CRM | Administrator | Kunlik |
| Manba aniqligi | Manbasi bo‘sh lidlar % | `utm_source`, `utm_campaign` maydonlari | CRM | Targetolog | Haftalik |

Shablon tagida yana uchta qator yozing: nomlash qoidalari (UTM va hodisa nomlari), test lid qanday belgilanadi va o‘lchov rejasi qachon qayta ko‘rib chiqiladi.

## Sayt uchun: GA4 hodisalari va asosiy hodisalar

Sayt uchun minimal to‘plam: forma yuborilishi, telefon raqamiga bosish, Telegram yoki WhatsApp tugmasiga bosish. Forma uchun Google tavsiya qilgan `generate_lead` hodisasidan foydalanish qulay — u [GA4’ning tavsiya etilgan hodisalari ro‘yxatida](https://support.google.com/analytics/answer/9267735) lid generatsiyasi uchun berilgan. Hodisalarni Google Tag Manager orqali o‘rnatish oson: [Google Tag Manager qo‘llanmasi](/blog/google-tag-manager/).

GA4’da muhim hodisa [asosiy hodisa (key event)](https://support.google.com/analytics/answer/13965727) sifatida belgilanadi; Google Ads uchun konversiya esa shundan keyin alohida yaratiladi. Rejada qaysi hodisalar asosiy ekanini oldindan yozing — aks holda hisobotlarda hamma bosish bir xil og‘irlikka ega bo‘ladi.

Yana bitta sozlama ko‘pincha unutiladi: ma’lumotlarni saqlash muddati. Standart GA4 xususiyatlarida [2 yoki 14 oy tanlash mumkin](https://support.google.com/analytics/answer/7667196), va bu sozlama tadqiqot (explorations) va voronka hisobotlariga ta’sir qiladi. Ishga tushirishdan oldin 14 oyni tanlang, aks holda o‘tgan yil bilan solishtirish imkoni bo‘lmaydi. GA4 sozlash bo‘yicha batafsil: [Google Analytics 4 qo‘llanmasi](/blog/google-analytics-4/).

Agar reklama Meta’da bo‘lsa, Pixel va Conversions API ham rejaga kiradi: qaysi hodisa yuboriladi va u GA4’dagi hodisaga qanday mos keladi — [Meta Pixel va Conversions API](/blog/meta-pixel-conversions-api/).

## Telegram uchun: bot va kanal

Telegram’da sayt kabi avtomatik analitika yo‘q, shuning uchun manba qo‘lda belgilanadi. Ikki asosiy usul:

- **Bot uchun start parametri.** Har bir reklama manbasiga alohida havola beriladi, masalan `t.me/bot_nomi?start=ig_kurs_dekabr`. Foydalanuvchi havolani ochganda bot `/start ig_kurs_dekabr` xabarini oladi. [Telegram hujjatlariga ko‘ra](https://core.telegram.org/bots/features#deep-linking) parametr 64 belgigacha bo‘lishi va faqat lotin harflari, raqamlar, `_` va `-` belgilaridan iborat bo‘lishi mumkin. Bot bu parametrni CRM’ga «manba» sifatida yozadi.
- **Kanal uchun alohida taklif havolalari.** Telegram administratorlarga asosiy havoladan tashqari qo‘shimcha taklif havolalari yaratish va har bir havola orqali kim qo‘shilganini ko‘rish imkonini beradi ([Telegram blogi](https://telegram.org/blog/autodelete-inv2)). Har bir reklama manbasiga alohida havola bering.

Bot ichidagi qadamlar (start → raqam yuborish → ariza) ham rejaga yoziladi, shunda qayerda odamlar tushib qolayotganini ko‘rasiz. Batafsil: [Telegram bot analitikasi](/blog/telegram-bot-analitikasi/).

## Lid-formalar uchun: forma → CRM

Meta lid-formalari kabinetda saqlanadi, lekin sotuv CRM’da bo‘ladi. Rejada uchta narsani belgilang:

- **Integratsiya usuli** va lid CRM’ga necha daqiqada tushishi kerakligi. Usullar: [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/).
- **Qaysi maydonlar uzatiladi:** ism, telefon, forma nomi, kampaniya va e’lon nomi. Kampaniya nomisiz CRM’da kanal bo‘yicha sotuvni hisoblab bo‘lmaydi.
- **Statuslar:** lid qaysi statusdan qaysi statusga o‘tadi va qachon «sotuv» hisoblanadi. Ta’riflar: [CRM’da lid statuslari](/blog/crm-lid-statuslari/).

Barcha kanallar uchun UTM qiymatlari bitta lug‘atdan olinadi. Jamoa uchun yagona qoidalar: [UTM nomlash standarti](/blog/utm-nomlash-standarti/).

## Shartli misol: o‘quv markazi kursini ishga tushirish

Shartli misol. O‘quv markazi yangi kursni boshlaydi: maqsad — bir oyda 60 ta to‘lov. Kurs narxi 1 200 000 so‘m, reklama byudjeti 18 mln so‘m.

Rejadagi hisob:

| Bosqich | Reja | Formula |
|---|---|---|
| To‘lovlar | 60 | maqsad |
| Lid → to‘lov konversiyasi | 10% | o‘tgan oqim tarixi |
| Kerakli lidlar | 600 | 60 / 10% |
| Ruxsat etilgan CPL | 30 000 so‘m | 18 000 000 / 600 |
| Bitta to‘lov narxi | 300 000 so‘m | 18 000 000 / 60 |

Kanallar: sayt (forma), Telegram bot va Meta lid-forma. Har biri uchun hodisa va manba rejada yozilgan. Ikkinchi haftada CRM ko‘rsatadi: 290 ta lid, ulardan 70 tasining manbasi bo‘sh. Reja bo‘lgani uchun sabab tez topildi — bot havolalaridan birida start parametri yo‘q edi. Tuzatilgandan keyin manbasi bo‘sh lidlar ulushi 24% dan 3% ga tushdi va oy oxirida kanallarni sotuv bo‘yicha solishtirish mumkin bo‘ldi. Rejasiz bu xato oylik hisobotda — kech — chiqardi.

## Ishga tushirishdan oldin test ro‘yxati

O‘lchov rejasi faqat tekshirilganda ishlaydi. Ishga tushirishdan bir kun oldin:

- har bir kanaldan bittadan test lid yuboring (sayt, bot, lid-forma) va ularni «TEST» deb belgilang;
- test lid CRM’ga rejadagi vaqt ichida tushdimi va manba maydonlari to‘ldimi — tekshiring;
- GA4’da real vaqt hisobotida hodisa ko‘rindimi;
- reklama havolalarida UTM borligini va qiymatlar lug‘atga mosligini ko‘ring;
- test lidlarni hisobotlardan chiqarib tashlang yoki o‘chiring.

Bu 30–40 daqiqa oladi. Level Marketing’da strategiya «plan va fakt» ko‘rinishida tuziladi — faktni plan bilan solishtirish uchun esa uni birinchi kundan to‘g‘ri yig‘ish kerak.

## Ko‘p uchraydigan xatolar

- **Hamma narsani o‘lchash.** 40 ta hodisa — hech kim qaramaydigan hisobot. Har bir maqsad uchun 1–3 ta hodisa yetarli.
- **Nomlarda tartibsizlik.** `Lead`, `lead_form`, `ariza` — bitta harakat uch xil nom bilan. Nomlar rejada bir marta yoziladi.
- **CRM’siz reja.** Sayt va kabinet raqamlari bor, sotuv esa yo‘q. Asosiy KPI har doim CRM’dan olinadi.
- **Mas’ulsiz ustunlar.** «Kim tekshiradi» bo‘sh bo‘lsa, buzilish bir necha hafta sezilmaydi.
- **Kam sotuvda faqat sotuvni kutish.** Sotuv oyiga 10 tadan kam bo‘lsa, oraliq signallarni ham rejaga qo‘shing: [mikrokonversiyalar](/blog/mikrokonversiyalar/).

## Savol-javob

### O‘lchov rejasini kim tuzishi kerak?

Targetolog yoki marketolog yozadi, lekin maqsad va KPI biznes egasi bilan, statuslar va maydonlar esa sotuv rahbari bilan kelishiladi. Bitta odam yozadi, uch kishi tasdiqlaydi.

### Kichik biznesga ham kerakmi?

Ha, faqat qisqaroq. Bitta sayt formasi va bitta Telegram bot bo‘lsa ham, reja 5–6 qatordan iborat bo‘ladi. Kichik biznesda har bir lid qimmat, manbasini yo‘qotish esa ko‘proq og‘riydi.

### Reja qachon yangilanadi?

Yangi kanal, yangi forma yoki CRM o‘zgarganda va har chorakda bir marta. Eski rejadagi hodisa endi yo‘q bo‘lsa, hisobot jim turadi va buni hech kim sezmaydi.

### O‘lchov rejasi va uchdan-uchgacha analitika farqi nima?

Reja — qanday o‘lchashni kelishish hujjati. Uchdan-uchgacha analitika esa shu kelishuv asosida qurilgan tizim: reklama → lid → bitim → to‘lov. Batafsil: [uchdan-uchgacha analitika](/blog/uchdan-uchgacha-analitika/).

## Xulosa

O‘lchov rejasi — reklamani ishga tushirishdan oldingi eng arzon sug‘urta: maqsad, KPI, hodisalar, ma’lumot joyi va mas’ul bir sahifada. U test lidlar bilan tekshirilsa, birinchi kundanoq kanallarni sotuv bo‘yicha solishtirish mumkin bo‘ladi. Hozirgi o‘lchovingizda qayerda ma’lumot yo‘qolayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/)
- [Lid formani CRM’ga ulash: 4 usul va tekshiruv ro‘yxati](/blog/lid-formani-crmga-ulash/)
