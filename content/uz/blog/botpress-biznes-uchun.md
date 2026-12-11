---
title: Botpress nima: narxi, kanallari va FAQ-bot namunasi
description: Botpress nima, narxi (2026-yil dekabr holatiga), Telegram va WhatsApp kanallari, FAQ va ariza yig‘uvchi bot namunasi hamda bir suhbat narxi hisobi.
date: 2026-12-11
slug: botpress-biznes-uchun
type: article
tags: botpress, AI chatbot, Telegram bot, ariza yig‘ish, mijozlarga javob
key: botpress-biznes-uchun
rubric: sotuv
---

Botpress — AI chatbotlar yaratish platformasi: siz unga bilimlar bazasini (narx, yetkazib berish, savol-javoblar) yuklaysiz, u esa saytda, Telegram yoki WhatsApp’da mijozga shu ma’lumot asosida javob beradi va kerak bo‘lsa ism hamda telefon raqamini yig‘adi. Bepul tarif bor, pullilari 2026-yil dekabr holatiga oyiga $150 dan boshlanadi.

## Botpress nima va u oddiy konstruktordan nimasi bilan farq qiladi

Botpress — bulutli platforma (Botpress Cloud). Oddiy tugmali Telegram-bot konstruktorlaridan farqi: bot qat’iy menyu bo‘yicha emas, sun’iy intellekt orqali javob beradi. Ya’ni mijoz «yetkazib berish qancha turadi?» deb o‘z so‘zlari bilan yozsa ham, bot sizning bazangizdan javob topadi.

Bot ikki qismdan iborat. Birinchisi — bilimlar bazasi: sayt havolasi, PDF, matn fayli. Ikkinchisi — suhbat mantig‘i: qaysi savolga qanday javob, qachon ma’lumot so‘rash, qachon odamga uzatish. Rasmiy hujjatlarda Botpress Studio (vizual muharrir) va Botpress Desk (suhbatlarni odam qabul qiladigan inboks) nomlari uchraydi. Dasturchilar uchun kod bilan ishlash vositasi ham bor, lekin tadbirkorga kerak bo‘lgani — Studio.

Shuni darrov aytib qo‘yamiz: bu «o‘rnating va unuting» mahsulot emas. Birinchi variant 1–2 soatda tayyor bo‘ladi, ammo uni haqiqiy savollarda sinab, noto‘g‘ri javoblarni tuzatish bir necha kun oladi. Umumiy fikr uchun [saytga AI chatbot: qachon foyda beradi va qanday sozlash kerak](/blog/sayt-uchun-ai-chatbot/) maqolasiga qarang.

## Botpress narxi qancha (2026-yil dekabr holatiga)

Botpress narxni «suhbat» (conversation) bo‘yicha hisoblaydi, AI ishlatilishi tarifga kiritilgan. Raqamlar [botpress.com/pricing](https://botpress.com/pricing) sahifasidan olingan; ular o‘zgarib turadi, to‘lashdan oldin sahifani qayta tekshiring.

| Tarif | Narxi | Nima kiradi |
|---|---|---|
| Free | $0 | 100 suhbat, 1 o‘rin, 3 ta AI-agent |
| Plus | $150/oy | oyiga 250 suhbat, 3 o‘rin, cheksiz agent, WhatsApp kanali, brendsiz veb-chat |
| Team | $750/oy | oyiga 1 500 suhbat, cheksiz o‘rin, jamoa va rollar |
| Enterprise | kelishuv bo‘yicha | hajm, SLA, ovozli kanal |

Plus tarifda limitdan ortiq har 100 suhbat uchun $65 (suhbatiga $0,65) to‘lanadi. Sahifada Plus va Team narxi yillik to‘lov sharti bilan ko‘rsatilgan, shuning uchun oylik to‘lovda narx boshqacha bo‘lishi mumkin — buni ro‘yxatdan o‘tishda ko‘ring.

Bu yerda kichik biznes uchun muhim nuqta: WhatsApp kanali pullik tarifdan boshlanadi, Telegram esa integratsiyalar ro‘yxatida bor. Bepul tarifda asosiy sinov uchun yetarli, ammo 100 suhbat jiddiy ish uchun tez tugaydi.

## Botpress qaysi kanallarda ishlaydi: Telegram, WhatsApp, Viber

Botpress hujjatlarida [Telegram](https://botpress.com/docs/integrations/integration-guides/telegram), WhatsApp, Viber, Messenger, Slack va veb-chat integratsiyalari alohida sahifalarda tavsiflangan. Bosh sahifada Instagram, SMS va elektron pochta ham ko‘rsatilgan. Biz bu ro‘yxatni faqat rasmiy sahifa asosida keltiramiz: har bir kanalning aniq shartlari (masalan, WhatsApp Business hisobi) alohida tekshiriladi.

O‘zbekiston uchun amaliy xulosa: mijozlaringiz Telegram’da bo‘lsa, Telegram kanali bepul sinov uchun eng oson yo‘l. WhatsApp’ni faqat mijoz bazangiz u yerda bo‘lsa ulang. Telegram bot qurishning o‘zi haqida [Telegram bot yaratish](/blog/telegram-bot-yaratish/) maqolasida yozganmiz.

## Botpress o‘zbek tilida javob beradimi

Rasmiy hujjatlarda «o‘zbek tili qo‘llab-quvvatlanadi» degan va’da topmadik, shuning uchun uni va’da qilmaymiz. Botpress ichida ishlaydigan til modeli o‘zbek matnni tushunadi va yozadi, lekin sifati modelga va savol murakkabligiga bog‘liq. Eng ishonchli yo‘l — o‘zingiz sinash.

Sinov rejasi 15 daqiqa oladi:

1. Bazaga 10 ta haqiqiy savol-javobni o‘zbek tilida yuklang.
2. Xuddi shu savollarni boshqacha so‘zlar bilan, lotin va kirill yozuvida, xatolar bilan yozing.
3. Bot bazada yo‘q narsani so‘raganingizda nima deyishini ko‘ring: «bilmayman» desa — yaxshi, to‘qib chiqarsa — yomon.
4. Natijani jadvalga yozing: to‘g‘ri / qisman / noto‘g‘ri.

10 tadan 8 tasi to‘g‘ri bo‘lmasa, botni mijozga ochmang: ruscha yoki ikki tilli variantni yoki odamga uzatishni kuchaytiring.

## FAQ va ariza yig‘uvchi bot: bosqichma-bosqich namuna

Maqsad: bot savolga javob bersin, qiziqqan mijozdan ism va telefon olsin, murakkab savolni odamga uzatsin. Shartli misol: toshkentlik o‘quv markazi, kurslar haqida savollar.

**1-qadam. Baza.** Bitta fayl tayyorlang: kurs nomi, narxi (so‘mda), jadvali, sinov darsi bor-yo‘qligi, manzil, ish vaqti. Eski narxlarni olib tashlang — bot eskisini ham aytib yuboradi.

**2-qadam. Ko‘rsatma.** Botga shunday matn bering (moslashtiring):

```
Sen o‘quv markazining yordamchisisan. Faqat bilimlar bazasidagi ma’lumot bilan javob ber.
Bazada javob bo‘lmasa: «Bu savol bo‘yicha menejerimiz aniq aytadi» deb, telefon raqamini so‘ra.
Narxni faqat bazadagi qiymat bilan ayt, hech qachon taxmin qilma.
Mijoz kursga qiziqsa, ismi va telefon raqamini so‘ra, so‘ng «Menejer 30 daqiqa ichida bog‘lanadi» de.
Qisqa yoz: 3 gapdan oshmasin. Mijoz qaysi tilda yozsa, shu tilda javob ber.
```

**3-qadam. Ariza yig‘ish.** Mijoz telefon raqamini yozganda ma’lumot Google Sheets yoki CRM’ga tushishi kerak. Botpress’da buning uchun integratsiyalar va veb-hook bor; murakkab bo‘lsa, [n8n](/blog/n8n-biznes-uchun/) orqali ulash mumkin. Dublikatlarni oldini olish uchun [CRM’da dubllar](/blog/crmda-dubllar/) maqolasidagi qoidani qo‘llang.

**4-qadam. Odamga uzatish.** Mijoz «menejer kerak», «shikoyat» yoki «to‘lov» desa, bot suhbatni to‘xtatib, Telegram’dagi xodimga xabar yuborsin. Botpress Desk aynan shu uchun mo‘ljallangan. Agar Desk ishlatmasangiz, ariza tushgan zahoti menejerga bildirishnoma ketishini sozlang.

## Bir suhbat qancha turadi: hisob-kitob

Botpress suhbat uchun pul oladi, shuning uchun foydali hisob — bitta suhbat narxi. Quyidagi raqamlar shartli misol.

| Ko‘rsatkich | Qiymat |
|---|---|
| Oyiga suhbatlar | 600 |
| Plus tarifi | $150 (250 suhbat kiradi) |
| Qo‘shimcha 350 suhbat | 4 paket × $65 = $260 |
| Jami | $410 |
| Bir suhbat | $410 ÷ 600 ≈ $0,68 |

Bu raqamni ikki narsa bilan solishtiring. Birinchisi — xodim vaqti: oyligi 4 000 000 so‘m bo‘lgan xodimning bir daqiqasi taxminan 380 so‘m (4 000 000 ÷ 22 kun ÷ 8 soat ÷ 60), bitta suhbatga 4 daqiqa ketsa ≈ 1 500 so‘m, ya’ni taxminan $0,12 (shartli kurs 12 800 so‘m/$). Demak, faqat vaqt tejash hisobida bot xodimdan qimmat: $0,68 ga qarshi $0,12.

Ikkinchisi — yo‘qotilgan mijoz. Bot kechasi, band paytda va bir vaqtda 50 ta yozishmaga javob bera oladi. Hisobni shunday qiling: oylik to‘lov ÷ bitta mijozdan foyda = oyiga nechta qo‘shimcha mijoz kerak. Shartli misol: bitta mijozdan foyda 300 000 so‘m (≈ $23) bo‘lsa, $410 ÷ $23 ≈ 18 ta qo‘shimcha mijoz. Bot oyiga 18 ta aks holda yo‘qolgan mijozni saqlab qola olmasa, to‘lov oqlanmaydi.

Oyiga 30–50 ta suhbatda bepul tarif yoki saytdagi oddiy Telegram tugmasi arzonroq.

## Level Marketing tajribasi: bot javobi va ariza tezligi

Biz Toshkentdagi marketing agentligimiz: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis, 30 dan ortiq brend va 50 dan ortiq loyiha, Meta reklama kabinetlarida $600 000 dan ortiq byudjetni boshqarganmiz. Quyidagi raqamlar sotuv emas, reklama raqamlari: reklama kabinetlarimiz bo‘yicha o‘rtacha, lid-forma reklamalari.

Ta’lim sohasida (o‘quv markazlari, kurslar) lid-forma orqali bitta ariza o‘rtacha $1,59 turadi: Toshkentda $1,27, viloyatlarda $2,13. Til maktablari odatda $2–4. Bepul birinchi qadam (sinov darsi, master-klass) arizani bir necha baravar arzonlashtiradi. Bundan bot uchun xulosa: ariza qimmat bo‘lgani uchun uni yo‘qotish — pul yo‘qotish. Bot birinchi javobni bir zumda beradi, lekin hal qiluvchi gap baribir odamniki.

Shuning uchun jarayonimizda ariza tushgach 30 daqiqa ichida javob beramiz, o‘z CRM’imizdagi AI-yordamchi esa qo‘ng‘iroq sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi. Botni biz «odamning o‘rniga» emas, «odam yetib kelgunicha birinchi javob» deb ko‘ramiz: bot savolni yopadi, telefonni oladi, menejer qo‘ng‘iroq qiladi. Reklama sifatini esa ~3 000 ta o‘z reklama videomizni tahlil qilib o‘rganganmiz — shu sababdan «hook» va davomiylik qoidalarimiz bor.

Telegram’dagi auditoriya bilan ishlash tajribamiz haqida: [Onlayn kurslar keysi: Telegram'da noldan 35 000 va 25 000 obunachi](/blog/keys-onlayn-kurs-telegram-auditoriya/).

Bot sizga kerakmi yoki reklamadan keladigan arizalarni to‘g‘ri qayta ishlash yetarlimi — buni bepul auditda ko‘rib chiqamiz: [ariza qoldiring](/ariza/).

## Botpress ma’lumotlari xavfsizmi

Botga yuklagan hamma narsa uchinchi tomon serveriga ketadi. Qoidalar:

- Bazaga faqat ochiq bo‘lishi mumkin bo‘lgan ma’lumotni yuklang: narx, jadval, shartlar. Mijozlar ro‘yxati, shartnoma, ichki hisobot — yo‘q.
- Mijoz telefon raqamini bergan bo‘lsa, buni bot aytsin: «raqamingizdan faqat sizga qo‘ng‘iroq qilish uchun foydalanamiz». Shaxsiy ma’lumotlar to‘plash bo‘yicha qoidalarni o‘zingiz va yuristingiz tekshirsin.
- Botga to‘lov kartasi raqamini yozdirmang. Bot bunday ma’lumotni so‘ramasligi kerak, to‘lov uchun havola bering.
- Botning har bir javobi «hamma narsa to‘g‘ri» degani emas. AI to‘qib chiqarishi mumkin, batafsil: [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/).

## Botpress kimga mos va kimga kerak emas

| Vaziyat | Tavsiya |
|---|---|
| Kuniga 20+ takrorlanuvchi savol, javoblar bazada bor | Botpress yoki o‘xshash vosita mos |
| Instagram/WhatsApp’da ko‘p yozishadi, menejer javobga ulgurmaydi | Mos, lekin avval javob tezligini o‘lchang |
| Oyiga 30–50 ta suhbat | Tugmali Telegram-bot, [bot konstruktorlari](/blog/telegram-bot-konstruktorlari/) yetadi |
| Javoblar har kuni o‘zgaradi (narx, qoldiq) | Avval bazani yangilash tartibini yarating |
| O‘zbekcha sifat muhim va sinov yomon chiqdi | Menyu + odamga uzatish |

Muqobillar: [Chatfuel](/blog/chatfuel-biznes-uchun/) Instagram va WhatsApp uchun, [Chatbase](/blog/chatbase-biznes-uchun/) sayt uchun, [Intercom Fin](/blog/intercom-fin-biznes-uchun/) yirik qo‘llab-quvvatlash jamoalari uchun.

## Savol-javob

### Botpress bepulmi?

Bepul tarif bor: pricing sahifasiga ko‘ra 100 suhbat, 1 o‘rin va 3 ta AI-agent. Jiddiy ish va WhatsApp uchun pullik tarif kerak bo‘ladi.

### Botpress Viber bilan ishlaydimi?

Rasmiy hujjatlarda Viber integratsiyasi alohida sahifa sifatida mavjud. Uni ulash shartlari va mintaqa cheklovlarini hujjatdan va o‘z hisobingizda tekshiring.

### O‘zbekistondan Botpress’ga qanday to‘lanadi?

Biz bu yerda to‘lov usulini tekshirib ko‘rmadik. Odatda xalqaro karta yoki xorijiy yuridik shaxs orqali to‘lanadi. Ro‘yxatdan o‘tishda to‘lov sahifasi sizning kartangizni qabul qilishini tekshiring; va’da qilmaymiz.

### Botpress GitHub va v12 nima?

Botpress dastlab ochiq kodli loyiha sifatida tanilgan, eski v12 versiyasi o‘sha davrdan. Bugungi Botpress Cloud — bulutli xizmat; biznes uchun asosan shu variantni ko‘rib chiqing, eski versiyani yangi loyiha uchun tanlamang.

## Xulosa

Botpress — savollari takrorlanadigan va ariza tez javob talab qiladigan biznes uchun ishchi vosita, ammo sehrli tugma emas. Avval bazani tayyorlang, o‘zbekcha sifatni 10 ta savolda sinang, bir suhbat narxini hisoblang va odamga uzatishni sozlang. Botdan oldin reklamadan kelayotgan arizalaringiz qayerda yo‘qolayotganini ko‘rish foydaliroq bo‘lishi mumkin: Level Marketing bepul auditida buni birga tekshiramiz.

## Shu mavzuda yana

- [Saytga AI chatbot: qachon foyda beradi va qanday sozlash kerak](/blog/sayt-uchun-ai-chatbot/)
- [Chatfuel nima: narxi, Instagram va WhatsApp uchun AI-bot](/blog/chatfuel-biznes-uchun/)
- [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/)
