---
title: Chatwoot nima: umumiy inbox, narxi va o‘zingiz o‘rnatish xarajati
description: Chatwoot nima, Cloud va self-hosted farqi, 2026-yil dekabr holatiga narxlar, Captain AI, kanallar. Cloud va o‘z serveri xarajati 12 oylik hisobda.
date: 2026-12-12
slug: chatwoot-biznes-uchun
type: article
tags: chatwoot, umumiy inbox, open source, mijozlar bilan yozishma, self-hosted
key: chatwoot-biznes-uchun
rubric: sotuv
---

Chatwoot — mijozlar yozishmasini bitta oynaga yig‘adigan ochiq kodli (open source) platforma: sayt chati va boshqa kanallar (Facebook, Instagram, WhatsApp, Telegram, elektron pochta, SMS va boshqalar) bitta inbox’ga tushadi va jamoa o‘rtasida taqsimlanadi. Uni o‘z serveringizga o‘rnatish yoki tayyor Cloud’da ishlatish mumkin. 2026-yil dekabr holatiga narxlar quyida.

## Chatwoot nima va u CRM emasmi

Chatwoot — yordam xizmati va savdo yozishmalari uchun inbox. Har bir mijoz suhbati bitta «suhbat» (conversation) bo‘ladi, uni menejerga biriktirish, yorliq (label) qo‘yish, tayyor javob (canned response) yuborish mumkin. Bu CRM emas: bitim, voronka va to‘lovlar bu yerda yuritilmaydi. Lekin yozishmalarni jamlash qismi aynan kerak narsa, chunki ariza uchta messenjerga tarqalganda hech kim kim javob berganini ko‘rmaydi.

Loyiha GitHub’da ochiq: [github.com/chatwoot/chatwoot](https://github.com/chatwoot/chatwoot). Litsenziya matni «portions of this software are licensed as follows» deb boshlanadi, ya’ni kodning bir qismi alohida shartlar bilan beriladi; tijorat foydalanish oldidan LICENSE faylini o‘qing.

## Chatwoot qaysi kanallarni qo‘llaydi

Rasmiy hujjatlarga ko‘ra: saytdagi live chat vidjeti, elektron pochta, Facebook Messenger, Instagram Direct, WhatsApp, Telegram, LINE va SMS. Har biri uchun alohida ulanish yo‘riqnomasi bor ([developers.chatwoot.com](https://developers.chatwoot.com/self-hosted/supported-features)).

Muhim eslatma O‘zbekiston uchun: Instagram va WhatsApp ulanishi Meta’ning rasmiy interfeyslari orqali ishlaydi, shuning uchun uning shartlari va cheklovlari Meta tomonidan belgilanadi. Chatwoot’ning o‘zbek yoki rus interfeysi borligini rasmiy sahifa nomma-nom tasdiqlamaydi; sinov akkauntida tekshiring.

## Chatwoot narxi (2026-yil dekabr holatiga)

Cloud narxlari [chatwoot.com/pricing](https://www.chatwoot.com/pricing) sahifasidan olingan, narx har bir operator (agent) uchun oyiga ko‘rsatilgan. Yillik chegirma sahifada ko‘rsatilmagan.

| Tarif | Narxi | Suhbatlar | Captain AI kreditlari / oy | Tarixni saqlash |
|---|---|---|---|---|
| Hacker | $0 (2 operatorgacha) | 500 / oy | yo‘q | 30 kun, faqat live chat |
| Startups | $19 | cheksiz* | 300 | 1 yil, barcha kanallar |
| Business | $39 | cheksiz* | 500 | 2 yil, avtomatlashtirish qoidalari, jamoalar |
| Enterprise | $99 | cheksiz* | 800 | 3 yil, SSO, audit jurnali |

*adolatli foydalanish siyosati bilan. Self-hosted tariflari haqida alohida sahifa bor; narxlarini u yerdan tekshiring.

## Captain AI nima

Captain — Chatwoot’ning AI qismi. Sahifada ko‘rsatilgan imkoniyatlar: assistent, operatorga yordamchi (Copilot), xotira, javob takliflari, suhbat xulosasi, bilimlardagi bo‘shliqni topish, monitoring va triaj. Pullik tariflarda oylik kreditlar kiritilgan, qo‘shimcha kredit 1 000 tasi uchun $20. Kreditlar foydalanishga qarab sarflanadi va qaytarilmaydi.

Qoida: AI’ni birinchi oydan yoqmang. Avval 2–3 hafta oddiy inbox va tayyor javoblar bilan ishlang, so‘ng eng ko‘p takrorlanadigan savollar ro‘yxatini yig‘ing va faqat o‘shalarga AI’ni ulang. Umumiy mantiq: [Saytga AI chatbot: qachon foyda beradi va qanday sozlash kerak](/blog/sayt-uchun-ai-chatbot/).

## O‘zingiz o‘rnatish (self-hosted) qancha turadi

Rasmiy hujjatlarga ko‘ra minimal talab: 2 ta CPU yadro, 4 GB RAM, 20 GB SSD, Ubuntu 20.04+; ishlab chiqarish uchun tavsiya: 4+ yadro, 8 GB+ RAM, 50 GB+ SSD, PostgreSQL 12+, Redis 6+ va Nginx kabi reverse proxy ([hujjat](https://developers.chatwoot.com/self-hosted)). O‘rnatish usullari: Linux serverga skript, Docker, Kubernetes, bulut provayderlarida tayyor variantlar.

Dasturning o‘zi uchun to‘lov bo‘lmasligi mumkin, lekin real xarajat boshqa joyda. Shartli misol (narxlar taxminiy, o‘zingiznikiga almashtiring):

| Statya | Cloud (Startups, 3 operator) | O‘z serveri |
|---|---|---|
| Dastur | $19 × 3 × 12 = $684 | $0 |
| Server | kiritilgan | $24 / oy × 12 = $288 (shartli) |
| Administrator | kiritilgan | 4 soat / oy × $15 × 12 = $720 (shartli) |
| Yangilanish, zaxira nusxa, nosozlik | kiritilgan | birinchi nosozlikda qo‘shimcha soatlar |
| 12 oylik jami | $684 | $1 008 va undan ko‘p |

Xulosa: 3–5 operatorli kichik jamoa uchun Cloud ko‘pincha arzonroq va xavfsizroq; o‘z serveri ma’lumotlar sizning qo‘lingizda qolishi shart bo‘lganda yoki administratoringiz bo‘lganda mantiqli. Bu hisob shartli misol.

## Level Marketing tajribasi: uch menejer bitta mijozga yozmasligi uchun

Uchta menejer bir xil mijozga ikki marta javob bersa yoki hech biri javob bermasa, reklama puli bekor ketadi. Level Marketing — Toshkentdagi 3 yoshli agentlik, 30 dan ortiq brend va 200 dan ortiq loyiha bilan ishlagan, $700 000 dan ortiq reklama byudjetini boshqargan. Shu tajribadan amaliy qoidalar chiqdi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid-forma lidi narxi (reklama raqami, sotuv emas): elektronika va asbob-uskuna do‘konlarida $0,39, ta’limda $1,59, B2B’da $1,89, mebel va interyerda $4,39. Mebelda DM’ga xabar taxminan $1,2 turadi. Bundan ikkita xulosa:

- Lid qancha arzon bo‘lsa, oqim shuncha katta. Oqim katta bo‘lganda uni bitta telefondagi WhatsApp’da yuritib bo‘lmaydi: bitta inbox, taqsimlash va tayyor javoblar kerak.
- Lid qimmat bo‘lsa (mebel, interyer), har bir javobsiz suhbat sezilarli zarar. Bu yerda asosiy ko‘rsatkich — birinchi javob vaqti.

Xarid qilish uchun installment (bo‘lib to‘lash) taklif qilinganda elektronika va asbob-uskuna do‘konlarida lid narxi $0,16–0,47 oralig‘ida bo‘ladi, ya’ni oqim yanada oshadi va inboxdagi navbat tezroq uzayadi. B2B’da esa forma o‘rniga qo‘ng‘iroq tugmasi ko‘pincha yaxshiroq ishlaydi, shuning uchun ularda yozishma emas, qo‘ng‘iroqni ham nazorat qilish kerak. Biz arizaga 30 daqiqa ichida javob berish qoidasini ushlaymiz va uni inbox hisobotida tekshirish mumkin: Chatwoot kabi vositalar birinchi javob vaqtini ko‘rsatadi. Elektronika do‘konlari uchun misol: [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/). Sizning yozishma oqimingiz va javob tezligingizni bepul auditda ko‘rib chiqamiz: [ariza qoldiring](/ariza/).

## 3 ta amaliy qo‘llanish

**1. Uch menejer uchun bitta inbox.** Hamma kanalni ulang, har bir suhbatni menejerga biriktiring. Qoida: javobsiz suhbat 30 daqiqadan oshsa, ko‘rinib qolsin. Qo‘shimcha: [Arizaga javob berish tezligi sotuvga qanday ta'sir qiladi](/blog/arizaga-javob-tezligi/).

**2. Tayyor javoblar va yorliqlar.** Eng ko‘p so‘raladigan 15 savol uchun tayyor javob yozing: narx, manzil, ish vaqti, to‘lov, muddat. Yorliqlar: «yangi», «narx so‘radi», «qo‘ng‘iroq kerak», «rad etdi». Oyiga bir marta yorliqlar bo‘yicha hisobotni ko‘ring: nima ko‘p so‘ralayotganini ko‘rasiz.

**3. Javob vaqti bo‘yicha hisobot.** Operator bo‘yicha birinchi javob vaqti va suhbat soni — bu menejerni nazorat qilishning eng soddasi. Maqsad: ish soatlarida 5 daqiqagacha. KPI haqida: [KPI nima: KPI tizimi, turlari, formulasi va tayyor jadval](/blog/kpi-nima/).

### Shartli misol

Kuniga 40 ta yozishma, 3 menejer. Inbox’dan oldin o‘rtacha birinchi javob 50 daqiqa, keyin 8 daqiqa. Agar javob tezlashganda yozishmalarning 10 foizi ko‘proq bitimga yaqinlashsa, bu kuniga 4 ta qo‘shimcha issiq suhbat. Raqamlar shartli; o‘zingizning boshlang‘ich o‘lchovingizdan boshlang.

## Chatwoot’ni birinchi haftada qanday ishga tushirish

Vositani yoqish yarim ish; qolgan yarmi — jamoa unda ishlashi. Birinchi hafta uchun oddiy reja:

1. **1-kun.** Cloud’da akkaunt oching (Hacker tarifi sinov uchun yetadi) va faqat bitta kanal — sayt chatini ulang. Hamma kanalni birdan ulamang: xatolarni topish qiyinlashadi.
2. **2-kun.** Operatorlarni qo‘shing, har biriga o‘z ismini bering. Mijoz «Operator 3»ga emas, odamga yozayotganini ko‘rsin.
3. **3-kun.** 15 ta tayyor javob va 5 ta yorliq tuzing. Yorliqlar kam bo‘lsin, aks holda hech kim ularni qo‘ymaydi.
4. **4–5-kun.** Instagram yoki Telegram’ni ulang, bitta test suhbat yuriting: yozing, taqsimlang, yopishni sinang.
5. **7-kun.** Hisobotni oching: birinchi javob vaqti qancha, qaysi yorliq ko‘p. Raqamlarni jamoa bilan ko‘ring va javob standartini yozib qo‘ying: «5 daqiqa, ish soatlarida».

Eng ko‘p uchraydigan xato: operatorlar eski usulda, shaxsiy telefonlarida javob berishda davom etadi va inbox bo‘sh qoladi. Rahbar bu qoidani birinchi kundan talab qilmasa, vosita ishlamaydi.

## Boshqa inbox yechimlari bilan neytral taqqoslash

Raqobatchilarning narxini bu yerda yozmayman, ularni o‘z maqolalarimizda ko‘ring: [Umnico](/blog/umnico-biznes-uchun/), [Wazzup](/blog/wazzup-biznes-uchun/), [respond.io](/blog/respond-io-biznes-uchun/). Taqqoslash mezonlari:

| Mezon | Chatwoot | Umnico, Wazzup, respond.io kabi xizmatlar |
|---|---|---|
| Kod ochiq | Ha | Har xizmatning o‘z shartlarini tekshiring |
| O‘z serveriga o‘rnatish | Mumkin | Rasmiy sahifadan tekshiring |
| Operator uchun narx | Cloud’da $19 dan, 2 operatorgacha bepul daraja | Har xizmatning rasmiy sahifasidan tekshiring |
| WhatsApp ulanishi | Rasmiy sahifa kanal sifatida ko‘rsatadi, shartlarni Meta belgilaydi | Ulanish turini (rasmiy API yoki oddiy) so‘rang |
| Sozlash murakkabligi | Cloud — past, o‘z serveri — yuqori | Sinov davrida o‘zingiz baholang |

Tanlash qoidasi: administratoringiz bo‘lmasa va jamoa 5 kishigacha bo‘lsa, Cloud yoki tayyor mahalliy xizmat; ma’lumot sizning serveringizda turishi shart bo‘lsa, self-hosted.

## Maxfiylik

Self-hosted variantda yozishmalar sizning serveringizda saqlanadi, lekin zaxira nusxa, yangilanish va kirish huquqlari uchun javobgarlik ham sizda. Cloud’da ma’lumotlar xizmat serverlarida bo‘ladi va tarif bo‘yicha saqlash muddati cheklanadi (Hacker’da 30 kun, Startups’da 1 yil). Mijozlarga ularning yozishmalari saqlanishini maxfiylik siyosatida yozing va menejerlarga shaxsiy telefonlarida ishlashni taqiqlang.

## Savol-javob

### Chatwoot bepulmi?

Cloud’da Hacker tarifi bepul (2 operatorgacha, oyiga 500 suhbat, 30 kun tarix, faqat live chat). Dasturni o‘z serveringizga ham o‘rnatish mumkin, lekin server va administrator xarajati alohida.

### Chatwoot Telegram va WhatsApp bilan ishlaydimi?

Rasmiy hujjatlarda Telegram va WhatsApp kanallari ko‘rsatilgan. WhatsApp ulanishi Meta shartlariga bog‘liq; O‘zbekiston raqami bilan sinab ko‘ring.

### Chatwoot’da AI bormi?

Ha, Captain AI: pullik tariflarda oyiga 300–800 kredit, qo‘shimcha 1 000 kredit $20.

### Chatwoot API bormi?

Loyiha hujjatlarida API bo‘limi bor; to‘liq imkoniyatlarini developers.chatwoot.com’da ko‘ring, men uni bu yerda sinamadim.

## Xulosa

Chatwoot kichik jamoa uchun bitta inbox yig‘ishning kuchli yo‘li, ayniqsa Cloud’da. O‘z serveri arzon ko‘rinadi, lekin administrator vaqtini hisobga olsangiz, har doim ham arzon emas. Avval jarayonni belgilang: kim, qaysi kanalda, necha daqiqada javob beradi, so‘ng vositani tanlang. Sizning holatingiz uchun Level Marketing’ning bepul auditi shu savolga javob topishga yordam beradi.

## Shu mavzuda yana

- [Umnico nima: messenjerlar uchun yagona inbox, tarif va xavf](/blog/umnico-biznes-uchun/)
- [Wazzup nima: WhatsApp va Telegram’ni CRM’ga ulash, narxi va xavf](/blog/wazzup-biznes-uchun/)
- [respond.io nima: narxi, WhatsApp va AI agentlar (2026)](/blog/respond-io-biznes-uchun/)
