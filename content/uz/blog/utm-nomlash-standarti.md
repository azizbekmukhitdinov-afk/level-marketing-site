---
title: UTM nomlash standarti: butun jamoa uchun bitta lug‘at
description: UTM lug‘ati qanday tuziladi: kichik harf qoidasi, source va medium uchun ruxsat etilgan qiymatlar, kampaniya nomi shabloni, generator jadval va eski ma’lumotni tozalash.
date: 2026-12-01
slug: utm-nomlash-standarti
type: article
tags: UTM, analitika, GA4, target reklama
key: utm-nomlash-standarti
rubric: target
---

UTM-belgilarni qo‘yish oson, ularni bir xil qo‘yish esa qiyin. Bir targetolog «Instagram», ikkinchisi «ig», SMM menejer «insta» deb yozadi — va oy oxirida hisobotda bitta kanal uch qatorga bo‘linib ketadi. Bu maqolada butun jamoa uchun bitta UTM lug‘atini qanday tuzish, kampaniya nomi shablonini, generator jadvalni va eski chalkash ma’lumotni tozalashni ko‘rib chiqamiz.

## Nega standart kerak: muammo qayerda

UTM nima ekanini [UTM-belgilar haqidagi asosiy maqolada](/blog/utm-belgilar/) tushuntirganmiz. Bu yerda gap boshqa narsada: belgilar bor, lekin ular bilan hisobot qurib bo‘lmaydi. Sabab odatda uchta:

- **Registr.** Google Analytics 4 yordam markazida aytilishicha, parametr qiymatlari [registrga sezgir](https://support.google.com/analytics/answer/10917952): `utm_source=google` va `utm_source=Google` — ikki xil manba.
- **Sinonimlar.** «telegram», «tg», «t.me», «telegram_kanal» — bitta manba to‘rt xil yozilgan.
- **Ma’nosiz kampaniya nomlari.** «test2», «yangi», «kampaniya_final» — uch oydan keyin hech kim bu nima bo‘lganini eslamaydi.

Natijada CRM’dagi sotuvlarni manba bo‘yicha guruhlaganda yarmi «boshqa» yoki «noma’lum» bo‘lib qoladi. Bunday hisobot bilan byudjetni kanallar o‘rtasida taqsimlab bo‘lmaydi. [Uchdan-uchgacha analitika](/blog/uchdan-uchgacha-analitika/) ham aynan shu bo‘g‘inda uziladi.

## Lug‘atning 6 asosiy qoidasi

1. **Faqat kichik lotin harflari.** Hech qachon bosh harf, kirill yoki emoji yo‘q.
2. **So‘zlar orasida faqat pastki chiziq** (`_`). Bo‘sh joy havolada `%20` ga aylanadi, chiziqcha va pastki chiziq aralashsa — qidiruv va filtr buziladi. Bitta belgini tanlang.
3. **Har bir parametr uchun yopiq ro‘yxat.** source va medium faqat lug‘atdagi qiymatlardan tanlanadi, yangi qiymat faqat lug‘at egasi orqali qo‘shiladi.
4. **Kampaniya nomi — shablon bo‘yicha**, erkin matn emas.
5. **Shaxsiy ma’lumot yo‘q.** UTM’ga mijoz ismi, telefon yoki email yozilmaydi — havola ochiq ko‘rinadi.
6. **Lug‘atning bitta egasi bor.** Odatda bu marketing rahbari yoki analitik. Usiz ro‘yxat bir oyda «o‘sib» ketadi.

## source va medium: ruxsat etilgan qiymatlar

GA4 trafikni kanallarga (Paid Social, Organic Social, Email va hokazo) avtomatik ajratadi va buni source va medium qiymatlariga qarab qiladi. [Standart kanal guruhlari qoidalariga](https://support.google.com/analytics/answer/9756891) ko‘ra, masalan, pullik kanal sifatida medium `^(.*cp.*|ppc|retargeting|paid.*)$` ifodasiga mos kelishi kerak, organik ijtimoiy tarmoq uchun `social` kabi qiymatlar, email uchun `email` ishlaydi. Shuning uchun lug‘atni GA4 tushunadigan qiymatlar atrofida quring.

| Kanal | utm_source | utm_medium | Izoh |
|---|---|---|---|
| Instagram/Facebook reklama | instagram yoki facebook | paid_social | GA4 «paid» so‘zini taniydi |
| Instagram profil havolasi | instagram | social | organik |
| Telegram kanal posti (o‘zimizniki) | telegram | social | organik |
| Telegram’dagi pullik post | telegram | paid_social | kanal nomi utm_content’da |
| Telegram Ads | telegram_ads | cpc | |
| Google qidiruv | google | cpc | avtoteg yoqilgan bo‘lsa ham qo‘lda havola uchun |
| Yandex Direkt | yandex | cpc | |
| Email rassilka | email | email | |
| SMS | sms | sms | GA4’da «Unassigned» bo‘lishi mumkin |
| Hamkor sayt yoki blogger | hamkor_nomi | referral | |
| QR-kod (oflayn) | qr | offline | joy utm_content’da |

Ro‘yxatga kirmagan qiymat ko‘rinsa — bu xato, uni tuzatish kerak. Kanal guruhlari qoidalari vaqt o‘tishi bilan yangilanadi, shuning uchun lug‘atni yiliga bir marta GA4 yordam sahifasi bilan solishtiring.

## Kampaniya nomi shabloni

utm_campaign eng ko‘p chalkashadigan maydon. Unga erkin matn emas, qismlardan yig‘iladigan shablon kerak:

`yil-oy_mahsulot_maqsad_auditoriya_geo`

Masalan: `2026-12_divan_lid_lookalike_toshkent`. Har bir qism ham o‘z ro‘yxatidan olinadi:

| Qism | Ruxsat etilgan qiymatlar (namuna) |
|---|---|
| yil-oy | 2026-12 (ishga tushirilgan oy) |
| mahsulot | divan, kreslo, matras, audit |
| maqsad | lid, sotuv, trafik, qamrov, xabar |
| auditoriya | keng, qiziqish, lookalike, retarget, baza |
| geo | toshkent, viloyat, uz |

utm_content kreativni bildiradi: `video_sharh_v2`, `karusel_narx_v1`. utm_term qidiruv reklamasida kalit so‘z uchun qoladi.

Muhim nuance: reklama kabinetidagi kampaniya nomi va utm_campaign bir xil bo‘lsin. Shunda kabinet ma’lumotini CRM bilan bitta kalit orqali birlashtirasiz.

## Dinamik parametrlar: qo‘lda yozmaslik

Meta reklamasida havolaga qiymatni qo‘lda yozish shart emas — URL parametrlari maydoniga dinamik o‘zgaruvchilarni qo‘yish mumkin. Meta dasturchilar hujjatlarida `{{campaign.name}}`, `{{adset.name}}`, `{{ad.name}}` kabi [o‘zgaruvchilar tasvirlangan](https://developers.facebook.com/docs/instagram/ads-api/guides/url-tags-for-tracking); ular nomni reklama birinchi marta e’lon qilingan paytdagi holatida saqlaydi. Demak, nom shablonga mos bo‘lsa, UTM ham avtomatik toza bo‘ladi. Kampaniyani keyin qayta nomlasangiz, eski nom havolada qolishi mumkin — shuning uchun nomni ishga tushirishdan oldin to‘g‘ri qo‘ying.

Google Ads’da avtomatik teglash (gclid) GA4 bilan bog‘langanda manbani o‘zi aniqlaydi, lekin CRM’ga arizani manba bilan saqlash uchun qo‘lda UTM ham foydali. Konversiyalarni sozlash bo‘yicha — [Google Ads konversiyalari](/blog/google-ads-konversiya-sozlash/) maqolasida.

## Generator jadval: havola qo‘lda yozilmaydi

Eng ishonchli usul — Google Sheets’da UTM generator. Ustunlar:

| Ustun | Qanday to‘ldiriladi |
|---|---|
| Sahifa URL | qo‘lda |
| source | ochiladigan ro‘yxat (lug‘at varag‘idan) |
| medium | ochiladigan ro‘yxat |
| yil-oy, mahsulot, maqsad, auditoriya, geo | ochiladigan ro‘yxatlar |
| utm_campaign | formula: qismlarni `_` bilan birlashtiradi |
| utm_content | qo‘lda, lekin LOWER va SUBSTITUTE bilan tozalanadi |
| Tayyor havola | formula |
| Kim, qachon | qo‘lda |

Tayyor havola formulasi taxminan shunday: `=A2&IF(ISNUMBER(SEARCH("?";A2));"&";"?")&"utm_source="&B2&"&utm_medium="&C2&"&utm_campaign="&I2&"&utm_content="&LOWER(SUBSTITUTE(J2;" ";"_"))`. Ochiladigan ro‘yxatlar uchun Sheets’dagi «Data validation» funksiyasi ishlatiladi — u ro‘yxatdan tashqari qiymatni kiritishga ruxsat bermaydi. Jadval funksiyalari haqida batafsil — [Google Sheets marketolog uchun](/blog/google-sheets-marketolog-uchun/) maqolasida.

Qoidaga bitta jumla qo‘shing: «Jadvalda yo‘q havola reklamaga qo‘yilmaydi». Shu bilan har bir havolaning tarixi qoladi.

## Shartli misol: eski chalkash ma’lumotni tozalash

Shartli misol. Mebel do‘konida 3 oy davomida CRM’ga 1 200 ta ariza tushgan. utm_source maydonida 23 xil qiymat bor: «Instagram», «instagram», «IG», «insta», «tg», «Telegram», «telegram_kanal», bo‘sh va hokazo.

Tozalash tartibi:

1. CRM’dan arizalarni manba maydoni bilan Sheets’ga eksport qiling.
2. Barcha noyob qiymatlar ro‘yxatini oling (UNIQUE funksiyasi).
3. Yonidagi ustunga har biri uchun «to‘g‘ri» qiymatni yozing — bu moslik jadvali.
4. VLOOKUP yoki XLOOKUP bilan har bir arizaga tozalangan manbani qo‘shing.
5. Asl ustunni o‘chirmang — yangi ustun yonida tursin.

| Holat | Arizalar | Ulush |
|---|---|---|
| Tozalashdan oldin: noma’lum/bo‘sh | 380 | 32% |
| Tozalashdan keyin: noma’lum/bo‘sh | 140 | 12% |
| Instagram (barcha yozilishlar birlashgan) | 610 | 51% |
| Telegram | 290 | 24% |
| Google | 160 | 13% |

Moslik jadvali 23 qiymatni 6 tagacha qisqartirdi va «noma’lum» ulushi 32% dan 12% ga tushdi. Qolgan 12% — UTM’siz havolalar (masalan, profil havolasi belgisiz qo‘yilgan). Ularni orqaga qaytarib bo‘lmaydi, lekin keyingi oydan boshlab yo‘qotish to‘xtaydi.

Moslik jadvalini saqlab qo‘ying: u yangi xato yozilishlarni ham avtomatik tuzatadi, to jamoa standartga o‘rganib olguncha.

## Joriy etish: 2 haftalik reja

- **1–2-kun.** Lug‘at varag‘ini tuzing: source, medium, kampaniya qismlari.
- **3–4-kun.** Generator jadvalni ochiladigan ro‘yxatlar bilan qiling.
- **5-kun.** Jamoaga 20 daqiqalik tushuntirish: nima uchun va qanday.
- **6–10-kun.** Barcha faol reklamalardagi havolalarni yangi standartga o‘tkazing. Instagram bio, Telegram kanal tavsifi, QR-kodlarni unutmang.
- **11–14-kun.** CRM’da kelgan arizalarni tekshiring: «noma’lum» ulushi tushdimi?

Keyin oyda bir marta 10 daqiqa: CRM’dagi yangi noyob qiymatlarni lug‘at bilan solishtirish. Kabinet va CRM raqamlari farqlansa — [bu maqoladagi 7 sababni](/blog/kabinet-va-crm-lidlar/) tekshiring.

## Ko‘p uchraydigan xatolar

- **Sayt ichki havolalariga UTM qo‘yish.** Foydalanuvchi o‘z saytingiz ichida UTM’li havolani bossa, manba qayta yoziladi va asl kanal yo‘qoladi.
- **utm_medium’ga kanal nomini yozish.** `utm_medium=instagram` — xato: medium kanal turini bildiradi.
- **Hamma narsani utm_campaign’ga tiqish.** Kreativ, auditoriya va joylashuv bitta uzun satrda bo‘lsa, filtr qilib bo‘lmaydi.
- **Formadagi yashirin maydonlarni unutish.** UTM saytda bo‘ladi, lekin ariza formasi uni CRM’ga uzatmasa — standartdan foyda yo‘q.

## Savol-javob

### Lug‘atni o‘zbek tilida yozish mumkinmi?

Mumkin, lekin faqat lotin harflari va apostrofsiz. `divan`, `toshkent` yaxshi; o‘ va g‘ dagi belgilar havolada kodlanib, filtrni buzadi — `o` va `g` deb yozing.

### Avtomatik teglash bo‘lsa, Google uchun UTM kerakmi?

GA4 uchun gclid yetarli. Lekin arizani CRM’da manba bilan saqlash uchun forma UTM’ni o‘qishi kerak, shuning uchun ko‘pchilik ikkalasini ham ishlatadi.

### Instagram reklamasida source qaysi: instagram yoki facebook?

Bitta Meta kampaniyasi ikkala platformada ko‘rsatiladi. Agar ajratish kerak bo‘lsa, source’ga dinamik platforma o‘zgaruvchisini qo‘yish mumkin; ajratish kerak bo‘lmasa, `meta` kabi bitta qiymat tanlang va unga sodiq qoling.

### Eski ma’lumotni GA4’da qayta yozib bo‘ladimi?

GA4’dagi yig‘ilgan ma’lumotni o‘zgartirib bo‘lmaydi. Tozalash tashqarida — Sheets’da yoki dashbordda moslik jadvali orqali qilinadi.

## Xulosa

UTM standarti — bu bitta varaq lug‘at, bitta generator jadval va bitta mas’ul odam. Shu uchtasi bo‘lsa, oy oxirida har bir kanalning ariza va sotuvini bir qatorda ko‘rasiz va byudjetni raqamlarga qarab taqsimlaysiz. Agar hozirgi hisobotlaringizda manbalarning yarmi «noma’lum» bo‘lsa, Level Marketing’ning bepul auditida reklama, havolalar va CRM o‘rtasidagi uzilishlarni birga topib beramiz.

## Shu mavzuda yana

- [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/)
- [Kabinetdagi lidlar va CRM mos kelmasa: 7 sabab va tekshiruv](/blog/kabinet-va-crm-lidlar/)
- [Stories’da havola stikeri: joylash, matn, UTM va CTR](/blog/stories-havola-stikeri/)
