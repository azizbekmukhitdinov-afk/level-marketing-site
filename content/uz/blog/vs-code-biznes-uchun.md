---
title: VS Code nima: bepul muharrir, vscode.dev va Copilot narxi
description: VS Code nima, qayerdan yuklanadi, vscode.dev brauzerda qanday ishlaydi, GitHub Copilot tariflari va dasturchisiz sayt matnini tahrirlash qadamlari.
date: 2026-12-13
slug: vs-code-biznes-uchun
type: article
tags: vs code, kod muharriri, vscode.dev, github copilot, dasturchi yollash
key: vs-code-biznes-uchun
rubric: biznes
---

VS Code (Visual Studio Code) — Microsoft chiqargan bepul kod muharriri: unda sayt, Telegram bot va skript fayllarini ochib tahrirlash mumkin. Rasmiy sahifada u «Free, built on open source» deb yozilgan, Windows, macOS va Linux uchun mavjud. Brauzerda ishlaydigan varianti ham bor — vscode.dev. Tadbirkor uchun uning foydasi ikkita: dasturchi bilan bir tilda gaplashish va kichik tahrirni o‘zi bajarish.

## VS Code nima va u nima uchun ishlatiladi

VS Code — «dasturlash tili» emas, balki matn muharriri. Word hujjat uchun nima bo‘lsa, VS Code kod fayllari uchun shu: HTML, CSS, JavaScript, Python, JSON, matnli sozlamalar. U rangli ajratib ko‘rsatadi, xatolarni belgilaydi, fayllar bo‘ylab qidiradi va «hamma joyda almashtir» tugmasiga ega.

Egasi uchun uchta amaliy qiymat bor:

- sayt yoki bot kodini dasturchi sizga topshirganda uni ochib ko‘ra olasiz;
- landing sahifadagi narx, telefon yoki matnni dasturchini kutmasdan tuzatasiz;
- «ish tugadi» degan gapni tekshirasiz: fayllar, hujjat va sozlamalar joyidami.

Rasmiy sahifa hozir muharrir bilan birga AI agentlar va modellar tanlovini ham ta’kidlaydi: Anthropic, OpenAI, Google va Microsoft modellari yoki o‘z kalitingiz (BYOK). Bu haqida pastroqda.

## VS Code yuklab olish: Windows va Mac uchun

VS Code yuklab olish uchun rasmiy sayt — code.visualstudio.com, «Download» sahifasi. U sizning qurilmangizni o‘zi aniqlaydi: Windows uchun x64 «User Installer», macOS uchun Universal .dmg, Linux uchun .deb. Talablar sahifada yozilgan: Windows 10 yoki 11 (64 bitli), macOS 12.0 yoki undan yangi.

Qadamlar:

1. code.visualstudio.com manzilini qo‘lda yozing; reklama havolalarini bosmang.
2. Qurilmangizga mos tugmani bosing (Windows uchun «Download for Windows»).
3. O‘rnatuvchini ishga tushiring; «Add to PATH» belgisini qoldiring.
4. Birinchi ochilishda «Do you trust the authors of the files in this folder?» so‘rovi chiqadi. Faqat o‘zingiz bilgan papkaga «Yes» deng: bu Workspace Trust xavfsizlik funksiyasi.

Rasmiy sahifa «VS Code download for Windows 11» va «for Mac» so‘rovlariga bir xil javob beradi, alohida «Windows 11 uchun versiya» yo‘q: Windows 10 va 11 bir installer.

## VS Code online: vscode.dev brauzerda

VS Code online — vscode.dev manzilidagi brauzer versiyasi. Rasmiy hujjatga ko‘ra u GitHub va Azure Repos’dagi omborlarni ochib, kichik tahrirlarni kiritishga mo‘ljallangan, qidiruv, sintaksis ranglari va kengaytmalar qo‘llab-quvvatlanadi. GitHub’dagi omborni `vscode.dev/github/<tashkilot>/<ombor>` manzili bilan to‘g‘ridan-to‘g‘ri ochish mumkin.

Dasturchi sizga «kod GitHub’da» desa, vscode.dev orqali o‘rnatishsiz ko‘rib chiqasiz. Hech narsa o‘rnatish shart emas, hatto telefondan ham ochiladi. Cheklov: brauzer versiyasi to‘liq muharrirning hamma funksiyasini bermaydi (masalan, terminal va ba’zi kengaytmalar), shuning uchun jiddiy ish uchun kompyuter versiyasi qulayroq.

## Dasturchi yollayotgan egasi nimani bilishi kerak

Sayt yoki bot topshirilganda VS Code’ning o‘zi emas, kod qayerda saqlanishi muhim. Dasturchi bilan shartnomadan oldin quyidagi jadvalni so‘rab oling.

| Savol | Nima uchun muhim | Yaxshi javob |
|---|---|---|
| Kod qayerda saqlanadi? | Dasturchi ketsa, kod yo‘qolmasin | Sizning GitHub akkauntingiz yoki tashkilotingiz |
| Domen va hosting kimning nomida? | Egalik nizosi | Sizning akkauntingizda |
| Parol va kalitlar kodda yozilganmi? | Bot tokeni o‘g‘irlanishi | Alohida `.env` fayl, omborga qo‘shilmagan |
| README bormi? | Yangi dasturchi tez kiradi | Ishga tushirish qadamlari yozilgan |
| Kim va qanday yangilaydi? | Tuzatishlar vaqti | Nomli mas’ul va muddat |

Domen va hosting haqida batafsil: [domen va hosting nima](/blog/domen-va-hosting-nima/). Sayt narxini oldindan baholash uchun [sayt narxi](/blog/sayt-narxi/) maqolasi foydali, dasturchi yoki konstruktor tanlovi esa [sayt yasash](/blog/sayt-yasash/) maqolasida ko‘rib chiqilgan.

## VS Code’da AI: Copilot, Cursor va Claude Code

VS Code’ning o‘zi bepul va asosan muharrir. AI imkoniyatlari rasmiy sahifaga ko‘ra GitHub Copilot orqali qo‘shiladi. GitHub’ning rasmiy tarif sahifasida (2026-yil dekabr holatiga):

| Tarif | Narx | Nimani beradi |
|---|---|---|
| Free | $0 | oyiga 2 000 ta kod to‘ldirish, cheklangan chat va agent |
| Pro | $10 / foydalanuvchi / oy | cheklanmagan kod to‘ldirish, $15 oylik kredit |
| Pro+ | $39 / foydalanuvchi / oy | premium modellar, $70 kredit |
| Max | $100 / foydalanuvchi / oy | eng yuqori hajm, $200 kredit |

Narxlar o‘zgaradi, to‘lov va Copilot’ning O‘zbekistondan mavjudligini ro‘yxatdan o‘tishdan oldin github.com/features/copilot/plans sahifasida tekshiring. Batafsil hisob: [GitHub Copilot](/blog/github-copilot-biznes-uchun/). VS Code’ga o‘xshash yondashuvdagi alohida mahsulot haqida [Cursor AI](/blog/cursor-ai-biznes-uchun/) va terminal agenti haqida [Claude Code](/blog/claude-code-biznes-uchun/) maqolalarini ko‘ring.

## Level Marketing tajribasi: sayt tuzatishlari va reklama tezligi

Level Marketing — Toshkentdagi marketing agentligi, 3 yil bozorda; 30 dan ortiq brend bizga ishonadi va 600 000 dollardan ortiq reklama byudjetini boshqarganmiz. Sayt tuzatishi reklamaga bevosita ta’sir qiladi: reklama sahifaga olib keladi, sahifadagi ishlamaydigan forma esa pulni yo‘qotadi.

Shartli misol (hisob-kitob, o‘lchov emas): reklama kabinetlarimiz bo‘yicha ta’lim sohasida lid-forma lidi o‘rtacha 1,59 dollar turadi. Kuniga 30 dollar sarflasangiz, bu taxminan 19 ta lid. Agar sayt formasi bir kun ishlamay qolsa va reklama aynan saytga yo‘naltirilgan bo‘lsa, bir kunda shuncha murojaat yo‘qoladi. Shuning uchun:

- Sayt matni, narx va telefon raqamini tuzatish uchun VS Code kabi muharrirdan foydalanishni o‘rganing yoki dasturchi bilan «bir kunda tuzatish» shartini yozing.
- Tuzatishdan oldin faylning nusxasini saqlang; keyin formani o‘zingiz sinab ko‘ring: arizani yuboring va CRM yoki Telegram’ga kelganini tekshiring.
- Lidga javob 30 daqiqa ichida berilishi kerak, shuning uchun ariza kelishi uchun forma sinovi har tuzatishdan keyin kerak.
- Landing tuzilmasi uchun [landing sahifa](/blog/landing-sahifa/) maqolasi, tezlik uchun [sayt tezligi](/blog/sayt-tezligi/) maqolasi bor.

Agentlikda ish 6 bosqichdan o‘tadi: brif va A nuqta, strategiya, kontent, ishga tushirish, optimizatsiya, hisobot va B nuqta. Saytga tegishli har tuzatish «ishga tushirish» bosqichini kechiktirmasligi kerak. Reels’ni 48 soatda ishlab chiqaramiz, shuning uchun sahifa ham shu tezlikda yangilanishi kerak. Reklamangiz va saytingiz tuzilmasini ko‘rib chiqish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Dasturchisiz: 3 ta amaliy ish

### 1. Landing sahifadagi matnni o‘zgartirish

1. Dasturchidan sayt fayllari nusxasini oling va alohida papkaga qo‘ying.
2. VS Code’da «File — Open Folder» orqali papkani oching.
3. `Ctrl+Shift+F` bilan eski narxni qidiring («890 000»).
4. Yangi qiymatni yozing va `Ctrl+S` bilan saqlang.
5. Faylni hostingga yuklashdan oldin brauzerda ochib, ko‘rib chiqing.

### 2. Bot sozlamasini tushunish

Bot papkasida `config.json` yoki `.env` bo‘lishi mumkin. Tokenni hech kimga yubormang va chatga tashlamang; sozlamalardagi matnlar (salomlashish, narx, ish vaqti) ni almashtirish mumkin, tokenga tegmang.

### 3. Kodni AI yordamida o‘qish

Tokenni olib tashlab, fayl matnini AI’ga bering:

> Quyidagi sayt faylida telefon raqami, narx va ariza formasi qayerda ekanini ko‘rsat. Nimani o‘zgartirish xavfsiz, nimaga tegmaslik kerakligini oddiy tilda yoz. Faylda tokenlar yo‘q, parol so‘ralmasin.

Kalit, token va mijoz ma’lumotlarini AI chatiga hech qachon yuklamang.

## Ishni qabul qilish: 6 ta tekshiruv

Dasturchi «tayyor» degan kuni VS Code’ni ochib, quyidagilarni ko‘ring. Dasturlashni bilish shart emas, faqat tartib va savol.

1. Papkada `README` fayli bor va u ishga tushirish qadamlarini aytadimi.
2. Parol, token va kalitlar fayl matnida ochiq yozilmaganmi (qidiruvda «token», «password», «api_key» so‘zlarini sinab ko‘ring).
3. Kod sizning GitHub akkauntingizga ko‘chirilganmi va sizda tarix (commit) ko‘rinadimi.
4. Sayt formasi sinov arizasini yuboradimi: telefon raqami, Telegram yoki CRM’ga tushganini o‘zingiz tekshiring.
5. Telefon va kompyuterda sahifa to‘g‘ri ochiladimi, rasmlar hajmi me’yordami.
6. Hosting, domen va bot akkauntlari kimning nomiga yozilgani aniq hujjatlashtirilganmi.

Shu ro‘yxat dasturchini «ishonmaslik» uchun emas, ishni topshirish tartibi uchun. Yaxshi dasturchi bu savollardan xafa bo‘lmaydi, chunki ular keyingi o‘zgartirishlarni ham osonlashtiradi.

## Kengaytmalar: nimani o‘rnatish kerak

VS Code funksiyalari kengaytmalar bilan kengayadi, ular rasmiy Extension Marketplace’da turadi. Egasiga ko‘pi kerak emas. Oddiy qoida: o‘rnatishdan oldin nashr etuvchi nomini va yuklashlar sonini ko‘ring, noma’lum muallifning kengaytmasini o‘rnatmang, ish kompyuterida 3–5 tadan ortiq qo‘shmang. Har bir kengaytma fayllaringizni o‘qishi mumkin, shuning uchun uni telefon ilovasi kabi tekshiring.

## Egasi uchun 5 ta tez tugma

Muharrirning yuzlab buyrug‘i bor, lekin egasiga beshtasi yetadi (Mac’da Ctrl o‘rniga Cmd).

| Tugma | Nima qiladi |
|---|---|
| Ctrl+P | fayl nomi bo‘yicha tez ochish |
| Ctrl+F | ochiq fayldan qidirish |
| Ctrl+Shift+F | butun papkadan qidirish |
| Ctrl+S | saqlash |
| Ctrl+Z | oxirgi o‘zgarishni qaytarish |

Qaytarish tugmasi eng muhimi: xato qilsangiz, Ctrl+Z bilan orqaga qaytasiz, fayl esa nusxangizda xavfsiz turadi.

## Cheklovlar va maxfiylik

VS Code kengaytmalari uchinchi tomon kodidir. Faqat kerakli va ishonchli kengaytmalarni o‘rnating; noma’lum muallifnikini o‘rnatmang. Microsoft hujjatiga ko‘ra VS Code telemetriya yuboradi, uni `telemetry.telemetryLevel` sozlamasida «off» qilish mumkin. Kompaniya hujjatlari bilan ishlasangiz, bu sozlamani tekshiring.

Yana bir chegara: muharrir kod yozishni o‘rgatmaydi. Murakkab o‘zgarish, to‘lov yoki ma’lumotlar bazasi bilan bog‘liq ishlarni dasturchiga topshiring.

## Savol-javob

### VS Code bepulmi?

Ha, rasmiy sahifada «Free, built on open source» deb yozilgan. Pullik narsa — GitHub Copilot kabi AI xizmatlari, ular alohida tarif bilan.

### vs code download for windows 11 uchun alohida versiya bormi?

Yo‘q. Windows 10 va 11 (64 bitli) uchun bitta o‘rnatuvchi bor, uni code.visualstudio.com saytining Download sahifasidan oling.

### VS Code’ni brauzerda ishlatsa bo‘ladimi?

Ha, vscode.dev manzilida. U GitHub’dagi omborlarni ochib, kichik tahrir kiritish uchun mo‘ljallangan, ba’zi desktop imkoniyatlari yo‘q.

### Dasturchisiz sayt matnini o‘zgartirish xavflimi?

Agar nusxa olsangiz va tuzatishdan keyin formani sinab ko‘rsangiz, matn almashtirish xavfi past. Kod mantiqiga tegmang.

## Kimga kerak

VS Code egasi uchun muhim bo‘lsa-da, dasturchi bo‘lish shart emas: sayt matnini tuzatish, dasturchi topshirgan faylni ko‘rish va ish sifatini tekshirish uchun u yetarli. Kodni o‘zingiz yozmoqchi bo‘lsangiz, AI yordamchilar (Copilot, Cursor, Claude Code) va tarif narxlarini alohida hisoblang. Sayt va reklama bog‘lanishini baholash uchun Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [GitHub Copilot nima: tariflar, narxi va foydasini hisoblash](/blog/github-copilot-biznes-uchun/)
- [Cursor AI nima: kod muharriri, narxi va xavflari](/blog/cursor-ai-biznes-uchun/)
- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
