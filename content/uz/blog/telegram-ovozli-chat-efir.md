---
title: Telegram kanalda efir: ovozli chat, jonli efir va yozib olish
description: Telegram kanal va guruhda ovozli chat va jonli efirni qanday o‘tkazish: savol-javob formati, OBS orqali RTMP, yozib olish, efirni e’lon qilish va yozuvdan foydalanish.
date: 2026-12-01
slug: telegram-ovozli-chat-efir
type: article
tags: Telegram, jonli efir, ovozli chat, Telegram kanal
key: telegram-ovozli-chat-efir
rubric: smm
---

Telegram kanalidagi efir — bu obunachilar bilan real vaqtda gaplashishning eng arzon yo‘li: kamera ham, studiya ham shart emas, ko‘pincha telefon va yaxshi mikrofon yetadi. Lekin ko‘p bizneslar efirni bir marta o‘tkazadi, 15 kishi kiradi va «bizga ishlamaydi» degan xulosaga keladi. Muammo formatda emas, tayyorgarlik va efirdan keyingi ishda. Quyida efir turlari, sozlamalar, e’lon qilish tartibi va yozuvdan qayta foydalanishni ko‘rib chiqamiz.

## Ovozli chat, video chat va jonli efir: farqi nimada

Telegram’da bir nechta jonli format bor va ularning nomi ilova versiyasiga qarab o‘zgarib turadi. Guruhda bu odatda «Video chat» (ovozli rejimda boshlash mumkin), kanalda esa «Live Stream» yoki «Jonli efir» deb ataladi. Telegram [FAQ sahifasiga](https://telegram.org/faq) ko‘ra, jonli efir kanal yoki guruhdan cheklanmagan sondagi tomoshabin uchun o‘tkaziladi. Ovozli chatlar kanallarga 2021-yilda qo‘shilgan va Telegram [blogida](https://telegram.org/blog/voice-chats-on-steroids) ishtirokchilar soniga cheklov yo‘qligi aytilgan.

| Format | Qayerda | Kim gapiradi | Qachon mos |
|---|---|---|---|
| Ovozli chat | Guruh yoki kanal | Admin va «qo‘l ko‘targan» tinglovchilar | Savol-javob, ekspert suhbati, klub uchrashuvi |
| Video chat | Guruh | Kamerasi yoqilgan ishtirokchilar | Kichik jamoa, masterklass, onboarding |
| Jonli efir (Live Stream) | Kanal yoki guruh | Asosan boshlovchi | Taqdimot, mahsulot ko‘rsatuvi, katta auditoriya |
| Efir OBS orqali (RTMP) | Kanal yoki guruh | Boshlovchi, bir nechta kamera, slaydlar | Professional ko‘rsatuv, vebinar |
| Live Stories | Profil, guruh yoki kanal (boost bilan) | Boshlovchi | Qisqa, spontan efir |

Oxirgi qator — yangi imkoniyat: Telegram [blogida](https://telegram.org/blog/live-stories-gift-auctions) yozilishicha, stories’da jonli efirni foydalanuvchilar, shuningdek boost orqali stories ochgan guruh va kanallar boshlashi mumkin. Mavjudligi ilova versiyasi va kanal darajasiga bog‘liq, shuning uchun ilovada tekshiring.

## Efirni qayerdan boshlash va kim boshqaradi

Menyu yo‘li taxminan shunday (versiyalarga qarab o‘zgaradi): kanal profilini oching → yuqoridagi «Live Stream»/«Video chat» tugmasi yoki «⋮» menyusi → «Start now» yoki «Schedule». Efirni boshlash uchun sizda admin huquqi bo‘lishi kerak. Live Stories bo‘yicha blogda aytilganidek, boshqa odamga efirni boshqarishni topshirish uchun unga «Manage Video Chats / Live Streams» admin huquqini bering.

Muhim sozlamalar:

- **Rejalashtirish.** FAQ’da adminlar video chatni oldindan rejalashtirishi mumkinligi aytilgan. Rejalashtirilgan efirni obunachilar oldindan ko‘radi, lekin bunga tayanmang — alohida e’lon post ham yozing.
- **Kim gapira oladi.** Tinglovchilarni ovozsiz qoldirib, «qo‘l ko‘tarish» orqali so‘z berish — savol-javob uchun eng xavfsiz rejim.
- **Spiker va tinglovchi havolalari.** Telegram [Voice Chats 2.0](https://telegram.org/blog/voice-chats-on-steroids) e’lonida ochiq kanal va guruhlar uchun spikerlar va tinglovchilar uchun alohida havolalar bor. Mehmon-ekspertga spiker havolasini yuborasiz, uni qo‘lda ovozini yoqish shart bo‘lmaydi.
- **Nomidan chiqish.** Admin efirga shaxsiy akkaunt yoki kanal nomidan qo‘shilishi mumkin — brend efiri bo‘lsa, kanal nomidan kiring.

## OBS orqali efir (RTMP)

Telefon kamerasi bilan efir oddiy savol-javob uchun yetadi. Agar slaydlar, ekran, ikki kamera yoki logotipli fon kerak bo‘lsa, OBS Studio yoki XSplit kabi dasturlardan efir qilasiz. Telegram [FAQ](https://telegram.org/faq)’da aytilishicha, buning uchun Telegram barcha platformalarda RTMP kalitini beradi. [Blogdagi yo‘riqnomaga](https://telegram.org/blog/downloads-attachments-streaming) ko‘ra, efir oynasida «Start With…» tugmasini bosasiz va dasturga kiritiladigan server manzili va kalitni olasiz.

Amaliy qoidalar:

1. Kalitni hech kimga bermang va ekran yozuvida ko‘rsatmang — kalit bilan istalgan odam sizning kanalingizga efir qila oladi.
2. Efirdan 30 daqiqa oldin yopiq test guruhida sinab ko‘ring: ovoz, kadr, internet tezligi.
3. Blogda OBS’da dasturiy kodlash (x264) sifatliroq ekanligi tavsiya qilingan; kompyuteringiz kuchsiz bo‘lsa, ruxsatni pasaytiring.
4. Tomoshabinlarga ilovani yangilashni eslating — eski versiyalarda efir ochilmasligi mumkin.

## Yozib olish va yozuvdan foydalanish

Telegram [e’loniga](https://www.telegram.org/blog/chat-themes-interactive-emoji-read-receipts) ko‘ra, adminlar jonli efir va video chatni yozib olishi mumkin: «Video va audio» yoki «Faqat audio», video uchun esa vertikal yoki gorizontal format tanlanadi. Yozuv tugagach, fayl adminning «Saved Messages» (Saqlangan xabarlar) chatiga tushadi. Yozib olish yoqilganda sarlavha yonida qizil nuqta ko‘rinadi — ishtirokchilarni oldindan ogohlantiring.

Yozuv efirning ikkinchi hayoti. Ko‘pchilik efirga jonli kirmaydi, lekin keyin yozuvni ko‘radi. Bitta 40 daqiqalik efirdan quyidagilarni olish mumkin:

- kanalga to‘liq yozuv (yoki audio) va vaqt belgilari bilan mundarija;
- eng yaxshi 3–5 ta savoldan 30–60 soniyalik vertikal kesimlar — Reels va stories uchun;
- tez-tez berilgan savollar bo‘yicha matnli post yoki kanal uchun FAQ;
- sotuv bo‘limi uchun e’tirozlar ro‘yxati.

Vertikal yozuvni tanlasangiz, kesimlarni qayta montaj qilish osonroq bo‘ladi; gorizontal format esa slaydli vebinar uchun qulay.

## Efir qachon sotuvga yordam beradi va qachon yo‘q

Efir hamma biznesga bir xil foyda bermaydi. Qaror qoidasi oddiy: mijoz sotib olishdan oldin ko‘p savol beradimi yoki mutaxassisga ishonishi kerakmi — efir ishlaydi. Mahsulot arzon va tushunarli bo‘lsa (masalan, non yoki ichimlik), efirdan ko‘ra yaxshi post va aksiya samaraliroq.

| Biznes | Efir formati | Maqsad |
|---|---|---|
| Klinika | Shifokor bilan savol-javob | Konsultatsiyaga yozilish |
| O‘quv markazi | Ochiq dars yoki imtihon tahlili | Sinov darsiga yozilish |
| B2B yetkazib beruvchi | Yangi mahsulot taqdimoti | Dilerlardan buyurtma |
| Mebel yoki ta’mir | Obyektdan jonli ko‘rsatuv | O‘lchovchi chaqirish |
| Kafe | Odatda kerak emas | Post va aksiya yetadi |

Jonli efir orqali to‘g‘ridan-to‘g‘ri sotish mexanikasi haqida [jonli efir orqali sotuv](/blog/jonli-efir-sotuv/) maqolasida yozganmiz. Telegram efiri esa ko‘proq ishonch va mavjud obunachilarni ilitish vositasi.

## Shartli misol: o‘quv markazi efiri

Shartli misol. Toshkentdagi ingliz tili markazining kanalida 4 000 obunachi bor. Markaz IELTS bo‘yicha 45 daqiqalik savol-javob efirini rejalashtiradi:

- e’lon: efirdan 3 kun oldin post, bir kun oldin eslatma, 1 soat oldin stories;
- efirga jonli kirganlar: 180 kishi (obunachilarning 4,5%);
- efir oxirida pin qilingan post orqali bepul sinov darsiga yozilish formasi — 22 ta ariza;
- yozuv kanalga joylangach, keyingi 7 kunda yana 9 ta ariza;
- sinov darsiga kelganlardan 12 kishi kursga yozildi, kurs narxi oyiga 900 000 so‘m.

Jami 31 ariza va 12 ta sotuv, ya’ni birinchi oy daromadi 10,8 mln so‘m. Xarajat — o‘qituvchining 2 soat vaqti va mikrofon. Ko‘rinib turibdiki, yozuvdan kelgan arizalar ham sezilarli: efirni yozib olmasangiz, natijaning bir qismini yo‘qotasiz. Natijani hisoblash uchun ariza havolasini UTM yoki alohida bot start parametri bilan belgilang, shunda «efirdan» va «yozuvdan» kelganlarni ajrata olasiz. Bot orqali tugma qo‘yish [kanaldagi tugmali post](/blog/kanalda-tugmali-post/) maqolasida bor.

## Qadamma-qadam reja

1. Mavzuni obunachilar savollaridan oling: oldindan [kanalda so‘rovnoma](/blog/telegram-kanalda-sorovnoma/) o‘tkazing.
2. Efirni rejalashtiring va sanasini e’lon qiling; ishchi kunlar kechqurun 19:00–21:00 oralig‘ini sinab ko‘ring, lekin o‘z statistikangizga qarang.
3. Spiker havolasini mehmonga yuboring, OBS bo‘lsa — test efir qiling.
4. Efir boshida 2 daqiqa kutib turing, kim kirganini salomlashing, rejani aytib bering.
5. Savollarni moderator yig‘sin: u eng ko‘p takrorlanganlarini boshlovchiga uzatadi.
6. Efir o‘rtasida va oxirida bitta aniq harakat taklif qiling — ariza formasi yoki bot havolasi.
7. Yozuvni o‘sha kuni kanalga joylang, keyingi haftada kesimlarni chiqaring.
8. Natijani [kanal statistikasi](/blog/telegram-kanal-statistikasi/) bilan birga oylik hisobotga qo‘shing.

## Ko‘p uchraydigan xatolar

- **E’lonsiz efir.** Rejalashtirilmagan efirga faqat tasodifan onlayn bo‘lganlar kiradi.
- **Hammaga mikrofon berish.** Bitta shovqinli ishtirokchi butun efirni buzadi. Tinglovchilarni ovozsiz qoldiring.
- **Harakatga chaqiruv yo‘q.** Odamlar foydali efirni eshitib, hech narsa qilmay chiqib ketadi.
- **Yozuvni unutish.** Yozib olish avtomatik emas, uni qo‘lda yoqish kerak.
- **Juda uzun efir.** 90 daqiqadan uzun efirda auditoriya kamayadi; 30–50 daqiqa yaxshiroq ishlaydi.
- **Natijani o‘lchamaslik.** Kirganlar soni emas, arizalar va sotuvlar muhim.

## Savol-javob

### Efir uchun Telegram Premium kerakmi?

Kanal yoki guruhda ovozli chat va jonli efir boshlash uchun admin bo‘lish yetadi. Stories’dagi jonli efir esa kanalda stories ochilgan bo‘lishini talab qiladi, bu boost darajasiga bog‘liq. Aniq shartlarni ilovada tekshiring.

### Efirga nechta odam kira oladi?

Telegram FAQ’da jonli efir uchun tomoshabinlar soni cheklanmaganligi aytilgan. Amalda chegara sizning auditoriyangiz va e’lon sifati bilan belgilanadi.

### Yozuv qayerda saqlanadi?

Efir tugagach, yozuv faylini Telegram adminning «Saved Messages» chatiga yuklaydi. U yerdan uni kanalga yoki montajga yuborasiz.

### Efirni Instagram bilan bir vaqtda o‘tkazsa bo‘ladimi?

Texnik jihatdan bu qo‘shimcha plagin yoki restream xizmati orqali mumkin, lekin kuchliroq kompyuter va internet talab qiladi. Boshlang‘ich bosqichda har platformaga alohida, o‘z auditoriyasiga mos efir qilgan ma’qul.

## Xulosa

Telegram efiri — kam xarajatli ishonch vositasi: u mutaxassisni ko‘rsatadi, savollarga javob beradi va yozuv sifatida haftalar davomida ishlaydi. Natija esa tayyorgarlik, bitta aniq harakatga chaqiruv va yozuvdan qayta foydalanishga bog‘liq. Efirlar sizning kanalingizda qanday ishlashi mumkinligini bilmoqchi bo‘lsangiz, Level Marketing jamoasidan bepul audit so‘rang — kanal va ariza voronkangizni ko‘rib chiqamiz.

## Shu mavzuda yana

- [Telegram kanalni noldan qanday o‘stirish mumkin](/blog/telegram-kanal-osish/)
- [Hamjamiyat marketingi: brend atrofida jamoa qurish](/blog/hamjamiyat-marketingi/)
- [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/)
