---
title: Kiro yuklab olish: IDE, CLI va telefon uchun rasmiy yo‘l
description: Kiro yuklab olish: kiro.dev/downloads dan IDE, terminal uchun buyruqlar, tizim talablari, Android va iPhone shartlari, muammolar jadvali va soxta fayllar.
date: 2026-12-24
slug: kiro-yuklab-olish
type: article
tags: Kiro, yuklab olish, IDE, CLI, AI dasturlash
key: kiro-yuklab-olish
rubric: biznes
cohort: reach
---

Kiro yuklab olish uchun rasmiy [kiro.dev/downloads](https://kiro.dev/downloads/) sahifasini oching va tizimingizga mos tugmani bosing: kompyuter uchun IDE (Windows, macOS, Linux) yoki terminal uchun CLI. O‘rnatish bepul, keyin GitHub, Google yoki AWS Builder ID bilan kirasiz. APK yoki «crack» fayllarni boshqa saytlardan olmang.

Bu mustaqil qo‘llanma, Kiro yoki Amazon sahifasi emas. Ma’lumot 2026-yil dekabr holatiga.

## Qaysi birini yuklash kerak

| Variant | Kimga | Qayerdan |
|---|---|---|
| Kiro IDE | kod yozadigan yoki saytni o‘zi o‘zgartiradigan odam | downloads sahifasi |
| Kiro CLI | terminal va avtomatlashtirish | buyruq bilan |
| VS Code kengaytmasi | tayyor VS Code ishlatuvchi | Visual Studio Marketplace |
| Telefon ilovasi | kompyuterdagi ishni kuzatish | do‘kon |

Ko‘pchilikka IDE yetadi. «Kiro AI» nima qilishi va spec namunasi: [Kiro AI nima](/blog/kiro-ai-biznes-uchun/).

## Tizim talablari

[Rasmiy o‘rnatish hujjatiga](https://kiro.dev/docs/getting-started/installation/) ko‘ra:

| Tizim | IDE | CLI |
|---|---|---|
| Windows | 10 yoki 11 (x64, ARM64) | faqat Windows 11 |
| macOS | Intel va Apple Silicon | macOS |
| Linux | Ubuntu 24+, Debian 13+, Fedora 40+, Arch, Mint 22+ | glibc 2.34+ yoki musl |

VS Code kengaytmasi uchun VS Code 1.145 yoki yangiroq kerak.

## Kompyuterga IDE o‘rnatish

1. kiro.dev/downloads sahifasida IDE bo‘limidan tizimingizni tanlang. Mac’da Apple Silicon yoki Intel variantini to‘g‘ri tanlang: «Apple menyusi → Ushbu Mac haqida» oynasida protsessor ko‘rsatilgan.
2. Faylni oching va o‘rnatish ko‘rsatmalarini bajaring.
3. Windows’da ko‘pchilikka **User Installer** mos: administrator huquqi shart emas. **System Installer** kompyuterdagi hamma foydalanuvchi uchun va admin huquqini so‘raydi.
4. Kiro’ni oching, kirish usulini tanlang. Qadamlari [Kiro kirish](/blog/kiro-kirish/) maqolasida.
5. Xohlasangiz, VS Code sozlamalarini ko‘chiring va papka oching.

IDE yangilanishlarni o‘zi yuklaydi. Qo‘lda tekshirish: Kiro menyusida «Check for Updates».

## CLI ni terminaldan o‘rnatish

Rasmiy buyruqlar:

| Tizim | Buyruq |
|---|---|
| macOS (Homebrew) | `brew install kiro-cli` |
| macOS va Linux | `curl -fsSL https://cli.kiro.dev/install \| bash` |
| Windows (PowerShell) | `irm 'https://cli.kiro.dev/install.ps1' \| iex` |

Windows’da PowerShell yoki Windows Terminal kerak, Command Prompt emas. O‘rnatgach `kiro-cli` ni ishga tushirib, brauzerda kiring. Buyruqni faqat rasmiy hujjatdan nusxa oling: begona saytdagi «o‘rnatish skripti» kompyuteringizda istalgan narsani bajarishi mumkin.

## Telefonga yuklab olish

Android ilovasi Google Play’da (Android 10+), lekin [mobil sahifaga](https://kiro.dev/mobile/) ko‘ra Pro va undan yuqori pullik tarif yoki tashkilot hisobi kerak. iPhone’da (iOS 26+) App Store’dagi **Kiro Enterprise** faqat tashkilot hisobi uchun, shaxsiy kirish esa hozircha TestFlight orqali erta kirishda. Ya’ni bepul foydalanuvchi uchun asosiy yo‘l kompyuter. Bepul tarif nimalar berishi: [Kiro bepul](/blog/kiro-bepul/).

## Level Marketing tajribasi: avval bitta vazifa

Level Marketing — Toshkentdagi marketing agentligi, jamoada 25 dan ortiq mutaxassis, 200 dan ortiq loyihada ishlaganmiz. Dasturchi vositasini yuklayotgan tadbirkorga beradigan maslahatimiz: o‘rnatishdan oldin nima qurishingizni bir gap bilan yozing, masalan «ariza formasi va Telegram’ga xabar». Aks holda dastur o‘rnatiladi-yu, natija bo‘lmaydi.

Keyin ikkinchi savol: arizani kim qabul qiladi? Bizda lidga javob 30 daqiqada beriladi, shu sababli forma tayyor bo‘lishi bilan xabar kimga kelishini sinang. Kompaniya kodi shaxsiy kompyuterda yagona nusxada qolmasin: repozitoriy firmaniki bo‘lsin. Sayt va reklama voronkasini birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

Dasturchi yollasangiz, ish boshlanishidan oldin ikki narsani kelishib oling: kod qaysi hisobda turadi va obunani kim to‘laydi. Sinov uchun bitta kichik sahifa bering va natijani telefonda o‘zingiz tekshiring: forma yuboriladimi, xabar menejerga yetib boradimi. Shu tekshiruv o‘tmaguncha reklama boshlamang.

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Fayl ochilmaydi | boshqa arxitektura yuklangan | Apple Silicon yoki Intel, x64 yoki ARM64 ni tekshiring |
| Linux’da ishlamaydi | tarqatma eski | talab jadvalini solishtiring |
| CLI topilmaydi | terminal yangilanmagan | yangi oyna oching |
| Windows CLI o‘rnatilmaydi | Windows 10 | IDE’dan foydalaning |
| Kirish oynasi ochilmaydi | brauzer bloklangan | [troubleshooting](https://kiro.dev/docs/ide/troubleshooting/) bo‘yicha log ko‘ring |
| Ma’mur parol so‘rayapti | tizimga o‘rnatuvchi tanlangan | User Installer yuklang |

## Kompaniya kompyuteriga o‘rnatishdan oldin

Ofis kompyuterida administrator ruxsati yoki korporativ proxy bo‘lishi mumkin. Rasmiy hujjat CLI va IDE uchun `HTTPS_PROXY` kabi o‘zgaruvchilarni qo‘llab-quvvatlashini aytadi; qiymatini faqat o‘z IT xodimingizdan oling. Loyiha papkasida parol yoki kalit turgan fayllarni ochmang.

## O‘rnatgandan keyin 5 daqiqalik tekshiruv

1. Versiyani tekshiring: CLI uchun terminalda `kiro-cli --version`.
2. Qaysi hisob bilan kirganingizni ko‘ring.
3. Bo‘sh sinov papkasi ochib, «Salom dunyo» sahifasini so‘rang.
4. Agent buyruq bajarishdan oldin ruxsat so‘rayotganiga ishonch hosil qiling.
5. Kredit hisobini obuna panelida ko‘ring.

Shunda muammo loyihaning emas, o‘rnatishning o‘zida ekanini erta bilib olasiz.

## Eski versiya va o‘chirish

Oldingi versiyalar downloads sahifasidagi ro‘yxatda turadi. IDE’ni tizimning odatiy usuli bilan o‘chirasiz: Mac’da Trash’ga, Windows’da «Ilovalar» bo‘limidan.

## Soxta yuklab olish sahifalari

- Manzil faqat **kiro.dev** (buyruqlar cli.kiro.dev).
- «Kiro Pro bepul», «cheksiz kredit», APK yoki arzon akkaunt takliflari rasmiy emas.
- Login va kartani Telegram botga bermang.

## Savol-javob

### Kiro yuklab olish bepulmi?

Ha, o‘rnatish bepul; Free tarifi oyiga kredit bilan cheklangan. Pullik tariflar ham bor.

### Kiro AI yuklab olish telefonda bo‘ladimi?

Android ilovasi pullik tarif yoki tashkilot hisobiga. Kompyutersiz bepul foydalanish mo‘ljallanmagan.

### Kiro IDE Windows 7 ga o‘rnatiladimi?

Yo‘q, rasmiy talab Windows 10 yoki 11.

### «Kiro VPN» nima?

Bu nom bilan boshqa dasturlar uchrashi mumkin. Kiro IDE VPN emas, kod yozish vositasi.

## Shu mavzuda yana

- [Kiro kirish: IDE, CLI va vebda akkauntga qanday kiriladi](/blog/kiro-kirish/)
- [Kiro bepul: 50 kredit nimaga yetadi va qayerda tugaydi](/blog/kiro-bepul/)
- [Kiro AI nima: narxi, bepul tarif va tayyor spec namunasi](/blog/kiro-ai-biznes-uchun/)
