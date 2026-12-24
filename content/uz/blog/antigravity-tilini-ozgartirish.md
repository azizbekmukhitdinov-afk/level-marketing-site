---
title: Antigravity tilini o‘zgartirish: menyu va javob tili
description: Antigravity tilini o‘zgartirish: ilovada Settings → Appearance → Language, o‘zbek va rus tillari bor. IDE, telefon, CLI va agent javob tili bo‘yicha qadamlar.
date: 2026-12-24
slug: antigravity-tilini-ozgartirish
type: article
tags: Antigravity tili, Antigravity o‘zbekcha, Google, ИИ, sozlamalar
key: antigravity-tilini-ozgartirish
rubric: biznes
cohort: reach
---

Antigravity ilovasida tilni «Settings» → «Appearance» → «Language» ro‘yxatidan almashtirasiz. Rasmiy [antigravity.google hujjatida](https://antigravity.google/docs/settings/) 30 ta til sanalgan, ular orasida o‘zbek va rus tillari bor. Funksiya bosqichma-bosqich ochilyapti: ilovaning 2.43.0 yoki yangi versiyasi va shaxsiy akkaunt kerak.

Bu mustaqil qo‘llanma, Google sahifasi emas. Parol yoki kod so‘ramaymiz.

## Kompyuter ilovasida (Windows, Mac, Linux)

1. Ilovani eng yangi versiyaga yangilang.
2. «Settings» ni oching va «Appearance» bo‘limiga kiring.
3. «Language» ro‘yxatini oching (Display language for the application interface).
4. O‘zbek yoki rus tilini tanlang. «System default» tanlansa, ilova operatsion tizim tiliga moslashadi.

Operatsion tizim tili qo‘llanadigan bo‘lsa, ilova o‘zi almashib, yuqorida bir martalik xabar ko‘rsatadi. Qaytarish uchun «Revert», xabarni yopish uchun «Dismiss» bosiladi.

## IDE, telefon, veb va CLI

| Mahsulot | Til qayerdan olinadi |
|---|---|
| Antigravity App | Settings → Appearance → Language |
| Web (Remote Control) | Ilovadagi kabi, o‘sha ro‘yxat |
| Antigravity Mobile | telefonning til sozlamalari |
| Antigravity IDE | IDE’ning «display language» sozlamasi |
| Antigravity CLI | hozircha faqat ingliz tili |

**IDE’da:** Ctrl+Shift+P (Mac’da Cmd+Shift+P) bosing, «display» deb yozing va «Configure Display Language» ni tanlang. Bu [VS Code’ning standart buyrug‘i](https://code.visualstudio.com/docs/configure/locales). Ro‘yxatda rus tili paketi bo‘lmasa, «Extensions» bo‘limida «Russian Language Pack» deb qidiring va o‘rnatgach ilovani qayta ishga tushiring. O‘zbekcha IDE paketini Microsoft katalogida topmadik. Agent panelining bir qismi inglizcha qolishi mumkin.

**Telefonda:** tizim tilini o‘zgartiring (Android va iPhone sozlamalarida «Til»).

## Agent o‘zbekcha javob bersin

Muhim farq: «Language» faqat menyu va tugmalarni o‘zgartiradi. Agent esa siz yozgan tilda javob beradi. Har safar bir xil til kerak bo‘lsa, umumiy qoida qo‘shing:

1. Kompyuterda `~/.gemini/GEMINI.md` faylini oching yoki yarating.
2. Bitta qator yozing, masalan: «Always answer in Uzbek (Latin script). Keep code and file names in English.»
3. Yangi suhbat oching va sinab ko‘ring.

Qoidalar haqida [rasmiy sahifa](https://antigravity.google/docs/rules/). Loyiha ichidagi AGENTS.md faylida ham yozsa bo‘ladi. Kod nomlari va buyruqlar inglizcha qolgani ma’qul.

## Agent uchun tayyor til qoidasi

Jamoada o‘zbek tilida ishlasangiz, GEMINI.md ga quyidagi matnni ko‘chiring va kerak joyini o‘zgartiring:

- Answer in Uzbek (Latin script), in simple business language.
- Keep file names, commands and code comments in English.
- Write prices in so‘m and dates as dd.mm.yyyy.
- If a term has no clear Uzbek form, give the English term in brackets.

Keyin bitta kichik topshiriq bering, masalan: «Shu papkadagi matn fayllarini ro‘yxat qilib bering». Javob tili va sana formati qoidaga mos kelsa, sozlash tayyor. Mos kelmasa, qoida fayli to‘g‘ri papkada ekanini va yangi suhbat ochganingizni tekshiring.

## Telefonda tilni almashtirish

Android’da «Settings» → «System» → «Languages», iPhone’da «Settings» → «General» → «Language & Region». Tugma nomlari telefon modeliga qarab farq qilishi mumkin. Antigravity Mobile shu tizim tilini oladi, alohida til tanlovi yo‘q. Ilovalar uchun alohida tilni qo‘llaydigan telefonlarda faqat Antigravity’ning tilini o‘zgartirish mumkin bo‘lishi ham mumkin.

## Muammo, sabab va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| «Language» yo‘q | funksiya hali ochilmagan yoki versiya eski | yangilang, biroz kutib qayta tekshiring |
| Ish akkauntida yo‘q | funksiya shaxsiy akkauntlar uchun | shaxsiy akkauntni tekshiring |
| IDE ruscha bo‘lmadi | til paketi yoqilmagan | «Configure Display Language» ni takrorlang va qayta ishga tushiring |
| Javob inglizcha | agent tili so‘rovga bog‘liq | GEMINI.md qoidasi yoki so‘rovda tilni ayting |
| Terminal inglizcha | CLI hozircha faqat inglizcha | ilovadan foydalaning |

## Level Marketing tajribasi: tilni jamoaga qarab tanlang

Level Marketing — Toshkentdagi marketing agentligi; 3 yoshda va 25 dan ortiq mutaxassisi bor. Til sozlamasi mayda ko‘rinadi, lekin jamoada ikki xil til ishlatilsa, ko‘rsatmalar chalkashadi.

Amaliy qoida: topshiriqni jamoa tushunadigan tilda yozing, lekin mijozga chiqadigan matnni (sayt, reklama, xabar) har doim til egasi o‘qisin. Agent tayyorlagan o‘zbekcha matnda qo‘shimchalar va raqamlarni tekshiring. Shuningdek mijoz bazasi yoki parollar bor papkani agentga ochmang.

Marketing va sotuvda sun’iy intellekt qayerda foyda berishini birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/). Sozlashdan keyin keyingi qadam: [Google Antigravity nima: narxi va tayyor topshiriq](/blog/google-antigravity-biznes-uchun/).

## Kirmagan yoki ishlamayotgan bo‘lsa

Ilovaga kira olmasangiz, [Antigravity kirish: Google akkaunti va xatolarni hal qilish](/blog/antigravity-kirish/) sahifasiga qarang; xatolar uchun [Antigravity ishlamayapti: xatolar va yechimlar](/blog/antigravity-ishlamayapti/). O‘rnatish [Antigravity yuklab olish: kompyuter va telefon uchun](/blog/antigravity-yuklab-olish/) maqolasida.

## Soxta «rusifikator» va APK’dan ehtiyot bo‘ling

Internetdagi norasmiy til paketlari va «rusifikator»lar Google mahsuloti emas; ayrimlari dastur fayllarini o‘zgartiradi. Ularni o‘rnatmaslikni maslahat beramiz, chunki ilovada tilni rasmiy sozlamadan tanlash mumkin. Google parolini so‘raydigan sayt, bot yoki APK’ga kirmang.

## Savol-javob

### Antigravity rus tiliga qanday o‘tkaziladi?

Settings → Appearance → Language ichida rus tilini (Russian) tanlang. IDE uchun «Configure Display Language».

### Antigravity tilini ingliz tiliga qanday qaytarish mumkin?

O‘sha ro‘yxatdan «English» ni tanlang.

### Antigravity o‘zbek tilida ishlaydimi?

Ilova interfeysi tillari ro‘yxatida o‘zbek tili bor. IDE va CLI uchun buni kutmang.

## Shu mavzuda yana

- [Antigravity kirish: Google akkaunti va xatolarni hal qilish](/blog/antigravity-kirish/)
- [Antigravity yuklab olish: kompyuter va telefon uchun](/blog/antigravity-yuklab-olish/)
- [Google Antigravity nima: narxi va tayyor topshiriq](/blog/google-antigravity-biznes-uchun/)
