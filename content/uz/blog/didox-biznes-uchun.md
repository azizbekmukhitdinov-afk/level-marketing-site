---
title: Didox nima: hujjat almashinuvi, ERI va birinchi hisob-faktura
description: Didox nima, qanday hujjatlar bilan ishlaydi, ERI bilan kirish, API va 2026-yil dekabr holatida nimani tekshirish kerak. Qadamlar, jadval va tayyor so‘rovlar.
date: 2026-12-12
slug: didox-biznes-uchun
type: article
tags: Didox, elektron hujjat almashinuvi, elektron hisob-faktura, ERI, E-IMZO
key: didox-biznes-uchun
rubric: biznes
---

Didox (didox.uz) — O‘zbekistonda elektron hujjat almashinuvi xizmati: u orqali hisob-faktura va boshqa birlamchi hujjatlarni ERI bilan imzolab, kontragentga qog‘ozsiz yuborasiz. Rasmiy saytda xizmat «ko‘pchilik korxonalar uchun bepul» deb yozilgan. Tarif jadvalini sayt ochiq ko‘rsatmagani uchun bu maqolada summa yo‘q — narxni kabinetda tekshiring (2026-yil dekabr holatiga).

## Didox nima va uni kim ishlab chiqargan

Didox — elektron hujjat almashinuvi operatori kabi ishlaydigan veb-xizmat va mobil ilova. App Store’dagi ilova kartasida ishlab chiquvchi sifatida Venkon Group LLC ko‘rsatilgan, ta’rif esa «hisob-fakturalar va boshqa birlamchi hujjatlarni elektron almashing» deb boshlanadi ([App Store](https://apps.apple.com/uz/app/didox-mobile/id1560122378)).

Ilova kartasi va rasmiy API hujjatiga qarab quyidagilar tasdiqlangan:

- hisob-faktura (ESF), gibrid hisob-faktura (dori-darmon varianti ham), TTN va «erkin» hujjatlar;
- ERI bilan imzolash: E-IMZO ilovasi orqali, so‘nggi versiyalarda esa ilovaning o‘zida;
- Dipay: Uzcard kartalarini qo‘shish va o‘tkazma tarixi (ilova kartasida);
- interfeys tili — ruscha va o‘zbekcha (API hujjatida `ru` va `uz` lokalizatsiyasi bor).

Shartnoma va ishonchnoma haqida: rasmiy saytdan tasdiqni ololmadik, [buxgalter.uz](https://buxgalter.uz/publish/doc/text168282_kak_zaklyuchit_dogovor_v_elektronnoy_forme_testiruem_novyy_funkcional) esa Didox’da elektron shartnoma va ishonchnoma tuzish mumkinligini yozadi. Shartnoma ikkala tomonning operatorida ham yoqilgan bo‘lishi kerak. Ishga tushirishdan oldin kabinetda bu bo‘limlarni o‘zingiz ochib ko‘ring.

## Didox narxi: nimani tekshirish kerak

Didox narxi qancha, degan savolga ishonchli raqam berolmaymiz: tarif sahifasi ochiq matn sifatida o‘qilmadi. Saytning o‘z tavsifida «ko‘pchilik korxonalar uchun bepul» deyilgan, boshqa saytlardagi tarif raqamlari esa eskirgan bo‘lishi mumkin.

Shuning uchun kabinetda quyidagini yozib oling:

| Savol | Nega muhim |
|---|---|
| Oyiga nechta chiquvchi hujjat bepul? | Hajmingiz limitdan oshsa, narx boshlanadi |
| Limitdan keyin bitta hujjat necha so‘m? | Oyiga 300 hujjatda har so‘m sezilarli |
| Kiruvchi hujjatni imzolash pullikmi? | Xaridorlar ko‘p bo‘lsa, ko‘p kiruvchi hujjat bo‘ladi |
| API va ERP integratsiyasi alohida to‘lanadimi? | 1C yoki ombor dasturi bilan bog‘lasangiz |

## Birinchi hisob-faktura: qadam-baqadam

Interfeys vaqt o‘tishi bilan o‘zgaradi, shuning uchun mantiqni eslab qoling.

1. **ERI tayyorlang.** Direktor yoki vakolatli xodimning kaliti E-IMZO’da bo‘lishi kerak. Kalitsiz xizmatga kirib bo‘lmaydi.
2. **Didox’da ro‘yxatdan o‘ting.** didox.uz’da tashkilot STIR’i bilan ERI orqali kiring va xizmat shartlarini (oferta) qabul qiling.
3. **Kontragentni toping.** Uning STIR’i bo‘yicha qidiring. Kontragent ham elektron hujjat almashinuvida bo‘lishi kerak.
4. **Hujjatni to‘ldiring.** Tovar nomi, IKPU kodi, o‘lchov birligi, miqdor, narx, QQS. Qatorlarni bitta fayldan yuklash mumkin bo‘lsa, Excel shablonidan foydalaning.
5. **ERI bilan imzolab yuboring.** Hujjat holatini kabinetda ko‘rasiz: yuborildi, imzolandi yoki rad etildi.
6. **Rad etilsa.** Sababni o‘qing, xatoni to‘g‘rilab yangi hujjat yuboring. Qoidalar va muddatlar uchun [elektron hisob-faktura haqidagi maqolani](/blog/elektron-hisob-faktura/) va soliq xizmatining rasmiy ko‘rsatmasini oching.

QQS bilan bog‘liq qatorlarda xato qilmaslik uchun [QQS asoslari](/blog/qqs-asoslari/) maqolasidagi hisob misolini ko‘ring.

## Kiruvchi shartnomani imzolash

Kontragent sizga shartnoma yuborsa, kabinetda «kiruvchi» bo‘limida ko‘rinadi. Imzolashdan oldin uchta narsani tekshiring: tomonlar rekvizitlari, to‘lov muddati va jarima bandi, imzolovchining vakolati. Ishonchli kontragentmi, degan savol uchun [kontragentni tekshirish ro‘yxati](/blog/kontragentni-tekshirish/) tayyor.

## Didox va boshqa operatorlar: qaysi mezon bo‘yicha tanlanadi

O‘zbekistonda boshqa operatorlar ham bor, ularning joriy ro‘yxatini soliq xizmatidan so‘rang. Brend nomi bo‘yicha emas, mezon bo‘yicha taqqoslang:

| Mezon | Didox bo‘yicha tasdiqlangan | Operatordan so‘rang |
|---|---|---|
| Hujjat turlari | ESF, gibrid ESF, TTN, erkin hujjat | Shartnoma, ishonchnoma, dalolatnoma bormi |
| ERI | E-IMZO, ilovada imzolash | Qaysi kalit turlari ishlaydi |
| Til | Ruscha, o‘zbekcha | Texnik yordam vaqti |
| API | Bor, sherik tokeni kerak | Test muhiti, narxi |
| Mobil ilova | iOS ilovasi bor (App Store) | Android versiyasi, barqarorlik, sharhlar |

Muhim nuqta: Didox API’dan foydalanish uchun sherik tokeni kerak va u hisob menejeri orqali beriladi ([API hujjati](https://api-docs.didox.uz)). Ya’ni «ERP’ni ulaymiz» deganda avval vendordan ruxsat so‘raysiz.

## Didox’da sun’iy intellekt bormi

Rasmiy manbalarda (sayt tavsifi, ilova kartasi, API hujjati) AI funksiyalari haqida gap yo‘q. Shuning uchun «Didox AI» degan narsani va’da qilmaymiz. AI’ni xizmatning yoniga qo‘yasiz: ChatGPT, Claude yoki Gemini hujjatni yuborishdan oldin tekshiradi.

**1-so‘rov: shartnoma loyihasini tekshirish.** Maxfiy ma’lumotni (STIR, hisob raqam, narx) olib tashlab yuboring:

> Quyida O‘zbekistonda yetkazib berish shartnomasi loyihasi (ma’lumotlar yashirilgan). Menga ro‘yxat ber: to‘lov muddati aniqmi, jarima va kechikish bandi bormi, qabul qilish tartibi yozilganmi, nizo hal qilish joyi ko‘rsatilganmi. Har bir kamchilik uchun bitta jumla taklif yoz. Huquqiy maslahat emas, tekshiruv ro‘yxati.

**2-so‘rov: hujjat qatorlarini solishtirish.** Buyurtma va hisob-faktura qatorlarini jadval qilib bering va ikkalasidagi nom, miqdor va narx farqini toping. Natijani baribir o‘zingiz ko‘zdan kechirasiz.

## Level Marketing tajribasi: hujjat tezligi B2B savdosining bir qismi

Level Marketing — Toshkentdagi marketing agentligi: 3 yil bozorda, 50 dan ortiq loyiha, Meta reklama byudjetlarida $600 000 dan ko‘p boshqarilgan. B2B va ishlab chiqarish bo‘yicha 10 dan ortiq loyihamiz bor.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lid-forma reklamasi) B2B va ishlab chiqarishda $1,89: Toshkentda $2,18, viloyatlarda $1,33. Bular reklama raqamlari, sotuv emas. Shundan amaliy xulosa: B2B’da lidni olish arzon, uni shartnomaga aylantirish esa jarayon tezligiga bog‘liq.

Biz lidga 30 daqiqa ichida javob berishni qoida qilganmiz. Hujjat uchun ham shu mantiq ishlaydi: xaridor «ha» desa, shartnoma va hisob-faktura o‘sha kuni ketishi kerak. Qog‘ozli kurerni kutish — mijozning fikri sovib qoladigan joy. Elektron almashinuvga o‘tgan kompaniya taklifga qo‘shib shuni ham ayta oladi: «Shartnomani bugun ERI bilan imzolaymiz».

Ikkinchi amaliy tavsiya: B2B’da forma o‘rniga ko‘pincha qo‘ng‘iroq tugmasi yaxshi ishlaydi. Qo‘ng‘iroqdan keyin menejer hujjat yuborish uchun xaridorning STIR’ini so‘rashi kerak, shuning uchun skriptga «STIR va hujjat oladigan elektron manzil» savolini kiriting.

Ulgurji savdoga reklama bo‘yicha ochiq misolimiz: [TEH keysi: elektr asboblari ulgurjichisi onlayn savdoga chiqdi — $0,51 dan 18 661 ta murojaat](/blog/keys-teh-elektr-asboblar/). Bepul auditda sizning B2B voronkangizni ko‘rib chiqamiz: [/ariza/](/ariza/).

## Shartli misol: elektron hujjat qancha vaqt tejaydi

Bu shartli misol, o‘z raqamlaringizni qo‘ying. Ulgurji kompaniya oyiga 300 ta hujjat (hisob-faktura, TTN, dalolatnoma) rasmiylashtiradi.

| Ko‘rsatkich | Qog‘ozda | Elektron |
|---|---|---|
| Bitta hujjatga ketadigan vaqt | 15 daqiqa (chop etish, imzo, kuryer) | 3 daqiqa |
| Oyiga | 300 × 15 = 4 500 daqiqa = 75 soat | 300 × 3 = 900 daqiqa = 15 soat |
| Farq | | 60 soat |

60 soatni xodimning bir soatlik narxiga ko‘paytiring va Didox tarifi bilan solishtiring. Agar tarif sizga bepul bo‘lsa, hisob oddiy. Muhimi, hujjatning kechikishi pul kechikishi: ba’zan xaridor hujjat imzolanmaguncha to‘lovni ushlab turadi. Bu haqda [debitor va kreditor qarz](/blog/debitor-va-kreditor-qarz/) maqolasida.

## Marketolog Didox’dan nima oladi

Hisob-fakturalar jurnali — savdoning eng aniq ro‘yxati. Eksport yoki kabinet ro‘yxatidan uchta jadval chiqadi:

- **Kim nechta marta olgan.** Oyiga bir martadan ko‘p olgan xaridorlar — sodiq mijozlar. Ularga alohida taklif qiling, reklamaga pul sarflamang.
- **Qaysi mijoz yo‘qolgan.** Oldin har oy olgan, so‘nggi 60 kunda olmagan xaridorlar qo‘ng‘iroq ro‘yxatiga tushadi.
- **O‘rtacha hujjat summasi.** Bu [o‘rtacha chek](/blog/ortacha-chek-aov/) bilan bir xil mantiq: summani hujjat soniga bo‘lasiz.

Faqat o‘z mijozlaringiz ma’lumotidan foydalaning va uni begona xizmatlarga yuklamang.

## Ma’lumot xavfsizligi

- ERI kalitini xodimlar o‘rtasida almashmang: kalit egasi hujjat uchun javob beradi.
- Xodim ketganda kabinetdagi vakolatini o‘chiring.
- AI’ga hujjat yuborganda STIR, hisob raqam va narxlarni yashiring.
- Hujjat nusxalarini o‘z arxivingizga ham saqlang.

## Kimga Didox kerak

| Holat | Xulosa |
|---|---|
| QQS to‘lovchi, ESF muntazam chiqaradi | Kerak: bu asosiy ish |
| Oyiga 5–10 ta hujjat, bitta operatorda | Yetarli, avval bepul limitni tekshiring |
| Xaridorlari boshqa operatorda | Aniqlang: ular sizga ulana oladimi |
| Ombor va kassa avtomatizatsiyasi kerak | Didox emas, [BILLZ](/blog/billz-biznes-uchun/) yoki [REGOS](/blog/regos-biznes-uchun/) kabi dastur, Didox unga ulanadi |

Soliq rejimini hali tanlamagan bo‘lsangiz, avval [soliq rejimini tanlash](/blog/soliq-rejimini-tanlash/) maqolasiga qarang: ESF majburiyati rejimga bog‘liq.

## Savol-javob

### Didox nima?
Didox — hisob-faktura va boshqa birlamchi hujjatlarni ERI bilan imzolab elektron almashadigan xizmat. Veb-kabinet va mobil ilovasi bor.

### Didox bepulmi?
Saytning o‘z tavsifida «ko‘pchilik korxonalar uchun bepul» deyilgan. Aniq limit va narxni kabinetda yoki yordam xizmatidan so‘rang.

### Didox’ga ERI kerakmi?
Ha, kirish va imzolash ERI (E-IMZO) orqali. API hujjatida parol bilan kirish ham bor, lekin hujjat imzosi baribir ERI bilan.

### Didox API’ni qanday olaman?
Sherik tokeni kerak, uni hisob menejeridan so‘raysiz. Sinov muhiti ham bor ([api-docs.didox.uz](https://api-docs.didox.uz)).

## Xulosa

Didox hujjat aylanishini tezlashtiradi, lekin bu marketing emas, savdo jarayonining qismi. Tarif, kontragent operatori va hujjat turlarini sinab ko‘rmasdan va’da bermang. Savdo voronkangizning qayerida to‘xtashini ko‘rmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Elektron hisob-faktura: kim, qachon va qanday rasmiylashtiradi](/blog/elektron-hisob-faktura/)
- [QQS asoslari: kim to‘laydi, stavka va hisob-kitob misoli](/blog/qqs-asoslari/)
- [ERP nima: CRM va 1C’dan farqi, modullar, talablar shabloni](/blog/erp-nima/)
