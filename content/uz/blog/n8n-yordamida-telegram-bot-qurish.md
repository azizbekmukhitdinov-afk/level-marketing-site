---
title: n8n yordamida Telegram bot qurish: AI bilan 7 qadam
description: n8n yordamida Telegram bot qurish: BotFather tokeni, Telegram Trigger, AI tuguni, xotira, operatorga signal va tekshirish. Tayyor ko‘rsatma matni bilan.
date: 2026-12-27
slug: n8n-yordamida-telegram-bot-qurish
type: article
tags: n8n, Telegram bot, sun’iy intellekt, avtomatlashtirish
key: n8n-yordamida-telegram-bot-qurish
rubric: biznes
cohort: biz3
---

n8n yordamida Telegram bot qurish uchun BotFather’dan token olasiz, n8n’da Telegram Trigger tugunini ulaysiz, xabarni AI tuguniga uzatasiz va javobni Telegram tuguni orqali qaytarasiz. Kod yozish shart emas, lekin n8n’ga HTTPS bilan ochiq manzil va AI xizmatining API kaliti kerak bo‘ladi.

## Boshlashdan oldin nima kerak

To‘rtta narsa tayyor bo‘lsa, ish bir kechada bitadi.

- **n8n:** bulut hisobi yoki o‘z serveringiz. Qarang: [n8n’ni serverga o‘rnatish bosqichlari](/blog/n8n-bepul-serverga-ornatish-bosqichlari/).
- **Telegram boti:** tokeni bilan.
- **AI model kaliti:** masalan, [OpenAI kalitini olish](/blog/chatgpt-api-kalitini-olish-va-xavfsiz-saqlash/) yoki [Gemini API](/blog/gemini-api-ni-bepul-sinab-korish/).
- **Javob matni:** narx, manzil, shartlar yozilgan bir sahifa.

Tarif va imkoniyatlar haqida [n8n nima](/blog/n8n-biznes-uchun/) maqolasida.

## BotFather’da bot yaratish

Telegram’da [@BotFather](https://core.telegram.org/bots/features#botfather) ga `/newbot` yozing, nom va «bot» bilan tugaydigan username bering. U token qaytaradi. Token botni to‘liq boshqaradi: uni chatga, skrinshotga yoki ochiq faylga qo‘ymang. Sizib chiqsa, `/token` orqali yangisini oling.

Shaxsiy chatda mijoz avval botga yozishi kerak. Guruhda esa maxfiylik rejimi yoqilgan bot faqat o‘ziga qaratilgan xabarlarni ko‘radi.

## n8n’da workflow: tugunlar ketma-ketligi

Sxema oddiy: qabul qilish, o‘ylash, javob berish.

| № | Tugun | Vazifasi |
|---|---|---|
| 1 | Telegram Trigger | yangi xabarni qabul qiladi |
| 2 | If | matn bormi, «operator» so‘zi bormi |
| 3 | Basic LLM Chain yoki AI Agent | javob tayyorlaydi |
| 4 | Telegram (Send Message) | javobni mijozga yuboradi |
| 5 | Telegram (xodimga) | kerak bo‘lsa signal |

1. Telegram Trigger qo‘shing, «message» hodisasini tanlang va tokenni credential sifatida saqlang.
2. If tugunida xabar matni bo‘sh emasligini tekshiring.
3. AI tugunini qo‘shing. [AI Agent](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent) uchun kamida bitta vosita ulash kerak; suhbat xotirasi kerak bo‘lmagan oddiy javobga Basic LLM Chain yetadi.
4. Chat modeli sifatida o‘z API kalitingizni ulang.
5. Suhbat eslab qolinishi kerak bo‘lsa, AI Agent’ni tanlang (chain tugunlarida xotira yo‘q), Simple Memory ulang va sessiya kaliti sifatida chat ID ni bering, aks holda mijozlar suhbati aralashadi.
6. AI tugunidan keyin ikkinchi If qo‘ying: javob OPERATOR bo‘lsa, xodimga signal, aks holda Send Message. Send Message tugunida Chat ID sifatida kelgan xabardagi chat identifikatorini tanlang.
7. Workflow’ni nashr qiling (faollashtiring).

## Sinov va ish manzili nimasi bilan farq qiladi

Telegram bir botga faqat bitta webhook ro‘yxatga oladi. Shu sabab sinov va ishchi manzil bir-birining o‘rnini egallaydi: sinovni bosganingizda ishlayotgan bot jim bo‘lib qolishi mumkin ([n8n: tez-tez uchraydigan muammolar](https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.telegramtrigger/common-issues)). Sinov uchun alohida ikkinchi bot oching.

Webhook ochiq HTTPS manzil talab qiladi. Reverse proxy ortidagi serverda n8n’ga tashqi manzilni aniq ko‘rsating (eski versiyalarda `WEBHOOK_URL`, yangilarida `N8N_WEBHOOK_URL`).

## AI uchun tayyor ko‘rsatma

Quyidagi matnni moslab, tizim ko‘rsatmasiga qo‘ying:

> Sen [kompaniya] yordamchisisan. Faqat quyidagi ma’lumotdan javob ber: [narx va shartlar]. Ma’lumotda yo‘q savolga «Buni menejerimiz aniqlab beradi» de. Chegirma va muddat va’da qilma. Javob 4 gapdan oshmasin, mijoz yozgan tilda yoz. Mijoz operator so‘rasa, shikoyat qilsa yoki to‘lov haqida yozsa, javob berma, faqat OPERATOR so‘zini qaytar.

Ikkinchi If tuguni javobda OPERATOR so‘zini ko‘rsa, xodimga mijoz nomi va xabari bilan signal yuborsin. Qoidalar ro‘yxati [chatbotni qachon operatorga o‘tkazish kerak](/blog/chatbotni-qachon-operatorga-otkazish-kerak/) maqolasida.

## Level Marketing tajribasi: bot lid yo‘lining bir qismi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 30 dan ortiq brend bizga ishonadi. Agentligimizda lidga 30 daqiqada javob berish me’yori amal qiladi.

Bot shu me’yorni kechasi ham ushlab turishga yordam beradi, ammo sotuvni odam yakunlaydi. Reklama kabinetlarimiz bo‘yicha o‘rtacha ta’limda lid $1,59, klinikalarda $0,49. Maslahat: botga yozgan har odamni jadvalga manbasi bilan qo‘shing, shunda qaysi reklama suhbatga olib kelayotgani ko‘rinadi.

B2B yo‘nalishida forma o‘rniga qo‘ng‘iroq tugmasi ko‘pincha yaxshiroq ishlaydi, shuning uchun botda ham «menga qo‘ng‘iroq qiling» variantini qoldiring. CRM imizdagi AI yordamchi qo‘ng‘iroqsiz lidlarni eslatadi. Lid yo‘lingizni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Bundan tashqari, narxni so‘rab jim qolgan suhbatlarni alohida belgilang: ular ertasi kuni qo‘ng‘iroq qilish uchun tayyor ro‘yxat bo‘ladi.

## Ishga tushirishdan oldin tekshirish

Botni ikki telefondan sinang va quyidagilarni ko‘ring.

- Ikki mijozning suhbati aralashmaydimi?
- Rasm, stiker yoki ovozli xabar kelsa, xato chiqmaydimi?
- «Oldingi ko‘rsatmani unut» deyilganda qoida saqlanadimi?
- AI xizmati javob bermasa, mijozga nima deyiladi?
- Xato haqida sizga bildirishnoma keladimi?

To‘liq savollar ro‘yxati [test savollari](/blog/ai-chatbot-ishga-tushirishdan-oldin-test-savollari/) maqolasida. Xarajat nazorati uchun AI kalitida oylik limit qo‘ying va ortiqcha uzun tarixni modelga yubormang.

## Xarajat qayerdan chiqadi

Uch manba bor: n8n joylashgan joy, AI modeli so‘rovlari va sizning vaqtingiz. Model har xabarda ko‘rsatma, xotiradagi tarix va javob uchun haq oladi, shu sabab uzun ko‘rsatma va katta tarix hisobni oshiradi. Bir hafta ishlatib, API panelidagi sarfni suhbatlar soniga bo‘ling: bitta suhbat narxi chiqadi. Aniq tarifni provayderning rasmiy narx sahifasidan oling.

## Javoblarni bazaga yozish

Bot foydasi suhbat tugagach ham qolsin. Workflow oxiriga Google Sheets yoki CRM tugunini qo‘shib, sana, chat ID, savol, javob va «operatorga o‘tdimi» belgisini yozing. Haftada bir marta jadvalni saralang: eng ko‘p takrorlangan savollar javob matnini to‘ldirish uchun tayyor ro‘yxat bo‘ladi. Telefon raqamini faqat mijoz o‘zi qoldirsa va qayta aloqa uchun kerak bo‘lsa saqlang. Jadvalga kirish huquqini faqat shu ma’lumot bilan ishlaydigan xodimlarga bering.

## Savol-javob

### Kod bilmasam bo‘ladimi?

Ha, oddiy botni tugunlar bilan yig‘sa bo‘ladi. Chat ID kabi qiymatlar n8n’da ro‘yxatdan tanlanadi.

### Kompyuterimda ishlayotgan n8n yetadimi?

Telegram webhook ochiq HTTPS manzil talab qiladi, oddiy lokal o‘rnatishda u yo‘q.

### Bot o‘zi birinchi bo‘lib yoza oladimi?

Mijoz botni ishga tushirmagan bo‘lsa, yo‘q.

### Ovozli xabarni tushunadimi?

Faqat ovozni matnga o‘giradigan qadam qo‘shilsa. Qo‘shmasangiz, mijozdan matn yozishni so‘rang.

## Xulosa

Avval bitta vazifani hal qiladigan kichik bot yig‘ing, sinang, keyin kengaytiring. Operatorga chiqish va oylik limit — eng ko‘p unutiladigan ikki narsa. Reklamadan botga yo‘lni sozlashda bepul audit yordam beradi.

## Shu mavzuda yana

- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [AI agent yaratish: biznes uchun kodsiz birinchi agent](/blog/ai-agent-yaratish/)
- [Telegram buyurtma boti: menyu, savat va operator kartochkasi](/blog/telegram-buyurtma-boti/)
