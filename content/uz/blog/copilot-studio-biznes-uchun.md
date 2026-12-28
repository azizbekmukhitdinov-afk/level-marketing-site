---
title: Copilot Studio nima: narxi, litsenziya va 3 ta AI agent
description: Copilot Studio nima, qanday kiriladi, narxi (Copilot Credits) 2026-yil dekabr holatiga, oddiy Copilot’dan farqi va 3 ta agent: FAQ, buyurtma holati, HR.
date: 2026-12-11
slug: copilot-studio-biznes-uchun
type: article
tags: copilot studio, ai agent, microsoft, chatbot, copilot credits
key: copilot-studio-biznes-uchun
rubric: biznes
---

Copilot Studio — Microsoft’ning o‘z AI agentlari va botlarini kod yozmasdan yig‘adigan konstruktori: agent kompaniya hujjatlari va ma’lumotlari asosida javob beradi. Narx «Copilot Credit» bilan o‘lchanadi: oyiga $200 turadigan paketda 25 000 kredit, paketsiz esa har kredit $0,01 (2026-yil dekabr holatiga).

## Copilot Studio nima va oddiy Copilot’dan farqi

Copilot Studio — agent qurish platformasi. Oddiy Microsoft Copilot (Word, Excel, Teams’dagi yordamchi) tayyor holda keladi va sizning o‘rningizga o‘ylamaydi. Copilot Studio’da esa siz o‘zingizning agentingizni yaratasiz: unga ko‘rsatma, bilim manbalari (fayllar, SharePoint, sayt) va harakatlar (xat yuborish, buyurtma holatini so‘rash) berasiz.

Qisqa farq:

| | Microsoft Copilot | Copilot Studio |
|---|---|---|
| Nima uchun | har kungi ish: xat, jadval, xulosa | o‘zingizning agent/bot yaratish |
| Kim ishlatadi | xodimning o‘zi | siz yaratasiz, xodim yoki mijoz ishlatadi |
| Ma’lumot | sizning Microsoft 365 ma’lumotlaringiz | siz tanlagan manbalar va tizimlar |
| Qo‘llash | Word, Excel, Teams | Teams, sayt va boshqa kanallar |

Excel’dagi yordamchi haqida: [Microsoft Copilot Excel: tarif, til va 3 ta biznes vazifa](/blog/excel-copilot-biznes-uchun/), umumiy ko‘rinish: [Microsoft Copilot biznes uchun: Word, Excel, Outlook va Teams](/blog/copilot-dan-foydalanish/).

## Copilot Studio’ga kirish: login va sinov

Kirish manzili — copilotstudio.microsoft.com. Microsoft’ning rasmiy yo‘riqnomasiga ko‘ra ([Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-subscriptions)):

- Yakka foydalanuvchi sifatida sinov uchun ro‘yxatdan o‘tish mumkin; sinov muddati tugagach 30 kunga uzaytiriladi.
- Shaxsiy pochta (masalan, gmail) rad etilishi mumkin: ish yoki o‘quv akkaunti kerak (Microsoft 365).
- Sinov litsenziyasida agent yaratib, test oynasida sinab ko‘rish mumkin, lekin **nashr qilib bo‘lmaydi**.
- «Ro‘yxatdan o‘tolmadingiz» xabari chiqsa, odatda IT-administrator o‘z-o‘zini ro‘yxatdan o‘tkazishni o‘chirgan.

O‘zbekistondan Microsoft hisobi va to‘lov (Azure yoki Microsoft 365 administrator markazi) ishlashini oldindan Microsoft hamkori yoki rasmiy yordamdan aniqlashtiring: bu yerda ishlashini va’da qila olmaymiz.

## Copilot Studio narxi va litsenziyasi: Copilot Credits

2023–2025’dagi «xabarlar» o‘rniga 2025-yil 1-sentabrdan o‘lchov birligi — **Copilot Credit** ([Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing)). Uch to‘lov usuli bor:

| Usul | Qanday ishlaydi |
|---|---|
| Oldindan to‘lov paketi | oyiga $200 — 25 000 kredit (Microsoft litsenziya qo‘llanmasi, 2025-yil noyabr) |
| Pay-as-you-go | Azure obunasi orqali, oy oxirida har kredit uchun $0,01 |
| Microsoft 365 Copilot litsenziyasi | xodimlar uchun agent ishlatish (klassik va generativ javoblar) qo‘shimcha to‘lovsiz, agent xodimning o‘z identifikatori bilan ishlasa |

Narxlarni Microsoft’ning [Copilot Studio litsenziya qo‘llanmasi](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/microsoft-365/Microsoft-Copilot-Studio-Licensing-Guide-November-2025-PUB.pdf) va [narx sahifasi](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio) bilan tekshiring: Microsoft narxlarni o‘zgartirib turadi.

Agentning har bir harakati kredit sarflaydi ([stavkalar jadvali](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management)):

| Harakat | Kredit |
|---|---|
| Klassik javob (oldindan yozilgan) | 1 |
| Generativ javob (AI yozadi) | 2 |
| Agent harakati (masalan, tizimga so‘rov) | 5 |
| Tenant graph grounding (Microsoft 365 butun ma’lumotida qidiruv) | 10 |

Eng muhim cheklov: litsenziyasiz agentni ishlatolmaysiz va sarf paketdan oshsa, agent to‘xtab qolishi mumkin (tenant 125% ga yetganda). Pay-as-you-go ulangan bo‘lsa, agent to‘xtamaydi, ortiqcha sarf Azure hisobiga yoziladi.

## Shartli misol: bitta FAQ-agent oyiga qancha turadi

Mijozlar uchun sayt agentini oling: kuniga 100 ta suhbat, har suhbatda 4 ta klassik va 2 ta generativ javob.

- Bir suhbat: 4 × 1 + 2 × 2 = 8 kredit.
- Kuniga: 100 × 8 = 800 kredit.
- Oyiga (30 kun): 24 000 kredit.

Bu bitta paketga (25 000 kredit, $200) deyarli to‘g‘ri keladi. Pay-as-you-go’da xuddi shu sarf 24 000 × $0,01 = $240. Bu shartli hisob: haqiqiy sarf agent sozlamalariga va suhbat uzunligiga bog‘liq. Microsoft rasmiy [sarf kalkulyatori](https://microsoft.github.io/copilot-studio-estimator/)ni beradi.

Diqqat: agent «reasoning» (chuqur fikrlovchi) model bilan ishlasa, har 1000 token uchun 10 kredit qo‘shiladi va bitta xabar yuzlab kredit sarflashi mumkin. Oddiy FAQ uchun uni yoqmang.

## 3 ta amaliy agent

### 1. Ichki FAQ-bot (xodimlar uchun)

Vazifa: xodimlar «ta’til qanday olinadi», «buyurtma qanday rasmiylashtiriladi» deb so‘raydi. Siz reglament fayllarini bilim manbai qilasiz va agentga shunday ko‘rsatma berasiz:

> Sen kompaniya xodimlariga yordam beruvchi agentsan. Faqat biriktirilgan hujjatlar asosida javob ber. Javobda qaysi hujjat ekanini ko‘rsat. Hujjatda javob bo‘lmasa, «Bunday ma’lumot yo‘q, HR bilan bog‘laning» de. Narx va maosh haqida taxmin qilma.

Agar xodimlarda Microsoft 365 Copilot litsenziyasi bo‘lsa, shu turdagi ichki foydalanish qo‘shimcha to‘lovsiz.

### 2. Buyurtma holati agenti

Mijoz «buyurtmam qayerda?» deb so‘raydi. Agent buyurtma raqamini oladi, tizimga (CRM, jadval) so‘rov yuboradi va holatni aytadi. Bu «agent harakati» (5 kredit), shuning uchun u FAQ’dan qimmatroq. Premium konnektorlar kerak bo‘lishi mumkin; bu standalone obunani talab qiladi. Teams’ga kiritilgan oddiy rejada bunday konnektorlar yo‘q ([Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-subscriptions)).

### 3. HR agenti

Nomzodlar uchun: ish vaqti, shartlar, savollarga javob; nomzod anketasini yig‘ish. Maxfiy ma’lumotni (pasport, ish haqi) agentga kiritishdan oldin kimga ko‘rinishini aniqlang. Qo‘shimcha: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).

## Level Marketing tajribasi: bot yaxshi, lekin lidga javob tezligi muhimroq

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25+ mutaxassis, 30+ brend, 200+ loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjet. Biz mijozlarga agent yoki bot haqida maslahat berganda, avval jarayonni so‘raymiz, keyin vositani.

Bizning amaliy qoidalarimiz:

- **Lidga 30 daqiqada javob.** Agentni bunga yordamchi sifatida ulang: u birinchi javobni beradi, lekin savdo qo‘ng‘irog‘i odam tomonidan bo‘ladi.
- **Nazorat.** O‘z CRM’imizda AI yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Agent ham xuddi shunday nazoratga muhtoj: javoblarni haftada bir marta ko‘rib chiqing.
- **Kanal tanlash.** B2B savdoda ko‘pincha forma emas, qo‘ng‘iroq tugmasi yaxshi ishlaydi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lead-form reklamalar):

| Soha | O‘rtacha lid narxi |
|---|---|
| B2B va ishlab chiqarish | $1,89 |
| Ta’lim | $1,59 |
| Klinikalar | $0,49 |

Bu reklama raqamlari, savdo emas. Xulosa: har bir lid pul turadi, shuning uchun uni «botga tashlab qo‘yish» qimmat. B2B ulgurji savdo keysimiz: [TEH keysi: elektr asboblari ulgurjichisi onlayn savdoga chiqdi — $0,51 dan 18 661 ta murojaat](/blog/keys-teh-elektr-asboblar/).

Mijozlarga javob jarayoningizni birga ko‘rib chiqish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Cheklovlar

- **Microsoft muhiti kerak.** Ish/o‘quv akkaunti, administrator, ko‘pincha Microsoft 365 va Azure. Telegram-do‘kon uchun bu ortiqcha.
- **Narx oldindan noaniq.** Sarf suhbat uzunligiga bog‘liq; chegara qo‘ying (admin markazida agent uchun oylik limit bor).
- **Til.** O‘zbek tilida sifatni o‘zingiz sinang; rasmiy tasdiq topmadik.
- **Javobgarlik.** Generativ agent xato qilishi mumkin; narx, shartnoma va tibbiy savollarni unga ishonmang.
- **Kanallar.** Telegram yoki Instagram’ga ulash uchun qo‘shimcha vositalar kerak bo‘lishi mumkin; tekshiring.

## Copilot Studio yoki oddiy bot: qaror jadvali

| Holat | Tavsiya |
|---|---|
| Kompaniya Microsoft 365 va Teams’da ishlaydi, ichki FAQ kerak | Copilot Studio |
| Faqat Telegram’da savol-javob bot | oddiy Telegram bot yoki [Botpress nima: narxi, kanallari va FAQ-bot namunasi](/blog/botpress-biznes-uchun/) |
| Birinchi agentni kodsiz sinash | [AI agent yaratish: biznes uchun kodsiz birinchi agent](/blog/ai-agent-yaratish/) |
| Agent nima ekanini tushunmoqchisiz | [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/) |

## Savol-javob

### Copilot Studio bepulmi?

Sinov bor: agent yaratib sinab ko‘rish mumkin, lekin nashr qilib bo‘lmaydi. Nashr uchun paket yoki pay-as-you-go kerak (2026-yil dekabr holatiga).

### Copilot Studio litsenziyasi qancha turadi?

Rasmiy qo‘llanmaga ko‘ra oyiga $200 — 25 000 kredit, yoki har kredit $0,01 pay-as-you-go’da. Narxni Microsoft sahifasida tekshiring.

### Copilot Studio’ga qanday kiriladi?

copilotstudio.microsoft.com orqali ish yoki o‘quv akkaunti bilan. Shaxsiy pochta rad etilishi mumkin.

### Copilot Studio va Microsoft Copilot bir narsami?

Yo‘q. Copilot — tayyor yordamchi; Copilot Studio — o‘z agentingizni yig‘adigan konstruktor.

## Xulosa

Copilot Studio Microsoft muhitida ishlaydigan, ichki FAQ yoki buyurtma holati kabi aniq vazifasi bor kompaniya uchun mos. Boshlash uchun bitta kichik agent oling, sarfni 2 hafta kuzating va faqat keyin kengaytiring. Mijozlar bilan javob jarayoningizni bepul auditda Level Marketing bilan ko‘rib chiqishingiz mumkin.

## Shu mavzuda yana

- [Microsoft Copilot Excel: tarif, til va 3 ta biznes vazifa](/blog/excel-copilot-biznes-uchun/)
- [Botpress nima: narxi, kanallari va FAQ-bot namunasi](/blog/botpress-biznes-uchun/)
- [AI agent yaratish: biznes uchun kodsiz birinchi agent](/blog/ai-agent-yaratish/)
