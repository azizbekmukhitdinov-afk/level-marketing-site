---
title: Claude Code yuklab olish: Windows, Mac va telefon
description: Claude Code yuklab olish: rasmiy o‘rnatish buyruqlari Windows, Mac va Linux uchun, desktop ilova, telefondan foydalanish, tarif talabi va xatolar yechimi.
date: 2026-12-23
slug: claude-code-yuklab-olish
type: article
tags: Claude Code, Anthropic, o‘rnatish, AI agent
key: claude-code-yuklab-olish
rubric: biznes
cohort: reach
---

Claude Code yuklab olish uchun rasmiy [o‘rnatish qo‘llanmasidagi](https://code.claude.com/docs/en/setup) buyruqni terminalga kiriting yoki terminalsiz Claude desktop ilovasini o‘rnatib, «Code» bo‘limini oching. Foydalanish uchun Claude pullik obunasi (Pro, Max, Team yoki Enterprise) yoki Claude Console akkaunti kerak. Bepul tarif yetarli emas.

Bu Anthropic sahifasi emas, mustaqil qo‘llanma: login va to‘lov ma’lumotini so‘ramaymiz.

## Talablar

| Nima | Kerak |
|---|---|
| Windows | 10 (1809) yoki yangiroq |
| macOS | 13.0 yoki yangiroq |
| Linux | Ubuntu 20.04+, Debian 10+ va boshqalar |
| Xotira | 4 GB va undan ko‘p |
| Hudud | Anthropic [qo‘llaydigan mamlakatlar](https://www.anthropic.com/supported-countries); O‘zbekiston ro‘yxatda bor |

## Terminal orqali o‘rnatish

**macOS, Linux, WSL:**

`curl -fsSL https://claude.ai/install.sh | bash`

**Windows PowerShell:**

`irm https://claude.ai/install.ps1 | iex`

Keyin:

1. Yangi terminal oynasini oching.
2. `claude --version` yozing — versiya raqami chiqishi kerak.
3. Loyiha papkasiga o‘tib, `claude` buyrug‘ini ishga tushiring.
4. Brauzerda ochilgan oynada akkauntingizga kiring.

Homebrew yoki WinGet ishlatsangiz: `brew install --cask claude-code` yoki `winget install Anthropic.ClaudeCode`. Bu usullarda yangilanishni qo‘lda qilasiz.

## Terminalsiz: desktop ilova

1. [Rasmiy desktop yo‘riqnomasidan](https://code.claude.com/docs/en/desktop-quickstart) Windows yoki macOS faylini yuklang (Linux uchun beta).
2. O‘rnatib, Anthropic akkauntingiz bilan kiring.
3. Yuqoridagi yoki yon paneldagi **Code** bo‘limini oching va papka tanlang.

Desktop ilova ichida Claude Code bor, alohida Node.js yoki terminal dasturi kerak emas.

## Level Marketing tajribasi: kod yozishdan oldin jarayonni yozing

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis. O‘z CRM’imizda qo‘ng‘iroq sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlarni eslatadigan AI yordamchi ishlaydi. Undan olingan dars vositaga bog‘liq emas: avtomatlashtirishdan oldin qoidaning o‘zi aniq bo‘lishi kerak.

Ishimiz 6 bosqichdan iborat: brif va A nuqta, strategiya, kontent, ishga tushirish, optimizatsiya, hisobot. Siz ham birinchi topshiriqni shunday bering: hozir nima bor, natija qanday ko‘rinishi kerak, qaysi faylga tegmaslik lozim. Kichik ishdan boshlang — masalan, arizalar jadvalidan haftalik hisobot. Haqiqiy mijoz raqamlari o‘rniga namunaviy ma’lumot bering va natijani qo‘lda tekshiring. Qaysi jarayonni birinchi tartibga solishni [bepul auditda](/ariza/) aniqlaymiz.

## Telefonda Claude Code

Telefon uchun alohida «Claude Code APK» yo‘q. Rasmiy [Claude ilovasi](https://code.claude.com/docs/en/mobile) (iOS va Android) ichida **Code** bo‘limi bor: undan bulutdagi sessiyalarni boshlash yoki kompyuteringizdagi sessiyani boshqarish mumkin. Kod telefonning o‘zida ishlamaydi. Bulut sessiyalari uchun mos tarif kerak, repozitoriy bilan ishlashda GitHub ulanadi.

## Xatolar va yechimlar

| Muammo | Sababi | Nima qilish |
|---|---|---|
| `claude` topilmadi | Papka PATH’da yo‘q | [Rasmiy tuzatish qo‘llanmasi](https://code.claude.com/docs/en/troubleshoot-install) bo‘yicha PATH qo‘shing |
| `irm` tanilmadi | CMD oynasida turibsiz | PowerShell oching |
| `&&` xato beradi | CMD buyrug‘i PowerShell’da yozilgan | O‘z qobig‘ingizga mos buyruqni oling |
| «App unavailable in region» | Mamlakat qo‘llanmaydi | Rasmiy ro‘yxatni tekshiring |
| Desktop’da yangilash taklifi | Tarif mos emas | Pullik obunani tekshiring |

## Soxta o‘rnatuvchidan himoya

- Buyruqni faqat **claude.ai** yoki **code.claude.com** manzilidan oling.
- Reklama havolasi, forum yoki videodagi begona buyruqni terminalga qo‘ymang: u parollaringizni o‘g‘irlashi mumkin.
- «Claude Code bepul crack» yoki sotiladigan akkauntlardan foydalanmang.

Nima qura olishini [Claude Code tadbirkor uchun](/blog/claude-code-biznes-uchun/) maqolasida ko‘ring, oddiy chat uchun esa [Claude’dan foydalanish](/blog/claude-dan-foydalanish/) yetarli.

## Birinchi ishga tushirish: xavfsiz sinov

Yangi papka oching va ichiga namunaviy «arizalar.csv» faylini qo‘ying. Keyin shunday topshiriq bering:

> Shu papkadagi arizalar.csv faylini o‘qi. Manba bo‘yicha arizalar sonini hisoblab, hisobot.md fayliga jadval qilib yoz. Boshqa fayllarni o‘zgartirma. Avval rejangni ko‘rsat.

Tekshiruv:

- reja topshiriqqa mosmi;
- qaysi buyruqlarni ishga tushirmoqchi — tushunmaganingizga ruxsat bermang;
- hisobotdagi jami son jadvaldagi qatorlar soniga teng chiqadimi.

Mijozlar bazasi, to‘lov kalitlari va parollar turgan papkada sinov o‘tkazmang. Natija yoqqach ham haqiqiy ma’lumotdan oldin nusxa oling.

Qaysi variant sizga mos: kod va fayllar bilan har kuni ishlaydiganlarga terminal yoki muharrir kengaytmasi, tadbirkorga desktop ilova, yo‘lda natijani kuzatishga mobil ilova qulay.

## Savol-javob

### Claude Code bepulmi?

Yo‘q. Rasmiy hujjat pullik obuna yoki Console akkauntini talab qiladi. 2026-yil dekabr holatiga Pro oylik to‘lovda 20 dollar ([narxlar](https://claude.com/pricing)).

### Claude Code’ni Android’ga yuklab olsa bo‘ladimi?

Claude ilovasini Google Play’dan o‘rnatib, Code bo‘limidan foydalaning. Alohida APK izlamang.

### O‘rnatishga dasturlashni bilish shartmi?

O‘rnatish uchun yo‘q, ayniqsa desktop ilovada. Natijani tekshirish uchun esa asosiy tushuncha foydali.

## Xulosa

Terminalni bilsangiz — rasmiy buyruq, bilmasangiz — desktop ilova, yo‘lda — Claude mobil ilovasi. Obunani oldindan tekshiring. Biznes jarayonini avtomatlashtirishdan oldin Level Marketing bilan bepul maslahatlashing.

## Shu mavzuda yana

- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
- [Claude’dan foydalanish: biznes uchun amaliy qo‘llanma](/blog/claude-dan-foydalanish/)
- [Claude uchun promptlar: rasmiy qo‘llanma va 30 ta prompt](/blog/claude-uchun-promptlar/)
