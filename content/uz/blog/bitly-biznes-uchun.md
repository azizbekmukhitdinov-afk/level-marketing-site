---
title: Bitly nima: qisqa havola, QR kod va narx (2026-yil dekabr)
description: Bitly nima, bepul reja limitlari, narxi va QR kod bilan banner natijasini o‘lchash: 3 banner bo‘yicha skan va lid narxi hisobi hamda UTM bilan bog‘lash.
date: 2026-12-13
slug: bitly-biznes-uchun
type: article
tags: Bitly, qisqa havola, QR kod, UTM, reklama tahlili
key: bitly-biznes-uchun
rubric: target
---

Bitly — uzun havolani qisqartiradigan, QR kod yaratadigan va bosish hamda skanerlash sonini hisoblaydigan onlayn xizmat. Bepul rejada oyiga 5 ta qisqa havola va 2 ta QR kod beriladi, kengroq analitika esa pullik rejalarda. Biznes uchun asosiy foyda: bannerdagi QR yoki bio-havola qaysi joydan odam keltirganini ko‘rish.

## Bitly nima va u nima qiladi

Bitly (bitly.com) havolani `bit.ly/abc123` ko‘rinishiga keltiradi, havolaga qancha bosilganini sanaydi va shu havolaga QR kod yasab beradi. Xizmatning o‘z saytida bu mahsulotlar “URL Shortener”, “QR Code Generator”, “Pages” (bio-havola sahifasi) va “Analytics” deb ataladi.

Qisqa havola ikki ishga yaraydi. Birinchisi — chiroyli va eslab qolish oson manzil: bannerda yoki Stories’da uzun havolani yozib bo‘lmaydi. Ikkinchisi — o‘lchash: har bir joyga alohida havola qo‘ysangiz, qaysi joy ishlayotganini ko‘rasiz.

Muhim cheklov: Bitly o‘zi mijoz topib bermaydi va savdoni ko‘rsatmaydi. U faqat “odam havolaga kirdi” yoki “QR skanerlandi” faktini beradi. Buyurtma yoki ariza hisobi alohida sozlanadi, bu haqda quyida yozamiz.

## Bitly narxi va bepul reja limitlari (2026-yil dekabr holatiga)

Quyidagi raqamlar Bitly’ning rasmiy narxlar sahifasidan (bitly.com/pages/pricing) olingan. Narxlar tez-tez o‘zgaradi, to‘lovdan oldin sahifani o‘zingiz tekshiring. Rasmiy sahifada O‘zbekiston kartalari bilan to‘lov yoki o‘zbek/rus interfeysi haqida ma’lumot yo‘q — buni kafolatlab bo‘lmaydi.

| Reja | Narx | Havola / oy | QR kod / oy | Ma’lumotlar tarixi |
|---|---|---|---|---|
| Free | $0 | 5 | 2 | taqqoslash jadvalida ko‘rsatilmagan |
| Core | $10/oy (yiliga $120) | 100 | 5 | 30 kun |
| Growth | $29/oy (yiliga $348) | 500 | 10 | 4 oy (taqqoslash jadvalida 120 kun) |
| Premium | $199/oy (yiliga $2 388) | 3 000 | 200 | 1 yil |
| Enterprise | kelishuv bo‘yicha | kelishiladi | kelishiladi | 2 yil |

Nimalarni bilish kerak:

- Bepul rejada 3 ta o‘zimiz tanlagan oxiri (custom back-half) va 2 ta bio-sahifa bor; bosish va skanerlash soni cheklanmagan deb yozilgan. Rejaning o‘zi “With Ads” (reklama bilan) deb belgilangan.
- UTM Builder (havolaga UTM qo‘shish) rasmiy jadvalda pullik rejalardan, ya’ni Core’dan boshlab ko‘rinadi.
- Brendli domen (masalan, `levelm.uz/ariza` o‘rniga o‘z domeningiz) Growth’dan beriladi.
- Core va undan yuqori rejalarda Bitly Assist — havola yaratish va natijani sun’iy intellekt bilan tahlil qilish funksiyasi bor. Boshqa AI vositalari (ChatGPT, Claude va boshqalar) bilan integratsiya ham jadvalda sanalgan.

## Bitly bilan 3 ta amaliy ish

### 1. Offline banner va flayerni QR orqali kuzatish

Banner, flayer, vizitka, mahsulot qadog‘i — hammasiga QR kod qo‘yish mumkin. Eng muhim qoida: har bir joyga **alohida** havola va alohida QR. Agar uchta banner uchun bitta QR bersangiz, qaysi banner ishlaganini hech qachon bilmaysiz.

Bannerning o‘zi QR’ni “skan qiling” degan sababsiz ishlatmaydi. QR yoniga bitta aniq va’da yozing: “Skan qiling — narxni 1 daqiqada oling” va uni ariza formasiga olib boring. Oddiy QR yaratish usullari uchun [QR kod yaratish bepul](/blog/qr-kod-yaratish/) maqolasiga qarang.

### 2. Instagram bio va Stories’dagi qisqa havola

Instagram profilida bitta havola maydoni bor. Uzun manzil o‘rniga qisqa havola qo‘yish bio’ni toza ko‘rsatadi. Bundan ham muhimi: Stories, Reels tavsifi va bio uchun alohida havola yaratsangiz, qaysi joydan ko‘p bosilganini ajratasiz. Bio matni namunalari uchun [Instagram bio namunalari](/blog/instagram-bio-namunalari/) maqolasi foydali.

### 3. Kanallarni solishtirish

Bir xil taklif — uch xil joyda: bio, Telegram kanal, SMS yoki bannerda. Har biriga o‘z havolasi. Bir hafta o‘tgach, bosish soni va ariza sonini yonma-yon qo‘yasiz. Bu aniq hisob emas, lekin “qaerga e’tibor berish kerak” degan savolga yetarli javob beradi.

## Bitly va UTM: ikkalasini qanday birlashtirish kerak

Bitly sizga “nechta bosish” deydi. Google Analytics 4 esa “bosgandan keyin nima qildi” deb aytadi. Ikkalasini bog‘lash uchun UTM-belgilar kerak: uzun havolaga `utm_source`, `utm_medium`, `utm_campaign` qo‘shiladi, keyin u Bitly’da qisqartiriladi. GA4 bu parametrlarni kampaniya ma’lumoti sifatida o‘qiydi — rasmiy qo‘llanma: [support.google.com/analytics/answer/10917952](https://support.google.com/analytics/answer/10917952).

Namuna (shartli misol):

`https://sizningsayt.uz/ariza/?utm_source=banner&utm_medium=qr&utm_campaign=chilonzor-dek`

Shu uzun havolani Bitly’ga qo‘yasiz, QR yasaysiz, bannerga chop etasiz. Bepul rejada UTM Builder yo‘q, shuning uchun parametrlarni qo‘lda yozasiz. Nomlash qoidasini oldindan belgilab oling — [UTM nomlash standarti](/blog/utm-nomlash-standarti/) va [UTM-belgilar](/blog/utm-belgilar/) maqolalarida tayyor tizim bor. GA4 sozlamasi uchun [Google Analytics 4 qo‘llanmasi](/blog/google-analytics-4/) kerak bo‘ladi.

## Misol: 3 banner, 1 ta QR sxemasi, skan va lid narxi

Quyidagi raqamlar — shartli misol, haqiqiy tadqiqot emas. Uchta banner joylashtirdik deylik; har birining o‘z QR’i va o‘z UTM’i bor. Oyning oxirida Bitly’dan skan sonini, GA4 yoki CRM’dan ariza sonini olamiz.

| Banner | Chop va joy narxi | Skan | Skan narxi | Ariza | Ariza narxi |
|---|---|---|---|---|---|
| A (magistral yoni) | 1 200 000 so‘m | 340 | 3 529 so‘m | 17 | 70 588 so‘m |
| B (savdo markazi ichi) | 800 000 so‘m | 95 | 8 421 so‘m | 2 | 400 000 so‘m |
| C (bekat) | 2 000 000 so‘m | 410 | 4 878 so‘m | 12 | 166 667 so‘m |
| Jami | 4 000 000 so‘m | 845 | 4 734 so‘m | 31 | 129 032 so‘m |

Hisob oddiy: skan narxi = xarajat ÷ skan soni (1 200 000 ÷ 340 ≈ 3 529). Ariza narxi = xarajat ÷ ariza soni.

Bu yerdan xulosa: eng ko‘p skan emas, eng arzon **ariza** muhim. A banneri skanda ikkinchi, arizada birinchi. B banneri eng qimmat chiqdi — keyingi oy uni olib tashlab, A turidagi joyga o‘tkazish mantiqli. Lekin shuni unutmang: skan — bu odam telefonini ko‘targani, mijoz emas. Skan soni bir odamning takroriy skanlarini ham o‘z ichiga olishi mumkin. Ariza ham sotuv emas: undan keyin qo‘ng‘iroq va uchrashuv bor.

## Level Marketing tajribasi: reklama raqami va offline raqamni aralashtirmaslik

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 200 dan ortiq loyiha va 30 dan ortiq brend bilan, Meta reklama kabinetlarida 700 000 dollardan ortiq byudjetni boshqarganmiz. Bu yerda reklama sohasidagi raqamlarimiz: ular lid-forma reklamasi bo‘yicha, sotuv emas.

Ko‘chmas mulk va qurilish segmentida reklama kabinetlarimiz bo‘yicha lid-formadan bitta lidning o‘rtacha narxi taxminan $2,02; butun mamlakat bo‘yicha $1,29, viloyatlarda $2,75. Bu raqamlar sizga nima beradi? Banner yoki QR natijasini o‘lchaganda taqqoslash uchun chegara: agar bannerdan kelgan ariza narxi onlayn lid narxidan keskin yuqori bo‘lsa, banner brend uchun ishlayotgan bo‘lishi mumkin, lekin lid manbai sifatida qimmat. Bunday banner uchun “qancha ariza” emas, “qancha ko‘rinish” deb alohida maqsad qo‘yish kerak.

Ikkinchi amaliy qoida: reklama hisobotida onlayn lid va QR/havola orqali kelgan arizani **alohida** qatorlarda ushlang. Meta formasi orqali kelgan lidni “Meta”, QR orqali kelganini “Banner” deb belgilang, aks holda ikkita turli narx bitta o‘rtachaga aralashib ketadi. Oyiga bir marta hisobotni mijoz ofisida shaxsan taqdim etamiz — shu sababli raqamlarning har biri qayerdan olinganini ko‘rsata olish kerak.

Uchinchi qoida: lid kelgach, 30 daqiqa ichida javob berish kerak. Yaxshi QR bo‘lsa-yu, ariza yarim kun javobsiz yotsa, skan narxi behuda ketadi.

Ko‘chmas mulk bo‘yicha ochiq keys: [Global Avenue keysi: 6 oyda 100 ta kvartira sotuvi](/blog/keys-global-avenue/). O‘z loyihangizda QR, bannerlar va onlayn reklama raqamlarini birga ko‘rib chiqish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Bitly xavflari va cheklovlari

**Bosilgan havolaga ishonchsizlik.** Qisqa havolaning ortida nima turganini ko‘rib bo‘lmaydi, shuning uchun ba’zi foydalanuvchilar qisqa havolani bosmaydi. Mijozlarga yuboriladigan rasmiy xatlarda, shartnomada va moliyaviy mavzularda to‘liq manzil yoki o‘z domeningizdagi havola ishonchliroq. Brendli havola Growth rejasidan boshlanadi.

**Bepul reja kichik.** Oyiga 5 ta havola — bitta kichik kampaniyaga ham yetmaydi. Uchta banner, bio, Stories va Telegram uchun 5 dan ortiq havola kerak bo‘ladi.

**Chop etilgan QR — o‘zgarmas.** Banner chop etilgach, QR’ni almashtirib bo‘lmaydi. Bitly QR’lari rasmiy tavsifda “dynamic” deb yuritiladi, ya’ni manzilni keyin o‘zgartirish mumkin, lekin “Redirects” (qayta yo‘naltirish) soni rejaga bog‘liq: Core’da oyiga 5, Free’da yo‘q. Reja tugasa yoki akkaunt yo‘qolsa, chop etilgan QR nima bo‘lishini to‘lovdan oldin rasmiy qoidalardan tekshiring.

**Akkaunt va xavfsizlik.** Havola va QR bitta akkauntga bog‘langan: kirish ma’lumotini jamoada qo‘l bilan tarqatmang. Biznes akkauntlarini himoyalash haqida [Biznes akkaunt xavfsizligi](/blog/biznes-akkaunt-xavfsizligi/) maqolasida yozilgan.

**O‘zbekistondan foydalanish.** Rasmiy sahifa saytning O‘zbekistonda ochilishi, to‘lov usullari va til tanlovi haqida hech narsa yozmaydi. Hisob ochishdan oldin o‘zingiz sinab ko‘ring va pullik rejaga o‘tishdan oldin to‘lov ishlashiga ishonch hosil qiling.

## Bitly o‘rniga: UTM + GA4, Linktree, Taplink

Bitly yagona yo‘l emas. Maqsadga qarab tanlang:

| Mezon | Bitly | UTM + GA4 (havolasiz) | Linktree / Taplink |
|---|---|---|---|
| Asosiy vazifa | qisqa havola, QR, bosish soni | kelgan odam sayt ichida nima qilganini ko‘rish | bio’da bir nechta havola bitta sahifada |
| Qisqa manzil | ha | yo‘q (uzun manzil) | sahifa manzili qisqa |
| QR kod | ha, rejaga qarab limit | alohida QR generator kerak | ba’zi xizmatlarda bor, rasmiy sahifadan tekshiring |
| Sayt ichidagi harakat | yo‘q | ha (GA4) | cheklangan |
| Narx | bepul + pullik rejalar | bepul (GA4) | rejaga qarab, rasmiy sahifadan tekshiring |

Bio uchun havola sahifasini xohlasangiz, [Linktree nima](/blog/linktree-biznes-uchun/) va [Taplink nima](/blog/taplink-biznes-uchun/) maqolalariga qarang. Faqat o‘lchash kerak bo‘lsa, ko‘pincha UTM bilan GA4 yetadi, Bitly esa qisqa va qulay havola uchun qo‘shimcha.

## Bitly kimga kerak

- **Kerak:** offline reklamasi (banner, flayer, qadoq) bor va QR orqali natijani ko‘rmoqchi bo‘lgan biznes; Stories va bio’da ko‘p havola ishlatadigan SMM jamoasi.
- **Shart emas:** faqat Instagram’da ishlaydigan, sayti yo‘q, havolani bir marta qo‘yadigan kichik biznes — bepul QR generator yoki bio sahifasi yetadi.
- **Ehtiyot bo‘ling:** moliyaviy yoki rasmiy xatlarda qisqa havola ishonchni kamaytirishi mumkin.

## Savol-javob

### Bitly bepulmi?

Bepul reja bor: oyiga 5 ta havola va 2 ta QR kod, 2 ta bio-sahifa. Reja “With Ads” deb belgilangan. Kengroq analitika, UTM Builder va brendli havola pullik rejalarda. Aniq narxni bitly.com/pages/pricing sahifasidan o‘qing.

### Bitly qisqa havolasi muddati tugaydimi?

Rasmiy narxlar sahifasida “Link Expiration” (muddatni belgilash) alohida funksiya sifatida sanalgan, ya’ni muddat siz belgilaydigan sozlama. Bepul rejadagi havolalarning umri haqida sahifada alohida qoida ko‘rsatilmagan; muhim kampaniya oldidan Bitly yordam markazini tekshiring.

### Bitly bilan QR kodni qanday yasayman?

Akkauntga kiring, “QR Codes” bo‘limida uzun yoki qisqa havolani kiriting, dizaynni tanlang va PNG, JPEG yoki SVG formatida yuklab oling. Chop etish uchun SVG qulay. Bannerga qo‘yishdan oldin telefon bilan sinab ko‘ring.

### Bitly kerakmi, agar UTM bor bo‘lsa?

UTM kampaniyani aniqlaydi, Bitly esa uzun havolani qisqartirib, QR beradi va bosishni sanaydi. Ikkalasi bir-birini to‘ldiradi: UTM — GA4 uchun, Bitly — odamga qulay manzil uchun.

## Xulosa

Bitly kichik, aniq ishni yaxshi bajaradi: qisqa havola, QR va bosish soni. Uning kuchi — har bir joyga alohida havola berib, natijani solishtirish. Bepul reja bunga yetarli emas, shuning uchun avval 2–3 haftalik sinov kampaniyasi o‘tkazing va faqat kerak bo‘lsa pullik rejaga o‘ting. Banner, QR va onlayn reklamani birga hisoblab, qayerga pul sarflashni bilmoqchi bo‘lsangiz — Level Marketing’dan bepul audit so‘rang.

## Shu mavzuda yana

- [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/)
- [QR kod yaratish bepul: telefonda, Chrome va Canva orqali](/blog/qr-kod-yaratish/)
- [Linktree nima: Instagram bio uchun sahifa, narx va tuzilma](/blog/linktree-biznes-uchun/)
