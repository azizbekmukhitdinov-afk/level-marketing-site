---
title: E-imzo qanday ishlatiladi: hujjat imzolashdan yangilashgacha
description: E-imzo qanday ishlatiladi: modul, kalit va parol bilan hujjat imzolash, telefondan QR orqali imzo, muddat, yangilash, xatolar va ofis uchun tayyor nazorat varaqasi.
date: 2026-12-24
slug: e-imzo-qanday-ishlatiladi
type: article
tags: E-IMZO, ERI kalit, elektron imzo, hujjat imzolash, biznes
key: e-imzo-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

E-imzo — elektron raqamli imzo (ERI) kaliti bilan ishlaydigan dastur. Ishlatish tartibi: kompyuterga E-IMZO modulini o‘rnatasiz, `.pfx` kalit faylini joyiga qo‘yasiz, imzo kerak bo‘lgan saytda kalitni tanlab, parolini yozasiz. Telefonda esa «E-IMZO (ID Card)» ilovasi QR-kod orqali imzolaydi. Rasmiy manzil: [e-imzo.soliq.uz](https://e-imzo.soliq.uz/).

Bu maqola Soliq qo‘mitasi sahifasi emas, mustaqil yo‘riqnoma. Kalit, parol, SMS kod yoki to‘lov so‘ramaymiz. Sayt tugmalari va oynalari yangilanishi mumkin, shu sabab ekraningizdagi nomlar biroz farq qilsa, rasmiy ko‘rsatmaga qarang.

## E imzo qanday ishlaydi: uchta narsa birga kerak

Ko‘p odam «e-imzo» deganda bitta narsani tushunadi, aslida uchta qism bor:

| Qism | Nima | Qayerda turadi | Yo‘qolsa nima bo‘ladi |
|---|---|---|---|
| Kalit fayli (`.pfx`) | shaxsiy yopiq kalitingiz | kompyuter, flesh-karta yoki telefon | begona qo‘lga tushsa, sertifikatni bekor qilish kerak |
| Parol (PIN) | faylni ochadigan kod | faqat egasining xotirasi yoki himoyalangan joy | tiklash xizmati yordam bermasa, yangi kalit |
| E-IMZO moduli yoki ilovasi | saytga imzoni yuboradigan dastur | kompyuter yoki telefon | qayta o‘rnatiladi, kalitga ta’sir qilmaydi |

[Elektron raqamli imzo to‘g‘risidagi qonunga](https://lex.uz/acts/-6234904) (O‘RQ-793) ko‘ra, elektron hujjatdagi imzo qog‘ozdagi qo‘lda qo‘yilgan imzoga tenglashadi, agar uchta shart birga bajarilsa: imzoning haqiqiyligi tasdiqlansa, imzolash paytida sertifikat amalda bo‘lsa va imzo sertifikatda ko‘rsatilgan maqsadda ishlatilsa. Yuridik shaxsning ERI bilan tasdiqlangan hujjati muhrli qog‘oz hujjatga tenglashtiriladi.

Amaliy xulosa: muddati tugagan kalit bilan qo‘yilgan imzoga ishonib bo‘lmaydi, shuning uchun muddatni nazorat qilish imzolashning bir qismi.

## E imzo qanday olinadi

Kalit onlayn (e-imzo.soliq.uz’dagi «Elektron kalit olish») yoki Davlat xizmatlari markazi orqali rasmiylashtiriladi. Onlayn yo‘lda ariza to‘ldiriladi, telefonga kelgan kod tasdiqlanadi, QR-kod «Soliq» ilovasida FaceID bilan tekshiriladi va kalit yaratiladi ([rasmiy qo‘llanma](https://e-imzo.soliq.uz/files/instruction_online_ecp_uz_FaceID.pdf)).

Parol talabi qat’iy: kamida 10 belgi, 2 ta kichik va 2 ta katta lotin harfi hamda raqamlar.

Narx bazaviy hisoblash miqdoriga bog‘langan: jismoniy shaxsga 7%, yuridik shaxs va YaTTga 10%. 2026-yil 1-sentabrdan BHM 440 000 so‘m ([PF-115 farmoni](https://lex.uz/uz/docs/-8283656)), ya’ni mos ravishda 30 800 va 44 000 so‘m. Kalit turlari, to‘lov usullari va imtiyozlar alohida maqolada: [Elektron raqamli imzo (ERI) olish](/blog/elektron-raqamli-imzo/).

## E imzo qanday o‘rnatiladi

Modulni faqat [rasmiy yuklab olish sahifasidan](https://e-imzo.soliq.uz/download/) oling. Qaysi faylni tanlash va Windows, Mac, Ubuntu farqlari [E-imzo yuklab olish](/blog/e-imzo-yuklab-olish/) maqolasida batafsil yozilgan. Bu yerda o‘rnatishdan keyingi uch tekshiruv:

1. Dastur ishga tushgan va yopilmagan.
2. Kalit fayli `DSKEYS` papkasida (rasmiy qo‘llanmalarda C:\DSKEYS yoki D:\DSKEYS).
3. Brauzer qayta ochilgan, kalit saytning ro‘yxatida ko‘rinadi.

Firefox’da modul bilan ulanish bo‘lmasa, rasmiy [o‘rnatish sahifasida](https://e-imzo.soliq.uz/install/) sertifikat istisnosini qo‘shish qadami ko‘rsatilgan. Uni faqat o‘sha sahifadagi ko‘rsatma bo‘yicha bajaring.

## E imzo qanday ochiladi va hujjat qanday imzolanadi

`.pfx` faylni ikki marta bosib «ochish» shart emas. Kalit imzo so‘ragan sayt yoki dasturda ochiladi. Umumiy tartib:

1. E-IMZO dasturini ishga tushiring.
2. Kerakli xizmat saytida ERI bilan kiring yoki imzolash tugmasini bosing.
3. Ochilgan ro‘yxatdan kalitni tanlang. Bir nechta kalit bo‘lsa, ism, tashkilot va muddatni solishtiring.
4. Parolni yozing va tasdiqlang.
5. Sayt «imzolandi» degan holatni ko‘rsatguncha sahifani yopmang.
6. Hujjat ro‘yxatida holat o‘zgarganini tekshiring va kerak bo‘lsa nusxasini saqlang.

Sayt bilan kirishning o‘zi boshqa savol: [E-imzo kirish](/blog/e-imzo-kirish/).

### Imzolashdan oldin 30 soniyalik tekshiruv

Imzo qo‘yilgach, «adashibman» deyish qiyin. Har safar beshta narsani ko‘ring:

- kim yuborgan: kontragent nomi va STIR;
- summa va valyuta, QQS alohida ko‘rsatilganmi;
- hujjat raqami va sanasi shartnoma bilan mosmi;
- qaysi kalit tanlangan: shaxsiymi yoki tashkilotniki;
- sizda bu hujjatni imzolash vakolati bormi.

### To‘ldirilgan misol: hisob-fakturani tasdiqlash (shartli)

| Qadam | Misol | Javobgar |
|---|---|---|
| Hujjat keldi | 15 000 000 so‘m + QQS 12% = 16 800 000 so‘m | buxgalter |
| Solishtirish | shartnoma, buyurtma, ish bajarilgani dalolatnomasi | menejer |
| Imzo | tashkilot ERI kaliti, egasi o‘zi parol yozadi | direktor |
| Nazorat | holat «imzolangan», arxivga tushdi | buxgalter |

Nomlar va summalar shartli. Hisob-fakturaning muddati va rekvizitlari haqida: [elektron hisob-faktura](/blog/elektron-hisob-faktura/).

## Telefonda imzolash: QR-kod orqali

Kompyuteringiz yoningizda bo‘lmasa, «E-IMZO (ID Card)» ilovasi ishlaydi. Uni [Google Play](https://play.google.com/store/apps/details?id=uz.yt.idcard.eimzo) yoki [App Store](https://apps.apple.com/uz/app/id1563416406) orqali o‘rnating.

1. `.pfx` faylni telefonning `Downloads` papkasiga yoki flesh-kartaga ko‘chiring. Chat orqali yubormang.
2. Imzo kerak bo‘lgan sayt yoki ilova QR-kod ko‘rsatadi.
3. E-IMZO ilovasida kodni skanerlang, kalitni tanlang.
4. Parolni yozing va natijani saytda tekshiring.

iPad’da ilovani Safari yonida (Split View) ochib, sayt imzo so‘rovini to‘g‘ridan-to‘g‘ri ilovaga yuborishini sozlash mumkin: ilova ichida besh qadamli ko‘rsatma bor. Bu App Store sahifasidagi ta’rifda yozilgan; qurilmangizda ko‘rinishi farq qilishi mumkin.

## E imzo qanday yangilanadi

Ikki xil «yangilash» bor, ularni aralashtirmang.

**Modul yangilash.** Saytda xatolik chiqsa, rasmiy sahifadan yangi versiyani o‘rnating. Kalit fayli o‘zgarmaydi.

**Sertifikat muddatini uzaytirish.** Qonunning 22-moddasiga ko‘ra sertifikat ro‘yxatga olingan paytdan 24 oydan oshmaydigan muddatga beriladi va ikki martadan ko‘p bo‘lmagan muddatga uzaytirilishi mumkin. Uzaytirishni muddat tugamasidan oldin shaxsiy kabinet orqali bajarish kerak. Muddat o‘tib ketgan bo‘lsa, yangi kalit rasmiylashtirishga tayyorlaning. Kabinetdagi tugmalar nomi farq qilishi mumkin; savol bo‘lsa, markaz raqami +998 (71) 202-32-32.

**Parol.** Kalitni saqlash qoidalarida parolni vaqti-vaqti bilan almashtirib turish tavsiya etiladi. Unutilgan parol uchun saytning «ERI Parolini olish» xizmatini sinang; yordam bermasa, yangi kalit kerak bo‘ladi.

## Level Marketing tajribasi: imzo bitta odamga qamalib qolmasin

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Ishimiz olti bosqichda boradi va oylik hisobot mijoz ofisida yuzma-yuz topshiriladi. Bunday tartib shuni o‘rgatdi: har bir qadamda kim nimani tasdiqlashi oldindan yozib qo‘yilmasa, ish eng oxirgi kunda to‘xtaydi.

ERI bilan ishlovchi kichik biznesga maslahatimiz shunday.

1. Imzolash oynasini ish kuniga bog‘lang: masalan, seshanba va juma kunlari soat 11:00 da direktor kutayotgan hujjatlarni ko‘radi.
2. Hujjat kelgan sanani va kim imzolashi kerakligini umumiy jadvalga yozing. Parol jadvalga yozilmaydi.
3. Kalit muddati tugashidan bir oy oldin eslatma qo‘ying.
4. Direktor ketganda imzolash vakolati kimga o‘tishini hujjat bilan belgilang, parolni og‘zaki berib ketmang.

Xuddi shu mantiq sotuvda ham ishlaydi: bizda yangi arizaga 30 daqiqa ichida javob beriladi, CRM’imizdagi AI-yordamchi esa qo‘ng‘iroqsiz qolgan lidni eslatadi. Hujjatda ham «eslatma kimda» degan savolga javob bo‘lishi kerak. Reklamadan kelgan arizalardan shartnomagacha bo‘lgan yo‘lda qayerda vaqt yo‘qolayotganini ko‘rishni istasangiz, [bepul auditga ariza qoldiring](/ariza/).

Yana bir tavsiya: yangi xodim uchun bir sahifalik ko‘rsatma yozing. Unda modul qayerda, hujjat kimdan kutilishi va muammo chiqsa kimga aytilishi ko‘rsatiladi. Shunda ta’til yoki kasallik paytida ham savol bitta odamning telefonida qotib qolmaydi.

## Qaysi holatda qaysi usul: qaror jadvali

| Vaziyat | Usul | Nega |
|---|---|---|
| Ofisda har kuni hujjat | kompyuterdagi modul | tez va ro‘yxat ko‘rinadi |
| Safarda, bitta-ikkita imzo | telefon ilovasi va QR | kompyuter kerak emas |
| iPad’da ishlaydigan rahbar | ilova va Safari yonma-yon | sayt so‘rovi ilovaga boradi |
| Umumiy yoki begona kompyuter | imzolamang | fayl va parol iz qoldirishi mumkin |
| Xodim ketyapti | kalitni topshirish emas, sertifikatni to‘xtatish yoki bekor qilish | qoida kalitni boshqaga berishni taqiqlaydi |

## Qog‘oz va elektron yo‘lni solishtirish (shartli hisob)

Kompaniya oyiga 20 ta shartnoma va dalolatnoma almashadi. Shartli ravishda, kuryer bir hujjatni ikki tomonga olib borib kelishi 40 000 so‘m, qog‘oz va chop etish 3 000 so‘m.

| Ko‘rsatkich | Qog‘ozda | ERI bilan |
|---|---|---|
| Oylik yetkazish va chop | 20 × 43 000 = 860 000 so‘m | 0 so‘mga yaqin |
| Yillik | 10 320 000 so‘m | 0 so‘mga yaqin |
| Kalit (1 ta tashkilot, 24 oy) | — | 44 000 so‘m, ya’ni oyiga 1 833 so‘m |

Bu reklama qilinadigan «aniq tejam» emas: kuryer narxi va hujjatlar soni har kimda boshqacha, operator xizmati pullik bo‘lsa, uni ham qo‘shing. Formulani o‘z raqamlaringiz bilan to‘ldiring. Hujjat operatori misoli: [Didox nima](/blog/didox-biznes-uchun/).

## Ofis uchun nazorat varaqasi (nusxa oling)

| Savol | Javob |
|---|---|
| Kalit egasi va lavozimi | |
| Kalit turi: shaxsiy / tashkilot | |
| Sertifikat tugash sanasi | |
| Eslatma sanasi (tugashidan 30 kun oldin) | |
| Fayl turgan qurilma | |
| Modul o‘rnatilgan kompyuterlar | |
| Egasi yo‘qligida kim hujjatni kutadi | |
| Kalit sizib chiqsa, kimga qo‘ng‘iroq qilinadi | |

Parol bu varaqaga yozilmaydi.

## Muammolar: sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Ro‘yxatda kalit yo‘q | dastur yopiq yoki fayl boshqa papkada | dasturni yoqing, faylni `DSKEYS`ga qo‘ying |
| Parol qabul qilinmaydi | klaviatura tili, Caps Lock | lotin raskladkasini tekshiring |
| Imzo tugmasi javob bermaydi | modul eskirgan | rasmiy sahifadan yangisini o‘rnating |
| «Muddati tugagan» | 24 oy o‘tgan | yangi kalit rasmiylashtiring |
| Telefon QR o‘qimaydi | ilova yoki kod eskirgan | ilovani yangilang, saytda kodni qayta chiqaring |

## Kalit begona qo‘lga tushsa

Rasmiy [saqlash qoidalari](https://e-imzo.soliq.uz/files/pravila.docx) kalitni boshqalarga bermaslikni, parolni hech kimga aytmaslikni talab qiladi. Kalit yoki parol sizib chiqqan deb gumon qilsangiz:

1. Kalitdan foydalanishni darhol to‘xtating.
2. Saytdagi «Sertifikatni bekor qilish» yoki «vaqtincha to‘xtatish» bo‘limidan yoki markazdan murojaat qiling.
3. Qoidalarda arizani bir ish kuni ichida topshirish aytilgan; tashkilot kaliti uchun rahbar imzosi va muhr kerak bo‘ladi.

Shubhali «yordamchi»ga kompyuteringizga masofadan ulanishga ruxsat bermang va kalit faylini «tekshirish uchun» yubormang. Umumiy himoya odatlari: [biznes akkaunt xavfsizligi](/blog/biznes-akkaunt-xavfsizligi/).

## Ko‘p uchraydigan xatolar

- Bitta kalitni butun bo‘lim ishlatadi. Javobgarlik noaniq bo‘ladi.
- Parol monitordagi qog‘ozda turadi.
- Muddat tugagani hisobot kuni ma’lum bo‘ladi.
- Modul begona sayt yoki Telegramdan yuklanadi.
- Imzolashdan oldin summa va kontragent tekshirilmaydi.

## Savol-javob

### E imzo qanday olinadi va necha so‘m?

Onlayn yoki Davlat xizmatlari markazi orqali. Jismoniy shaxsga 30 800 so‘m, yuridik shaxs va tadbirkorga 44 000 so‘m (BHM 440 000 so‘m bo‘lganda).

### E imzo qanday ishlatiladi telefonda?

«E-IMZO (ID Card)» ilovasini o‘rnating, `.pfx` faylni telefonga ko‘chiring va saytdagi QR-kodni skanerlang.

### E imzo necha yil amal qiladi?

Sertifikat 24 oydan oshmaydigan muddatga beriladi, uni ikki martadan ko‘p bo‘lmagan holda uzaytirish mumkin.

### E imzo parolini unutsam nima qilaman?

«ERI Parolini olish» xizmatini sinang. Yordam bermasa, yangi kalit rasmiylashtiring.

## Xulosa

E-imzo bilan ishlash uch narsaga tayanadi: to‘g‘ri modul, xavfsiz kalit va nazorat qilinadigan muddat. Bir marta varaqa to‘ldiring, imzolash kunini belgilang va eslatmani kalendarga qo‘ying. Sotuv va arizalar bilan ishlash tartibini ham birga ko‘rib chiqishni istasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Shu mavzuda yana

- [E-imzo yuklab olish: Windows, Mac va telefon uchun rasmiy](/blog/e-imzo-yuklab-olish/)
- [E-imzo kirish: ERI kalit bilan saytga kirish qadamlari](/blog/e-imzo-kirish/)
- [Elektron raqamli imzo (ERI) olish 2026: narxi va qadamlar](/blog/elektron-raqamli-imzo/)
