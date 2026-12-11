---
title: Google Jules nima: AI agent, limitlar va 31-dekabrda yopilishi
description: Google Jules nima edi, tariflar va kunlik limitlar, nega Google uni 2026-yil 31-dekabrda yopadi va nima bilan almashtirish kerak. PR tekshirish ro‘yxati.
date: 2026-12-11
slug: google-jules-biznes-uchun
type: article
tags: Google Jules, AI agent, GitHub, kod tekshirish, Antigravity
key: google-jules-biznes-uchun
rubric: biznes
---

Google Jules — bu GitHub’dagi loyihangiz bilan ishlaydigan asinxron AI dasturchi agent: siz vazifa yozasiz, u kodni bulutdagi virtual mashinada o‘zgartiradi va tayyor pull request (PR) qoldiradi. Muhim yangilik: Google 2026-yil 31-dekabrda Jules’ni to‘xtatishini e’lon qildi, 11-noyabrdan beri u faqat o‘qish rejimida. Shuning uchun bu maqola ikki narsa haqida: Jules nima qilgan va shu ishni endi nima bilan bajarish kerak.

## Google Jules nima (google jules ai)

Rasmiy [jules.google](https://jules.google/) saytida Jules «autonomous coding agent» deb ta’riflangan. U shunday ishlagan: GitHub’dagi repozitoriy va branch tanlanadi, vazifa oddiy tilda yoziladi, Jules loyihani bulutdagi virtual mashinaga ko‘chiradi, reja tuzadi, siz rejani tasdiqlaysiz, so‘ng o‘zgarishlar (diff) ko‘rsatiladi va PR ochiladi. Vazifani GitHub’da issue’ga «jules» belgisini qo‘yib ham berish mumkin edi.

Boshqa AI muharrirlardan (masalan, [Cursor AI](/blog/cursor-ai-biznes-uchun/)) farqi: siz uni qarab turmaysiz. Vazifa berib, boshqa ish bilan shug‘ullanasiz; tayyor bo‘lganda bildirishnoma keladi. Shuning uchun uni «asinxron» deyishadi.

## Jules to‘xtatilmoqda: nima bo‘ldi va nima qilish kerak

Jules’ning rasmiy [changelog sahifasida](https://jules.google/docs/changelog/) 2026-yil 29-oktabrdagi «Jules Turndown» xabari turibdi. Undan:

- Jules 2026-yil 31-dekabrda to‘xtatiladi (wind down);
- sessiyalarni tugatish uchun 2026-yil 11-noyabrgacha vaqt berilgan, undan keyin yil oxirigacha faqat o‘qish rejimi;
- sabab: Google agentli dasturlash yo‘nalishlarini birlashtiryapti, Jules’dan olingan tajriba Antigravity kabi mahsulotlarga ketmoqda;
- kodingiz, branch va PR’laringiz GitHub’da qoladi, lekin Jules ichidagi sozlamalar, muhit o‘zgaruvchilari, rejalashtirilgan vazifalar, xotira va sessiyalar tarixini eksport qilib olish mumkin: `npm install -g @google/jules`, so‘ng `jules login`.

Bugun, 2026-yil 11-dekabrda, xabarga ko‘ra yangi vazifa berib bo‘lmaydi. Agar Jules’da kerakli sozlamalar yoki tarix bo‘lsa, 31-dekabrgacha eksport qiling. «Google Jules download» deb qidirsangiz, bu faqat eksport uchun CLI (Jules Tools) bo‘ladi; Jules’ni yangidan o‘rnatib bo‘lmaydi.

Nima bilan almashtirish kerak: Google o‘zi yo‘nalishni [Google Antigravity](/blog/google-antigravity-biznes-uchun/) ga yo‘naltiryapti. Boshqa variantlar: [OpenAI Codex](/blog/openai-codex-biznes-uchun/), [GitHub Copilot](/blog/github-copilot-biznes-uchun/) va [Devin](/blog/devin-ai-biznes-uchun/). Terminaldagi Google agenti haqida: [Gemini CLI](/blog/gemini-cli-biznes-uchun/).

## Jules limitlari va tariflari (google jules models, google jules argon)

Yopilishgacha ishlagan tariflar sahifasida quyidagilar bo‘lgan ([jules.google/docs/usage-limits](https://jules.google/docs/usage-limits/)):

| Tarif | Kunlik vazifa | Bir vaqtdagi vazifa | Model |
|---|---|---|---|
| Jules (bepul) | 15 | 3 | Gemini 2.5 Pro |
| Jules in Pro | 100 | 15 | yangi modellarga yuqori kirish (Gemini 3 Pro dan) |
| Jules in Ultra | 300 | 60 | yangi modellarga ustuvor kirish |

Pullik tariflar Google AI Pro va Ultra obunasi orqali berilgan va faqat @gmail.com shaxsiy akkauntlar uchun. Kunlik limit «24 soatlik sirpanuvchi oyna» bo‘yicha hisoblangan.

«Google Jules Argon» so‘rovi haqida: Gemini 4 Argon modeli Antigravity’ning korporativ model ro‘yxatida bor, Jules sahifalarida esa biz uni topmadik. Ya’ni Argon Jules bilan emas, Antigravity bilan bog‘liq.

## Google Jules api key va API: nima bo‘lgan

2025-yil oktabrda Jules’ning REST API’si va buyruq qatori vositasi chiqqan edi. API kalit bilan Jules’ni o‘z tizimingizdan (masalan, xato haqida xabar kelganda) chaqirish mumkin edi. Yopilish e’lon qilingani uchun yangi integratsiya qurish mantiqsiz: o‘rniga Antigravity SDK yoki tanlagan yangi agentning API’sini ko‘ring. Eski integratsiyangiz bo‘lsa, 31-dekabrdan keyin ishlamaydi deb hisoblang.

## Jules’ga o‘xshash agentga topshirish mumkin bo‘lgan 3 ish

Quyidagi uchta ish har qanday asinxron agent (Jules, uning o‘rnini bosuvchilar) uchun mos: natijasi PR ko‘rinishida keladi va tekshirib bo‘ladi.

**1. Xatoni tuzatish.** Prompt: «Ariza formasida telefon raqam “+998 90 123 45 67” formatda kiritilsa, xato chiqyapti. Sababini toping, tuzating va shu holat uchun test qo‘shing. Boshqa fayllarga tegmang.»

**2. Test yozish.** Prompt: «utils.js ichidagi parseQueryString funksiyasi uchun test yozing: bo‘sh qator, takrorlangan kalit va maxsus belgilar holatlari bo‘lsin.» Bu — Jules rasmiy tavsiflagan namunaviy vazifalardan biri.

**3. Kutubxonani yangilash.** Prompt: «Loyihadagi paketlarni so‘nggi barqaror versiyaga yangilang, testlarni ishga tushiring va nima o‘zgargani haqida PR tavsifiga yozing.» Eng xavfli qismi shu: yangilangan paket sayt ishini buzishi mumkin, shuning uchun PR’ni quyidagi ro‘yxat bo‘yicha tekshiring.

## Jules qanday sozlanardi: muhit, AGENTS.md va cheklovlar (google jules app)

Jules’ni boshlash uchun jules.google’da Google akkaunt bilan kirib, GitHub’ni ulaganlar va kerakli repozitoriylarni tanlaganlar. Har vazifa yangi virtual mashinada bajarilgan: repo ko‘chirilgan, bog‘liq paketlar o‘rnatilgan, o‘zgarish qilingan. Loyiha to‘g‘ri yig‘ilishi uchun sozlash skripti (setup script) berish mumkin edi ([hujjat](https://jules.google/docs/)). «Google Jules app» deb qidirilgan mobil ilova rasmiy hujjatlarda ko‘rinmaydi: u brauzer orqali ishlagan.

Cheklovlar ham aniq bo‘lgan:

- uzoq davom etadigan buyruqlar (masalan, `npm run dev`) sozlash skriptida qo‘llab-quvvatlanmagan, faqat alohida o‘rnatish va test buyruqlari;
- eng yaxshi ishlaydigan tillar: JavaScript/TypeScript, Python, Go, Java, Rust;
- loyiha ildizidagi `AGENTS.md` fayli agentga qoidalarni bergan: kodni qanday ishga tushirish, qaysi uslubda yozish.

Bu uchinchi band hozir ham foydali: har bir agent uchun bir sahifali qoidalar fayli yozish — bu o‘sha brif. Unda loyihaning vazifasi, test buyrug‘i va «tegilmaydigan» fayllar ro‘yxati bo‘lsin. Bunday fayl bo‘lmasa, har qanday agent taxmin qiladi.

## Level Marketing tajribasi: xato arizani qanday «yeydi» va kim javob beradi

Biz Toshkentdagi marketing agentligimiz: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis, 50 dan ortiq loyiha va Meta reklama kabinetlarida $600 000 dan ortiq byudjetni boshqarganmiz.

Agent tuzatadigan xatolar orasida eng qimmat — ariza formasidagi xato. Reklama pul sarflayveradi, ariza esa yo‘qoladi. Sizga raqamli misol (shartli misol): kuniga 10 ta lid, lid narxi $1,5 bo‘lsa, reklama sarfi kuniga $15 ni tashkil qiladi. Forma 3 kun buzuq tursa, taxminan 30 lid kelmaydi, ya’ni $45 reklama puli behuda ketadi, boshqa yo‘qotilgan sotuvni hisobga olmagan holda. Reklamachi buni birinchi bo‘lib sezadi: lidlar soni keskin tushadi.

Amaliy qoidalar, siz uchun:

- Dasturchi yoki agent saytga tegib bo‘lgach, har safar test arizasini o‘zingiz yuboring va u CRM yoki Telegram’ga kelishini ko‘ring. Bizda mijozga 30 daqiqa ichida javob berish qoidasi bor, bu esa ariza yetib kelgandagina ishlaydi.
- Agentga «ishlayaptimi?» deb ishonmang, natijani o‘zingiz tekshiring. Bizning CRM’imizdagi AI yordamchi qo‘ng‘iroq qilinmagan lidlar haqida eslatadi: yo‘qolgan arizani aynan shunday nazorat qatlami ushlaydi.
- Reklama hisobotida lidlar soni kutilmaganda tushsa, birinchi tekshiriladigan narsa — forma.

Bu amaliyotchi maslahati, va u har qanday kod agenti uchun to‘g‘ri. Reklamangiz va saytingiz arizalarni to‘g‘ri yig‘ayotganini tekshirish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Agentning PR’ini qanday tekshirish kerak (chek-list)

Agent «tayyor» desa ham, siz yoki dasturchingiz quyidagilarni ko‘rib chiqing:

| Tekshiruv | Nima uchun |
|---|---|
| Faqat so‘ralgan fayllar o‘zgarganmi | Agent ba’zan ortiqcha narsaga tegadi |
| Testlar o‘tdimi va yangi test qo‘shilganmi | «Ishlaydi» degan so‘z dalil emas |
| Kalit, parol, token qo‘shilmaganmi | Jules hujjati ham maxfiy kalitni repoga yozmaslikni so‘raydi |
| Paket yangilanganda sayt ochilyaptimi | Yangilash sayt ishini buzishi mumkin |
| Sinov nusxada forma ishlayaptimi | Asosiy daromad yo‘li shu |

Jules’ning rasmiy FAQ’sida kod bulutdagi, internetga ulangan virtual mashinada bajarilishi va u ommaviy hisoblash muhiti kabi ehtiyotkorlik talab qilishi aytilgan. Maxfiy ma’lumotlar haqida: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## Kimga kerak edi va endi nima qilish kerak

Jules GitHub’da sayti yoki ilovasi bor va bitta dasturchisi bor kompaniya uchun mo‘ljallangan edi: takrorlanuvchi mayda ishlarni agentga, murakkab qarorlarni dasturchiga. Endi bu holatda: yangi vosita tanlang, repoga qo‘yiladigan `AGENTS.md` faylini yozing (Jules ham unga qaragan; boshqa agentlar ham shunday fayl yoki o‘zining qoidalar fayliga ega bo‘lishi mumkin: tekshiring) va kichik vazifadan boshlang. Dasturchi o‘rnini bosish haqida: [AI dasturchilarni almashtiradimi](/blog/ai-dasturchilarni-almashtiradimi/).

## Savol-javob

### Google Jules hozir ishlaydimi?

Rasmiy xabarga ko‘ra, 2026-yil 11-noyabrdan keyin u faqat o‘qish rejimida, 31-dekabrda to‘liq to‘xtatiladi. Yangi loyiha uchun uni tanlamang.

### Jules’dagi ma’lumotlarimni qanday saqlab qolaman?

Jules Tools’ni o‘rnating (`npm install -g @google/jules`), kiring (`jules login`) va rasmiy eksport ko‘rsatmasidan foydalaning. Kod, branch va PR’lar GitHub’da qoladi.

### Jules bepul edimi?

Ha, bepul tarif bor edi: kuniga 15 vazifa, bir vaqtda 3 ta, Gemini 2.5 Pro modeli. Pullik tariflar Google AI Pro va Ultra bilan kelgan.

### Jules o‘rniga nimani sinash kerak?

Google’ning o‘zi Antigravity’ni ko‘rsatmoqda. Boshqa variantlar: Codex, GitHub Copilot, Devin. Tanlashdan oldin narx va maxfiylik shartlarini o‘qing.

## Xulosa

Jules taxminan bir yarim yil davom etgan tajriba bo‘ldi, lekin g‘oyasi qoladi: kichik, aniq vazifani agentga topshirish va tayyor PR’ni tekshirish. Asosiy qoida o‘zgarmaydi: agent yozadi, odam tekshiradi, arizalar yetib kelishini esa siz o‘zingiz sinab ko‘rasiz. Saytingiz va reklamangiz arizalarni to‘g‘ri yig‘ayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Gemini CLI nima: o‘rnatish, bepul limit va Antigravity CLI](/blog/gemini-cli-biznes-uchun/)
- [OpenAI Codex nima: tadbirkor uchun tarif, limit va xavflar](/blog/openai-codex-biznes-uchun/)
- [GitHub Copilot nima: tariflar, narxi va foydasini hisoblash](/blog/github-copilot-biznes-uchun/)
