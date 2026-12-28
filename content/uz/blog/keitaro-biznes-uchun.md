---
title: Keitaro tracker nima: narxi, kimga kerak va alternativa
description: Keitaro tracker nima, 2026-yil dekabr narxi, server talabi, 3 ta qonuniy ish va 3 landing bo‘yicha lid narxi jadvali. Oddiy biznesga UTM + GA4 + CRM yetadimi?
date: 2026-12-12
slug: keitaro-biznes-uchun
type: article
tags: Keitaro, tracker, UTM, split-test, reklama analitikasi
key: keitaro-biznes-uchun
rubric: target
---

Keitaro tracker — bu o‘z serveringizga o‘rnatiladigan reklama trekeri: u reklamadagi har bir klikni yozib oladi, foydalanuvchini kerakli sahifaga yo‘naltiradi va keyin kelgan lid yoki sotuvni o‘sha klikka bog‘lab beradi. Natijada har bir manba, reklama va landing bo‘yicha lid narxini ko‘rasiz. Oddiy mahalliy biznesga u odatda kerak emas.

## Keitaro tracker nima va kim chiqargan

Keitaro — keitaro.io saytidagi dastur. Rasmiy sahifa uni reklama samaradorligi va atributsiya vositasi deb ataydi: Meta, Google, email va sayt bo‘yicha kliklar, konversiyalar va xarajatlarni bir joyga yig‘adi. Asosiy farqi: Keitaro “o‘z serveringizda” ishlaydi (self-hosted), ya’ni ma’lumotlar sizning VPS’ingizda turadi, boshqa kompaniya omborida emas.

Bu uning kuchi ham, og‘riqli joyi ham. Kuchi: ma’lumot sizniki, hisobot tez, domen sizniki. Og‘riqli joyi: server sotib olish, sozlash, yangilash va zaxira nusxa — hammasi sizning ishingiz. Rasmiy yo‘riqnoma bo‘yicha dastur CentOS 9 Stream (yoki 10 Stream) o‘rnatilgan, panelsiz “toza” serverni talab qiladi, kamida 4 GB RAM va 20 GB SSD tavsiya qilinadi.

Keitaro asosan arbitraj va media-baying jamoalari uchun yaratilgan: ular bir kunda yuz minglab klik yuboradi va har bir klikni hisoblaydi. “Keitaro tracker reddit” yoki “review” deb qidirsangiz ham, muhokamalarning aksariyati shu auditoriyadan. Mahalliy do‘kon, o‘quv markazi yoki klinika egasi uchun savol boshqacha: “menga bu kerakmi?”.

## Tracker nima qiladi: click → redirect → postback

Tracker sodda g‘oyaga tayanadi. Uch qadam:

1. **Click.** Odam reklamaga bosadi. Havola sizning saytingizga emas, trekeringiz domeniga olib boradi va shu zahoti klik yozib olinadi (manba, kampaniya, qurilma, shahar).
2. **Redirect.** Tracker bir zumda odamni belgilangan landingga yo‘naltiradi. Bir nechta landing bo‘lsa, trafikni ular o‘rtasida bo‘ladi.
3. **Postback.** Odam ariza qoldirgach yoki to‘lagach, sizning tizimingiz (CRM, sayt, to‘lov) trekerga “shu klik natija berdi” deb signal yuboradi. Bu signal postback (S2S postback) deyiladi.

Shu uch qadamdan so‘ng har bir klikni natijaga bog‘laysiz. Jadvalda farqni ko‘ring:

| Savol | Reklama kabineti (Meta) | Tracker |
|---|---|---|
| Qancha klik bo‘ldi? | Ha | Ha |
| Qaysi landing ko‘proq ariza berdi? | Qisman (sayt pikseli bilan) | Ha, to‘g‘ridan-to‘g‘ri |
| CRM’dagi sotuv qaysi reklamadan? | Yo‘q | Ha, postback bilan |
| Bir nechta manba (Meta, Google, Telegram) bitta hisobotda | Yo‘q | Ha |
| Serverni o‘zingiz yuritasizmi | Yo‘q | Ha |

Muhim: Meta lid-formasi (instant form) ishlatsangiz, odam saytga umuman kirmaydi, shuning uchun klik yo‘li yo‘q — tracker bu yerda deyarli hech narsa qo‘shmaydi. Lid kabinetdan CRM’ga o‘tadi, ma’lumot esa [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/) orqali yig‘iladi.

## Keitaro tracker narxi (2026-yil dekabr holatiga)

[Rasmiy narx sahifasi](https://keitaro.io/en/pricing) “Individual” bo‘limida yillik to‘lov uchun oyiga hisoblangan narxlarni ko‘rsatadi:

| Reja | Oyiga (yillik to‘lovda) | Foydalanuvchi | Domen + SSL |
|---|---|---|---|
| Starter | 40 € | 1 | 1 |
| Advanced | 72 € | 1 | 100 |
| Expert | 104 € | 5 | 500 |

Sahifada “Business” bo‘limi ham bor, oylik to‘lov narxi esa yillikdan boshqacha bo‘lishi mumkin — to‘lashdan oldin sahifani o‘zingiz oching. Uchinchi tomon sayt-agregatorlarda boshqa raqamlar uchraydi (€49, €89, €129 yoki $49), ular eskirgan bo‘lishi mumkin; ishonmang, rasmiy sahifani ko‘ring.

Litsenziya narxiga server xarajati qo‘shiladi. Rasmiy hujjat kuniga 100 000 dan kam klik uchun VPS’da 4 GB RAM va 2 CPU’ni tavsiya qiladi. Server kompaniyalari (DigitalOcean, Hetzner va boshqalar) hujjatda sanalgan; ularning narxini o‘zlari sahifasidan ko‘ring. O‘zbekistondan chet el kartasi bilan to‘lov mumkinmi — kafolat bera olmaymiz, o‘z bankingizda tekshiring. Bepul reja yo‘q: “Keitaro tracker free” qidiruviga rasmiy javob topilmadi, faqat jonli demo va ro‘yxatdan o‘tish bor.

### Keitaro’da AI bormi

Rasmiy hujjatlar menyusida “MCP” bo‘limi bor, ammo uning nima qilishini tekshirmadik, shuning uchun AI imkoniyati sifatida yozmaymiz. Amalda ChatGPT, Claude yoki Gemini trekerning yonida yordam beradi: UTM nomlarini bir xil qilish, hisobotni tahlil qilish uchun CSV’ni tushuntirish, postback havolasini tekshirish. Mijozlar ma’lumotini (telefon, ism) AI’ga yubormang — faqat raqamli hisobotni bering.

## Kimga Keitaro kerak va kimga kerak emas

Qaror qoidasi bitta: **“Mening reklamam odamni saytga olib boradimi va bir nechta variantni solishtirishim kerakmi?”**

| Vaziyat | Tracker kerakmi |
|---|---|
| Meta lid-forma, lidlar CRM’ga tushadi | Yo‘q. Kabinet va CRM yetadi |
| Instagram’dan Direct’ga yozishadi | Yo‘q |
| Bitta landing, kuniga 20–30 klik | Yo‘q. UTM va GA4 yetadi |
| 3–5 landing, har biriga alohida reklama, oyiga 3 000+ klik | Ehtimol |
| Meta + Google + Telegram bitta hisobotda, CRM bilan postback | Ha, yoki Google Sheets bilan hisob |
| Server yuritadigan texnik odam yo‘q | Yo‘q yoki tayyor “bulut” yechim |

Qaror shu: server sozlay oladigan odam, bir nechta manba va sayt trafigi bo‘lsa — Keitaro mantiqli. Aks holda u haftalab vaqt oladi, foydasi esa Google Sheets’dagi jadvalga teng.

## Level Marketing tajribasi: lid narxi trekerdan oldin qayerdan keladi

Biz Toshkentdagi marketing agentlikmiz: 3 yil, 200 dan ortiq loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjet boshqarilgan. Amaliyotda trekerdan oldin to‘g‘ri savol boshqa: lid qancha turadi va u sotuvga aylandimi.

O‘z reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma reklamalari, 2026-yil noyabrgacha) lid narxi nishaga qarab keskin farq qiladi. Bu reklama raqamlari, sotuv emas:

| Nisha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asboblar do‘konlari | $0,39 |
| Klinikalar va tibbiyot | $0,49 |
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Ko‘chmas mulk va qurilish | $2,02 |
| Mebel va interer | $4,39 |

Bu raqamlardan amaliy qoida: agar mebel lidi $4, kurs lidi $1,6 turadigan bo‘lsa, “eng arzon lid” emas, “CRM’da qo‘ng‘iroqqa yetgan lid narxi” muhim. Shuning uchun lid-formali biznes uchun asosiy hisob kabinet + CRM’dir, tracker emas. Agar lid-formani saytga o‘tkazib landing sinab ko‘rmoqchi bo‘lsangiz, avval oddiy A/B yo‘lini tanlang: [A/B va multivariant test](/blog/ab-va-multivariant-test/) qoidalariga qarang.

Lidga 30 daqiqa ichida javob berish bizning ichki talabimiz: sekin javob arzon lidni ham qimmatga aylantiradi. Elektronika do‘konida reklama, kontent va sotuv birga qanday ishlaganini [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/) maqolasida o‘qing.

Reklamangiz bo‘yicha qaysi hisob sizga kerakligini bepul auditda birga ko‘rib chiqamiz: [ariza qoldiring](/ariza/).

## Keitaro bilan 3 ta qonuniy ish

Quyidagi uchta usul reklama qoidalariga zid emas.

### 1. Landinglarni split-test qilish

Bitta kampaniya, ikkita yoki uchta sahifa. Tracker trafikni teng bo‘ladi (masalan 33/33/33) va har bir sahifadan nechta ariza kelganini yozadi. Hujjatda “Split Testing of Landing Pages and Offers” bo‘limi shu uchun. Qoida: bir vaqtda bitta o‘zgartirish (sarlavha yoki forma, ikkalasi emas), va har sahifa kamida 100 klik yig‘guncha xulosa qilmang.

### 2. UTM va sub-id bo‘yicha lid narxi

Har bir reklama havolasiga o‘z belgisini qo‘yasiz (masalan `sub_id=reels_01`). Keyin hisobotda har kreativ bo‘yicha xarajat va lidni ko‘rasiz. UTM’ni bir xil yozish uchun [UTM nomlash standarti](/blog/utm-nomlash-standarti/) maqolasidagi lug‘atdan foydalaning; asoslari [UTM-belgilar](/blog/utm-belgilar/) maqolasida.

### 3. CRM’dan postback

Lid “sotuv” bosqichiga o‘tganda CRM trekerga signal yuboradi. Shunda hisobot “lid narxi” emas, “sotuv narxi”ni ko‘rsatadi. Bu eng foydali, lekin eng murakkab qism: CRM’ingiz webhook yoki URL chaqiruvini qo‘llashi kerak.

## Misol: 3 ta landing, bitta kampaniya

Shartli misol (raqamlar illyustratsiya, haqiqiy natija emas). O‘quv markazi 3 ta sahifani sinaydi, har biriga 1 000 000 so‘m reklama sarflanadi:

| Landing | Klik | Ariza | Konversiya | Lid narxi |
|---|---|---|---|---|
| A: uzun sahifa | 520 | 26 | 5,0 % | 38 462 so‘m |
| B: qisqa sahifa + forma | 610 | 42 | 6,9 % | 23 810 so‘m |
| C: sinov darsi taklifi | 480 | 48 | 10,0 % | 20 833 so‘m |

Hisob: konversiya = ariza ÷ klik (26 ÷ 520 = 5 %), lid narxi = 1 000 000 ÷ ariza. Birinchi qarashda C yutadi. Lekin CRM’dan postback kelsa, ko‘rinish o‘zgarishi mumkin: C’ning 48 lididan 5 tasi yozilsa, qatnashuv narxi 200 000 so‘m, B’ning 42 lididan 6 tasi yozilsa — 166 667 so‘m. Shuning uchun faqat lid soniga qarab “g‘olib”ni tanlamang, [konversiya](/blog/konversiya-nima/) va [lid](/blog/lid-nima/) tushunchalarini oxirigacha kuzating.

## Alternativa: UTM + GA4 + CRM

Ko‘pchilik uchun tracker o‘rnini bu uch bo‘g‘in bosadi:

- **UTM havolalari** — har bir reklamaga belgilar.
- **Google Analytics 4** — saytga kelgan trafik va ariza hodisasi. Sozlash: [Google Analytics 4 qo‘llanmasi](/blog/google-analytics-4/).
- **Google Tag Manager** — hodisalarni kodsiz ulash: [Google Tag Manager](/blog/google-tag-manager/).
- **CRM** — lid manbasi maydoni va sotuv bosqichi.

Agar sotuv jarayonida telefon ko‘p bo‘lsa, qo‘ng‘iroqlarni ham manbaga bog‘lash kerak bo‘ladi: bunga [Calltouch nima](/blog/calltouch-biznes-uchun/) va [Roistat nima](/blog/roistat-biznes-uchun/) maqolalari yordam beradi (bu bulutli xizmatlar, server kerak emas). Oddiy jadval: ustunlar “manba, sarf, lid, sotuv, daromad” — haftada bir to‘ldirsangiz, 80 % masalani hal qiladi.

## Cloaking va qoidabuzarlik: nima uchun o‘rgatmaymiz

Keitaro hujjatlarida “Black and White lists” va bot ro‘yxatlari kabi bo‘limlar bor. Internetda bunday treker ko‘pincha cloaking uchun tilga olinadi: reklama tekshiruvchisiga bir sahifa, haqiqiy odamga boshqasini ko‘rsatish. Bu Meta va Google reklama qoidalarini buzadi, akkaunt bloklanishiga olib keladi. Biz bu usulni tavsiya qilmaymiz va o‘rgatmaymiz. Faqat yuqoridagi uch qonuniy ishni qiling va reklama siyosatini [Meta reklama standartlari](https://transparency.meta.com/policies/ad-standards/) sahifasidan tekshirib turing.

Ma’lumot xavfsizligi: trekerdagi klik logida IP, qurilma va shahar bor. Shaxsiy ma’lumotni (telefon raqami) postback URL’iga qo‘ymang, faqat anonim identifikator (klik ID) yuboring.

## Savol-javob

### Keitaro tracker nima uchun kerak?

Reklama klikini sayt ichidagi harakat va lid bilan bog‘lash uchun: qaysi manba va landing arizani olib kelganini ko‘rish. Meta lid-formali oddiy biznesga ko‘pincha kerak emas.

### Keitaro tracker bepulmi?

Rasmiy narx sahifasida bepul reja ko‘rinmadi: Starter yillik to‘lovda oyiga 40 €. Bundan tashqari server uchun to‘laysiz. Joriy shartlarni keitaro.io’dan tekshiring.

### Keitaro tracker integration: CRM bilan ulanadimi?

Ha, S2S postback orqali: CRM yoki sayt trekerning postback manziliga so‘rov yuboradi. Facebook, Google Ads va TikTok bilan integratsiyalar hujjatda keltirilgan. CRM’ingiz webhook qo‘llashi kerak.

### Keitaro o‘rniga nima ishlatsa bo‘ladi?

UTM + Google Analytics 4 + CRM’dagi “manba” maydoni, qo‘ng‘iroqlar uchun esa Calltouch yoki Roistat. Bu texnik bilimni kam talab qiladi.

## Xulosa

Keitaro kuchli, lekin tor vazifa uchun: bir nechta manba, ko‘p landing va yetarlicha trafik. Meta lid-forma bilan ishlaydigan mahalliy biznesga avval lid sifati, CRM va javob tezligi muhim. Reklamangizda qaysi hisob sizga haqiqatan kerakligini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [Google Tag Manager: teglar, triggerlar va xatolarsiz o‘rnatish](/blog/google-tag-manager/)
- [Roistat nima: narxi, kuzatuv va Google Sheets alternativasi](/blog/roistat-biznes-uchun/)
