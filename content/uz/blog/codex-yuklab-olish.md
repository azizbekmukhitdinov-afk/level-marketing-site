---
title: Codex yuklab olish: kompyuter va telefonga rasmiy havolalar
description: Codex yuklab olish: Windows, macOS, Linux va telefon uchun rasmiy manzillar, o‘rnatish qadamlari, terminal buyruqlari, muammolar jadvali va soxta fayl belgilari.
date: 2026-12-23
slug: codex-yuklab-olish
type: article
tags: codex yuklab olish, Codex, ChatGPT, OpenAI, dasturlash
key: codex-yuklab-olish
rubric: biznes
cohort: reach
---

Codex yuklab olish uchun rasmiy manzil — [chatgpt.com/download](https://chatgpt.com/download/). Kompyuterda Codex alohida dastur emas: u ChatGPT ilovasi ichida turadi, shuning uchun ChatGPT’ni o‘rnatib, akkauntga kirasiz va Codex’ni tanlaysiz. Telefonda ham rasmiy ChatGPT ilovasi kerak. Dastur yuklab olish bepul.

Bu mustaqil qo‘llanma, OpenAI sahifasi emas. Biz fayl tarqatmaymiz, login va kod so‘ramaymiz.

## Windows’ga Codex yuklab olish

1. [ChatGPT Windows ilovasi sahifasidagi](https://learn.chatgpt.com/docs/windows/windows-app) **Download the ChatGPT desktop app** havolasini bosing. U Microsoft domenidagi o‘rnatuvchini beradi.
2. Faylni ishga tushirib, o‘rnatishni yakunlang.
3. **ChatGPT**’ni oching va akkauntingiz bilan kiring.
4. Yon paneldan **Codex**’ni tanlang va loyiha papkasini oching.

Buyruq qatori orqali o‘rnatmoqchi bo‘lsangiz, rasmiy hujjat PowerShell uchun shuni beradi:

`winget install --id 9PLM9XGG6VKS -s msstore`

**Microsoft Store’siz** ilova uchun alohida rasmiy o‘rnatuvchi hujjatda ko‘rsatilmagan: yuqoridagi buyruq ham Store manbasidan oladi. Store ishlamaydigan kompyuterda pastdagi terminal versiyasidan foydalaning.

## macOS va Linux

**Mac’da:** chatgpt.com/download sahifasidan macOS faylini oling, ilovani Applications papkasiga o‘tkazing, oching va kiring. Avval eski Codex ilovasini ishlatgan bo‘lsangiz, sahifaga ko‘ra uni yangilab, ChatGPT ichidan Codex’ni ochasiz.

**Linux’da:** ilova hozircha sinov (preview) holatida. [Rasmiy Linux qo‘llanmasi](https://learn.chatgpt.com/docs/linux/linux-app) Ubuntu 24.04 va 26.04, Debian 13, Fedora 43 va 44 hamda Arch uchun x64 va ARM64 paketlarini sanaydi. Ubuntu va Debian uchun `.deb`, Fedora uchun `.rpm` olinadi.

## Terminal uchun Codex CLI

Dasturchilar uchun [rasmiy CLI sahifasida](https://learn.chatgpt.com/docs/codex/cli) quyidagi yo‘llar bor:

| Tizim | Buyruq |
|---|---|
| macOS va Linux | `curl -fsSL https://chatgpt.com/codex/install.sh \| sh` |
| Windows PowerShell | `powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 \| iex"` |
| npm bor kompyuter | `npm install -g @openai/codex` |
| Homebrew | `brew install --cask codex` |

O‘rnatgach, loyiha papkasida `codex` deb yozing. Skriptni internetdan ishga tushiradigan buyruqni faqat rasmiy sahifadan ko‘chiring: chat yoki guruhdan kelgan o‘xshash qator begona dastur o‘rnatishi mumkin.

## Codex telefonga: Android va iPhone

Alohida «Codex» ilovasini qidirmang. [ChatGPT ilovasini App Store’dan](https://apps.apple.com/app/chatgpt/id6448311069) yoki [Google Play’dan](https://play.google.com/store/apps/details?id=com.openai.chatgpt) o‘rnating; ishlab chiqaruvchi OpenAI ekanini tekshiring.

Telefon Codex’ni o‘zida ishlatmaydi, balki boshqaradi: vazifa bulutda yoki ulangan kompyuteringizda bajariladi ([mobil qo‘llanma](https://learn.chatgpt.com/docs/mobile)). Kompyuterga ulash tartibi:

1. Mac yoki Windows ilovasida **Settings** > **Connections** > **Control this Mac or PC** bo‘limini oching.
2. Chiqqan QR kodni telefon bilan skanerlang.
3. Bir xil ChatGPT akkauntiga kiring va ulanishni tasdiqlang.
4. Telefonda **Codex** bo‘limini oching (ayrim versiyalarda **Remote** deb turishi mumkin).

Kompyuter yoniq va internetda bo‘lishi kerak. Bo‘limlar bosqichma-bosqich ochilayotgani uchun ekraningiz farq qilishi mumkin.

## Muharrirga kengaytma

VS Code kabi muharrirda ishlasangiz, alohida ilova shart emas: Codex’ning [IDE kengaytmasi](https://learn.chatgpt.com/docs/codex/ide) bor. Uni muharrir ichidagi rasmiy do‘kondan, nashriyotchisi OpenAI ekanini tekshirib o‘rnating.

## Level Marketing tajribasi: o‘rnatishdan oldin bitta savol

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. O‘z CRM’imizda qo‘ng‘iroqlarni tekshiradigan AI yordamchi bor, shuning uchun AI vositasiga qaysi ma’lumot berilishi biz uchun amaliy savol.

Maslahatimiz: Codex’ni o‘rnatishdan oldin «u qaysi papkani ko‘radi?» deb so‘rang. Sinov uchun bo‘sh yoki nusxa papka oching. Mijozlar telefonlari, parollar va to‘lov ma’lumoti turgan fayllarni unga bermang. Ilova buyruqlarni bajara oladi, shuning uchun dastlab har amal uchun ruxsat so‘raydigan rejimda ishlang. Reklama va ariza oqimingizni tartibga solmoqchi bo‘lsangiz, [bepul audit uchun ariza](/ariza/) qoldiring.

Biznes egasi uchun amaliy tartib: bitta kompyuter, bitta sinov papkasi va bitta kichik vazifa, masalan to‘qima ma’lumotli jadvalni tartibga keltirish. Natijani odam tekshirgandan keyingina vositani boshqalarga o‘rnating.

## Codex yuklab olishda muammo

| Muammo | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Store’da o‘rnatilmayapti | Microsoft Store ishlamayapti yoki kompaniya cheklagan | administratorga yozing yoki CLI’ni o‘rnating |
| Ilovada Codex ko‘rinmaydi | eski versiya | ilovani yangilang, akkauntni tekshiring |
| `codex` buyrug‘i topilmadi | terminal yangi yo‘lni ko‘rmayapti | terminalni yopib, qayta oching |
| `npm` buyrug‘i ishlamaydi | Node.js o‘rnatilmagan | jadvaldagi boshqa usulni tanlang |
| Telefonda bo‘lim yo‘q | eski ilova yoki bosqichma-bosqich ochilish | ilovani yangilang |
| Limit tugadi | tarifdagi ulush ishlatilgan | **Settings** > **Usage**’da tiklanish vaqtini ko‘ring |

## Bepulmi va qaysi tarif kerak

Dasturning o‘zi bepul. Ishlatish hajmi ChatGPT tarifiga bog‘liq: [narxlar sahifasida](https://learn.chatgpt.com/docs/pricing) 2026-yil dekabr holatiga Free $0, Go $8, Plus $20 oyiga ko‘rsatilgan, bepul tarif imkoniyati eng cheklangan. Batafsil hisob va xavflar: [OpenAI Codex nima: tadbirkor uchun tarif, limit va xavflar](/blog/openai-codex-biznes-uchun/). O‘rnatgandan keyingi kirish, telefon tasdig‘i va xatolar alohida yozilgan: [Codex kirish](/blog/codex-kirish/).

## Soxta faylni qanday tanish mumkin

- Havola chatgpt.com, openai.com, learn.chatgpt.com, microsoft.com yoki rasmiy do‘konga olib borsin.
- «Codex Pro bepul», «crack», «APK mod» deb tarqatilgan fayllarni o‘rnatmang.
- Telegram’dan kelgan `.exe` yoki `.apk` faylni ochmang.
- Akkaunt sotadigan botlardan hech narsa olmang.

## Savol-javob

### Codex’ni bepul yuklab olsa bo‘ladimi?

Ha. ChatGPT ilovasi va CLI bepul o‘rnatiladi. Cheklov ishlatish limitida.

### Codex telefonga yuklab olinadimi?

Alohida ilova sifatida emas. ChatGPT ilovasi ichidagi Codex yoki Remote bo‘limidan foydalanasiz.

### Codex skachat qilish uchun APK kerakmi?

Yo‘q. Android’da Google Play’dagi rasmiy ChatGPT yetarli.

## Shu mavzuda yana

- [Codex kirish: ChatGPT akkaunti bilan qanday kiriladi](/blog/codex-kirish/)
- [OpenAI Codex nima: tadbirkor uchun tarif, limit va xavflar](/blog/openai-codex-biznes-uchun/)
- [Cursor yuklab olish: endi u Grok Build, rasmiy havola](/blog/cursor-yuklab-olish/)
