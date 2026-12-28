---
title: OpenCode nima va qanday ishlatiladi: ochiq AI-agent
description: OpenCode — ochiq kodli AI dasturlash agenti. O‘rnatish, model ulash, ruxsatlar, Go tarifi narxi va kichik biznes uchun amaliy misol shu yerda.
date: 2026-12-27
slug: opencode-nima-va-qanday-ishlatiladi
type: article
tags: OpenCode, AI agent, dasturlash, terminal
key: opencode-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz3
---

OpenCode — kod bilan ishlaydigan ochiq manbali AI-agent: siz vazifani oddiy tilda yozasiz, u loyiha fayllarini o‘qiydi, o‘zgartiradi va buyruqlarni ishga tushiradi. U terminal ilovasi, desktop dastur va veb-interfeys ko‘rinishida mavjud. Asosiy farqi — bitta kompaniyaning modeliga bog‘lanmaydi: provayderni o‘zingiz ulaysiz.

## OpenCode nima uchun kerak va kimga mos

OpenCode dasturchiga va kod bilan vaqti-vaqti bilan ishlaydigan odamga takroriy ishni topshirish imkonini beradi. [Rasmiy hujjatlarga](https://opencode.ai/docs/) ko‘ra u macOS, Linux va Windows tizimlarida, ARM64 hamda x64 protsessorlarda ishlaydi. Juda eski protsessorlar (masalan, Intel Core 2) qo‘llab-quvvatlanmaydi.

Odatda quyidagi holatlarda foydali:

- sayt yoki botdagi kichik xatoni topib tuzatish;
- notanish loyiha kodini tushuntirib berish;
- bir xil o‘zgarishni o‘nlab faylda takrorlash;
- testlar va oddiy skriptlar yozish.

Kodni umuman tushunmaydigan tadbirkor uchun agent mustaqil “dasturchi” bo‘la olmaydi: natijani tekshiradigan odam kerak. Bu yondashuv haqida [vibe coding maqolasida](/blog/vibe-coding-biznes/) batafsil yozganmiz.

## OpenCode qanday o‘rnatiladi

O‘rnatish bitta buyruq bilan bajariladi, qaysi buyruq kerakligi tizimingizga bog‘liq. Hujjatlarda keltirilgan variantlar (2026-yil dekabr holatiga):

| Usul | Buyruq | Eslatma |
|---|---|---|
| O‘rnatish skripti | `curl -fsSL https://opencode.ai/v2/install \| bash` | macOS va Linux |
| Homebrew | `brew install anomalyco/tap/opencode-v2` | macOS, Linux |
| npm | `npm install -g @opencode/cli` | Node.js o‘rnatilgan bo‘lishi kerak |
| Tayyor fayl | rasmiy sahifadan yuklab olinadi | Windows uchun qulay |

Hujjatlarda Windows paket menejerlari qo‘llab-quvvatlanmasligi aytilgan, shuning uchun Windowsda tayyor faylni faqat rasmiy saytdan oling. Desktop versiya ham alohida yuklanadi.

## OpenCode ishlatish bo‘yicha birinchi qadamlar

Birinchi ish — model provayderini ulash, keyin loyiha papkasida vazifa berish.

1. Terminalda loyiha papkasiga o‘ting va OpenCode’ni ishga tushiring.
2. `/connect` buyrug‘i bilan provayderni tanlang va hisobingizni ulang.
3. `/models` buyrug‘i bilan modelni tanlang.
4. Avval faqat savol bering: “Bu loyiha nima qiladi va asosiy fayllar qaysi?”
5. Shundan keyin kichik, aniq vazifa topshiring va o‘zgarishlarni Git orqali ko‘rib chiqing.

[Provayderlar sahifasida](https://opencode.ai/docs/providers) ko‘rsatilishicha, ChatGPT Plus yoki Pro obunasi bilan kirish, Claude Code o‘rnatilgan bo‘lsa Claude tarifidan foydalanish yoki API kalit ulash mumkin.

## OpenCode narxi: bepulmi

Dasturning o‘zi ochiq kodli, lekin model ishlatish pullik bo‘lishi mumkin. [OpenCode Go](https://opencode.ai/go) obunasi 2026-yil dekabr holatiga oyiga 10 dollar, Go Plus — 40 dollar; qo‘llaniladigan joyda soliq qo‘shiladi. Bundan tashqari, Console orqali balans to‘ldirib, har so‘rov uchun to‘lash va ayrim bepul modellardan foydalanish mumkin.

O‘zbekistonda chiqarilgan bank kartasi bilan to‘lov o‘tishi haqida rasmiy tasdiq topmadik — to‘lov sahifasida tekshiring. Bepul modellar ro‘yxati o‘zgarib turadi.

## Level Marketing tajribasi: AI-agentga topshirishdan oldin vazifani aniqlash

Level Marketing — Toshkentdagi marketing agentligi: 3 yillik tajriba va 25 dan ortiq mutaxassis. Jamoamizda reklama, SMM, video va analitika yo‘nalishlari bor, 200 dan ortiq loyiha bilan ishlaganmiz.

Ishimiz olti bosqichda quriladi: avval brif va boshlang‘ich nuqta, keyin reja, kontent, ishga tushirish, optimallashtirish va hisobot. AI-agent bilan ham shu tartibni qo‘llashni maslahat beramiz: avval “hozir nima bor va nima bo‘lishi kerak” degan savolga yozma javob bering, so‘ng agentga bitta bosqichni topshiring. O‘z CRM tizimimizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan AI-yordamchi ishlaydi, shuning uchun AI chiqargan natijani odam nazoratisiz qabul qilmaslik zarurligini yaxshi tushunamiz.

Sayt yoki lead shakli tayyor bo‘lsa-yu mijoz kam kelsa, muammo koddan emas, reklama yoki taklifdan bo‘lishi mumkin. Buni [bepul auditda](/ariza/) birga ko‘rib chiqamiz.

## Ruxsatlar va xavfsizlik: nimani cheklash kerak

Agent buyruq ishga tushira oladi, shuning uchun ruxsatlarni sozlash shart. [Ruxsatlar hujjatida](https://opencode.ai/docs/permissions) uchta qiymat bor: `allow` (so‘ramasdan bajaradi), `deny` (bloklaydi) va `ask` (sizdan so‘raydi).

Kichik loyiha uchun boshlang‘ich namuna:

```json
{
  "permissions": [
    { "action": "read", "resource": "*", "effect": "allow" },
    { "action": "read", "resource": "*.env", "effect": "deny" },
    { "action": "edit", "resource": "*", "effect": "ask" },
    { "action": "shell", "resource": "*", "effect": "ask" }
  ]
}
```

Qoidalar tartib bilan qo‘llanadi va oxirgi mos kelgani ustun bo‘ladi. Parol, token va mijozlar bazasi saqlanadigan fayllarni agent o‘qiy oladigan papkada qoldirmang. Bepul yoki arzon model so‘rovlaringizdan o‘qitish uchun foydalanishi mumkinmi — provayderning maxfiylik shartlarini o‘qing. Umumiy qoidalar [biznesda AI xavfsizligi](/blog/ai-xavfsizligi-biznesda/) maqolasida.

## Misol: Toshkentdagi kichik do‘kon boti

Quyidagi holat shartli misol. Do‘kon Telegram-botida buyurtma summasi yetkazib berish narxisiz chiqyapti. Agentga topshiriq shunday yoziladi:

```text
Loyihada buyurtma summasi hisoblanadigan joyni top. Hozir yetkazib berish narxi qo‘shilmayapti.
Toshkent ichida 25 000 so‘m, viloyatlarga 45 000 so‘m qo‘shilsin.
Avval rejani yozib ber, men tasdiqlagandan keyin fayllarni o‘zgartir.
O‘zgarishdan so‘ng tekshirish uchun 3 ta misol hisobini ko‘rsat.
```

Natijani tekshirish: 100 000 so‘mlik buyurtma Toshkent uchun 125 000, viloyat uchun 145 000 so‘m chiqishi kerak. Shu ikki sonni botda qo‘lda sinab ko‘ring.

Muqobillar — [Codex](/blog/codex-qanday-ishlatiladi/) va [Claude Code](/blog/claude-code-qanday-ishlatiladi/): ikkalasi ham o‘z ishlab chiqaruvchisining tariflari atrofida qurilgan.

## Natijani qabul qilishdan oldin tekshiruv ro‘yxati

Agent “tayyor” deganidan keyin ish tugamaydi. Quyidagi ro‘yxatni har bir vazifada qo‘llang:

| Savol | Qanday tekshiriladi |
|---|---|
| Qaysi fayllar o‘zgardi? | `git diff` natijasini o‘qing |
| So‘ralmagan o‘zgarish bormi? | keraksiz qatorlarni qaytaring |
| Kalit yoki parol kodga yozilmadimi? | `.env` va yangi qatorlarni ko‘ring |
| Asosiy funksiya ishlayaptimi? | sinov buyurtmasi yoki arizani o‘zingiz yuboring |
| Orqaga qaytish mumkinmi? | o‘zgarishdan oldin commit qiling |

Ish serverida emas, nusxada sinang. Agar agent bir xatoni uch martadan ko‘p tuzata olmasa, suhbatni yangidan boshlang: vazifani qisqaroq yozing, xato matnini to‘liq bering va qaysi faylga tegmaslik kerakligini ayting.

Jamoada bir necha kishi ishlasa, loyiha qoidalarini bitta faylga yozib qo‘yish foydali: qaysi tilda yozilgani, qanday tekshirilishi, qaysi papkalar taqiqlangani. Shunda har safar bir xil tushuntirishni takrorlamaysiz.

## Savol-javob

### OpenCode’ni dasturlashni bilmasdan ishlatsa bo‘ladimi?

Ishga tushirish mumkin, lekin natijaning to‘g‘riligini tekshirish qiyin bo‘ladi. Mijoz ma’lumoti yoki to‘lov bilan bog‘liq kodni dasturchi ko‘rib chiqishi kerak.

### OpenCode qaysi modellar bilan ishlaydi?

U ko‘plab provayderlarni qo‘llab-quvvatlaydi: OpenAI, Anthropic, Google va boshqalar, shuningdek mahalliy ishga tushiriladigan modellar. Ro‘yxatni `/models` buyrug‘ida ko‘rasiz.

### Telefonda ishlaydimi?

Asosiy vositalar kompyuter uchun. Veb-interfeysga `opencode pair` buyrug‘i bergan havola orqali ulanish mumkin, sozlash tartibi rasmiy hujjatda.

## Xulosa

OpenCode — modelni erkin tanlashni istaydiganlar uchun qulay ochiq agent. Git, ruxsatlar va kichik vazifalardan boshlang. Agar asl maqsad saytdan ko‘proq ariza olish bo‘lsa, [bepul auditga yoziling](/ariza/).

## Shu mavzuda yana

- [Codex yoki Claude Code farqi: qaysi birini tanlash kerak](/blog/codex-yoki-claude-code-farqi/)
- [Warp terminali nima va qanday ishlatiladi: AI bilan ish](/blog/warp-terminali-nima-va-qanday-ishlatiladi/)
- [Dasturchi uchun sun’iy intellekt: vositalar, test va muddatlar](/blog/dasturchi-uchun-suniy-intellekt/)
