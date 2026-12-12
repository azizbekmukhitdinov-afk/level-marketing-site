---
title: Firebase nima: Spark va Blaze narxi, push-xabar va analitika
description: Firebase nima, biznes egasi uchun qaysi mahsulotlari kerak, Spark va Blaze rejalari (2026-yil dekabr), push, analitika va hosting misollari, dasturchiga 8 savol.
date: 2026-12-13
slug: firebase-biznes-uchun
type: article
tags: firebase, google firebase, push-xabar, ilova analitikasi, hosting
key: firebase-biznes-uchun
rubric: biznes
---

Firebase — bu Google’ning ilova va saytlar uchun tayyor “orqa qism” xizmati: foydalanuvchilar kirishi, ma’lumotlar bazasi, push-xabarlar, analitika va hosting bir panelda. Dasturchi serverni noldan yozmaydi, bu vaqt va pulni tejaydi. Biznes egasi uchun asosiy savol: qaysi qismi bepul, qaysi biriga pul ketadi va kim nazorat qiladi.

## Firebase nima va u kimga kerak

Firebase — Google’ning Android, iOS va veb-ilovalar uchun mahsulotlar to‘plami. Rasmiy sahifada ular “Build” (Auth, Firestore, Hosting, Cloud Functions, Storage) va “Run” (Cloud Messaging, Crashlytics, Analytics, App Distribution, Remote Config) guruhlariga bo‘lingan. Hammasi bitta loyihada ishlaydi va hisob-kitob ham bitta: [Firebase narxlari](https://firebase.google.com/pricing).

Firebase nimaga tegishli emas: u sayt yaratuvchi yoki “ilova yasab beruvchi” emas. U dasturchi uchun vosita. Agar sizda Telegram bot yoki oddiy sayt bo‘lsa, Firebase kerak bo‘lmasligi mumkin. Mobil ilova yoki kuchli push-xabar, ilova ichidagi analitika kerak bo‘lsa, Firebase ko‘p hollarda birinchi tanlovlardan biri.

O‘zbekistondan foydalanish: rasmiy narxlar sahifasida alohida mamlakatlar ro‘yxati va to‘lov usullari ko‘rsatilmagan. Pullik reja (Blaze) uchun to‘lov kartasi kerak, uning o‘tishini oldindan o‘zingiz tekshiring; Free (Spark) reja uchun karta talab qilinmaydi.

## Firebase mahsulotlari biznes tilida

| Mahsulot | Nima qiladi | Biznesga nima beradi |
|---|---|---|
| Authentication | Telefon, email, Google orqali kirish | Mijoz kabineti, bonuslar |
| Cloud Firestore | Bulutdagi baza | Buyurtmalar, katalog, bron |
| Hosting | Statik sayt va veb-ilova joylashtirish | Landing, ichki panel |
| Cloud Messaging (FCM) | Push-xabar yuborish | Aksiya, buyurtma holati |
| Analytics | Ilova ichidagi hodisalar | Qaysi tugma bosildi, qayerda ketdi |
| Crashlytics | Ilova uzilishlari hisoboti | Qaysi telefonda ilova yopiladi |
| App Distribution | Sinov versiyasini testerlarga tarqatish | Chiqishdan oldin tekshiruv |

Boshqa muqobil: [Supabase](/blog/supabase-biznes-uchun/) ochiq kodli backend sifatida shunga o‘xshash vazifani bajaradi. Tanlov dasturchi tajribasi va ilova turiga bog‘liq.

## Firebase narxi: Spark va Blaze (2026-yil dekabr holatiga)

Rasmiy narxlar sahifasida ikki reja: Spark (to‘lov usuli talab qilinmaydi, bepul limitlar) va Blaze (pay-as-you-go, ishlatganingizcha to‘laysiz; shartlarga mos kelsangiz $300 bepul kredit; Spark’dagi bepul limitlar Blaze’da ham saqlanadi). Qoidalar o‘zgarishi mumkin: to‘lashdan oldin [firebase.google.com/pricing](https://firebase.google.com/pricing) sahifasini qayta o‘qing.

| Qism | Bepul limit (sahifadagi ma’lumot) |
|---|---|
| Cloud Messaging, Analytics, Crashlytics, App Distribution | Bepul (no-cost) |
| Authentication (email, Google va b.) | 50 000 faol foydalanuvchi/oy gacha bepul |
| Authentication, telefon (SMS) | Spark’da mavjud emas; Blaze’da har yuborilgan SMS uchun to‘lov |
| Firestore (Standard) | 1 GiB, kuniga 50 000 o‘qish, 20 000 yozish, 20 000 o‘chirish |
| Hosting | 10 GB saqlash, kuniga 360 MB trafik; oshgani pullik |
| Cloud Functions, Cloud Storage | Spark ustunida “Not applicable”, bepul limitlar Blaze uchun yozilgan |

Eng muhim 2 narsa: telefon raqami bo‘yicha kirish (SMS kod) pullik reja va har SMS’ga to‘lovni talab qiladi, kuniga 360 MB hosting trafigi esa kichik landing uchun ham tez tugashi mumkin (pastdagi hisobga qarang). SMS narxi mamlakatga qarab farqlanadi, aniq stavkani rasmiy sahifadagi “current rates” bo‘limida ko‘ring.

## Firebase bilan 3 ta biznes vazifa

### 1. Do‘kon ilovasi uchun push-xabar

Cloud Messaging bepul. Dasturchi ilovaga FCM’ni ulaydi, siz esa Firebase console’dagi Messaging bo‘limidan xabar yozasiz yoki tizimingiz (CRM, sayt) avtomatik yuboradi. Push turlari: buyurtma qabul qilindi, kuryer yo‘lda, savat esingizdami, aksiya. Qoida: bir foydalanuvchiga haftada 2–3 tadan ko‘p yubormang, aks holda ilova o‘chiriladi.

### 2. Ilova analitikasi

Firebase Analytics ilova ichidagi hodisalarni (event) yig‘adi: ro‘yxatdan o‘tish, savatga qo‘shish, buyurtma. Dasturchidan 5 ta hodisa so‘rang: `sign_up`, `view_item`, `add_to_cart`, `begin_checkout`, `purchase`. Shunda “ilovani 100 kishi yukladi, 12 tasi buyurtma berdi” degan voronka ko‘rinadi. Sayt tarafi uchun [Google Analytics 4](/blog/google-analytics-4/) maqolasiga qarang.

### 3. Landing yoki ichki panelni Hosting’da joylashtirish

Hosting statik sayt va bir sahifali ilovalarni global CDN’ga bitta buyruq bilan joylaydi (rasmiy hujjat). Dasturchi uchun ketma-ketlik: `npm install -g firebase-tools`, `firebase login`, `firebase init hosting`, `firebase deploy`. Custom domen va SSL Spark’da ham ko‘rsatilgan. Domen va hosting asoslari: [Domen nima, hosting nima](/blog/domen-va-hosting-nima/).

## Firebase console, login va boshqa savollar

Firebase console — Google akkaunt bilan kiriladigan boshqaruv paneli (firebase.google.com saytida “Go to console”). Loyiha egasi sizning Google akkauntingiz bo‘lishi kerak, dasturchi esa rol bilan taklif qilinadi: aks holda ilova dasturchining akkauntida qoladi. Egasining Google akkauntida ikki bosqichli tekshiruvni yoqing: [Google Authenticator maqolasi](/blog/google-authenticator-biznes-uchun/).

**Firebase App Distribution** — Android va iOS’ning chiqarilmagan versiyalarini ishonchli testerlarga tarqatadigan vosita, rasmiy narxlar sahifasida bepul ko‘rsatilgan. Do‘kon ilovasini Google Play’ga yuklashdan oldin testerlarga shu orqali berish mumkin: [Google Play Console maqolasi](/blog/google-play-console-biznes-uchun/).

**Firebase Studio** bo‘yicha rasmiy sahifada yozilgan: Firebase Studio 2027-yil 22-martda to‘xtatiladi (sunsetting), 2026-yil 22-iyundan boshlab yangi workspace ochish va ro‘yxatdan o‘tish o‘chirilgan; mavjud workspace’larni Google AI Studio yoki Google Antigravity’ga ko‘chirish mumkin. Firebase’ga allaqachon joylangan ilovalar to‘xtamaydi, Firestore va Authentication kabi asosiy mahsulotlarga bu ta’sir qilmaydi. Shuning uchun Firebase Studio’da yangi loyiha boshlamang: [manba](https://firebase.google.com/docs/studio).

**Firebase MCP** — hujjatlarda “AI tools, skills, & MCP” bo‘limida tilga olingan: AI yordamchilarni (masalan, kod yozuvchi agentlarni) Firebase bilan ulash vositasi. Biznes qoidasi: bunday ulanish loyihangizga dasturchi huquqlari bilan kiradi, shuning uchun uni faqat ishonchli dasturchida va ishchi loyihada emas, test loyihada ishlating.

## Hisob kutilmaganda oshib ketishi: byudjet va ogohlantirish

Rasmiy “Avoid surprise bills” sahifasi bo‘yicha: Blaze’ga o‘tganingizda tizim avtomatik ravishda “alerts-only” byudjet o‘rnatishni taklif qiladi; bu byudjet faqat elektron pochta orqali xabar beradi, xizmatni **to‘xtatmaydi**. To‘xtatadigan “spend cap” byudjetlari faqat Firebase AI Logic, App Hosting, Cloud Functions va Extensions uchun mavjud: xarajat 100% ga yetganda xizmat oyning qolgan qismiga to‘xtatiladi.

Yozilgan keng tarqalgan sabablar: bazadagi so‘rovga limit qo‘yilmagani (millionlab natija) va Cloud Functions’ning bir-birini chaqiruvchi cheksiz sikli. Sinovni mahalliy Emulator Suite’da o‘tkazish tavsiya etiladi: [manba](https://firebase.google.com/docs/projects/billing/avoid-surprise-bills).

Dasturchiga 8 ta savol:

1. Loyiha egasi kimning Google akkaunti?
2. Spark’da qolamizmi yoki Blaze kerakmi va nega?
3. Telefon orqali kirish (SMS) ishlatilsa, oylik SMS xarajati qancha bo‘ladi?
4. Budget alert qaysi email’ga o‘rnatilgan va qaysi chegarada?
5. Firestore so‘rovlarida limit bormi?
6. Xavfsizlik qoidalari (Security Rules) yozilganmi va tekshirilganmi?
7. Test va ishchi loyiha alohida-alohidami?
8. Zaxira va kodni olish qanday: dasturchi ketsa nima bo‘ladi?

## Shartli hisob: bepul limit qachon tugaydi

Shartli misol: kichik do‘kon ilovasi va bitta landing.

| Qism | Hisob | Natija |
|---|---|---|
| Firestore o‘qish | Kuniga 1 500 foydalanuvchi × 30 o‘qish = 45 000 | 50 000 bepul limit ichida |
| Firestore o‘qish (o‘sish) | 2 500 foydalanuvchi × 30 = 75 000 | 25 000 o‘qish limitdan oshiq |
| Hosting trafik | Sahifa 2 MB; 360 MB ÷ 2 MB | kuniga ≈ 180 tashrif |
| Telefon orqali kirish | 1 000 yangi ro‘yxatdan o‘tish × 1 SMS | 1 000 ta pullik SMS |

Ko‘rinib turibdiki, bepul reja prototip va kichik ilova uchun yetadi, lekin reklama bilan trafik kelsa, limitlar tez tugaydi. Hosting’da kuniga 180 tashrifdan keyin ham pul to‘lash kerak (rasmiy sahifada Blaze’da trafik $0,15/GB). Narxlar o‘zgaradi, shuning uchun hisobni dasturchi bilan joriy sahifa bo‘yicha qayta tekshiring.

## Level Marketing tajribasi: reklama raqamlarini ilova hodisalari bilan bog‘lash

Biz Toshkentdagi marketing agentligimiz: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis va 30 dan ortiq brend bor, Meta kabinetlarida 600 000 dollardan ko‘p byudjetni boshqarganmiz. Firebase biznes uchun foydali bo‘lishi uchun u reklama raqamlari bilan yonma-yon ko‘rilishi kerak.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lid-forma reklamasi): elektronika va asboblar do‘konlarida $0,39, ta’limda $1,59, mebel va interyerda $4,39. Bular reklama raqamlari, sotuv emas. Lid narxi va ilovadagi `purchase` hodisasi birgalikda ko‘rilganda aniq bo‘ladi: reklama arzon lid olib keldi, lekin ilovada buyurtma bermadi, demak muammo ilovada yoki sotuv bosqichida.

Amaliy qoidalar:

- Dasturchidan hodisalarni reklama bilan solishtirish uchun nomlab bering va nomlarni hujjatga yozing: aks holda hisobotda “nima sanalyapti” noma’lum.
- Reklamani optimallashtirish (jarayonimizning 5-qadami) tasdiqlangan raqamga tayanadi. Hodisa noto‘g‘ri sanalsa, optimallashtirish ham noto‘g‘ri bo‘ladi.
- Ilovada ro‘yxatdan o‘tgan, lekin buyurtma bermagan odamga push yuborishdan oldin shaxsiy aloqa yo‘lini ham ko‘rib chiqing: bizda lidga 30 daqiqa ichida javob berish qoidasi bor, chunki tez aloqa ko‘pincha avtomatik xabardan kuchliroq bo‘ladi.
- Ilova analitikasi bilan bir qatorda mijoz bilan aloqa tarixini ham saqlang: bizda o‘z CRM tizimimiz bor va undagi AI yordamchi qo‘ng‘iroq qilinmagan lidlarni eslatadi.

Organik video bilan olingan natija namunasi: [iTOPS keysi: 3 oyda 6 million organik ko‘rish](/blog/keys-itops/). Reklama va ilova analitikangizni birga ko‘rib chiqamiz: [bepul audit uchun ariza qoldiring](/ariza/).

## Savol-javob

### Firebase bepulmi?

Spark rejasi to‘lov usulini talab qilmaydi va ko‘pgina mahsulotlarda bepul limitlar bor. Blaze’da ishlatganingizcha to‘laysiz, Spark’dagi bepul limitlar saqlanadi. Aniq limitlar rasmiy sahifada ko‘rsatilgan.

### Firebase Studio hali ishlayaptimi?

Rasmiy hujjatga ko‘ra, Firebase Studio 2027-yil 22-martda to‘xtatiladi, 2026-yil 22-iyundan yangi workspace ochish o‘chirilgan. Yangi loyiha uchun boshqa vositadan foydalaning.

### Firebase Hosting’da sayt joylashtirsa bo‘ladimi?

Ha, statik va bir sahifali saytlar uchun; custom domen va SSL ko‘rsatilgan. Kunlik 360 MB bepul trafik chegarasini e’tiborda tuting.

### Firebase Analytics va Google Analytics farqi nima?

Firebase Analytics ilova ichidagi hodisalarni yig‘adi, GA4 esa sayt va ilovani birgalikda ko‘rsatadi. Aniq ulanish usulini dasturchi bilan kelishing.

## Xulosa

Firebase — ilova uchun tayyor orqa qism: push, analitika va hosting bepul limitlar bilan boshlanadi, lekin telefon orqali kirish va ko‘p so‘rovlar pullik bo‘lishi mumkin. Loyiha egasi bo‘lib o‘zingiz turing, budget alert o‘rnating va dasturchiga yuqoridagi 8 savolni bering. Reklama va ilova hisobotini birlashtirmoqchi bo‘lsangiz, Level Marketing bepul auditini so‘rang.

## Shu mavzuda yana

- [Supabase nima: narxi, xavfsizligi va Lovable bilan aloqasi](/blog/supabase-biznes-uchun/)
- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [FlutterFlow nima: ilova narxi, AI va Telegram bilan farqi](/blog/flutterflow-biznes-uchun/)
