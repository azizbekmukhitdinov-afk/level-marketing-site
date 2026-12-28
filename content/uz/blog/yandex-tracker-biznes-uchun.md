---
title: Yandex Tracker nima: SLA, navbat va narx (2026-dekabr)
description: Yandex Tracker nima, kimga kerak, bepul rejim va to‘lov qoidalari, 30 daqiqalik SLA qoidasini sozlash namunasi va Jira, YouGile bilan taqqoslash jadvali.
date: 2026-12-12
slug: yandex-tracker-biznes-uchun
type: article
tags: Yandex Tracker, vazifalar menejeri, SLA, kanban, Yandex 360
key: yandex-tracker-biznes-uchun
rubric: biznes
---

Yandex Tracker — Yandex tomonidan ishlab chiqilgan vazifalar va loyihalarni yuritish tizimi: unda navbatlar (queue), kanban va scrum doskalari, ish jarayoni (status) sozlamalari va javob muddati taymeri — SLA bor. U Yandex 360 for Business tarifiga kiradi yoki Yandex Cloud orqali alohida yoqiladi. 2026-yil dekabr holatiga narx va to‘lov shartlarini rasmiy sahifada qayta tekshiring.

## Yandex Tracker nima va u kimga kerak

Tracker — oddiy “vazifalar ro‘yxati” emas, **so‘rovlar oqimini** boshqarish vositasi. Har bir murojaat, vazifa yoki xato alohida “issue” (karta) bo‘ladi, u navbatga tushadi, mas’ul va muddat oladi. Rasmiy yordam sahifasida ikki asosiy ko‘rinish tilga olingan: kanban va scrum doskalari hamda har bir navbat uchun alohida ish jarayoni, ruxsatlar va avtomatlashtirish.

Kimga mos: 5–50 kishilik jamoa, ayniqsa murojaatlar soni ko‘p bo‘lsa — qo‘llab-quvvatlash xizmati, reklama agentligi, IT-bo‘lim, internet-do‘kon operatsiyalari. Kimga ortiqcha: 2–3 kishilik jamoa, uning uchun oddiy doska yetadi; qarang: [Trello nima: biznes uchun 3 ta tayyor doska va narxlar](/blog/trello-biznes-uchun/).

Til haqida: yordam hujjatlari rus va ingliz tillarida mavjud. Interfeysda o‘zbek tili borligini rasmiy sahifalardan tasdiqlay olmadim, shuning uchun va’da bermayman — sinov akkauntida o‘zingiz ko‘ring.

## Yandex Tracker narxi va bepul rejim (2026-yil dekabr holatiga)

Narx bo‘yicha aniq raqamni men rasmiy sahifadan o‘qiy olmadim: eski Yandex Cloud narx sahifasi hozir yordam markaziga yo‘naltiriladi, tarif jadvali esa Yandex 360 tarif sahifasida. Shu sababli so‘m yoki dollar summasini yozmayman. Rasmiy yordamdan tasdiqlangan qoidalar mana bunday:

| Qoida | Nima deyiladi |
|---|---|
| Yandex 360 for Business | 250 tagacha xodimli tashkilot Tracker kiritilgan tarifni yoqsa, barcha xodimlar foydalana oladi |
| Katta tashkilot yoki bir qism xodim | Tracker’siz tarif + Tracker’ni alohida xodimlarga qo‘shimcha sifatida |
| To‘lov hisobi | Tracker bo‘yicha to‘lov hisobdagi balansdan yechiladi; oyning boshida oy birinchi kunidagi “to‘liq huquqli” foydalanuvchilar soniga qarab hisoblanadi |
| Oy o‘rtasida | Foydalanuvchi qo‘shsangiz, joriy oy to‘lovi oshadi; olib tashlasangiz, kamaymaydi — oydagi eng ko‘p son uchun to‘lanadi |
| Qarz | 15-sanagacha to‘lanmasa, Tracker faqat o‘qish rejimiga o‘tadi |
| Faqat ko‘rish | “To‘liq huquq” va “faqat o‘qish” alohida hisoblanadi: ko‘rish uchun pullik joy kerak emas |

Yandex Cloud hujjatlarida ilgari “to‘liq huquqli 5 foydalanuvchigacha bepul” sharti keltirilgan edi, lekin joriy sahifada buni tasdiqlay olmadim. Bepul rejaga tayanib jamoani yig‘ishdan oldin shu shartni o‘zingiz tekshiring.

**Muhim:** O‘zbekistondagi yuridik shaxs Yandex 360 yoki Yandex Cloud uchun qanday to‘lashi mumkinligini rasmiy sahifalardan tasdiqlay olmadim. To‘lov usuli, shartnoma va hisob-faktura masalasini sotib olishdan oldin sotuvchidan yozma so‘rang.

## Yandex Tracker’da AI bormi

“Neyro” tugmasi navbat ichida yo‘qligini tasdiqlay olmadim, uni yozmayman. Rasmiy hujjatlarda boshqa tasdiqlangan narsa bor: **Tracker MCP-serveri**. U tashqi AI-yordamchini (MCP qo‘llaydigan dastur) sizning vazifalaringiz, loyihalaringiz va maqsadlaringizga ulaydi. Manzil: `https://mcp.tracker.yandex.net/mcp`, kirish OAuth yoki IAM token bilan. Yordamchi token egasining huquqlari bilan ishlaydi, ya’ni u ko‘rmaydigan navbatni ko‘rmaydi.

Cheklovlar rasmiy sahifada ham yozilgan: fayl mazmuni uzatilmaydi, yuklanadigan fayl 256 KiB gacha, ommaviy amallar asinxron bajariladi. Amaliy qoida: AI’ga vazifalarni **o‘qish va qoralama yozish** uchun bering, o‘chirish va ommaviy o‘zgartirishni qo‘lda tasdiqlang. Yandex’ning AI-yechimlari haqida: [YandexGPT va Alisa AI biznes uchun: narx, API, cheklovlar](/blog/yandexgpt-alisa-biznes-uchun/).

## Yandex Tracker SLA: 30 daqiqada birinchi javob qoidasi

SLA — murojaatga **birinchi javob** berish muddati va uni nazorat qiluvchi taymer. Rasmiy qo‘llanmadagi tartib quyidagicha:

1. Navbat sozlamalarida “SLA qoidalari” bo‘limini oching va yangi qoida yarating.
2. Qoidaga nom bering va ish jadvalini tanlang — taymer faqat ish vaqtida yuradi.
3. Vazifalar guruhini yarating, birinchi javob muddatini yozing (hujjatda `2h 30m` formati ko‘rsatilgan, siz `30m` yozasiz) va ogohlantirish vaqtini belgilang.
4. “Muddat o‘tib ketsa” bo‘limida e’lon turini (elektron pochta) va mas’ulni tanlang.
5. Taymer shartlari: **boshlanishi** — vazifa yaratilganda; **to‘xtashi** — navbat jamoasidan javob olinganda.
6. Saqlang.

Taymer murojaat yaratilganda boshlanadi va navbat jamoasi a’zosi vazifa sahifasidan izoh yoki xat yuborganda to‘xtaydi. Bitta navbatga bir nechta qoida qo‘shish mumkin.

**Shartli misol.** Onlayn do‘konda kuniga 40 ta murojaat keladi. Ish jadvali: 09:00–19:00. Qoida: javob muddati 30 daqiqa, ogohlantirish 20-daqiqada, o‘tib ketsa — o‘zgarish rahbarga. Birinchi haftada 40 ta murojaatdan 6 tasi 30 daqiqadan oshdi, ya’ni 15%. Hisobot ko‘rsatadi: oshganlarning hammasi tushlik payti 13:00–14:00 oralig‘ida. Yechim — tushlikni navbatga bo‘lish, 6 tadan 1–2 taga tushadi. Bu raqamlar sinov uchun uydirilgan; o‘zingizning haftalik ma’lumotingizni qo‘ying.

## Level Marketing tajribasi: 30 daqiqa qoidasi qog‘ozda emas, taymerda bo‘lishi kerak

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 200 dan ortiq loyiha va Meta reklama kabinetlarida $700 000 dan ortiq byudjetni boshqargan jamoamiz bor. Bizning qoidamiz oddiy: lidga 30 daqiqa ichida javob berish. Reklama pulini sarflab olingan murojaat javobsiz yotsa, lid narxining farqi qolmaydi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lead-form reklamasi, reklama raqamlari, sotuv emas):

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim markazlari va kurslar | $1,59 |
| Klinika va tibbiyot | $0,49 |
| B2B va ishlab chiqarish | $1,89 |
| Mebel va interer | $4,39 |

Bundan amaliy xulosa: interer sohasida bitta lid ≈ $4,4 turadi, demak 30 daqiqalik SLA’ni buzgan har bir murojaat shu summani yo‘qotadi. Shuning uchun SLA hisobotida eng avval **muddatni buzgan murojaatlar soni**ga qarang, o‘rtacha javob vaqtiga emas: o‘rtacha 12 daqiqa bo‘lib, 3 ta murojaat 4 soat kutishi mumkin.

Ikkinchi qoida: taymerni faqat **birinchi javob** uchun qo‘ying, “yopish” uchun emas. Birinchisini mijoz sezadi, ikkinchisi ichki ish. Navbatni kim yuritishi (kim “javob beruvchi”) taymer yoqilishidan oldin belgilangan bo‘lsin.

Uchinchi qoida: ish jarayonini oltita qadamga qisqartiring — brif (A nuqta), strategiya, kontent, ishga tushirish, optimallashtirish, hisobot (B nuqta). Navbat statuslari ham shu zanjirga o‘xshash bo‘lsa, jamoa adashmaydi, har oy oxirida esa “reja va fakt” taqqoslash oson bo‘ladi. Hisobotni biz mijoz ofisida shaxsan taqdim etamiz, shuning uchun raqamlar jadvalda tayyor turishi kerak.

Murojaatlaringiz tezligini auditdan o‘tkazmoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Yandex Tracker’da 3 ta ishlatish senariysi

### 1. Qo‘llab-quvvatlash navbati SLA bilan

Navbat “SUPPORT”, statuslar: Yangi → Jarayonda → Mijozdan javob kutilmoqda → Yopildi. “Mijozdan javob kutilmoqda” statusida taymerni to‘xtatish mumkin (hujjatda taymerni pauzaga qo‘yish va qayta boshlash sozlamasi bor). Bu mijoz javob bermagan murojaat sizning statistikangizni buzmasligini ta’minlaydi.

### 2. Marketing kontent doskasi

Kanban doskasi: G‘oya → Ssenariy → Syomka → Montaj → Tasdiq → Post. Har bir videoga bitta karta, muddat — post sanasi. WIP chegarasini qo‘ying: “Montaj” ustunida bir vaqtda 3 tadan ortiq karta bo‘lmasin. Shunda kechikish ko‘rinadi. Boshqa variantlar: [YouGile nima: 10 kishigacha bepul tarif, narx va doska qoidalari](/blog/yougile-biznes-uchun/), [Planfix nima: tariflar, 5 kishigacha bepul reja va MCP](/blog/planfix-biznes-uchun/).

### 3. Dasturlash sprintlari

Scrum doskasi, ikki haftalik sprint, har bir vazifaga baho. Bu qismda Tracker Jira bilan o‘xshash; jamoangiz Jira’ga o‘rgangan bo‘lsa, ko‘chish uchun kam sabab bor. Taqqoslash uchun: [Jira nima: tadbirkor uchun oddiy tushuntirish va lug‘at](/blog/jira-biznes-uchun/).

## Yandex Tracker, Jira, YouGile va Planfix: qaysi biri qachon

Narx emas, mezonlar bo‘yicha, narxni rasmiy sahifadan tekshirasiz:

| Mezon | Yandex Tracker | Jira | YouGile | Planfix |
|---|---|---|---|---|
| Asosiy kuch | navbatlar, SLA, Yandex 360 bilan birga | dasturiy jamoalar, murakkab ish jarayoni | oddiy doska, tez start | vazifa + CRM bir joyda |
| Kirish osonligi | o‘rtacha | murakkab | oson | o‘rtacha |
| SLA taymeri | bor (navbat sozlamasida) | tarif va qo‘shimchaga bog‘liq | tekshiring | tekshiring |
| O‘zbekistondan to‘lov | tasdiqlanmagan, so‘rang | tekshiring | tekshiring | tekshiring |

Qaror qoidasi: murojaat oqimi va javob muddati muhim bo‘lsa — Tracker yoki Jira. Faqat “kim nima qilyapti” ko‘rinishi kerak bo‘lsa — YouGile yoki Trello yetadi. Hisobot vizualizatsiyasi kerak bo‘lsa, [DataLens nima: Google Sheet’dan marketing dashboard yig‘ish](/blog/datalens-biznes-uchun/) bilan Tracker ma’lumotini jadvalga ulashni ko‘ring.

## Yandex Tracker nima uchun kerak bo‘lmasligi mumkin

Uch holat. Birinchisi, jamoa kichik va bir joyda: Telegram guruh va umumiy jadval yetadi. Ikkinchisi, to‘lovni tasdiqlay olmasangiz: vositani yoqib, keyin to‘xtab qolishdan ko‘ra, boshqa vositada boshlash yaxshi. Uchinchisi, jamoa Yandex 360 pochta va diskiga o‘tishni xohlamasa: Tracker shu ekotizim bilan birga qulay.

Ma’lumot xavfsizligi: murojaatlarda mijoz telefoni va shartnoma tafsilotlari bo‘ladi. Xodim ketganda kirishni darhol yoping, “faqat o‘qish” huquqini ko‘pchilikka bering va navbat ruxsatlarini ro‘yxat qilib qo‘ying.

## Savol-javob

### Yandex Tracker bepulmi?

Rasmiy yordam sahifalarida bepul rejim shartini tasdiqlay olmadim. Ilgari “5 ta to‘liq huquqli foydalanuvchigacha bepul” deyilgan, hozirgi shartni sotib olishdan oldin Yandex 360 sahifasidan tekshiring. “Faqat o‘qish” huquqi alohida hisoblanadi.

### Yandex Tracker bepul yuklab olinadimi yoki onlayn ishlaydimi?

Bu brauzerdagi xizmat (veb-ilova); asosiy ish brauzerda bajariladi. Alohida o‘rnatish talab qilinadimi, rasmiy hujjatlardan tasdiqlay olmadim.

### Yandex Tracker API yoki MCP orqali ulash mumkinmi?

MCP-server mavjud (`mcp.tracker.yandex.net`), kirish OAuth yoki IAM token bilan, yordamchi token egasi huquqi bilan ishlaydi. Oddiy API bo‘yicha ham hujjatlarni qidiring; men bu maqolada uning tafsilotini tekshirmadim.

### Yandex Tracker O‘zbekistondan ishlaydimi?

Veb-xizmat sifatida ochilishini sinab ko‘ring; to‘lov va yuridik shartlar alohida masala va men uni tasdiqlay olmadim. Sotuvchidan yozma javob oling.

## Xulosa

Tracker murojaatlar oqimi va javob muddatini nazorat qilishni istagan jamoa uchun kuchli: SLA taymeri 30 daqiqalik qoidani raqamga aylantiradi. Kichik jamoa uchun oddiy doska yetadi. Birinchi qadam: bitta navbat, bitta SLA qoidasi, bir haftalik hisobot. Reklamadan keladigan murojaatlaringiz tezligini tekshirmoqchi bo‘lsangiz, Level Marketing bepul auditini so‘rang.

## Shu mavzuda yana

- [Jira nima: tadbirkor uchun oddiy tushuntirish va lug‘at](/blog/jira-biznes-uchun/)
- [YouGile nima: 10 kishigacha bepul tarif, narx va doska qoidalari](/blog/yougile-biznes-uchun/)
- [Planfix nima: tariflar, 5 kishigacha bepul reja va MCP](/blog/planfix-biznes-uchun/)
