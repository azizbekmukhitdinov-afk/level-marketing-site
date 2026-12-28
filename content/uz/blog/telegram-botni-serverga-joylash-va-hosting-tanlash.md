---
title: Telegram botni serverga joylash va hosting tanlash
description: Telegram botni serverga joylash va hosting tanlash: polling yoki webhook, VPS yoki serverless, ma’lumotlar qonuni, oylik xarajat hisobi va tekshiruv.
date: 2026-12-27
slug: telegram-botni-serverga-joylash-va-hosting-tanlash
type: article
tags: Telegram bot, hosting, server, webhook
key: telegram-botni-serverga-joylash-va-hosting-tanlash
rubric: smm
cohort: biz3
---

Telegram botni serverga joylash uchun uni tun-kun ishlaydigan joyga qo‘yish kerak: VPS, bulutli platforma yoki serverless. Polling usulida dastur doim ishlab turadi, webhook usulida esa HTTPS manzilli server kerak. Kichik biznes botiga odatda eng arzon VPS yoki serverless yetadi.

## Polling yoki webhook: avval usulni tanlang

Hosting tanlovi yangilanishlarni qanday olishingizga bog‘liq.

| Belgi | Polling (getUpdates) | Webhook |
|---|---|---|
| Domen va SSL | Shart emas | Shart |
| Dastur | Doim ishlab turadi | So‘rov kelganda javob beradi |
| Mos hosting | VPS, doimiy jarayon | VPS, platforma, serverless |
| Sinov uchun | Qulay | Qiyinroq |

Ikkalasi bir vaqtda ishlamaydi. Webhook uchun portlar 443, 80, 88 yoki 8443, sertifikat haqiqiy, redirect yo‘q ([Bots FAQ](https://core.telegram.org/bots/faq)). Olinmagan yangilanishlar 24 soatdan ortiq saqlanmaydi ([Bot API](https://core.telegram.org/bots/api)).

## Hosting turlari

| Tur | Qachon mos | Kamchiligi |
|---|---|---|
| VPS (virtual server) | Bir nechta bot, baza, to‘liq nazorat | Sozlash va yangilash sizda |
| Platforma (PaaS) | Tez ishga tushirish, kam server bilimi | Narx va limit platformaga bog‘liq |
| Serverless | Kam yoki notekis trafik | Uzoq ishlaydigan vazifaga mos emas |
| Bot konstruktori | Kodsiz oddiy bot | Ma’lumot va imkoniyat platformada |
| O‘z kompyuteringiz | Faqat sinov | Uyqu, internet va tok uzilishi |

Misol uchun, Cloudflare Workers bepul tarifida kuniga 100 000 so‘rov bor, limit yarim tunda (UTC) yangilanadi ([rasmiy hujjat](https://developers.cloudflare.com/workers/platform/limits/), 2026-yil dekabr holatiga). Boshqa provayderlarda narx va limitni ularning rasmiy sahifasidan tekshiring. Kod yozmasangiz, [bot konstruktorlari](/blog/telegram-bot-konstruktorlari/)ni ko‘ring.

## Joylash qadamlari (VPS misoli)

1. Server va operatsion tizimni tanlang, kirish uchun SSH kalit yarating.
2. Dasturni serverga ko‘chiring, tokenni kodga emas, muhit o‘zgaruvchisiga qo‘ying.
3. Kutubxonalarni o‘rnating va botni qo‘lda ishga tushiring.
4. Avtomatik qayta ishga tushirishni sozlang (systemd yoki konteyner).
5. Webhook bo‘lsa, domen va HTTPS ulang, so‘ng setWebhook chaqiring.
6. Zaxira nusxa va loglarni yoqing.
7. getWebhookInfo yoki test xabar bilan tekshiring.

Nosozlik bo‘lsa, [bot javob bermasligi sabablari](/blog/telegram-bot-javob-bermay-qolsa-sabablari-va-yechim/) yordam beradi.

## Ma’lumotlar qayerda saqlanadi

Bot mijoz ismi va telefonini yig‘sa, shaxsga doir ma’lumotlar qonuni qo‘llanadi. 2026-yil martdagi o‘zgarishdan keyin [O‘RQ-547](https://lex.uz/docs/4396419) 27¹-moddasi bo‘yicha biometrik, genetik va O‘zbekiston telekom operatorlari foydalanuvchilari ma’lumotlari albatta mamlakat hududida saqlanishi kerak; boshqa ma’lumotlarni xorijda saqlash shartlar bilan mumkin (yetarli himoyaga ega davlat, tasdiqlangan shartnoma shartlari yoki xalqaro standartlarga rioya). Xorijdagi serverni tanlashdan oldin yurist bilan tekshiring va [maxfiylik siyosati](/blog/maxfiylik-siyosati-sayt/)ni yozing.

## Level Marketing tajribasi: server — reklamaning oxirgi halqasi

Biz Toshkentda 3 yildan beri ishlayotgan marketing agentlikmiz, 25 dan ortiq mutaxassisimiz bor. Reklama budjetlarini boshqarishda (Meta kabinetlarida 700 000 dollardan ortiq) amalga oshirilmaydigan eng qimmat xato — reklama ishlayotganda mijoz javobsiz qolishi. Shuning uchun maslahatimiz: hosting narxidan emas, to‘xtab qolish xavfidan boshlang.

Elektronika va asbob do‘konlarida lid arzon (kabinetlarimiz bo‘yicha o‘rtacha $0.39), demak oqim katta bo‘ladi; bunday biznesga bot barqaror ishlashi va buyurtmani operatorga tez yetkazishi muhim. Kichik budjetda ham server holatini har kuni tekshirishga mas’ul odam tayinlang.

Hosting tanlovini dasturchiga topshirib, o‘zingiz bir narsani nazorat qiling: bot o‘chsa, sizga kim va qanday xabar beradi.

Reklamani boshlashdan oldin shu nazorat tartibini tayyorlab qo‘ying.

Buni bir sahifalik hujjat qilib yozing.

Reklamadan botgacha yo‘lni tekshirib berishimizni istasangiz, [bepul auditga yoziling](/ariza/).

## Xarajat hisobi (shartli misol)

Hisobni oylik ko‘ring. Raqamlar shartli, haqiqiy narxni provayderdan oling.

| Band | Oyiga, so‘m |
|---|---|
| VPS | 80 000 |
| Domen (yiliga 120 000 ÷ 12) | 10 000 |
| Zaxira nusxa | 20 000 |
| Dasturchi nazorati (1 soat) | 150 000 |
| Jami | 260 000 |

Yillik: 260 000 × 12 = 3 120 000 so‘m. Eng katta qism ko‘pincha server emas, odam mehnati. Bepul tarif tanlasangiz, limit tugaganda bot to‘xtashini hisobga oling.

## Hosting tanlash uchun 6 savol

Provayder sahifasini ochishdan oldin javob yozib oling — shunda ortiqcha tarif olmaysiz.

| Savol | Nega kerak |
|---|---|
| Bot kuniga nechta xabar qabul qiladi? | Limit va resursni belgilaydi |
| Ma’lumotlar bazasi bormi? | Serverless yetmasligi mumkin |
| Qanday ma’lumot yig‘iladi? | Saqlash joyi talabiga ta’sir qiladi |
| Kim sozlaydi va kuzatadi? | VPS texnik odamni talab qiladi |
| To‘lov qaysi karta bilan? | Xizmat mahalliy kartani qabul qilishi kerak |
| Ko‘chirish oson-mi? | Provayderga bog‘lanib qolmaslik uchun |

Shartli misol: Toshkentdagi gul do‘koni kuniga 40 ta buyurtma oladi, buyurtmalar bazada saqlanadi va botni dasturchi oyiga bir marta tekshiradi. Bunday holatda kichik VPS va kunlik zaxira nusxa yetarli; serverless tanlansa, baza alohida xizmatda turadi. Kuniga 4 000 xabar qabul qiladigan bot uchun esa navbat tizimi va monitoring kerak bo‘ladi.

## Xavfsizlik bo‘yicha minimal talab

Token va parollarni kodda saqlamang; serverga kirishni SSH kalit bilan qiling; keraksiz portlarni yoping; dastur kutubxonalarini yangilab turing. Zaxira nusxani boshqa joyda saqlang va oyda bir marta tiklab ko‘ring — tiklanmaydigan zaxira foydasiz. Dasturchi ketsa, server va domen kompaniya hisobida qolsin: shaxsiy akkauntga ochilgan hosting keyin qaytarib olinmasligi mumkin.

## Qachon boshqa hostingga o‘tish kerak

Quyidagilardan biri bo‘lsa, tarifni ko‘rib chiqing: xabarlar kechikmoqda, server xotirasi doim to‘la, zaxira olinmaydi yoki bepul limit oy o‘rtasida tugaydi. Ko‘chirishdan oldin bazani eksport qiling, yangi manzilda setWebhook’ni qayta chaqiring va eski serverni darhol o‘chirmang: bir-ikki kun solishtirib ko‘ring.

## Savol-javob

### Bepul hosting yetadimi?

Sinov va kichik bot uchun yetishi mumkin, lekin uyquga ketadigan bepul tariflar buyurtma botiga mos emas. Limit va shartlarni o‘qing.

### O‘zbekistonda server olish kerakmi?

Qaysi ma’lumot yig‘ishingizga bog‘liq. Qonun talabini yurist bilan tekshiring.

### Bot kodini kim joylaydi?

Dasturchi yoki texnik xodim. Unga server kirishi, token va zaxira tartibini hujjat sifatida topshirishni talab qiling.

### Bot serveri qancha resurs talab qiladi?

Bu xabar soni, ma’lumotlar bazasi va fayllarga bog‘liq. Kichik buyurtma boti uchun eng kichik tarifdan boshlab, bir oy davomida xotira va protsessor yuklanishini kuzating, keyin kerak bo‘lsa kattalashtiring.

## Xulosa

Avval usul (polling yoki webhook), keyin hosting turi, so‘ng ma’lumotlar talabi va zaxira. Botni mas’ulsiz qoldirmang. Bot orqali sotuvni kuchaytirmoqchi bo‘lsangiz, [bepul audit](/ariza/) bor.

## Shu mavzuda yana

- [Telegram bot narxi: konstruktor yoki buyurtma, narx omillari](/blog/telegram-bot-narxi/)
- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Telegram botda to‘lov: provayder, havola yoki Stars](/blog/telegram-botda-tolov/)
