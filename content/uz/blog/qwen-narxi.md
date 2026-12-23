---
title: Qwen narxi: Lite, Plus, Pro obunalari va API to‘lovi
description: Qwen narxi 2026-yil dekabrida: chatdagi Lite 4, Plus 19, Pro 99 dollar, Token Plan 6 dollardan, API tariflari, so‘mda hisob va bekor qilish.
date: 2026-12-23
slug: qwen-narxi
type: article
tags: Qwen, Qwen narxi, obuna, API, sun’iy intellekt
key: qwen-narxi
rubric: biznes
cohort: reach
---

Qwen’ning rasmiy ilovasida bepul boshlash mumkin, pullik obunalar esa [App Store sahifasi](https://apps.apple.com/uz/app/qwen-alibaba-ai-assistant/id6757738627)da: **Lite 4 dollar, Plus 19 dollar, Pro 99 dollar** (2026-yil dekabr). Dasturchilar uchun alohida [Token Plan](https://docs.qwencloud.com/token-plan/personal/token-plan-personal-overview) 6 dollardan, API esa tokenlar bo‘yicha hisoblanadi.

Bu mustaqil qo‘llanma, Qwen yoki Alibaba sahifasi emas. To‘lov va parolni bu yerda so‘ramaymiz.

## Chat obunalari: Lite, Plus, Pro

| Tarif | Narx | So‘mda (taxminan) | Nima beradi |
|---|---|---|---|
| Bepul | 0 | 0 | boshlang‘ich foydalanish |
| Lite | 4 $ | 48 232 | ko‘proq chat limiti, oyiga 400 kredit |
| Plus | 19 $ | 229 103 | kengaytirilgan kvota, 2 000 kredit |
| Pro | 99 $ | 1 193 746 | ustuvor kirish, 10 500 kredit, eng katta video va rasm limiti |

So‘m summasi Markaziy bankning 2026-yil 23-dekabrdagi kursi (1 $ = 12 058,04 so‘m) bilan taxminiy. Bank konvertatsiyasi va soliqlar farq qilishi mumkin. Kredit raqamlari ilovaning rasmiy tavsifida oylik deb ko‘rsatilgan; to‘lov davrini xarid oynasida tekshiring. Tavsifda Plus va Pro’ga birinchi marta obuna bo‘lganlar uchun birinchi oyga 50 % chegirma ham aytilgan.

## Qaysi tarif kimga

| Vazifa | Boshlang‘ich tanlov |
|---|---|
| Savol, matn, tarjima ba’zan | bepul |
| Har kuni chat va ayrim rasm | Lite |
| Rasm va video kontent | Plus |
| Ko‘p video va rasm, katta limit | Pro |
| Kod vositasi bilan ishlash | Token Plan yoki API |

Qimmat tarifdan boshlamang: bir hafta bepul ishlatib, qaysi limitga tiralganingizni yozib qo‘ying. Bepul limitlar haqida [Qwen bepulmi](/blog/qwen-bepul/) maqolasida.

## Token Plan: kod vositalari uchun

[Rasmiy hujjat](https://docs.qwencloud.com/token-plan/personal/token-plan-personal-overview) bo‘yicha individual tariflar: Lite 6 $ (20 000 kredit), Essential 10 $ (45 000), Standard 18 $ (80 000), Pro 43 $ (200 000) oyiga. Yangi foydalanuvchiga Lite 3 $ va Essential 5 $ (2027-yil 1-yanvargacha). Kvota keyingi oyga o‘tmaydi.

Muhim: reja faqat dasturlash va agent vositalarida interaktiv ishlash uchun, avtomatik skript yoki o‘z ilovangiz orqasida ishlatish taqiqlangan. Individual tarifni bekor qilish hozircha qo‘llanmaydi va obunaga qaytarish shartlari sahifada ko‘rsatilmagan. Shuning uchun avval oylik variantni tanlang.

Alibaba Cloud’dagi eski **Coding Plan** Pro esa 50 $ / oy, cheklangan kvotali; Lite varianti sotuvdan olingan ([hujjat](https://www.alibabacloud.com/help/en/model-studio/coding-plan)).

## Qwen Code narxi

Qwen Code dasturining o‘zi ochiq kodli, lekin model uchun to‘lov bor. Eski bepul kirish (Qwen OAuth) 2026-yil 15-aprelda to‘xtatilgan. Hozir [rasmiy yo‘riqnoma](https://github.com/QwenLM/qwen-code/blob/main/docs/users/configuration/auth.md) bo‘yicha chat’dagi Plus yoki Pro obunasi, Token Plan yoki API kaliti kerak.

## API narxi (1 million token)

Singapur, xalqaro rejim ([rasmiy narxlar](https://www.alibabacloud.com/help/en/model-studio/model-pricing), 2026-yil 23-dekabrda yangilangan):

| Model | Kirish | Chiqish |
|---|---|---|
| qwen4-max | 1,50 $ | 4,50 $ |
| qwen3.8-max | 2 $ | 6 $ |
| qwen3.7-max | 2,50 $ | 7,50 $ |
| qwen3.7-plus (256K gacha) | 0,40 $ | 1,60 $ |
| qwen3.8-flash | 0,15 $ | 0,47 $ |

qwen3.7-plus uchun vaqtinchalik 20 % chegirma ko‘rsatilgan. Yangi Model Studio akkauntiga ayrim modellar bo‘yicha 1 million tokenlik bepul kvota beriladi (odatda 90 kun). “Qwen-max” deb qidirayotgan bo‘lsangiz, hozirgi jadvaldagi max modellari yuqorida.

## Misol: bir oylik API xarajati

Shartli misol: do‘kon boti bir oyda 100 000 kirish va 80 000 chiqish tokeni sarfladi.

| Model | Hisob | So‘mda taxminan |
|---|---|---|
| qwen3.8-flash | 0,1 × 0,15 + 0,08 × 0,47 = 0,053 $ | 640 |
| qwen3.7-plus | 0,1 × 0,40 + 0,08 × 1,60 = 0,168 $ | 2 030 |
| qwen4-max | 0,1 × 1,50 + 0,08 × 4,50 = 0,51 $ | 6 150 |

Kurs yuqoridagidek. Haqiqiy token soni matn uzunligiga bog‘liq, shuning uchun bir hafta sinovdan keyin hisoblang.

## Level Marketing tajribasi: AI narxini foyda bilan o‘lchash

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis. Obuna narxiga emas, tejalgan vaqtga qarashni maslahat beramiz.

Bir xodim bir hafta davomida qaysi vazifa qancha daqiqa olganini yozsin, keyin Qwen bilan qaytadan o‘lchang. Agar tejalgan vaqt tarif narxini qoplamasa, bepul variantda qoling. Matn yozdirish lidni arzonlashtirmaydi: reklama kabinetlarimiz bo‘yicha o‘rtacha lid-forma narxi ta’limda taxminan 1,59 dollar, klinikalarda 0,49 dollar (bu reklama raqamlari, sotuv emas). Shuning uchun avval kampaniya va javob tezligini tartibga soling: arizaga 30 daqiqa ichida javob bering. Jarayonlaringizni birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

## To‘lov va bekor qilish

To‘lov ilova do‘koni orqali o‘tadi. iPhone’da obunani [Apple yo‘riqnomasi](https://support.apple.com/en-us/118428) bo‘yicha, Android’da [Google Play yo‘riqnomasi](https://support.google.com/googleplay/answer/7018481) bo‘yicha bekor qilasiz. Ilovani o‘chirish obunani to‘xtatmaydi. Veb-to‘lov usullari va O‘zbekiston kartalari qabul qilinishi rasman tasdiqlanmagan, to‘lov oynasida tekshiring.

## Ko‘p uchraydigan xatolar

| Xato | Nima qilish |
|---|---|
| Chat obunasini API deb o‘ylash | chat obunasi va API alohida hisoblanadi |
| Token Plan’ni bot uchun olish | taqiqlangan, API oling |
| Coding Plan kaliti o‘rniga oddiy kalit | ortiqcha pay-as-you-go hisob chiqishi mumkin |
| Sotuvchidan “Qwen Pro” akkaunt olish | faqat rasmiy to‘lov |

## Savol-javob

### Qwen bepulmi?

Ilovani bepul boshlash mumkin, pullik tariflar limitni oshiradi.

### Qwen Code qancha turadi?

Dasturning o‘zi bepul ochiq kod, model uchun obuna yoki API to‘lovi kerak.

### Qwen 4 max qancha?

API’da 1 million kirish tokeni 1,50 $, chiqish 4,50 $ (Singapur).

## Shu mavzuda yana

- [Qwen AI nima: bepul chat, o‘zbek tili va ochiq modellar](/blog/qwen-biznes-uchun/)
- [Qwen yuklab olish: telefon va kompyuterga rasmiy yo‘l](/blog/qwen-yuklab-olish/)
- [Qwen kirish: Qwen Chat’ga kirish va ro‘yxatdan o‘tish](/blog/qwen-kirish/)
