---
title: Postman nima: API so‘rovini integratordan oldin sinash
description: Postman nima va API oddiy tilda nima, bepul tarif va narxlar (2026-yil dekabr holatiga), Telegram sendMessage va CRM webhook’ni sinash, xavfsizlik qoidalari.
date: 2026-12-13
slug: postman-biznes-uchun
type: article
tags: Postman, API, webhook, Telegram bot, integratsiya
key: postman-biznes-uchun
rubric: biznes
---

Postman — bu API’ga so‘rov yuborib, javobini ko‘rish uchun dastur: bir dasturning boshqasiga «buyruq» yuborishini qo‘lda sinab ko‘rasiz. Integrator «CRM va Telegram’ni ulaymiz» desa, Postman bilan bu ulanish haqiqatan ishlashini o‘zingiz tekshira olasiz. Dastur kod yozishni talab qilmaydi.

## API nima — oddiy tilda

API — bir dasturning boshqasi bilan gaplashish qoidasi. Restoranga o‘xshatish mumkin: siz (so‘rov) ofitsiantga buyurtma aytasiz, ofitsiant oshxonaga olib boradi, javob (taom yoki «bu yo‘q») qaytaradi. Telegram bot, CRM, reklama kabineti, to‘lov tizimi — hammasi shu «ofitsiant» orqali ishlaydi.

Har bir so‘rovda to‘rt narsa bo‘ladi:

- **manzil (URL)** — qayerga yuboriladi;
- **usul** — GET (ma’lumot olish) yoki POST (ma’lumot yuborish);
- **sarlavhalar (headers)** — masalan, kirish kaliti;
- **tana (body)** — yuboriladigan ma’lumot.

Javobda esa status kodi va ma’lumot keladi. Postman aynan shu to‘rtlikni jadval ko‘rinishida to‘ldirishga va javobni o‘qishga yordam beradi.

## Postman nima qiladi

Postman — API Platform, uni Postman, Inc. kompaniyasi chiqaradi. Rasmiy saytda uning bo‘limlari sanab o‘tilgan: API client (so‘rov yuborish), collections va Collection Runner (so‘rovlar to‘plamini ketma-ket yurgizish), mock server, monitor, Webhook Testing va boshqalar.

Tadbirkor, marketolog yoki no-code mutaxassis uchun asosiy foydasi bitta: **«ulanish buzilgan» degan muammoni integratorsiz ajratish**. Savol «Telegram xabari kelmayapti» bo‘lsa, Postman bilan alohida tekshirasiz: Telegram serveri so‘rovni qabul qiladimi (javob 200), yoki muammo sizning integratsiyangizdami.

## Postman yuklab olish: web va desktop

Postman yuklab olish sahifasida Windows (Intel va ARM), macOS (Intel va Apple silicon) va Linux uchun dastur bor. Brauzerda ishlaydigan «Postman web» ham mavjud: hujjatlarda yozilishicha, ko‘p vazifa shunda bajariladi, lekin ba’zi imkoniyatlar faqat desktop ilovada ([learning.postman.com](https://learning.postman.com/docs/getting-started/installation/installation-and-updates/)).

Oddiy qoida: kompyuteringizga o‘rnatishga ruxsat bo‘lsa — desktop; korporativ kompyuter bo‘lib, dastur o‘rnatib bo‘lmasa — web. Yuklab olishni faqat rasmiy postman.com’dan qiling; «Postman yuklab olish» deb topilgan boshqa saytlardan fayl olmang.

O‘zbekistondan ishlash va to‘lov haqida rasmiy sahifada alohida ma’lumot yo‘q. Bepul tarifdan boshlang va pullik tarifga o‘tishdan oldin to‘lov usulini o‘zingiz tekshiring.

## Narx va AI: 2026-yil dekabr holatiga

Rasmiy narx sahifasi ([postman.com/pricing](https://www.postman.com/pricing/)) bo‘yicha:

| Tarif | Narx | AI kreditlar | Kimga |
|---|---|---|---|
| Free | $0 | 100 | yakka foydalanuvchi, so‘rov sinash |
| Solo | $9/oy (yillik to‘lovda) | 400 / oy | AI va avtomatlashtirishni tez ishlatish |
| Team | $19 / foydalanuvchi / oy (yillik to‘lovda) | 400 / foydalanuvchi | jamoaviy ishlash, rollar |
| Enterprise | kelishuv | 800 / foydalanuvchi (umumiy) | katta tashkilotlar |

Oylik to‘lovdagi narx sahifada ko‘rsatilgan ko‘rinishda, yillik to‘lovga chegirma bilan keladi — joriy summani shu sahifadan tekshiring.

AI qismi: sahifada «Agent Mode» (API ish jarayonlarini AI bilan avtomatlashtirish), Postman MCP Server va AI kreditlar tilga olingan. Funksiyalar tez o‘zgaradi, shuning uchun nima kreditga kirishini va qaysi tarifda ekanini rasmiy sahifadan o‘qing. Postman ichidagi AI bo‘lmasa yoki cheklangan bo‘lsa, ChatGPT, Claude yoki Gemini kabi tashqi yordamchidan ham foydalanish mumkin: API hujjatidan «shu so‘rovni qanday yig‘aman» deb so‘rang. Faqat unga token yoki mijoz ma’lumotini bermang.

## Postman bilan Telegram sendMessage’ni sinash

Bu eng yaxshi birinchi mashq: pul va xavf yo‘q, natija darrov ko‘rinadi. Telegram Bot API rasmiy hujjati ([core.telegram.org/bots/api](https://core.telegram.org/bots/api)) bo‘yicha xabar `sendMessage` metodi bilan yuboriladi.

1. Telegram’da @BotFather orqali sinov boti oching va token oling ([Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)).
2. Botga o‘zingiz «/start» yozing — shunda bot sizga yoza oladi.
3. Postman’da yangi so‘rov oching, usul — **POST**, manzil: `https://api.telegram.org/bot{{BOT_TOKEN}}/sendMessage`.
4. «Body» bo‘limida JSON tanlang va yozing: `{"chat_id": "{{CHAT_ID}}", "text": "Sinov: yangi ariza keldi"}`.
5. **Send** bosing. Javobda `"ok": true` bo‘lsa va xabar telefoningizga kelsa — ulanish ishlaydi.

Chat ID’ni bilmasangiz, botga xabar yozib, `getUpdates` metodini chaqirasiz: javobdagi `chat.id` kerak qiymat. Telegram bot orqali arizalarni yig‘ish haqida: [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/).

## CRM yoki n8n webhook’ni sinash

Webhook — «biror voqea bo‘lganda shu manzilga ma’lumot yubor» degan qoida. Masalan, reklama formasi to‘ldirilganda ma’lumot sizning CRM’ingizga yoki avtomatlashtirish jarayoniga (n8n, Make) tushadi.

Tekshirish ketma-ketligi:

1. Avtomatlashtirish vositasida webhook manzilini oling (n8n’da «Webhook» node’ining Test URL’i).
2. Postman’da **POST** so‘rov oching, shu manzilni qo‘ying, body’ga namunaviy lid yozing: `{"name": "Sinov", "phone": "+998900000000", "source": "test"}`.
3. Jarayonni «test rejimida» kutish holatiga qo‘ying va Postman’dan yuboring.
4. Ma’lumot tushdimi? Keyingi qadam (CRM kartochka, Telegram xabari) ishladimi?

Shu tarzda «reklama formasi ishlamayapti» muammosini ikkiga bo‘lasiz: so‘rov webhook’ga yetib boryaptimi yoki uzilish keyinroqmi. Bu jarayonlar haqida batafsil: [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/), [Make AI agents nima: kredit narxi va lid yo‘naltirish](/blog/make-ai-agents-biznes-uchun/) va [Lid formani CRM’ga ulash: 4 usul va tekshiruv ro‘yxati](/blog/lid-formani-crmga-ulash/).

## Status kodlari: marketolog uchun jadval

| Kod | Ma’nosi | Nima qilish kerak |
|---|---|---|
| 200 | muvaffaqiyatli | ulanish ishlaydi |
| 400 | so‘rov noto‘g‘ri tuzilgan | JSON va maydon nomlarini tekshiring |
| 401 | kirish huquqi yo‘q | token noto‘g‘ri yoki eskirgan |
| 404 | manzil topilmadi | URL yoki webhook manzili xato (test/production farqi) |
| 429 | juda ko‘p so‘rov | sekinroq yuboring, keyinroq qayta urining |
| 500 | server tomonida xato | muammo ularda — integratorga yoki xizmatga yozing |

Aniq xato matni ko‘pincha javob tanasida (body) bo‘ladi — uni ham o‘qing, faqat kodga qarab qolmang. Telegram rasmiy FAQ’iga ko‘ra, bitta chatga soniyasiga bir martadan ko‘p xabar yubormaslik kerak, aks holda 429 xatolari boshlanadi ([core.telegram.org/bots/faq](https://core.telegram.org/bots/faq)).

## Level Marketing tajribasi: so‘rovni sinash — hisobotdagi raqamni tekshirish kabi

Level Marketing — Toshkentdagi marketing agentligi; asoschi Aziz Muxitdinov marketingda 6 yildan beri ishlaydi, jamoamizda 25 dan ortiq mutaxassis bor, 30 dan ortiq brend bilan ishlaymiz. Reklamadan keladigan har bir lid zanjirdan o‘tadi: forma → CRM → menejerning qo‘ng‘irog‘i. Zanjirning bitta bo‘g‘ini uzilsa, reklama puli yo‘qoladi.

Shu sababli amaliy qoida: integrator ishni topshirganda «ishlaydi» degan so‘zga emas, test arizaga ishoning. Postman bilan o‘zingiz yuborgan sinov lid CRM’da chiqsa va menejer xabar olsa — qabul qilasiz. Lidga 30 daqiqa ichida javob berish qoidasi aynan shu zanjirning tezligiga bog‘liq; sinov so‘rovi qancha vaqt ichida Telegram’ga yetganini ham vaqtini yozib qo‘ying.

Yana bir qoida reklama raqamlari bilan bog‘liq. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi klinikalarda $0,49, ta’limda $1,59, B2B’da $1,89 — bu lid-forma reklamasining raqami, savdo emas. Agar kabinetda lid bor-u, CRM’da yo‘q bo‘lsa, birinchi shubha — webhook yoki integratsiya; sababni [Kabinetdagi lidlar va CRM mos kelmasa: 7 sabab va tekshiruv](/blog/kabinet-va-crm-lidlar/) maqolasi bo‘yicha ajrating.

Bizning CRM’imizda AI yordamchi bor: u sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi. Ammo ulanish tekshiruvi har doim odam qo‘lidagi sinov so‘rovidan boshlanadi. Zanjirni tekshirib berishimizni xohlasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Xavfsizlik: tokenlar bilan nima qilmaslik kerak

Token — parol bilan teng. Bot tokenini bilgan odam botingizdan xabar yubora oladi, CRM kalitini bilgan odam mijozlar bazasini ko‘ra oladi.

- Tokenni URL va body ichiga qo‘lda yozmang: Postman **Environment** o‘zgaruvchisini ishlating (`{{BOT_TOKEN}}`), maxfiy qiymatlarni esa Postman Vault’da saqlang (rasmiy hujjatda «vault secrets» deb ataladi).
- Collection’ni boshqa odamga jo‘natishdan oldin real token qiymatlarini olib tashlang yoki o‘zgaruvchilarni bo‘sh qoldiring.
- Ommaviy workspace’da hech narsa saqlamang; xususiy workspace tanlang.
- Skrinshotni integratorga yuborayotganda URL va header’lardagi kalitlarni yopib qo‘ying.
- Token chiqib ketgan bo‘lsa — darrov yangilang (BotFather’da `/revoke`), eskisi ishlamay qoladi.
- Mijozlarning haqiqiy telefon raqamlarini sinov uchun ishlatmang, o‘zingiz yasagan raqam qo‘ying.

Postman akkaunti uchun ham 2FA yoqing va akkaunt kompaniya e-pochtasiga bog‘langan bo‘lsin.

## Postman kimga kerak

| Vaziyat | Kerakmi? |
|---|---|
| Integrator ishini qabul qilish | ha, test so‘rovlar uchun |
| Make / n8n jarayonini sozlayotgan marketolog | ha, webhook va API’ni sinash uchun |
| Faqat Instagram kontent bilan ishlayotgan SMM | yo‘q |
| O‘zingiz kod yozmaydigan, lekin dasturchi bilan gaplashadigan egasi | ha, 30 daqiqalik o‘rganish yetadi |

## Savol-javob

### Postman bepulmi?

Ha, Free tarif $0 va 100 AI kredit beradi; kollaboratsiya va kengaytirilgan funksiyalar pullik tariflarda. Aniq tarkib o‘zgarishi mumkin, shuning uchun postman.com/pricing sahifasiga qarang.

### Postman online ishlaydimi?

Ha, brauzer uchun Postman web bor. Rasmiy hujjatga ko‘ra, ba’zi funksiyalar faqat desktop ilovada, shuning uchun to‘liq imkoniyat kerak bo‘lsa, ilovani o‘rnating.

### Postman nima uchun kerak, agar menda dasturchi bor bo‘lsa?

Dasturchi kodni yozadi, siz esa natijani mustaqil tekshirasiz. Test so‘rovlar yordamida «nima uzildi» degan savolga javobni tez topasiz va integratorga aniq xatoni ko‘rsatasiz.

### «Postman PAT» nima?

PAT odatda «personal access token» ma’nosida ishlatiladi, ya’ni shaxsiy kirish kaliti. Parol sifatida muomala qiling: uni chatga, skrinshotga va ommaviy collection’ga qo‘ymang. Qaysi kalit kerakligini Postman hujjatidan tekshiring.

## Xulosa

Postman — integratorga ishonishni «tekshirib ko‘rishga» almashtiradigan dastur. Telegram sendMessage va webhook’ni bir marta sinab ko‘rsangiz, API siz uchun sirli bo‘lmay qoladi. Tokenlarni himoya qiling, test rejimida ishlang va zanjirni to‘liq tekshirib oling.

## Shu mavzuda yana

- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [Telegram va CRM integratsiyasi: nimani, qanday va qanchalik tez](/blog/telegram-crm-integratsiya/)
- [Make AI agents nima: kredit narxi va lid yo‘naltirish](/blog/make-ai-agents-biznes-uchun/)
