---
title: Gemini CLI nima: o‘rnatish, bepul limit va Antigravity CLI
description: Gemini CLI nima, qanday o‘rnatiladi, 2026-yil iyundan bepul kirish Antigravity CLI’ga ko‘chgani, fayl va CSV ishlari uchun promptlar va xavfsizlik.
date: 2026-12-11
slug: gemini-cli-biznes-uchun
type: article
tags: Gemini CLI, Antigravity CLI, Google AI, terminal, AI agent
key: gemini-cli-biznes-uchun
rubric: biznes
---

Gemini CLI — Google’ning ochiq kodli terminal AI-agenti: kompyuteringizdagi papkada buyruq beradigan matn oynasi, u fayllarni o‘qiydi, o‘zgartiradi va buyruq ishga tushiradi. 2026-yil dekabr holatiga u asosan korxona (Google Cloud, Code Assist) uchun qoldi, bepul va Google AI Pro foydalanuvchilari esa Antigravity CLI’ga o‘tkazilgan.

## Gemini CLI nima (gemini cli nima, gemini cli github)

Gemini CLI — `gemini` buyrug‘i bilan ishlaydigan dastur. Siz odatiy tilda yozasiz (“bu papkadagi barcha fayllarni sanasi bo‘yicha nomlab chiq”), u esa rejani ko‘rsatadi va ruxsatingiz bilan bajaradi. Kodi GitHub’da ochiq: [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli).

Eng muhimi, siz o‘qigan eski maqolalar eskirgan bo‘lishi mumkin. Rasmiy README’ning boshida hozir quyidagilar yozilgan:

- Gemini CLI endi Gemini Code Assist Standard/Enterprise litsenziyalari va Google Cloud uchun mo‘ljallangan;
- bepul individual kirish va Google AI Pro/Ultra obunasi 2026-yil 18-iyunda Antigravity CLI (`agy`) ga ko‘chirilgan;
- yangi Gemini 4 seriyasi uchun u sozlanmagan.

Google buni 2026-yil 19-mayda [rasmiy e’lon qilgan](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/). Demak, oddiy tadbirkor uchun savol “Gemini CLI’ni o‘rnatamanmi?” emas, “Google’ning terminal agenti Antigravity CLI’ni sinab ko‘ramanmi?” bo‘lib qoldi.

## Gemini CLI va Antigravity CLI: farqi (gemini cli vs antigravity, gemini cli vs antigravity cli)

| Belgi | Gemini CLI (`gemini`) | Antigravity CLI (`agy`) |
|---|---|---|
| Kim uchun | Code Assist Standard/Enterprise, Google Cloud | bepul va Google AI Pro/Ultra akkauntlar, Google Cloud |
| Bepul kirish | 2026-yil 18-iyundan to‘xtatilgan | Google yozishicha, shu yerga ko‘chirilgan |
| Yangi modellar | Gemini 4+ uchun sozlanmagan | Gemini 4 uchun mo‘ljallangan |
| Yaratilgan til | Node.js (npm) | Go, tezroq ishlashi aytilgan |
| Qaerdan | GitHub, npm | [antigravity.google](https://antigravity.google/product/antigravity-cli) |

Google yana alohida “Gemini API CLI” (`gemini-api`) ham chiqargan: bu agent emas, skriptlar uchun oddiy buyruqlar to‘plami. Tadbirkorga u kerak bo‘lmaydi.

Narx va limit haqida: Antigravity CLI’ning joriy bepul limiti yoki Pro tarifi narxini biz tasdiqlay olmadik va soxta raqam yozmaymiz. [Antigravity sahifasidagi](https://antigravity.google/) tarifga qarang. Shuningdek, O‘zbekistondan kirish yoki o‘zbek tilida ishlashi bo‘yicha Google alohida kafolat bermaydi: o‘zbekcha buyruq yozib ko‘ring, lekin muhim ishlarni inglizcha yoki ruscha yozish aniqroq natija berishi mumkin.

## Gemini CLI o‘rnatish: 3 qadam (gemini cli install, gemini cli download)

Agar korxona litsenziyangiz bo‘lsa yoki API kalitingiz bilan sinamoqchi bo‘lsangiz, README’dagi yo‘l shunday:

1. Node.js o‘rnating (nodejs.org), keyin terminalni oching.
2. Quyidagilardan birini bajaring:

```
npx @google/gemini-cli
npm install -g @google/gemini-cli
brew install gemini-cli
```

3. Papkaga kirib `gemini` deb yozing va akkauntga kiring.

Birinchisi o‘rnatmasdan bir martalik ishga tushiradi, ikkinchi va uchinchisi doimiy o‘rnatadi (brew faqat macOS va Linux uchun). Yuklab olishni faqat rasmiy GitHub, npm yoki Google sahifalaridan qiling; “gemini cli yuklab olish” deb qidirib chiqadigan boshqa saytlar soxta bo‘lishi mumkin. Antigravity CLI uchun yuklab olish sahifasi: antigravity.google/download.

## Dasturchi bo‘lmagan odam nima qila oladi

Terminal agent dasturchi uchun yaratilgan, lekin fayl ishlarida buxgalter, marketolog va menejerga ham foyda beradi. Haqiqiy vazifalar:

- **Fayllarni saralash**: yuzlab skrin-shot va hujjatni oy va turi bo‘yicha papkalarga bo‘lish.
- **Ommaviy nomlash**: `IMG_4821.jpg` o‘rniga `mahsulot-qizil-001.jpg`.
- **CSV hisobot**: Meta’dan eksport qilingan lidlar faylidan manba bo‘yicha jadval.

Tayyor promptlar (inglizcha, chunki agentlar uchun aniqroq):

```
Look only at the folder ./hisobot. Do not delete or overwrite anything.
List what you see, then propose a plan to rename photos to
product-color-number.jpg. Wait for my OK before running.
```

```
Read leads.csv (columns: date, source, phone, status).
Make a new file summary.csv: leads per source and share of status "sold".
Do not change leads.csv. Explain every step in plain language.
```

## Misol: 240 ta fayl va 1 200 qatorli CSV

Shartli misol (raqamlar haqiqiy mijozdan emas): sizda 240 ta nomsiz mahsulot surati va 1 200 qatorli lid fayli bor. Qo‘lda: suratlarni nomlash va papkalash taxminan 2 soat, lidlarni jadvalda guruhlash yana 1 soat. 3 soat, soatiga 40 000 so‘mdan 120 000 so‘m. Agent bilan: siz bir marta 10 daqiqada reja yozasiz, 10–15 daqiqa tekshirasiz, jami taxminan 30 daqiqa. Lekin natijani nazorat qilish vaqti baribir ketadi: 1 200 qatorning 20–30 tasini o‘zingiz tekshirib chiqing, chunki agent ustun nomini noto‘g‘ri tushunishi mumkin.

## Birinchi sessiya: xavfsiz tartib

Terminal agent bilan birinchi marta ishlayotgan bo‘lsangiz, quyidagi tartibni ushlang:

1. Bo‘sh papka oching va ichiga 10–20 ta nusxa fayl qo‘ying; asl fayllar boshqa joyda qolsin.
2. Birinchi prompt faqat “o‘qi va tavsif ber” bo‘lsin, o‘zgartirishsiz.
3. Agent reja ko‘rsatsa, uni oxirigacha o‘qing: qaysi fayl, qaysi buyruq, qayerga yoziladi.
4. Faqat bir turdagi ishni ruxsat bering (masalan, nomlash), o‘chirishni ruxsat bermang.
5. Ish tugagach, natijani 5–10 ta fayl bo‘yicha qo‘lda solishtiring.
6. Hammasi to‘g‘ri bo‘lsa, ishni haqiqiy papkaning nusxasida takrorlang.

Bu tartib sizni “bir buyruq bilan hamma narsani buzib qo‘ydim” holatidan saqlaydi. Agent xatolari odatda yomon niyatdan emas, noaniq vazifadan chiqadi: “tartibga sol” degan buyruq har kim uchun boshqa ma’no beradi, “faylni oy bo‘yicha papkalarga ko‘chir, nomini o‘zgartirma” esa bitta ma’no beradi. Shuning uchun har promptda uchta narsani yozing: qaysi papka, nima qilish mumkin, nima qilish mumkin emas.

## Level Marketing tajribasi: fayl avtomatizatsiyasi va lidlar

Level Marketing Toshkentda 3 yildan beri faoliyat yuritadi. Bizda 25 dan ortiq mutaxassis (target, SMM, video, analitika) ishlaydi; 200 dan ortiq loyihada Meta reklama kabinetlari orqali 700 000 $ dan ortiq byudjet boshqarilgan. Bular reklama ko‘rsatkichlari, sotuv natijasi emas.

Biz uchun “CSV bo‘yicha hisobot” kundalik ish. O‘zimizning taxminan 3 000 ta reklama videomizni matnga o‘girib, hook rate, hold rate va lid narxini solishtirganmiz: bunday tahlilni faqat tartibli, bir xil formatdagi fayllar bilan qilish mumkin. Xulosa AI agentga ham taalluqli: agentdan oldin faylning tuzilishi (ustunlar, sana formati, manba nomi) bir xil bo‘lishi kerak, aks holda tezlashgan xato tezroq ko‘payadi.

Ikkinchi qoida lidlar haqida. Reklamadan kelgan arizaga javob tezligi sotuvni hal qiladi, shuning uchun biz mijoz lidiga 30 daqiqa ichida javob beramiz. Agent hisobotni soniyalarda chiqarsa ham, “qaysi lidga qo‘ng‘iroq qilinmadi” degan savolni odam yoki CRM yopishi kerak. Bizning CRM’imizda AI yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi; ya’ni ish jarayonini terminal bilan emas, tayyor tizim bilan yopamiz.

| Vazifa | Qayerda hal qilamiz |
|---|---|
| Bir martalik fayl tozalash | terminal agent (nusxada) |
| Doimiy lid hisoboti | tayyor tizim yoki jadval |
| Lidga qo‘ng‘iroq nazorati | CRM va odam |

Reklama lidlaringiz bilan nima qilishni bilmasangiz yoki hisobotlaringiz tartibsiz bo‘lsa, [bepul audit](/ariza/) uchun ariza qoldiring. Hisobotni AI bilan jadvalda yig‘ish haqida: [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/).

## Xavfsizlik: agent kompyuterda nimani o‘zgartira oladi (gemini cli nima uchun xavfli)

Chat-bot faqat javob yozadi, terminal agent esa harakat qiladi: fayl yaratadi, o‘chiradi, buyruq ishga tushiradi. Shuning uchun qoidalar boshqacha.

| Xavf | Qoida |
|---|---|
| Fayl o‘chib ketishi | faqat papka nusxasida ishlang, asl nusxa alohida |
| Noto‘g‘ri buyruq | har harakatdan oldin tasdiq so‘rashni o‘chirmang; avtomatik rejimni asl fayllarda yoqmang |
| Ma’lumot oqishi | fayl mazmuni Google serveriga yuboriladi: parol, shartnoma, mijoz bazasini bermang |
| Soxta o‘rnatuvchi | faqat rasmiy GitHub/npm/Google sahifasi |
| Parol va kalitlar | `.env`, API kalit va bank fayllari bor papkada ishlamang |

Maxfiylik qoidalari uchun [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasini o‘qing. Sozlamalar versiyadan versiyaga o‘zgaradi, shuning uchun tasdiq rejimini rasmiy hujjatda tekshiring.

## Qaysi vosita kimga: Gemini CLI, Claude Code, Codex

| Vosita | Kimga mos |
|---|---|
| Antigravity CLI / Gemini CLI | Google ekotizimi, Cloud bor jamoa |
| [Claude Code](/blog/claude-code-biznes-uchun/) | dasturchisiz tadbirkor, sayt yoki avtomat qurish |
| [OpenAI Codex](/blog/openai-codex-biznes-uchun/) | ChatGPT obunachisi, kod vazifalari |
| [Google AI Studio](/blog/google-ai-studio/) | terminalsiz, brauzerda prototip |

Agar terminal sizga begona bo‘lsa, Google AI Studio yoki oddiy chat bilan boshlang. Umumiy xarajat va obuna haqida: [AI xarajatlari](/blog/ai-xarajatlari/).

## Savol-javob

### Gemini CLI nima uchun kerak?

U fayl va kod bilan ishlaydigan terminal agent: papkani o‘qiydi, reja tuzadi va buyruqlarni bajaradi. Tadbirkor uchun asosiy foyda: fayl saralash, nomlash va CSV’dan hisobot.

### Gemini CLI bepulmi?

2026-yil 18-iyundan Google bepul individual kirishni Antigravity CLI’ga ko‘chirgan. Gemini CLI hozir asosan pullik korxona litsenziyasi yoki to‘lov API kaliti bilan ishlaydi. Antigravity’ning joriy limitini rasmiy sahifadan tekshiring.

### Gemini CLI’ni qanday o‘rnatish mumkin?

Node.js bilan `npm install -g @google/gemini-cli` yoki macOS’da `brew install gemini-cli`. Faqat rasmiy GitHub va Google sahifalaridan foydalaning.

### Dasturchi bo‘lmasam ham ishlata olamanmi?

Ha, fayl va hisobot vazifalari uchun, lekin faqat nusxa papkada va har harakatdan oldin tasdiqni o‘qib. Bank, mijoz bazasi va parollar bor papkaga bermang.

## Xulosa

Gemini CLI bugun asosan korxona vositasi, oddiy foydalanuvchi uchun Google yo‘li Antigravity CLI orqali o‘tadi. Terminal agent fayl va CSV ishlarini tezlashtiradi, lekin nusxa papka, tasdiq va tekshiruvsiz xavfli. Reklama va lid hisobotlaringiz tartibini Level Marketing bepul auditida ko‘rib chiqamiz.

## Shu mavzuda yana

- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
- [OpenAI Codex nima: tadbirkor uchun tarif, limit va xavflar](/blog/openai-codex-biznes-uchun/)
- [Google AI Studio: biznes uchun nima va qanday foydalanish](/blog/google-ai-studio/)
