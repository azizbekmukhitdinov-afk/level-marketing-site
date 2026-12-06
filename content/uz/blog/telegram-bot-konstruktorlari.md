---
title: Telegram bot konstruktorlari yoki o‘z botingiz: tanlov mezonlari
description: Kodsiz Telegram bot konstruktori va buyurtma asosida yozilgan bot: ma’lumot egaligi, to‘lov, CRM’ga eksport, narx va ko‘chish xavfi bo‘yicha mezonlar jadvali va hisob.
date: 2026-12-01
slug: telegram-bot-konstruktorlari
type: article
tags: Telegram bot, konstruktor, no-code, avtomatlashtirish
key: telegram-bot-konstruktorlari
rubric: biznes
---

Telegram bot kerak bo‘lganda tadbirkor oldida ikki yo‘l turadi: kodsiz konstruktorda bir kunda yig‘ish yoki dasturchiga buyurtma berish. Ikkalasi ham ishlaydi, lekin xato tanlov bir yildan keyin qimmatga tushadi: obunachilar ro‘yxatini olib chiqib bo‘lmaydi, arizalar CRM’ga qo‘lda ko‘chiriladi, to‘lov qo‘shib bo‘lmaydi. Bu maqolada aniq brendlarni baholamaymiz — faqat har qanday konstruktorni tekshirish mumkin bo‘lgan mezonlar va qaror qoidalarini beramiz.

## Konstruktor va o‘z bot: farqi nimada

Telegram nuqtai nazaridan ikkala holatda ham bot bir xil: u BotFather’da yaratiladi va token oladi. Token botni boshqarish kaliti — Telegram hujjatlarida aytilganidek, uni bilgan har kim botingizni boshqara oladi ([Telegram Bot Features](https://core.telegram.org/bots/features)). Farq tokenni kim ushlab turishida va botning «miyasi» qayerda ishlashida:

- **Konstruktor** — siz tokenni servisga berasiz, servis o‘z serverida ssenariy, tugmalar va rassilkani yuritadi. Sozlash vizual: bloklar va strelkalar.
- **O‘z bot** — dasturchi kod yozadi, kod sizning serveringizda yoki hostingda ishlaydi, ma’lumotlar bazasi sizniki.

Muhim texnik fakt: bot yangilanishlarni ikki usuldan biri bilan oladi — getUpdates yoki webhook, va bu usullar bir-birini istisno qiladi ([Bot API](https://core.telegram.org/bots/api)). Ya’ni bitta botni bir vaqtda ham konstruktorga, ham o‘z kodingizga ulab bo‘lmaydi. Ko‘chish — bu «o‘chirib, yoqish» momenti, uni rejalashtirish kerak.

Botni noldan qanday yaratish haqida: [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/).

## Tanlov mezonlari jadvali

| Mezon | Konstruktor | O‘z bot | Konstruktorga nima savol berish |
|---|---|---|---|
| Ishga tushirish tezligi | Kunlar | Haftalar | — |
| Boshlang‘ich xarajat | Past | Yuqori | Bepul tarifda qanday cheklov bor? |
| Oylik xarajat | Obuna, ko‘pincha foydalanuvchi soniga bog‘liq | Hosting va qo‘llab-quvvatlash | Narx 10 000 foydalanuvchida qancha bo‘ladi? |
| Ma’lumot egaligi | Servis bazasida | Sizning bazangizda | Foydalanuvchilar ID’lari va javoblarini eksport qilsa bo‘ladimi? |
| CRM’ga uzatish | Tayyor integratsiya yoki webhook bo‘lsa | Istalgan tarzda | Har bir arizani tashqi URL’ga yubora oladimi? |
| To‘lov | Servis qo‘llagan usullar | Bot Payments API orqali istalgan ruxsat etilgan usul | Raqamli tovar uchun Stars qo‘llab-quvvatlanadimi? |
| Murakkab mantiq | Cheklangan | Cheklanmagan | Shartlar, o‘zgaruvchilar, jadval bilan ishlash bormi? |
| Ko‘chish xavfi | Yuqori | Past | Tokenni qaytarib olsam, nima yo‘qoladi? |

Jadvaldagi eng muhim qator — ma’lumot egaligi. Bot sizniki (token sizda), lekin kim botni ishga tushirgani, kim nima javob bergani konstruktor bazasida turadi. Bot faqat o‘ziga yozgan foydalanuvchiga xabar yubora oladi, shuning uchun foydalanuvchilar ID ro‘yxati — rassilka uchun asosiy aktiv. Uni eksport qilib bo‘lmasa, ko‘chgandan keyin eski auditoriyaga yozish imkoni yo‘qoladi. Rassilka qoidalari haqida: [Telegram botda rassilka: mijoz bloklamasligi uchun 7 qoida](/blog/telegram-bot-rassilka-qoidalari/).

## To‘lov: avval qoidani tekshiring

Telegram qoidasi aniq: raqamli tovar va xizmatlar uchun to‘lov faqat Telegram Stars’da amalga oshirilishi kerak, jismoniy tovar va xizmatlar uchun esa boshqa valyuta va to‘lov provayderlaridan foydalanish mumkin ([Telegram Stars to‘lovlari](https://core.telegram.org/bots/payments-stars)). Demak:

- onlayn kurs, elektron kitob, pullik kontent sotsangiz — konstruktor Stars’ni qo‘llab-quvvatlashi kerak;
- kafe, do‘kon, klinika uchun — provayder orqali to‘lov yoki tashqi to‘lov havolasi kerak, va aynan sizning provayderingiz ulanishini tekshiring.

Ko‘p konstruktorlarda to‘lov «bor» deb yoziladi, lekin faqat ma’lum mamlakatlar provayderlari bilan. O‘zbekistondagi to‘lov tizimi ulanadimi — servisdan yozma tasdiq so‘rang.

## Konstruktorni bir soatda tekshirish

Tarifga pul to‘lashdan oldin bepul yoki sinov rejimida uchta amaliy test qiling. Birinchisi — eksport: o‘zingiz botga 3–4 marta har xil javob bilan yozing va foydalanuvchilar ro‘yxatini faylga yuklab oling. Faylda Telegram ID va javoblar bo‘lmasa, keyinchalik ko‘chish qiyin bo‘ladi. Ikkinchisi — tashqi yuborish: test arizani webhook orqali sinov manziliga yoki CRM’ga yuboring va qancha soniyada yetib borganini ko‘ring. Uchinchisi — tokenni almashtirish: BotFather’da yangi token oling va uni servisga kiritish qanchalik oson ekanini tekshiring. Bu uch test qaysi servis sizni «qamab qo‘yishi»ni darhol ko‘rsatadi.

## Shartli misol: o‘quv markazi

Shartli misol. O‘quv markazi bot orqali sinov darsiga yozilishni qabul qiladi: oyiga 300 ta ariza. Ikki variantni 24 oyga hisoblaymiz.

| Xarajat | Konstruktor | O‘z bot |
|---|---|---|
| Boshlang‘ich ishlab chiqish | 0 | 12 mln so‘m |
| Oylik to‘lov (obuna yoki hosting/qo‘llab-quvvatlash) | 300 000 so‘m | 500 000 so‘m |
| Arizalarni CRM’ga qo‘lda ko‘chirish | 300 × 1,5 daq = 7,5 soat, 300 000 so‘m | 0 (avtomatik) |
| Oyiga jami | 600 000 so‘m | 500 000 so‘m |
| 24 oyga jami | 14,4 mln so‘m | 24 mln so‘m |

Raqamlar konstruktor foydasiga ko‘rinadi. Lekin hisobga qo‘shilmagan narsa bor: qo‘lda ko‘chirishda ariza yo‘qoladi yoki kechikadi. Agar shu sababli oyiga 10 ta ariza javobsiz qolsa va ulardan 20 foizi 1,5 mln so‘mlik kursni sotib olishi mumkin edi, yo‘qotish oyiga 3 mln so‘m — 24 oyda 72 mln so‘m. Shuning uchun xulosa: konstruktor tanlang, lekin faqat arizani CRM’ga avtomatik yubora oladiganini. Integratsiya qanday qurilishi haqida: [Telegram va CRM integratsiyasi: nimani, qanday va qanchalik tez](/blog/telegram-crm-integratsiya/).

## Qaror qoidalari

Konstruktor yetarli, agar:

- ssenariy oddiy: savollar, tugmalar, arizani menejerga yuborish;
- oyiga bir necha yuz foydalanuvchi va murakkab hisob-kitob yo‘q;
- servis foydalanuvchilar va javoblarni eksport qiladi va webhook yoki CRM integratsiyasi bor;
- g‘oyani tez tekshirish kerak: bot umuman ishlaydimi.

O‘z bot kerak, agar:

- botda katalog, savat, narx hisoblash yoki ombor qoldig‘i bor;
- to‘lov va chek sizning buxgalteriya jarayoningizga ulanishi kerak;
- bot boshqa tizimlar bilan ishlaydi: CRM, 1C, jadval, saytdagi kabinet;
- foydalanuvchilar o‘n minglab va konstruktor tarifi foydalanuvchi soniga qarab qimmatlashadi.

Oraliq variant ham bor: Mini App yoki sayt bilan birga ishlaydigan bot. Bu haqda: [Telegram Mini App biznes uchun: katalog, bron va to‘lov](/blog/telegram-mini-app/). Sayt uchun xuddi shunday tanlov qanday qilinishi: [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/).

## Ko‘chish xavfini kamaytirish: 6 qadam

1. Botni BotFather’da o‘z akkauntingizda yarating, tokenni servisga o‘zingiz bering. Agentlik yoki frilanser yaratgan bo‘lsa, egalikni o‘zingizga o‘tkazishni so‘rang: BotFather’da bot egaligini boshqa foydalanuvchiga o‘tkazish mumkin, lekin yangi egasi botga oldin kamida bir marta yozgan bo‘lishi kerak ([Telegram Bot Features](https://core.telegram.org/bots/features)).
2. Birinchi oydanoq foydalanuvchilar ro‘yxatini va javoblarni eksport qilib turing.
3. Arizalarni darhol CRM’ga yuboring — bot bazasi asosiy manba bo‘lmasin.
4. Ssenariyni matn ko‘rinishida hujjatlashtiring: qaysi savol, qaysi tugma, qayerga o‘tadi.
5. Xodim ketganda yoki servisdan voz kechganda BotFather’da tokenni yangilang — eski token ishlamay qoladi.
6. Ko‘chishni kam yuklamali soatga rejalashtiring: Telegram olinmagan yangilanishlarni 24 soatdan ortiq saqlamaydi ([Bot API](https://core.telegram.org/bots/api)), shuning uchun yangi tizim shu muddat ichida ulanishi kerak.

## Ko‘p uchraydigan xatolar

- **Botni pudratchi akkauntida qoldirish.** U bilan munosabat buzilsa, bot ham, username ham unda qoladi.
- **Faqat bepul tarifga qarab tanlash.** Foydalanuvchilar ko‘payganda narx keskin oshadi va ko‘chish allaqachon qiyin.
- **CRM’siz ishlash.** Konstruktor bazasi CRM emas: unda mas’ul, status va keyingi qadam yo‘q. Qaysi CRM mos: [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/).
- **Rassilkani spamga aylantirish.** Ko‘p bloklash botning obro‘siga va javoblar soniga ta’sir qiladi.
- **Ssenariyni hech kim tekshirmasligi.** Har oy botdan o‘zingiz o‘tib ko‘ring: buzilgan tugma oylab sezilmaydi.

## Savol-javob

### Konstruktordan o‘z botimga o‘tsam, username o‘zgaradimi?

Yo‘q, agar bot va token sizniki bo‘lsa. Yangi kodni o‘sha tokenga ulaysiz, foydalanuvchilar o‘sha botni ko‘radi. Faqat eski konstruktor bazasidagi ma’lumotlarni oldindan olib qo‘yish kerak.

### Konstruktor bot orqali to‘lov qabul qilsa bo‘ladimi?

Agar servis Telegram to‘lovlarini qo‘llab-quvvatlasa, ha. Raqamli tovar uchun Stars kerak, jismoniy tovar uchun esa provayderingiz ulanishini alohida tekshiring.

### Kichik do‘konga dasturchi kerakmi?

Ko‘pincha yo‘q. Arizani CRM’ga yuboradigan va ro‘yxatni eksport qiladigan konstruktor yetadi. Dasturchi katalog, savat va integratsiyalar paydo bo‘lganda kerak.

### Konstruktor yopilib qolsa nima bo‘ladi?

Token sizda bo‘lsa, bot o‘zi qoladi, lekin ssenariy va baza yo‘qoladi. Shuning uchun eksport va ssenariy hujjati sug‘urta vazifasini bajaradi.

## Xulosa

Konstruktor va o‘z bot o‘rtasidagi tanlov texnik emas, biznes qarori: ma’lumot kimda turadi, ariza CRM’ga qanday tushadi va bir yildan keyin ko‘chish qancha turadi. Oddiy ssenariy uchun konstruktor yaxshi start, lekin eksport va integratsiyani birinchi kundan tekshiring. Bot va arizalar yo‘lingiz qayerda yo‘qotayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/)
- [Marketing avtomatlashtirish: nimani robotga berish kerak](/blog/marketing-avtomatlashtirish/)
