---
title: Codex qanday ishlatiladi: birinchi vazifadan natijagacha
description: Codex qanday ishlatiladi: ilova, terminal, VS Code va telefonda birinchi vazifa, tayyor topshiriq shabloni, AGENTS.md namunasi va so‘mdagi hisob.
date: 2026-12-24
slug: codex-qanday-ishlatiladi
type: article
tags: codex qanday ishlatiladi, OpenAI Codex, AI agent, AGENTS.md, dasturlash
key: codex-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Codex shunday ishlatiladi: ChatGPT akkaunti bilan [ilova](https://chatgpt.com/download), terminal yoki muharrirni oching, loyiha papkasini tanlang, nima kerakligini oddiy tilda yozing, taklif qilingan o‘zgarishlarni ko‘rib chiqing va natijani o‘zingiz sinab ko‘ring. Birinchi vazifani kichik va tekshiriladigan qiling.

Bu mustaqil qo‘llanma, OpenAI sahifasi emas. Ma’lumotlar 2026-yil 24-dekabr holatiga; ekrandagi nomlar versiyaga qarab farq qilishi mumkin. Akkaunt ochish va kirish alohida yozilgan: [Codex kirish](/blog/codex-kirish/).

## Codex nima qiladi va oddiy chatdan farqi

Oddiy chat matn beradi, uni o‘zingiz nusxalaysiz. Codex esa papkadagi fayllarni o‘qiydi, o‘zgartiradi va buyruq ishga tushiradi. Shuning uchun u «maslahat beruvchi» emas, «ijrochi»: topshiriq qanchalik aniq bo‘lsa, natija shunchalik kam tuzatish talab qiladi.

Amalda ish to‘rt bosqichdan iborat:

1. Papkani ochasiz (yaxshisi nusxasini).
2. Vazifani yozasiz va kerak bo‘lsa avval reja so‘raysiz.
3. Agent ruxsat so‘rasa, nima qilmoqchi ekanini o‘qiysiz.
4. O‘zgarishlar ro‘yxatini (diff) ko‘rib, natijani sinaysiz.

## Codex’ni qayerda ishlatish: ilova, CLI, VS Code yoki telefon

| Qayerda | Kimga qulay | Qanday boshlanadi |
|---|---|---|
| ChatGPT kompyuter ilovasi | dasturchi bo‘lmagan egaga | mahsulot tanlagichdan **Codex**, keyin papka |
| Terminal (Codex CLI) | dasturchiga | loyiha papkasida `codex` |
| VS Code kengaytmasi | kod muharririda ishlaydiganga | chap panelda Codex belgisi |
| Bulut (web) | kompyuter o‘chiq paytda ham ishlashi kerak bo‘lsa | **Work in → Cloud**, muhit (environment) tanlanadi |
| Telefon | yo‘lda vazifa berish va tasdiqlash | ChatGPT ilovasidagi **Codex** bo‘limi |

[Rasmiy boshlash qo‘llanmasi](https://learn.chatgpt.com/docs/quickstart) ilovani tavsiya etadi. Bulutdagi Codex Cloud Free va Go tarifida yo‘q ([yordam sahifasi](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)). O‘rnatish: [Codex yuklab olish](/blog/codex-yuklab-olish/).

## Codex ilovasida birinchi vazifa: 6 qadam

1. ChatGPT ilovasini oching va akkauntga kiring.
2. Loyiha yoki papkani tanlang. Sinov uchun alohida «codex-sinov» papkasini yarating va unga namunaviy fayl soling.
3. Mahsulot tanlagichdan **Codex**’ni tanlang va yangi chat oching.
4. Vazifani yozing. Birinchi marta shunchaki tushuntirishni so‘rang: «Bu papkada nima bor va har bir fayl nima ish qiladi? Hech narsani o‘zgartirma».
5. Keyin bitta o‘zgarish so‘rang.
6. O‘zgarishlar panelida qaysi qatorlar qo‘shilgan va o‘chirilganini ko‘ring, keyin qabul qiling yoki qaytaring.

Kod yozilgan papka Git bilan yuritilsa, vazifadan oldin va keyin nazorat nuqtasi (commit) qo‘ying: xatoni bir buyruq bilan qaytarasiz. Git bilmasangiz, papkaning nusxasini oling.

## Codex CLI qanday ishlatiladi

Terminalda loyiha papkasiga o‘ting va `codex` yozing. Birinchi marta **Sign in with ChatGPT** tanlanadi. [CLI hujjatidagi](https://learn.chatgpt.com/docs/codex/cli) eng kerakli buyruqlar:

| Buyruq | Nima uchun |
|---|---|
| `/init` | loyiha qoidalari uchun AGENTS.md qoralamasi |
| `/plan` | kodga tegmasdan reja tuzdirish |
| `/permissions` | agent nimani so‘ramasdan qila olishini belgilash |
| `/model` | model va fikrlash darajasini tanlash |
| `/review` | o‘zgarishlarni xato izlab ko‘rib chiqish |
| `/status` | joriy sozlama va limit qoldig‘i |

Faqat o‘qish rejimida ishga tushirish uchun: `codex --sandbox read-only --ask-for-approval on-request`. Ishga tushmasa yoki limit chiqsa, [Codex ishlamayapti](/blog/codex-ishlamayapti/) maqolasiga qarang.

## Codex VS Code’da qanday ishlatiladi

VS Code’ga OpenAI chiqargan kengaytmani o‘rnating, chap paneldagi Codex belgisini bosing; ko‘rinmasa Command Palette’da **Codex: Open Codex Sidebar** ni ishga tushiring ([IDE hujjati](https://learn.chatgpt.com/docs/codex/ide)). Afzalligi: ochiq fayl va belgilangan qator avtomatik kontekstga qo‘shiladi, ya’ni «mana shu funksiyani tushuntir» deyish kifoya. Xcode va JetBrains’da ham integratsiya bor.

## Codex telefondan qanday ishlatiladi

Telefon kodni o‘zi bajarmaydi, ulangan kompyuter yoki bulut bajaradi. Kompyuter ilovasida **Settings → Connections → Control this Mac or PC** bo‘limini oching, QR kodni telefon bilan skanerlang, bir xil akkauntga kiring va ulanishni tasdiqlang. Kompyuter yoniq va internetda tursin ([mobil qo‘llanma](https://learn.chatgpt.com/docs/mobile)). Telefondan yangi vazifa berish, ruxsat so‘rovini tasdiqlash va o‘zgargan fayllarni ko‘rish mumkin. Imkoniyat bosqichma-bosqich ochilgani uchun sizda hali ko‘rinmasligi mumkin.

## Codex uchun topshiriq (prompt) shabloni

OpenAI [tavsiyasi](https://learn.chatgpt.com/docs/learn/best-practices) bo‘yicha yaxshi topshiriqda to‘rt qism bor: maqsad, kontekst, cheklovlar va «tayyor» mezoni. Nusxa oling:

> **Maqsad:** [nima o‘zgarishi kerak].
> **Kontekst:** [qaysi fayl yoki papka, xato matni, namuna].
> **Cheklovlar:** [nimaga tegma: narxlar, parollar, boshqa sahifalar].
> **Tayyor hisoblanadi, agar:** [qanday tekshiraman].

To‘ldirilgan misol, shartli do‘kon uchun:

> **Maqsad:** sayt ariza formasiga telefon maydonini tekshirish qo‘sh: faqat +998 va 9 ta raqam.
> **Kontekst:** form.html va form.js fayllari.
> **Cheklovlar:** dizaynni va matnlarni o‘zgartirma, yangi kutubxona qo‘shma.
> **Tayyor:** «+998901234567» o‘tadi, «90 123» va «abc» o‘tmaydi va xabar chiqadi. Tekshirib natijasini yoz.

Katta vazifada avval `/plan` bilan reja so‘rang va rejani tasdiqlang. Yo‘lda yo‘nalishni o‘zgartirmoqchi bo‘lsangiz, ish tugashini kutmay xabar yuborsangiz bo‘ladi.

## AGENTS.md: qoidani har safar qayta yozmaslik

Loyiha papkasidagi AGENTS.md fayli agent uchun yo‘riqnoma, Codex uni ishni boshlashdan oldin o‘qiydi ([hujjat](https://learn.chatgpt.com/docs/agent-configuration/agents-md)). Qisqa va aniq bo‘lsin:

> # Loyiha qoidalari
> - Sayt: do‘kon landingi, fayllar: index.html, form.js.
> - Matnlar o‘zbek lotin yozuvida, narxlar so‘mda.
> - Narxlar va telefon raqamini so‘ramasdan o‘zgartirma.
> - Har o‘zgarishdan keyin formani tekshir va natijani yoz.
> - Mijoz ma’lumotlari bor fayllarni o‘qima.

Codex bir xil xatoni ikki marta qilsa, shu faylga bitta qator qo‘shing.

## Level Marketing tajribasi: agentga berishdan oldin natijani o‘lchash

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Bizning ishimizda bir martalik kod emas, takrorlanadigan jarayonlar ko‘p: reklama hisoboti, lidlar ro‘yxati, Reels tayyorlash muddati (48 soat), arizaga 30 daqiqada javob berish. Shuning uchun AI vosita haqida birinchi savolimiz: «natijani kim va qanday tekshiradi?»

Bizda shunga o‘xshash ikki misol bor. O‘z CRM tizimimizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi, qaror esa odamda qoladi. Ikkinchisi: taxminan 3 000 ta o‘z reklama videomizni matnga aylantirib, hook rate, hold rate va lid narxi bo‘yicha solishtirdik. Mashina katta hajmni ko‘taradi, lekin xulosani odam tekshiradi.

Bundan kelib chiqadigan xulosa oddiy: avval jarayonni qo‘lda yozib chiqing, keyin faqat eng takrorlanadigan qadamni agentga bering. Kim tekshiradi, kim tasdiqlaydi va xato chiqsa kim qaytaradi — uchalasi oldindan ma’lum bo‘lsin. Tartibsiz jarayonni avtomatlashtirsangiz, xato tezroq ko‘payadi.

Codex uchun amaliy qoida: har bir vazifaga oldindan bitta tekshiruv yozing. Skript uchun — 20 qatorni qo‘lda solishtirish, forma uchun — uchta noto‘g‘ri va bitta to‘g‘ri raqam, hisobot uchun — jami summani kalkulyatorda qayta sanash. Tekshirib bo‘lmaydigan vazifani agentga bermang. Qaysi jarayonni avtomatlashtirish foyda berishini birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

Yana bir odat foyda beradi: har bir sinovni bitta jadvalga yozing — sana, vazifa, topshiriq matni, tekshiruv natijasi, ketgan vaqt. Ikki haftada qaysi ishda Codex vaqt tejashini, qaysi birida esa tuzatish ko‘proq vaqt olishini ko‘rasiz. Yaxshi ishlagan topshiriqni saqlab qo‘ying: keyingi xodim noldan o‘ylamaydi.

## Qaysi vazifani berish, qaysini bermaslik

| Vazifa | Qaror | Sabab |
|---|---|---|
| CSV’dagi takror telefonlarni tozalash | bering | natijani sanab tekshirsa bo‘ladi |
| Saytdagi matn yoki forma xatosi | bering, nusxada | ko‘z bilan ko‘rinadi |
| Hisobot jadvalini yig‘ish | bering | formulani qayta hisoblaysiz |
| To‘lov qabul qilish tizimi | dasturchisiz bermang | pul va xavfsizlik |
| Mijoz bazasini serverga ulash | dasturchisiz bermang | shaxsiy ma’lumot |
| «Butun saytni qayta yoz» | bo‘laklang | limit tez tugaydi, tekshirish qiyin |

## Kichik biznes uchun 4 ta tayyor topshiriq

**Lidlar ro‘yxati:** «leads.csv faylida telefon raqamlarini +998 formatiga keltir, takrorlarini alohida duplicates.csv’ga chiqar, asl faylni o‘zgartirma va nechta takror borligini yoz».

**Narxlar jadvali:** «prices.xlsx’dan saytdagi narxlar blokini yangila. O‘zgargan qatorlarni avval ro‘yxat qilib ko‘rsat, tasdiqlaganimdan keyin yoz».

**Havolalarni tekshirish:** «Loyihadagi barcha sahifalarda ishlamaydigan ichki havolalarni top va ro‘yxat qil. Hozircha hech narsani tuzatma».

**Kodni tushuntirish:** «Ariza formasi ma’lumotni qayerga yuboradi? Fayl va qator raqami bilan oddiy tilda tushuntir».

Uchinchi va to‘rtinchisi xavfsiz boshlanish: agent faqat o‘qiydi. Birinchi ikkitasini namunaviy ma’lumotda sinab, keyin haqiqiy faylning nusxasiga qo‘llang.

## Telefon raqami, VPN va hisob haqida

Kirishda ba’zan telefon tasdig‘i so‘raladi; [yordam sahifasi](https://help.openai.com/en/articles/8983040-what-does-phone-verification-look-like) internet-raqamlar qabul qilinmasligini yozadi, shuning uchun o‘zingizning mobil raqamingizni ishlating. Sotib olingan akkaunt yoki begona raqamdan foydalanmang. Terminalda API kalit bilan kirish ham mumkin, ammo unda to‘lov alohida hisoblanadi va bulut imkoniyatlari bo‘lmaydi.

## Misol hisob: skript necha kunda o‘zini oqlaydi

Shartli misol. Menejer har kuni reklamadan kelgan arizalarni qo‘lda birlashtirib, 25 daqiqa sarflaydi, oyiga 26 ish kuni. Jami 650 daqiqa, taxminan 10,8 soat. Soati 40 000 so‘m deb olinsa, oyiga 433 000 so‘m.

Codex bilan skript yozish va sinashga 4 soat ketadi (bir marta, 160 000 so‘m), keyin kuniga 5 daqiqa tekshiruv, oyiga 130 daqiqa, taxminan 87 000 so‘m. Plus tarifi $20, Markaziy bankning 24.12.2026 kursida (12 064,88) taxminan 241 000 so‘m.

| Holat | Oylik xarajat |
|---|---|
| Qo‘lda | 433 000 so‘m |
| Plus + tekshiruv | 328 000 so‘m |
| Farq | 105 000 so‘m |

Birinchi oyda 4 soatlik sozlash hisobga olinsa, sof foyda yo‘q. Ikkinchi oydan boshlab kichik tejash bor, obunani boshqa ishlarda ham ishlatsangiz, u kattaroq bo‘ladi. Tariflar: [Codex narxi](/blog/codex-narxi/); bepul sinash: [Codex bepul](/blog/codex-bepul/).

## Ko‘p uchraydigan xatolar va cheklovlar

- **«Yaxshiroq qil» deb yozish.** Mezon yo‘q bo‘lsa, agent o‘z didicha o‘zgartiradi.
- **Asl faylda ishlash.** Nusxa yoki commit’siz boshlamang.
- **Ruxsat so‘rovini o‘qimay tasdiqlash.** Buyruq fayl o‘chirishi yoki tarmoqqa chiqishi mumkin.
- **«Ishladi» degan javobga ishonish.** Natijani o‘zingiz oching.
- **Parol, API kalit yoki mijoz bazasini berish.** Qoidalar: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).
- **Sandbox’ni o‘chirish.** Odatiy holatda agent tarmoqsiz va faqat loyiha papkasi ichida yozadi ([xavfsizlik hujjati](https://learn.chatgpt.com/docs/agent-approvals-security)). Sababsiz kengaytirmang.

Codex xato qiladi, eskirgan kutubxonani taklif qilishi yoki vazifani chala deb emas, tugadi deb aytishi mumkin. Uni kichik tajribali yordamchi deb ko‘ring, tizim egasi emas. Boshqa agentni ham solishtirmoqchi bo‘lsangiz: [Claude Code biznes uchun](/blog/claude-code-biznes-uchun/).

## Savol-javob

### Codex’ni O‘zbekistonda ishlatsa bo‘ladimi?

OpenAI’ning [qo‘llab-quvvatlanadigan davlatlar ro‘yxatida](https://help.openai.com/en/articles/7947663-chatgpt-supported-countries) O‘zbekiston bor.

### Codex’ni bepul ishlatsa bo‘ladimi?

Free tarifda cheklangan hajmda, asosan kompyuter ilovasida. Bulut rejimi yo‘q.

### Dasturlashni bilmay ishlatsam bo‘ladimi?

Kichik va tekshiriladigan vazifalar uchun ha. Pul va shaxsiy ma’lumotli tizim uchun dasturchi kerak.

### Codex CLI bilan ilovaning farqi nima?

CLI buyruq satrida ishlaydi va skriptlarga ulanadi. Ilovada o‘zgarishlarni ko‘rish va tanlash qulayroq. Sozlamalar umumiy.

## Xulosa

Boshlash tartibi sodda: nusxa papka, aniq maqsad, reja, o‘zgarishni ko‘rish, o‘z tekshiruvingiz. Avval bitta haftalik ishni Codex’ga bering va vaqtni o‘lchang. Jarayonlaringizni tartibga solishda yordam kerak bo‘lsa, Level Marketing’ning [bepul auditiga](/ariza/) yoziling.

## Shu mavzuda yana

- [OpenAI Codex nima: tadbirkor uchun tarif, limit va xavflar](/blog/openai-codex-biznes-uchun/)
- [Codex yuklab olish: kompyuter va telefonga rasmiy havolalar](/blog/codex-yuklab-olish/)
- [ChatGPT uchun promptlar: formula va 40 ta tayyor prompt](/blog/chatgpt-uchun-promptlar/)
