---
title: Cline AI nima: ochiq kodli AI agent, narxi va xavflari
description: Cline AI — kod yozuvchi ochiq kodli AI agent. 2026-yil dekabr holatiga: narx logikasi, token xarajatini hisoblash, 3 ta vazifa uchun prompt va xavfsizlik qoidalari.
date: 2026-12-12
slug: cline-ai-biznes-uchun
type: article
tags: Cline, AI agent, kod yozish, ochiq kod, API
key: cline-ai-biznes-uchun
rubric: biznes
---

Cline AI — bu kompyuteringizdagi loyiha papkasi bilan ishlaydigan ochiq kodli (Apache 2.0) AI agent: u fayllarni o‘qiydi, kod yozadi, terminal buyruqlarini ishga tushiradi va natijani tekshiradi. Dasturning o‘zi bepul, siz faqat AI modelining ishlatilgan hajmi (token) uchun to‘laysiz. Tadbirkor uchun bu kichik vazifalarni dasturchisiz boshlash yo‘li, lekin nazoratsiz qoldirib bo‘lmaydi.

## Cline AI nima va kim yaratgan

Cline — Cline Bot Inc. kompaniyasining mahsuloti. Kod GitHub’da (cline/cline) Apache 2.0 litsenziyasi ostida ochiq, shuning uchun uni tekshirish va o‘zgartirish mumkin. Rasmiy saytga ko‘ra Cline bir nechta shaklda ishlaydi: kompyuter uchun alohida dastur (desktop), VS Code va boshqa muharrirlar uchun kengaytma, terminal uchun CLI hamda o‘z mahsulotingizga qo‘shish uchun SDK. Rasmiy sahifalarda mobil ilova ko‘rsatilmagan — telefon uchun «Cline AI Android» deb izlasangiz, rasmiy ilova topilmaydi, shubhali APK fayllardan uzoq turing.

Eng muhim farq: Cline o‘z modeliga ega «yopiq chat» emas. U vositachi qatlam: siz o‘z API kalitingizni (yoki provayderni) ulaysiz, Cline esa modelga to‘g‘ri ko‘rsatma beradi va natijani fayllarga yozadi. Shu sababli narx ham, maxfiylik ham siz tanlagan modelga bog‘liq.

## Cline AI agent: Plan va Act rejimlari qanday ishlaydi

Cline ikki rejimda ishlaydi. **Plan** rejimida agent loyihani o‘qiydi, savollar beradi va reja taklif qiladi, hech narsani o‘zgartirmaydi. **Act** rejimida rejani bajaradi. Rasmiy README’ga ko‘ra standart sozlamada har bir fayl o‘zgarishi va har bir terminal buyrug‘i sizning tasdig‘ingizni so‘raydi; «auto-approve» yoqilsa, agent o‘zi davom etadi.

Bundan uchta amaliy qoida kelib chiqadi:

- Har doim Plan’dan boshlang va rejani o‘qing: agent noto‘g‘ri tushungan bo‘lsa, buni pul sarflashdan oldin ko‘rasiz.
- Auto-approve’ni faqat nusxasi bor, ahamiyatsiz papkada yoqing.
- Har o‘zgarish «checkpoint» sifatida saqlanadi, ya’ni orqaga qaytarish mumkin — lekin bu git o‘rnini bosmaydi.

## Cline AI download: qayerdan yuklab olish va o‘rnatish

Faqat rasmiy manbalardan oling: cline.bot dagi desktop yuklamasi, VS Code yoki JetBrains do‘konidagi kengaytma, terminal uchun `npm i -g cline` buyrug‘i. Torrent, «crack» va noma’lum Telegram kanallardagi fayllar kod yozuvchi va kompyuterda buyruq bajaradigan dastur uchun xavfli: bunday dastur parollaringiz bor papkaga kira oladi.

Birinchi ishga tushirishda sizdan model provayderi so‘raladi: Anthropic, OpenAI, Google, OpenRouter, AWS Bedrock, mahalliy Ollama yoki LM Studio va OpenAI’ga mos istalgan API ro‘yxatda. Muhim savol: sizning mamlakatingizdan ushbu provayderga ro‘yxatdan o‘tish va to‘lov o‘tadimi? Bu har bir provayderda alohida, uni rasmiy qoidalardan tekshiring. Bir nechta modelni bitta kalit bilan ulash uchun [OpenRouter haqidagi maqolamizga](/blog/openrouter-biznes-uchun/) qarang.

## Cline narxi: bepul dastur, pullik token

2026-yil dekabr holatiga cline.bot/pricing sahifasida «Open Source» rejasi yakka foydalanuvchi uchun bepul; unga VS Code kengaytmasi, CLI va MCP Marketplace kiradi. Korxonalar uchun «Enterprise» rejasi bor, narxi savdo bo‘limi bilan kelishiladi (SSO, markazlashgan hisob-kitob va boshqalar). Saytda ClinePass nomli yana bir variant ko‘rinadi, lekin rasmiy narx sahifasida uning narxi va tarkibi yozilmagan, shuning uchun raqam keltirmaymiz — saytdan o‘zingiz tekshiring. Uchinchi tomon obzorlari narxni turlicha yozadi.

Sahifadagi asosiy jumla: AI modelidan foydalangandagina «inference» uchun to‘laysiz, yoki o‘z API kalitingizni ulaysiz. Ya’ni asosiy xarajat modeldan keladi.

### Xarajatni qanday hisoblash mumkin

Agent har so‘rovda loyiha konteksti bilan birga ketadi, shuning uchun «bitta kichik vazifa» ham ko‘p token yeydi. Shartli misol (narxlar uydirma, siz tanlagan modelning rasmiy narxini qo‘ying):

| Ko‘rsatkich | Qiymat |
|---|---|
| Vazifa | Sayt sarlavhasi va forma matnini tuzatish |
| Agent so‘rovlari soni | 20 ta |
| Har so‘rovda kirish tokeni | 25 000 |
| Jami kirish | 500 000 token |
| Jami chiqish (kod va izoh) | 40 000 token |
| Shartli narx | kirish $3 / 1 mln, chiqish $15 / 1 mln |
| Hisob | 0,5 × $3 + 0,04 × $15 = $1,5 + $0,6 = $2,1 |

Natija: taxminan 2 dollar. Xuddi shu vazifa xato yo‘ldan ketsa, so‘rovlar 80 taga chiqib, hisob 4 baravar o‘sadi. Shuning uchun kalitda oylik limit qo‘ying va birinchi haftada har kuni hisobni ko‘ring. Umumiy yondashuv: [AI API xarajatini nazorat qilish](/blog/ai-api-biznes-uchun/).

## Cline AI bilan 3 ta amaliy vazifa

Hammasida Plan rejimida boshlang va avval git yoki papka nusxasini oling.

### 1. Saytdagi kichik tuzatish

Prompt namunasi: «Plan rejimida: `index.html` ichidagi bosh sahifa sarlavhasini ‘Toshkentda 24 soatda yetkazib berish’ ga o‘zgartir, telefon raqami `+998 XX XXX XX XX` bo‘lgan tugmani barcha sahifalarda tekshir. Faqat shu ikki narsani o‘zgartir, boshqa fayllarga tegma. Reja bering, tasdiqlayman.» Cheklov «faqat shu» — agentni chegaralaydi.

### 2. Hisobot uchun skript

«CSV faylda ustunlar: sana, manba, lid soni, xarajat. Manba bo‘yicha o‘rtacha lid narxini hisoblab, yangi `report.csv` ga yozadigan Python skript yoz. Asl faylni o‘zgartirma.» Shuni lid hisobotiga bog‘lash uchun [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/) maqolasidagi ma’lumot tuzilmasidan foydalaning.

### 3. Telegram bot qoralamasi

«Telegram uchun oddiy bot: foydalanuvchi ism va telefon yuboradi, ma’lumot jadvalga tushadi. Token kodda emas, `.env` faylda tursin.» Bot kodi tayyor bo‘lsa ham, uni serverga joylash va kalitlarni himoyalashni dasturchi ko‘rib chiqsin. Botning o‘zi haqida: [Telegram bot yaratish](/blog/telegram-bot-yaratish/).

## Level Marketing tajribasi: AI vositadan oldin nimani o‘lchash kerak

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassisimiz bor va 200 dan ortiq loyihada 700 000 dollardan ortiq reklama byudjetini boshqarganmiz. Quyidagi raqamlar Meta reklama kabinetlarimiz bo‘yicha o‘rtacha, ular sotuv emas, lid-forma reklamasi ko‘rsatkichi.

Egalar ko‘pincha «avtomatlashtiraman» deb kod agentini sinashdan boshlaydi, lekin avval o‘lchash kerak. Chunki agent yaratgan skript faqat o‘zingiz bilgan raqamni tezlashtiradi. Bizning amaliyotda tartib doim bir xil: brif va nuqta A, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot. Avtomatlashtirish ham shu zanjirning bir qadami.

Amaliy maslahat: agent uchun birinchi vazifa sifatida o‘z ma’lumotingizni olinadigan hisobotni tanlang. Reklama kabinetidan CSV chiqarib, «manba bo‘yicha lid narxi» skriptini yozdiring: natijani qo‘lda hisoblash bilan solishtirib, agent xatosini darrov ko‘rasiz. Shuningdek, kalitni agentga berishda faqat o‘qish huquqli kalit ishlating.

Lid narxini bilish nega muhim — soha bo‘yicha farq katta:

| Soha | Lid-forma reklamasida o‘rtacha lid narxi |
|---|---|
| Elektronika va asboblar do‘konlari | $0,39 |
| Klinika va tibbiyot | $0,49 |
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Mebel va interer | $4,39 |

Qoida: lid arzon sohada arizalar ko‘p keladi, qo‘lda saralash qiyinlashadi va kichik skriptlar tezroq o‘zini oqlaydi. Narx yuqori sohada avval reklama sifatini tekshirish arzonroq. O‘z CRM’imizda ham AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi — lekin u sotuv jarayonini bilgan holda quriladi, tayyor agent bilan bir kunda emas.

Jarayoningizni birga ko‘rib chiqishni istasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Cline AI va boshqa vositalar: jadval

| Vosita | Nima bu | Narx logikasi | Kimga qulay |
|---|---|---|---|
| Cline | Ochiq kodli agent, desktop, kengaytma, CLI | Dastur bepul, model uchun to‘laysiz | O‘z kalit va xarajat ustidan nazorat istaganlarga |
| [Claude Code](/blog/claude-code-biznes-uchun/) | Anthropic’ning kod agenti | Anthropic tarifi yoki API | Bir provayder ichida qulay ish istaganlarga |
| [Cursor](/blog/cursor-ai-biznes-uchun/) | AI ichiga qurilgan kod muharriri | Obuna | Muharrirda ishlaydigan jamoaga |
| [GitHub Copilot](/blog/github-copilot-biznes-uchun/) | GitHub’ning kod yordamchisi | Obuna | GitHub’da ishlaydigan jamoaga |

Aniq tariflar tez o‘zgaradi, shuning uchun har bir mahsulotning rasmiy sahifasini ochib tekshiring. Boshqa tomondan Cline sizni bitta kompaniyaga bog‘lamaydi: modelni istalgan vaqt almashtirasiz.

## Cline AI xavflari va maxfiylik

- **Buyruqlar kompyuteringizda bajariladi.** Agent fayl o‘chirishi, paket o‘rnatishi mumkin. Tasdiqlashni o‘chirmang; bu muhim hujjatlar turgan kompyuterda ayniqsa xavfli.
- **Kod va fayllar modelga ketadi.** Nimani yuborsangiz, tanlangan provayder qayta ishlaydi. Mijoz bazasi, parollar, shartnomalarni papkaga qo‘ymang. Qoidalar: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).
- **Kalitlar.** API kalitini kodga yozdirmang, `.env` va oylik limit ishlating, kalit sizib chiqsa darhol almashtiring.
- **Tekshiruvsiz joylamang.** Ishlaydi degani xavfsiz degani emas: to‘lov, ariza va shaxsiy ma’lumot bilan ishlovchi kodni dasturchi ko‘rib chiqsin. Bu haqda [AI dasturchilarni almashtiradimi](/blog/ai-dasturchilarni-almashtiradimi/) maqolasida yozganmiz.

## Dasturchi yoki frilanserga nima berish kerak

Cline’ni o‘zingiz sinasangiz ham, ishni dasturchiga topshirsangiz ham, uch narsa foyda beradi: loyiha ildizida `.clinerules` fayli (til, uslub, taqiqlangan ishlar), aniq «tayyor» mezoni va xarajat limiti. Frilanserdan agent ishlatganini sir tutishni talab qilmang: muhimi natija tekshiruvdan o‘tishi va kalit sizning hisobingizda emasligi. Agar frilanser sizning kalitingizni ishlatsa, limit qo‘ying va ishdan so‘ng almashtiring.

## Savol-javob

### Cline AI bepulmi?

Dastur bepul va ochiq kodli, lekin AI modeli uchun to‘laysiz (o‘z API kalitingiz bilan yoki provayder orqali). Mahalliy model (Ollama, LM Studio) ishlatsangiz, token narxi bo‘lmaydi, ammo kompyuter kuchli bo‘lishi kerak va sifat pastroq bo‘lishi mumkin.

### Cline Uzbekistan’dan ishlaydimi?

Rasmiy sahifalarda hududiy cheklov ko‘rsatilmagan, lekin tanlagan model provayderi (ro‘yxatdan o‘tish, to‘lov) sizning mamlakatingizda ishlashi shart. Buni provayderning rasmiy ro‘yxatidan tekshiring; kafolat bermaymiz.

### Cline o‘zbek tilida ishlaydimi?

Cline kod bilan ishlaydi, o‘zbekcha ko‘rsatmani model tushunishi kerak. Yirik modellar o‘zbekcha matnni tushunadi, lekin murakkab vazifa uchun ko‘rsatmani qisqa rus yoki ingliz tilida yozish aniqroq natija beradi. Saytdagi o‘zbekcha matnni baribir o‘zingiz o‘qib chiqing.

### Cline va Cursor farqi nima?

Cursor — o‘zining muharriri va obunasi bor tayyor mahsulot. Cline — muharrir ichiga yoki alohida o‘rnatiladigan ochiq agent, modelni va to‘lovni o‘zingiz tanlaysiz. Birinchisi qulayroq, ikkinchisi moslashuvchan va xarajat shaffofroq.

## Xulosa: kimga kerak

Cline yaxshi tanlov, agar siz yoki jamoangiz texnik bo‘lsa, token xarajatini ko‘rib turishni va modelni erkin almashtirishni xohlasangiz. Texnik bo‘lmagan egaga kichik tajribalar uchun mos, jiddiy joylash uchun emas. Kod yozishdan oldin biznes jarayoningizdagi raqamlarni tartibga keltirish ko‘proq foyda beradi: bunda Level Marketing’ning bepul auditi yordam beradi.

## Shu mavzuda yana

- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
- [Cursor AI nima: kod muharriri, narxi va xavflari](/blog/cursor-ai-biznes-uchun/)
- [OpenRouter nima: yuzlab AI modelga bitta API, narx va komissiya](/blog/openrouter-biznes-uchun/)
