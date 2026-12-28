---
title: OpenAI Codex nima: tadbirkor uchun tarif, limit va xavflar
description: OpenAI Codex 2026-yil dekabr holatiga: qaysi ChatGPT tarifida bor, narxi, dasturchisiz tadbirkor nima qura oladi, Claude Code va Cursor bilan farqi hamda xavflar.
date: 2026-12-11
slug: openai-codex-biznes-uchun
type: article
tags: OpenAI Codex, Codex CLI, kod agenti, AI dasturlash, biznes
key: openai-codex-biznes-uchun
rubric: biznes
---

OpenAI Codex — OpenAI’ning kod yozadigan, tekshiradigan va tayyorlaydigan agenti. OpenAI yordam sahifasiga ko‘ra u ChatGPT’ning barcha tariflariga, jumladan Free va Go’ga ham kiradi, ammo bulutdagi (Cloud) rejim Free va Go’da yo‘q. Alohida “Codex obunasi” yo‘q: huquq ChatGPT tarifingiz orqali beriladi.

## OpenAI Codex nima va qayerda ishlaydi

Codex — kodni siz uchun yozadigan agent: vazifani oddiy tilda aytasiz, u fayllarni o‘qiydi, o‘zgartiradi va natijani ko‘rsatadi. [OpenAI yordam sahifasi](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) uni beshta joyda ishlashini yozadi:

| Joy | Nima |
|---|---|
| Desktop ilova | ChatGPT desktop ilovasidagi Codex rejimi |
| Codex CLI | terminal orqali (“openai codex cli”) |
| IDE kengaytmasi | kod muharriri ichida |
| Codex web | chatgpt.com/codex |
| Codex Cloud | OpenAI kompyuterlarida; kompyuteringiz uxlab yotganda ham ishlaydi |

Dasturchi bo‘lmagan egasi uchun eng oson kirish joyi — desktop ilova yoki veb. Terminal (CLI) esa buyruq satri bilan ishlashni talab qiladi. Ma’lum: Codex CLI ochiq manbali va Apache 2.0 litsenziyasi ostida; kodi [GitHub’da](https://github.com/openai/codex) joylashgan (“openai codex github” qidiruvi shu sahifaga olib boradi).

## OpenAI Codex narxi: qaysi tarifda bor

Codex uchun alohida narx yo‘q: u ChatGPT tarifiga kiradi. [Codex narxlar sahifasi](https://learn.chatgpt.com/docs/pricing) bo‘yicha 2026-yil dekabr holatiga:

| Tarif | Narx | Codex’da nima bor |
|---|---|---|
| Free | $0 | yengil, tezkor kod vazifalari (desktop ilovada, tarqatilishga qarab) |
| Go | $8/oy | yengil kod vazifalari |
| Plus | $20/oy | veb, CLI, IDE va iOS; bulut integratsiyalari; kredit qo‘shish mumkin |
| Pro | $100 dan | $100, $200 yoki $500 darajalar |
| Business | har foydalanuvchiga $20 (yillik, 2+ kishi) yoki $25 (oylik) | kredit qo‘shish mumkin |
| API kaliti | API narxi bo‘yicha | GitHub tekshiruvi yoki Slack kabi bulut imkoniyatlari yo‘q |

“OpenAI Codex obuna sotib olish” deb qidirganlar uchun qisqasi: alohida Codex obunasi sotilmaydi; Plus yoki yuqori tarif olinadi. Tarif tuzilishi haqida: [ChatGPT narxi: Free, Go, Plus, Pro va Business tariflari](/blog/chatgpt-tariflari-narxi/). O‘zbekistondan to‘lov masalasi ham o‘sha maqolada yoritilgan. Nom va ro‘yxat bir necha oyda o‘zgaradi, shuning uchun to‘lovdan oldin [chatgpt.com/pricing](https://chatgpt.com/pricing)ni tekshiring.

## Codex limitlari: 5 soatlik va haftalik oyna

Codex limiti ikki oyna bo‘yicha hisoblanadi: 5 soatlik va haftalik. Yordam sahifasi tariflar bo‘yicha aniq xabar sonini bermaydi: Settings > Usage yoki CLI’da `/status` buyrug‘i qoldiqni ko‘rsatadi. Sarf modelga, vazifa murakkabligiga va kontekstga bog‘liq; uzoq ishlaydigan vazifalar ko‘proq sarflaydi.

Narxlar sahifasi Plus va standart Business uchun 5 soat ichida mahalliy xabarlarning taxminiy oralig‘ini beradi (modelga qarab, masalan, yengil modelda yuzlab, kuchli modelda o‘nlab xabar). Limit tugasa, kredit sotib olib ishni davom ettirish mumkin: Plus va Pro foydalanuvchilari tarifni o‘zgartirmasdan kredit olishi mumkin, Business’da kredit rejalari bor. Oddiy tadbirkor uchun xulosa: kichik vazifa bilan boshlang, katta “butun saytni qayta yoz” so‘rovlari limitni tez yeydi.

## Dasturchisiz tadbirkor Codex bilan nima qura oladi

Real natija: kichik skriptlar, ichki asboblar va saytdagi oddiy tuzatishlar. Murakkab, mijoz to‘lovi yoki shaxsiy ma’lumot bilan ishlaydigan tizimni dasturchisiz ishga tushirmang. Uch aniq vazifa:

### 1. Excel eksportini tozalaydigan skript

> Papkada sales.csv bor. Python skript yoz: ustunlar nomini bir xil qil, telefon raqamlarini +998XXXXXXXXX formatiga keltir, takroriy qatorlarni olib tashla va clean.csv’ga yoz. Asl faylni o‘zgartirma. Nechta qator o‘chirilganini chiqar.

Natijani tekshiring: 20 qatorni qo‘lda solishtiring.

### 2. Kichik ichki kalkulyator

> Bitta HTML sahifa yoz: mahsulot narxi, chegirma foizi va yetkazib berish narxini kiritsam, jami summani so‘mda chiqarsin. Server kerak emas. Kodga izoh qo‘y.

Bu kabi sahifa mijoz bilan ishlashda yoki xodim uchun ishlaydi. Pul hisoblaydigan har bir formulani kalkulyatorda tekshiring.

### 3. Saytdagi oddiy tuzatish

> Mana saytning nusxasi. Bosh sahifadagi telefon raqamini [yangi raqam]ga almashtir va narxlar jadvalidagi “Boshlang‘ich” qatorini 500 000 so‘mga o‘zgartir. Boshqa hech narsaga tegma. Nima o‘zgarganini ro‘yxat qil.

Faqat nusxada ishlang. Sayt ishlab turgan serverga o‘zgarishni dasturchi ko‘rib chiqmaguncha qo‘ymang.

## Level Marketing tajribasi: kod agentidan oldin nimani hal qilish kerak

Level Marketing — Toshkentdagi marketing agentligi: 3 yoshda, 25+ mutaxassis (target, SMM, video, analitika), 30+ brend va 200 dan ortiq loyiha, Meta kabinetlarida 700 000 dollardan ortiq reklama byudjeti. Avtomatlashtirish bizga kerak, ammo har bir vositadan oldin “qaysi jarayonni tezlashtiramiz” degan savolni hal qilamiz.

Bizning olti bosqichli jarayonimizda (brif va A nuqta, strategiya, kontent, ishga tushirish, optimizatsiya, hisobot va B nuqta) kod agenti qaysi bosqichga yordam beradi, shuni aniq aytish mumkin: hisobotlarni tozalash, jadvallarni tayyorlash, sodda sahifalar. Strategiya va mijoz bilan muloqot esa odamda qoladi.

O‘z CRM’imizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi: bu mashina qiladigan, lekin odam nazorat qiladigan ishning namunasi. Kod agentiga ham shu qoida: natijani siz tekshirasiz, “ishladi” so‘ziga ishonmaysiz.

Raqamlar ham shuni aytadi. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi ta’limda taxminan $1,59, ko‘chmas mulk va qurilishda $2,02 (bu lid formasi reklamasi o‘rtachasi, sotuv emas). Lid kelayotgan, lekin jadvallar va hisobotlar chalkash bo‘lsa, hatto eng yaxshi kod agenti ham ularni foydali qilmaydi: avval jarayonni tuzating.

Taxminan 3 000 ta o‘z reklama videomizni transkripsiya qilib tahlil qilganmiz, bu ishning katta qismini mashina qildi, qoidalarni esa odam chiqardi. Agar jarayonlaringiz qaysi qismi avtomatlashtirishga loyiqligini bilmasangiz, [bepul audit](/ariza/)ga ariza qoldiring.

## OpenAI Codex vs Claude Code va Cursor

Uchalasi ham kod yozishga yordam beradi, lekin ular turli kompaniyalar mahsuloti va qo‘llanilish usuli har xil. Taqqoslash jadvali rasmiy tavsifga asoslangan; aniq tarif va limitlarni har bir rasmiy sahifadan tekshiring.

| Mezon | Codex | Claude Code | Cursor |
|---|---|---|---|
| Kim chiqargan | OpenAI | Anthropic | Cursor (alohida kompaniya) |
| Qanday kiriladi | ChatGPT tarifi orqali | o‘zining akkaunti orqali | kod muharriri ilovasi |
| Terminal | Codex CLI, ochiq manba | terminal vositasi | muharrir ichida |
| Tadbirkor uchun | ChatGPT tarifi bor bo‘lsa qulay | alohida maqolada batafsil | muharrir bilan ishlashni bilish kerak |

Batafsil: [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/) va [Cursor AI nima: kod muharriri, narxi va xavflari](/blog/cursor-ai-biznes-uchun/). Umumiy tanlov qoidasi: allaqachon to‘layotgan obunangizdan boshlang. ChatGPT Plus bor bo‘lsa, Codex’ni qo‘shimcha to‘lovsiz sinab ko‘ring, keyin boshqasini qiyoslang. Barcha AI vositalarni vazifa bo‘yicha solishtirish: [AI vositalari taqqoslash: biznes uchun qaysi biri qaysi vazifaga](/blog/ai-vositalari-taqqoslash/).

## Xavflar va xavfsizlik qoidalari

Kod agenti fayllarni o‘zgartiradi va buyruq ishlatadi, shuning uchun xato qimmatga tushishi mumkin. Qoidalar:

1. **Nusxada ishlang.** Asl fayl va sayt zaxirasini oling.
2. **Parol va kalitlarni bermang.** API kaliti, bank va CRM parollari promptga yozilmaydi.
3. **Har bir tasdiq so‘roviga qarang.** Agent buyruqni bajarishdan oldin ruxsat so‘rasa, nima qilishini o‘qing, ko‘r-ko‘rona “ha” demang.
4. **O‘zgarishlarni ko‘ring.** Agentdan nima o‘zgargani ro‘yxatini so‘rang va ishga tushirishdan oldin tekshiring.
5. **Mijoz ma’lumotini yuklamang.** Test uchun soxta ma’lumot ishlating; qoidalar: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).
6. **Ishlab turgan tizimga dasturchi tekshirmasdan qo‘ymang.**

Yordam sahifasi sozlamalar o‘zgarishini ham eslatadi: masalan, yangi CLI versiyalarida `untrusted` tasdiq siyosati endi qo‘llanmaydi. Demak eski qo‘llanmalarni ko‘chirmay, joriy hujjatni o‘qing.

## Hisob: skript qachon o‘zini oqlaydi

Shartli misol: buxgalter har hafta 3 ta Excel eksportini qo‘lda tozalaydi, har biriga 40 daqiqa ketadi. Haftasiga 2 soat, oyiga taxminan 8 soat.

| Variant | Bir martalik | Oyiga |
|---|---|---|
| Qo‘lda | 0 | 8 soat |
| Codex skripti | 2 soat (yozish va tekshirish) | taxminan 1 soat (natijani ko‘z bilan ko‘rish) |
| Tejash | | taxminan 7 soat |

Tejash taxminan 7 soat, ya’ni 12 oyda yuzlab soat. Lekin eksport formati o‘zgarsa, skript buziladi va yana tuzatish kerak. Shuning uchun skriptni ishlatayotgan kishi uning nima qilishini tushunishi kerak. Raqamlar shartli misol.

## Savol-javob

### OpenAI Codex bepulmi?

Yordam sahifasi Codex ChatGPT’ning barcha tariflarida, jumladan Free va Go’da bor deydi, lekin bulutli Codex Free va Go’da yo‘q. Limit cheklangan.

### OpenAI Codex yuklab olsa bo‘ladimi?

CLI’ni GitHub sahifasidagi buyruqlar (masalan, `npm install -g @openai/codex`) yoki desktop ilova orqali o‘rnatish mumkin; CLI’ga ChatGPT akkaunt bilan kiriladi. Faqat rasmiy manbadan yuklang.

### Dasturlashni bilmasam ham ishlatsam bo‘ladimi?

Kichik vazifalar uchun ha, lekin natijani tekshirish va zaxira olish sizning zimmangizda. Pul va mijoz ma’lumoti bilan ishlaydigan tizim uchun dasturchi kerak.

### Codex bilan Claude Code’dan qaysi birini tanlash kerak?

Qaysi obunangiz bor bo‘lsa, o‘shandan boshlang va bitta aniq vazifada ikkalasini solishtiring. Ikkalasini ham o‘z vazifangizda sinash eng ishonchli yo‘l.

## Xulosa

Codex ChatGPT tarifingiz bilan keladigan kod agenti: u skript, kichik asbob va oddiy tuzatishlar uchun foydali, lekin natijani tekshirish va xavfsizlik sizda qoladi. Boshlash uchun nusxada kichik vazifa bering va limit hisoblagichini kuzating. Qaysi jarayonni avtomatlashtirishga arziydi, bilmasangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
- [Cursor AI nima: kod muharriri, narxi va xavflari](/blog/cursor-ai-biznes-uchun/)
- [ChatGPT narxi: Free, Go, Plus, Pro va Business tariflari](/blog/chatgpt-tariflari-narxi/)
