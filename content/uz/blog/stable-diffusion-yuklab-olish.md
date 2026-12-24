---
title: Stable Diffusion yuklab olish: kompyuter, Mac va telefon
description: Stable Diffusion yuklab olish: rasmiy dastur ComfyUI va Hugging Face modellari, Windows va Mac qadamlari, fayl hajmi, telefon variantlari hamda litsenziya sharti.
date: 2026-12-24
slug: stable-diffusion-yuklab-olish
type: article
tags: Stable Diffusion, yuklab olish, ComfyUI, lokal AI, rasm yaratish
key: stable-diffusion-yuklab-olish
rubric: biznes
cohort: reach
---

Stable Diffusion bitta o‘rnatuvchi fayl emas, model. Kompyuterda ishlatish uchun ikki narsa yuklanadi: dastur, masalan [comfy.org/download](https://comfy.org/download) dagi ComfyUI, va model fayli Stability AI’ning [Hugging Face sahifasidan](https://huggingface.co/stabilityai). Telefon uchun Stability’ning o‘z ilovasi haqida ma’lumot topmadik.

Biz model muallifi emasmiz, bu mustaqil yo‘riqnoma. Model va uning imkoniyatlari haqida umumiy tushuncha: [Stable Diffusion nima](/blog/stable-diffusion-biznes-uchun/).

## Windows kompyuterga o‘rnatish

1. comfy.org/download sahifasida “Download Desktop” tugmasini bosib, Windows o‘rnatuvchisini oling.
2. Faylni ishga tushiring va ko‘rsatmalarga amal qiling.
3. Birinchi ochilishda o‘rnatish oynasi chiqadi, papka tanlab davom eting. Qo‘shimcha fayllar yuklanadi.
4. Model faylini `models/checkpoints` papkasiga qo‘ying.
5. Matnli so‘rov yozib, birinchi rasmni yarating.

[Rasmiy talab](https://docs.comfy.org/installation/desktop/install): Windows 10 yoki yangirog‘i, NVIDIA yoki AMD videokarta tavsiya etiladi (majburiy emas), har bir yig‘ma uchun kamida 4,85 GB bo‘sh joy. Model fayllari bunga qo‘shimcha.

## Mac’ga o‘rnatish

O‘sha sahifadan macOS variantini oling. macOS 13 yoki yangirog‘i va Apple Silicon (M1 va undan keyingi) kerak. Disk rasmini ochib, ilovani Applications papkasiga sudrang. Tizim ogohlantirish bersa, fayl rasmiy saytdan olinganini tekshirib, System Settings → Privacy & Security bo‘limida “Open Anyway” ni bosing. Intel protsessorli Mac bu o‘rnatuvchiga mos emas.

## Qaysi modelni yuklash kerak

| Model | Asosiy fayl hajmi | Yuklab olish sharti |
|---|---|---|
| SDXL base 1.0 | taxminan 6,94 GB | ochiq, ro‘yxatsiz |
| SD 3.5 Medium | taxminan 5,11 GB va matn kodlovchilari | Hugging Face’ga kirib shartni qabul qilish |
| SD 3.5 Large | taxminan 16,46 GB va matn kodlovchilari | xuddi shunday |

Yangi boshlovchiga SDXL’dan boshlash qulay: fayl bitta, ro‘yxat talab qilinmaydi. Fayl kengaytmasi `.safetensors` bo‘lgan variantni tanlang.

## Boshqa dasturlar: Forge va WebUI

GitHub’da [Forge](https://github.com/lllyasviel/stable-diffusion-webui-forge) uchun bir bosishli Windows arxivi, [AUTOMATIC1111 WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) uchun esa o‘rnatish yo‘riqnomasi bor. Muhim tafsilot: 2026-yil dekabr holatiga Forge’ning asosiy tarmog‘ida so‘nggi o‘zgarish 2025-yil iyunida, WebUI’da 2024-yil iyulida qilingan. Yangi modellar bilan ishlash rejangiz bo‘lsa, faol yangilanayotgan ComfyUI ishonchliroq. Dastur haqida: [ComfyUI nima](/blog/comfyui-biznes-uchun/).

## Telefonda Stable Diffusion

- **iPhone va iPad:** App Store’da uchinchi tomon ishlab chiquvchisining bepul [Draw Things](https://apps.apple.com/uz/app/draw-things-offline-ai-art/id6444050820) ilovasi bor, iOS 15.4 dan boshlab. Model telefon xotirasiga yuklanadi, eski qurilmada sekin ishlaydi.
- **Android:** ishonchli rasmiy ilovani tasdiqlay olmadik. Do‘kondagi “Stable Diffusion” nomli dasturlar odatda o‘z serveri va obunasi bilan ishlaydi.
- **APK fayllar:** forum yoki Telegram’dan olingan o‘rnatuvchini ochmang.

## Level Marketing tajribasi: o‘rnatishdan oldin vaqtni sanang

Level Marketing — Toshkentdagi marketing agentligi, jamoamizda 25 dan ortiq mutaxassis bor va 30 dan ortiq brend bizga ishonadi. Biznes egasi “bepul neyrotarmoq o‘rnatamiz” deganda, odatda bitta xarajat unutiladi: odamning vaqti.

Shuning uchun amaliy qoida: avval bulut xizmatida bir hafta sinab ko‘ring va haqiqatda nechta rasm kerakligini yozib boring. Oyiga o‘nlab rasm bo‘lsa, o‘rnatishga arzimaydi. Yuzlab bir xil formatli rasm va tayyor kuchli kompyuter bo‘lsa, lokal variant o‘ylab ko‘riladi. Har ikki holatda ham reklamaga chiqadigan rasmni odam tekshiradi: mahsulot shakli va yozuv buzilmaganmi. Qaysi kreativ ariza olib kelayotganini birga aniqlash uchun [bepul auditga yoziling](/ariza/).

## Muammo va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Model ro‘yxatda ko‘rinmaydi | fayl boshqa papkada | `models/checkpoints` ga ko‘chirib, ilovani qayta oching |
| Xotira yetmadi | videokarta kichik | o‘lchamni kamaytiring yoki yengilroq model oling |
| Juda sekin | protsessorda ishlayapti | mos videokarta yoki bulut xizmati |
| Hugging Face’dan yuklanmaydi | shart qabul qilinmagan | model sahifasida kirib tasdiqlang |
| Disk to‘ldi | har model bir necha gigabayt | keraksiz fayllarni o‘chiring |

## Litsenziya: yuklab olish bepul, shart bor

SD 3.5 uchun [Community License](https://stability.ai/community-license-agreement) yillik daromadi $1 milliondan kam tashkilotga bepul foydalanishga ruxsat beradi, ammo tijoriy maqsadda ishlatsangiz Stability AI’da ro‘yxatdan o‘tish talab qilinadi. SDXL boshqa hujjat — CreativeML Open RAIL++-M bilan tarqatiladi, unda taqiqlangan foydalanish turlari sanalgan. Reklamaga qo‘yishdan oldin o‘z modelingiz shartini o‘qing.

## Soxta yuklab olish sahifalari

Qidiruvda “Stable Diffusion download” degan ko‘plab saytlar chiqadi. Rasmiy manbalar: comfy.org, github.com dagi yuqoridagi loyihalar, huggingface.co/stabilityai va stability.ai. `.exe` yoki `.zip` faylni boshqa joydan olmang, “to‘liq versiya uchun to‘lang” degan sahifani yoping.

## O‘rnatishdan oldin kompyuterni tekshiring

- **Windows:** Ctrl+Shift+Esc bosing, “Performance” → “GPU” bo‘limida videokarta nomi va ajratilgan xotirani ko‘ring.
- **Mac:** Apple menyusi → “About This Mac” da chip M1 yoki yangirog‘i ekanini tekshiring.
- **Disk:** dastur va bitta model uchun amalda kamida 20 GB bo‘sh joy qoldirish qulay; bu bizning zaxira bilan bergan maslahatimiz.
- **Internet:** bir necha gigabaytli fayl uzilmasdan yuklanadigan ulanish tanlang.

## Birinchi sinov rasmi

O‘rnatib bo‘lgach, standart shablonni oching va SDXL faylini tanlang. So‘rovni inglizcha yozing, masalan: `a glass jar of honey on a wooden table, soft morning light, product photo, plain background`. O‘lchamni 1024×1024 qoldiring. Natijada bankaning shakli va yorug‘likni baholang, yorliqdagi yozuvni esa keyin dizayn dasturida qo‘shing. Bir xil so‘rov bilan 4–5 rasm olib, vaqtni o‘lchang: shu son kompyuteringiz ishga yaroqli ekanini har qanday jadvaldan aniqroq ko‘rsatadi.

## Yangilash va o‘chirish

Comfy Desktop yangilanganda modellar o‘z papkasida turadi, lekin muhim ish jarayonlarini (workflow) alohida faylga saqlab qo‘yish foydali. Dasturni o‘chirsangiz, model papkasi joy egallab qolishi mumkin: kerak bo‘lmasa, uni ham tekshiring. O‘chirilgan modellar va natijalarni qaytarib bo‘lmaydi.

## Savol-javob

### Stable Diffusion bepul yuklab olinadimi?

Dastur va model fayllari bepul. Tijoriy foydalanishda litsenziya shartlari va qurilma xarajati bor.

### Kuchsiz noutbukda ishlaydimi?

ComfyUI videokartasiz ham o‘rnatiladi, lekin rasm juda sekin chiqadi.

### Internetsiz ishlaydimi?

Dastur va model yuklab bo‘lingach, yaratish kompyuterning o‘zida bajariladi.

## Shu mavzuda yana

- [Stable Diffusion nima: kompyuterda rasm yaratish va litsenziya](/blog/stable-diffusion-biznes-uchun/)
- [ComfyUI nima: biznes uchun bepul rasm va video dasturi](/blog/comfyui-biznes-uchun/)
- [Flux AI nima: biznes uchun rasm modeli, narx va ishlatish](/blog/flux-ai-biznes-uchun/)
