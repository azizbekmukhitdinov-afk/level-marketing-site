---
title: Kiro AI nima: spec bilan dasturlash, narxi va bepul tarif
description: Kiro AI nima, spec (requirements, design, tasks) qanday ishlaydi, 2026-yil dekabr holatiga narxi va bepul tarif. Tayyor spec namunasi va xavflar.
date: 2026-12-11
slug: kiro-ai-biznes-uchun
type: article
tags: Kiro AI, spec-driven development, AI kod muharriri, AWS, dasturlash xarajati
key: kiro-ai-biznes-uchun
rubric: biznes
---

Kiro AI — bu Amazon (AWS) yaratgan AI dasturlash tizimi: kod muharriri, terminal, veb va mobil ilova. Uning asosiy farqi — avval «spec» (talablar, dizayn, vazifalar ro‘yxati) yoziladi, kod keyin yoziladi. 2026-yil dekabr holatiga bepul tarifi bor: oyiga 50 kredit. Biznes egasi uchun Kiro — texnik topshiriq (TZ) bilan ishlashni o‘rgatuvchi vosita.

## Kiro AI nima

Kiro — AI agent dasturchiga yordam beradigan platforma. Rasmiy [kiro.dev](https://kiro.dev/) saytida uni «agentic AI engineering system» deb ataydi va beshta shaklda beradi: kod muharriri (IDE), buyruq qatori (CLI), veb, mobil ilova va Kiro Crew (kompyuteringizda ishlaydigan agentlar ish maydoni). Muharrir Code OSS asosida qurilgan, ya’ni VS Code sozlamalarini ko‘chirish mumkin.

Siz vazifani oddiy tilda yozasiz, agent fayllarni o‘qiydi, kod yozadi va testlarni ishga tushiradi. Hamma AI kod muharrirlari shunday ishlaydi. Kiro’ning ajratib turadigan joyi — «vibe coding» (hammasini bitta uzun suhbatda aytish) o‘rniga oldindan hujjatlashtirilgan reja.

Kiro’ni Cursor, Claude Code va Codex bilan solishtirsangiz, farq vositada emas, tartibda: [Cursor AI](/blog/cursor-ai-biznes-uchun/) tezlikka, Kiro esa aniqlikka tikadi.

## Spec nima: talablar, dizayn, vazifalar (spec driven development)

Spec — bu uchta oddiy matn fayl: `requirements.md` (nima kerak), `design.md` (qanday qilinadi), `tasks.md` (qadam-baqadam vazifalar). Rasmiy hujjatga ko‘ra, Kiro kod yozishdan oldin shu uchalasini tuzadi va natijani keyin tekshiradi ([kiro.dev/docs/specs](https://kiro.dev/docs/specs/)).

Biznes tilida bu — brif. Reklama agentligiga «chiroyli reklama qilib bering» desangiz, natija tasodif bo‘ladi; «maqsad, auditoriya, byudjet, muddat» desangiz — nazorat qilsa bo‘ladigan ish. Dasturda ham xuddi shunday.

| Spec fayli | Savol | Biznesdagi analogi |
|---|---|---|
| requirements.md | Nima qurilyapti va kim uchun? | Brif, nuqta A va B |
| design.md | Qaysi qismlar, qanday bog‘lanadi? | Strategiya |
| tasks.md | Qaysi tartibda qilinadi? | Ish rejasi va chek-list |

Yana ikki tur bor: Bugfix Spec (xatoni ildizidan tuzatish) va Quick Spec (kichik ish uchun tezkor variant). Hamma tur hamma ilovada ishlamaydi: masalan, «Correctness» (xossalarga asoslangan testlar) hozircha faqat IDE’da.

## Kiro AI narxi va bepul tarif (kiro ai free)

Kiro AI free savoliga javob: ha, bepul tarif bor va u muddatsiz. [kiro.dev/pricing](https://kiro.dev/pricing/) sahifasida 2026-yil dekabr holatiga quyidagilar turibdi (narxlar soliqsiz, oyiga):

| Tarif | Narx | Kredit | Izoh |
|---|---|---|---|
| Free | $0 | 50 | ochiq modellar va Claude Sonnet 4.5, limit bilan |
| Pro | $20 | 1 000 | premium modellar |
| Pro+ | $40 | 2 000 | premium modellar |
| Pro Max | $100 | 5 000 | premium modellar |
| Power | $200 | 10 000 | premium modellar |
| Jamoa | $20 / o‘rin | 500 / o‘rin | kreditlar jamoada umumiy |

Qo‘shimcha kredit — $0,04. Birinchi marta Pro’ga o‘tsangiz, oyning qolgan qismi bepul va 500 sinov krediti beriladi (12 oy ichida ishlatiladi). Pullik tarif uchun bank kartasi kerak.

Kredit — bu vazifa uchun sarf birligi. Oddiy so‘rov 1 kreditdan kam, spec bo‘yicha vazifani bajarish odatda 1 kreditdan ortiq. Model qimmatroq bo‘lsa, kredit tezroq ketadi.

**Hisob (shartli misol).** Faraz qilaylik, spec bo‘yicha bitta vazifa o‘rtacha 2 kredit turadi. Free tarifdagi 50 kredit — taxminan 25 ta vazifa. Pro’da 1 000 kredit — 500 ta vazifa, har bir kredit $20 ÷ 1 000 = $0,02. Qo‘shimcha kredit esa $0,04, ya’ni ikki baravar qimmat. Xulosa: tarifni kredit sarfini 1–2 hafta kuzatgandan keyin tanlang.

## Kiro AI yuklab olish va O‘zbekistondan kirish (kiro ai download, kiro ai api key)

Yuklab olish: kiro.dev saytida macOS, Windows va Linux uchun o‘rnatuvchi bor; CLI buyruq qatori orqali o‘rnatiladi. Yuklashni faqat rasmiy saytdan qiling: «kiro ai download» so‘rovida qalbaki fayllar chiqishi mumkin.

Kirish usullari: GitHub, Google, AWS Builder ID yoki tashkilot hisobi. Hujjatda aytilishicha, AWS akkaunti shart emas. «Kiro AI API key» so‘rovi haqida: API kalit CI va headless (interfeyssiz) ishga tushirish uchun mavjud, oddiy foydalanuvchiga u kerak emas.

O‘zbekistondan ishlashi haqida: biz rasmiy hujjatda taqiq ham, ruxsat ham topmadik, shuning uchun va’da bermaymiz. Avval bepul tarifda kirib ko‘ring. Pullik tarif uchun kartangiz qabul qilinishini obuna qilishdan oldin tekshiring. O‘zbek tilida ishlashi haqida rasmiy ma’lumot yo‘q: topshiriqni ingliz yoki rus tilida yozish ishonchliroq.

## Tadbirkor uchun 3 ta aniq ish

**1. Saytdagi ariza formasi.** Spec uchun so‘rov: «Sayt uchun ariza formasi kerak: ism, telefon (+998), xizmat turi. Telefon noto‘g‘ri bo‘lsa, forma yuborilmasin. Ariza Telegram guruhga tushsin. Avval requirements, keyin design yozing, men tasdiqlamaguncha kod yozmang.»

Agent talablarni yozadi, siz o‘qib «reklama manbasi (utm) ham saqlansin» deb qo‘shasiz. Aynan shu bosqich pul tejaydi: kod yozilmasdan oldin xato topiladi. Formadagi savollar haqida: [lid-forma savollari](/blog/lid-forma-savollari/).

**2. Ichki hisobot vositasi.** «leads.csv faylida sana, manba, holat ustunlari bor. Manba bo‘yicha lidlar soni va sotuvga o‘tgan ulushni hisoblaydigan sahifa yasang. Tasks.md’da har bir qadamni alohida yozing.» Natija — Excel’ga muhtoj bo‘lmagan oddiy hisobot.

**3. CRM bilan integratsiya skripti.** «Saytdan kelgan ariza CRM’ning API’siga yuborilsin. Kalitlar .env faylda tursin, gitga tushmasin. Xatolik bo‘lsa, Telegram’ga xabar bering.» Kalit va parollarni agentga yozib bermang: faqat nomini ko‘rsating, qiymatni o‘zingiz qo‘ying.

Bu uch ish ham Kiro’ning kuchli tomoniga mos: natijasi aniq, tekshirib bo‘ladigan va kichik. Murakkab to‘lov tizimi yoki xavfsizlik uchun dasturchi kerak bo‘lib qoladi: [AI dasturchilarni almashtiradimi](/blog/ai-dasturchilarni-almashtiradimi/) maqolasida nima qolishini yozganmiz.

## Level Marketing tajribasi: brif yozish ham dasturlashning yarmi

Biz Toshkentdagi marketing agentligimiz: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis (targetolog, SMM, video, analitika) bor, 50 dan ortiq loyiha va Meta reklama kabinetlarida $600 000 dan ortiq byudjetni boshqarganmiz.

Kiro g‘oyasi — avval topshiriq, keyin ish — bizning jarayonimizning birinchi qadamiga to‘liq mos: 6 bosqichning boshida brif va «A nuqta» turadi, keyin strategiya, kontent, ishga tushirish, optimallashtirish va hisobot («B nuqta»). Strategiya bosqichida reja va fakt solishtiriladi. Bu bizda kod emas, reklama uchun: lekin mantiq bir xil. Aniq yozilmagan maqsadni hech kim, na agentlik, na AI agent, yaxshi bajara olmaydi.

Amaliy maslahatlar, siz uchun:

- Spec’ni o‘qiganda uch savol bering: «bu mening biznesimda nimani o‘zgartiradi?», «qaysi raqam bilan o‘lchayman?», «nima xato ketishi mumkin?». Agar javob spec’da yo‘q bo‘lsa, kod yozishga ruxsat bermang.
- Sayt formasi uchun texnik topshiriqqa tezlik talabini kiriting. Biz mijoz arizasiga 30 daqiqa ichida javob berishni qoida qilganmiz, sizning spec’ingizda ham «ariza 1 daqiqada Telegram’ga tushsin» degan satr bo‘lishi kerak.
- Hisobot sahifasini buyurtma qilsangiz, qaysi ko‘rsatkich asosiy ekanini oldindan yozing. Bizda oylik hisobot mijoz ofisida shaxsan taqdim etiladi: raqam ortidagi qaror muhim, jadval emas.

Bu brif haqidagi amaliyotchi maslahati, va u saytni qaysi vosita qurishiga bog‘liq emas. Saytingiz uchun brif yoki reklama auditi kerak bo‘lsa, [bepul audit uchun ariza qoldiring](/ariza/).

## Maxfiylik va xavflar: nimani yozmaslik kerak

Rasmiy [ma’lumotlarni himoya qilish sahifasida](https://kiro.dev/docs/privacy-and-security/data-protection/) quyidagilar bor:

- Free va individual obunachilarning kontenti (so‘rovlar, kod) xizmatni yaxshilash uchun ishlatilishi mumkin; bundan sozlamalarda voz kechish (opt out) mumkin.
- Free va individual foydalanuvchilar ma’lumoti AQSh sharqidagi (N. Virginia) regionda saqlanadi.
- Suiiste’molni aniqlash uchun kiritilgan matn 60 kungacha saqlanishi mumkin.
- Korporativ foydalanuvchilar kontenti xizmatni yaxshilash uchun ishlatilmaydi.

Qoidalar: mijozlar bazasi, parollar, API kalitlari va shartnomalarni agentga bermang. Kodni git’da saqlang, har bir o‘zgarishni ko‘rib chiqing, birinchi navbatda sinov nusxada ishga tushiring. Batafsil: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

Cheklovlar: agent xato qilishi mumkin; spec yaxshi bo‘lsa ham, natijani odam tekshirishi shart. Kreditlar qimmat modelda tez tugaydi. Mahsulot tez o‘zgaradi: tarif va modellar ro‘yxatini to‘lashdan oldin qayta tekshiring.

## Kiro AI kimga kerak, kimga kerak emas

| Holat | Xulosa |
|---|---|
| Frilanser dasturchi bilan ishlaysiz va TZ yozishni o‘rganmoqchisiz | Kerak: spec tayyor TZ beradi |
| Ichki hisobot yoki kichik sayt yasamoqchisiz, kodni o‘qiy olmaysiz | Bepul tarifda sinab ko‘ring, natijani dasturchiga ko‘rsating |
| Katta CRM yoki to‘lov tizimi kerak | Kerak emas: dasturchi jamoa kerak |
| Oddiy landing kerak | Konstruktor yoki tayyor shablon arzonroq |

Qiyoslash uchun: [Claude Code](/blog/claude-code-biznes-uchun/) terminalda ishlaydi va ko‘proq erkinlik beradi, [OpenAI Codex](/blog/openai-codex-biznes-uchun/) bulutda vazifa oladi, [Devin](/blog/devin-ai-biznes-uchun/) esa to‘liq «AI dasturchi» sifatida sotiladi.

## Savol-javob

### Kiro AI bepulmi?

Ha, Free tarifi bor: oyiga 50 kredit va cheklangan modellar. Kichik sinov uchun yetadi, har kunlik ish uchun yetmaydi. Pullik tariflar $20 dan boshlanadi (2026-yil dekabr holatiga).

### Kiro AI dasturlashni bilmagan odamga mos keladimi?

Qisman. Spec’ni o‘qish va tasdiqlash uchun dasturlash shart emas, lekin tayyor kodni xavfsizlik va sifat nuqtayi nazaridan baholash uchun tajriba kerak. Eng yaxshi variant — dasturchi bilan juftlikda ishlash.

### Kiro AI o‘zbek tilida ishlaydimi?

Rasmiy tasdiq yo‘q. Topshiriqni ingliz yoki rus tilida bering, o‘zbekcha matnlarni (sayt, xabar) alohida tekshiring.

### Kiro AI Cursor’dan nimasi bilan farq qiladi?

Kiro spec orqali ishlashga yo‘naltirilgan: talablar va reja kod yozilishidan oldin hujjatlashtiriladi. Cursor ko‘proq erkin suhbat va tezlikka qaratilgan. Ikkalasida ham yakuniy javobgarlik odamda.

## Xulosa

Kiro’dan eng katta foyda — kod emas, intizom: avval nima kerakligini yozasiz, keyin AI bajaradi, siz tekshirasiz. Bepul tarifda bir kichik vazifa bilan sinab ko‘ring: ariza formasi yoki hisobot sahifasi. Saytingiz arizalarni to‘g‘ri yig‘ayotganini yoki reklamangiz samarasini tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Cursor AI nima: kod muharriri, narxi va xavflari](/blog/cursor-ai-biznes-uchun/)
- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
- [Devin AI nima: AI dasturchi, narxi va kimga kerak (2026)](/blog/devin-ai-biznes-uchun/)
