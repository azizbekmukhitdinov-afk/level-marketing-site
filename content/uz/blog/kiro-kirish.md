---
title: Kiro kirish: IDE, CLI va vebda akkauntga qanday kiriladi
description: Kiro kirish: GitHub, Google, AWS Builder ID yoki tashkilot orqali kirish, IDE, terminal va telefonda qadamlar, brauzer ochilmasa va sessiya tugasa nima qilish.
date: 2026-12-24
slug: kiro-kirish
type: article
tags: Kiro, kirish, AWS Builder ID, GitHub, ro‘yxatdan o‘tish
key: kiro-kirish
rubric: biznes
cohort: reach
---

Kiro kirish uchun dasturni [kiro.dev/downloads](https://kiro.dev/downloads/) sahifasidan o‘rnating va ochilgan oynada **GitHub**, **Google**, **AWS Builder ID** yoki **Your organization** usulini tanlang. Brauzer ochiladi, tasdiqlaysiz va dasturga qaytasiz. AWS akkaunti shart emas.

Bu mustaqil qo‘llanma, Kiro yoki Amazon sahifasi emas: login va kodni hech kimga bermang. Ma’lumot 2026-yil dekabr holatiga, ekran yangilanishlar bilan o‘zgarishi mumkin.

## Alohida ro‘yxatdan o‘tish bormi

Kiro’ga email va parol bilan alohida akkaunt ochilmaydi. Siz mavjud hisob bilan kirasiz: GitHub, Google yoki bepul AWS Builder ID. Birinchi kirish ro‘yxatdan o‘tish o‘rnini bosadi ([rasmiy sahifa](https://kiro.dev/docs/getting-started/authentication/)). Qaysi usul bilan boshlagan bo‘lsangiz, keyin ham o‘shani tanlang, aks holda obuna va sozlamalar ko‘rinmasligi mumkin.

## IDE’da kirish (Windows, macOS, Linux)

1. Rasmiy saytdan o‘rnatuvchini yuklab oling va o‘rnating.
2. Kiro’ni oching: welcome oynasida kirish usulini tanlang.
3. Brauzerda hisobingizni tasdiqlang. GitHub’da ruxsat so‘raydigan ilova **kirodotdev** bo‘lib ko‘rinadi.
4. «Dasturga qayting» degan xabarni ko‘rgach, IDE’ga o‘ting.
5. Xohlasangiz, VS Code sozlamalarini ko‘chiring va papka oching.

## Terminal (CLI) orqali

`kiro-cli login` buyrug‘ini ishga tushiring va usulni tanlang. Server yoki SSH orqali ishlayotgan bo‘lsangiz, brauzer ochilmaydi: CLI havola va bir martalik kod beradi, ularni istalgan qurilmada ochib kiriting. Qaysi usul faolligini `kiro-cli whoami` ko‘rsatadi.

## Veb va telefon

Veb-versiya [app.kiro.dev](https://app.kiro.dev/) manzilida, lekin u Pro va undan yuqori tariflar uchun ([savol-javob](https://kiro.dev/faq/)). Android ilovasi Google Play’da (Android 10+). iPhone’da Google, GitHub yoki Builder ID bilan kirish hozircha TestFlight orqali erta kirishda, App Store’dagi «Kiro Enterprise» esa faqat tashkilot hisoblari uchun. iOS 26 talab qilinadi.

## Kompaniya hisobi

Admin Kiro’ni boshqarsa, **Your organization** ni tanlang. AWS IAM Identity Center uchun **Start URL** va **AWS Region** kerak, tashqi provayder (Okta, Microsoft Entra ID) uchun ish emaili yoki Kiro Start URL. Bularni administratordan so‘rang, taxmin qilib kiritmang.

## Level Marketing tajribasi: kirish kimga tegishli

Level Marketing — Toshkentdagi marketing agentligi, jamoada 25 dan ortiq mutaxassis bor, 200 dan ortiq loyihada qatnashganmiz. Sayt yoki kichik vositani dasturchiga buyurtma qilayotgan tadbirkorga bir amaliy maslahat beramiz: kirish masalasini ish boshlanishidan oldin kelishing.

Kimning GitHub yoki Google akkaunti bilan ishlanadi, kod qaysi repozitoriyda turadi, obunani kim to‘laydi. Hammasi dasturchining shaxsiy hisobida bo‘lsa, hamkorlik tugaganda loyihaga kira olmay qolishingiz mumkin. Kompaniya nomidan alohida GitHub hisobi oching, ikki bosqichli himoyani yoqing va parollarni agentga yozmang.

Sayt tayyor bo‘lgach, arizalar qayerga tushishini tekshiring: biz lidga 30 daqiqa ichida javob berishga harakat qilamiz. Reklama va sayt voronkasini [bepul auditda](/ariza/) ko‘rib beramiz.

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Brauzer ochilmaydi | tizim yoki ruxsat muammosi | [troubleshooting sahifasi](https://kiro.dev/docs/ide/troubleshooting/) bo‘yicha loglarni ko‘ring |
| «Your Kiro session expired» | Identity Center yoki Builder ID sessiyasi tugagan | **Reconnect** ni bosing |
| Identity Center kirishda xato | obuna faol emas yoki mintaqa | administratordan tekshirtiring |
| Kirdingiz, lekin «No profiles available» | profil ulanmagan | administratorga murojaat qiling |
| Veb-versiya ochilmaydi | bepul tarif | IDE yoki CLI’dan foydalaning |
| GitHub rad etadi | ruxsat bermagansiz | qayta urinib, kirodotdev’ga ruxsat bering |

## API kalit kimga kerak

CI/CD va avtomatlashtirish uchun CLI’da API kalit ishlatiladi. U faqat Pro, Pro+, Pro Max va Power obunachilarida: app.kiro.dev’da «API Keys» bo‘limida yaratiladi, to‘liq qiymati faqat bir marta ko‘rsatiladi. Uni kodga yoki chatga qo‘ymang. Oddiy foydalanuvchiga kalit kerak emas.

## Chiqish va xavfsizlik

IDE’da buyruqlar oynasini ochib **Kiro: Sign Out** ni tanlang. Begona kompyuterda kirgan bo‘lsangiz, ishni tugatib albatta chiqing. Maxfiylik: bepul va shaxsiy foydalanuvchilar kontentining bir qismi xizmatni yaxshilashga ishlatilishi mumkin, sozlamalarda bundan [voz kechsa bo‘ladi](https://kiro.dev/docs/privacy-and-security/data-protection/).

## Birinchi kirgandan keyin nimani tekshirish kerak

Kirish muvaffaqiyatli bo‘lsa ham, ishni boshlashdan oldin besh daqiqa ajrating:

- qaysi hisob bilan kirganingizni ko‘ring, ayniqsa kompyuterda shaxsiy va ish GitHub’i birga bo‘lsa;
- tarif va qolgan kreditni obuna panelida tekshiring;
- agent buyruq bajarishdan oldin ruxsat so‘rashini o‘chirmang;
- loyiha papkasida parol va kalit yozilgan fayllar yo‘qligiga ishonch hosil qiling.

Noto‘g‘ri hisob bilan kirgan bo‘lsangiz, avval chiqib, keyin kerakli usul bilan qayta kiring: aks holda kredit boshqa akkauntdan yechilishi yoki pullik obuna ko‘rinmasligi mumkin. Jamoada ishlasangiz, kim qaysi usul bilan kirishini bitta jadvalga yozib qo‘ying, shunda yangi xodim adashmaydi.

## Soxta saytni qanday tanish mumkin

Rasmiy manzil **kiro.dev** (veb ilova app.kiro.dev). «Cheksiz kredit», umumiy akkaunt yoki «kiro pro crack» takliflari, APK fayllar va login so‘raydigan botlar ishonchsiz. Tarif va limitlar haqida [Kiro bepul](/blog/kiro-bepul/), vositaning o‘zi haqida [Kiro AI nima](/blog/kiro-ai-biznes-uchun/) maqolasida o‘qing.

## Savol-javob

### Kiro registratsiya bepulmi?

Ha, kirish va Free tarif bepul, pullik tarifga o‘tishda karta so‘raladi.

### Kiro’ga telefon raqamisiz kirsa bo‘ladimi?

Kiro o‘zi GitHub, Google yoki Builder ID orqali kiritadi; provayder qanday tekshiruv so‘rashi o‘sha hisobga bog‘liq.

### «Bacho Kiro g‘ori kirish» nima?

Bu Bolgariyadagi g‘or, Kiro dasturiga aloqasi yo‘q.

### Kiro o‘zbek tilidami?

Rasmiy o‘zbekcha interfeys haqida ma’lumot topmadik, menyu inglizcha.

## Shu mavzuda yana

- [Kiro bepul: 50 kredit nimaga yetadi va qayerda tugaydi](/blog/kiro-bepul/)
- [Kiro AI nima: narxi, bepul tarif va tayyor spec namunasi](/blog/kiro-ai-biznes-uchun/)
- [Codex kirish: ChatGPT akkaunti bilan qanday kiriladi](/blog/codex-kirish/)
