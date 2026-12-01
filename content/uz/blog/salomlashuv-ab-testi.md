---
title: Xabarlar reklamasida salomlashuvni A/B test qilish: 6 qadam
description: Salomlashuvni A/B test qilish: bitta kreativ va ikki xil birinchi xabar bilan maqsadli suhbat ulushini solishtirish — 6 qadam, gipotezalar va hisob jadvali.
date: 2026-12-01
slug: salomlashuv-ab-testi
type: article
tags: target reklama, instagram direct, ab test, xabarlar reklamasi
key: salomlashuv-ab-testi
rubric: target
---

Direct’ga yozdiradigan reklamada odatda kreativ va auditoriyani sinashadi, lekin odam tugmani bosgandan keyin ko‘radigan **birinchi xabarni** hech kim tekshirmaydi. Holbuki aynan salomlashuv va tayyor savollar kim yozishini, nima deb yozishini va menejer suhbatni qayerdan boshlashini belgilaydi. Bu maqolada salomlashuvni A/B test qilishni ko‘rib chiqamiz: kreativ bir xil, birinchi xabar ikki xil, o‘lchov esa suhbat narxi emas, maqsadli suhbat ulushi.

## Birinchi xabar nega natijaga ta’sir qiladi

Odam «Xabar yuborish» tugmasini bosganda Direct, Messenger yoki WhatsApp ochiladi va unda reklama beruvchi oldindan tayyorlagan **xabar shabloni** turadi. Odam shu shablondagi savollardan birini bosadi yoki o‘zi yozadi. Demak, shablon uch narsani hal qiladi:

- **Kim yozadi.** «Salom! Narxini bilsam bo‘ladimi?» degan bitta tugma qiziquvchilarni ham bir bosishda yozdiradi. «Qaysi xona uchun mebel kerak?» degan savol esa aniq ehtiyoji borlarni ajratadi.
- **Nima deb yozadi.** Tayyor savol bosilganda menejer mijoz nima istashini darhol biladi va umumiy «salom»dan keyin uch marta qayta so‘ramaydi.
- **Suhbat qanchalik tez boshlanadi.** Shablonda avtomatik javob bo‘lsa, odam menejer yozguncha ham ma’lumot oladi.

Shuning uchun bir xil kreativ va bir xil auditoriyada salomlashuvni almashtirish suhbatlar sonini ham, ularning sifatini ham o‘zgartirishi mumkin. Buni taxmin bilan emas, test bilan bilish kerak.

## Xabar shabloni nimadan iborat

Meta’ning dasturchilar uchun hujjatida salomlashuv, tayyor savollar (icebreakers) va avtomatik to‘ldiriladigan xabar bitta `page_welcome_message` maydonida, reklama kreativi ichida sozlanishi aytilgan ([Meta for Developers: Ads that Click to Messenger](https://developers.facebook.com/documentation/business-messaging/messenger-platform/ads)). Bu muhim: shablon e’lonning bir qismi, ya’ni ikki xil shablon — bu ikki xil e’lon.

| Element | Nima qiladi | Hujjatdagi cheklov |
|---|---|---|
| Salomlashuv matni | Chat ochilganda odam birinchi ko‘radigan gap | 300 belgidan oshmasligi kerak |
| Tayyor savollar | Bir bosishda yuboriladigan tugmalar | Savol sarlavhasi — 80 belgigacha |
| Savolga avtomatik javob | Tugma bosilganda darhol keladigan javob | 300 belgigacha |
| Avto-to‘ldirish matni | Odam o‘zi yozadigan maydonga qo‘yiladigan tayyor gap | Shablon sozlanmasa, Meta standart matn qo‘yadi |

Ads Manager’da bu bo‘lim e’lon darajasida, «Xabar shabloni» (Message template) deb ataladi. Interfeys tez-tez yangilanadi, shuning uchun aniq tugma nomlarini o‘z kabinetingizda tekshiring.

## Nimani test qilish mumkin: 5 gipoteza

Bitta testda bitta narsani o‘zgartiring. Quyida — xabarlar reklamasi uchun eng foydali gipotezalar va har biriga nisha bo‘yicha namuna.

| Gipoteza | A variant | B variant | Kim uchun |
|---|---|---|---|
| Ochiq yoki aniqlovchi savol | «Narxini bilsam bo‘ladimi?» | «Oshxona yoki yotoqxona mebeli kerakmi?» | Mebel do‘koni |
| Narx tugmasi bor yoki yo‘q | Savollar ichida «Narxi qancha?» bor | Uning o‘rnida «Qaysi o‘lcham kerak?» | Mebel, maishiy texnika |
| Avtomatik javob bor yoki yo‘q | Tugma bosilganda faqat menejer javobi | Tugma bosilganda qisqa javob va keyingi savol | Klinika, o‘quv markazi |
| Savollar soni | 2 ta tugma | 4 ta tugma | Har qanday nisha |
| Salomlashuv uzunligi | Bitta qisqa gap | Taklif va ish vaqti bilan 2–3 gap | Klinika, xizmatlar |

Qaysi gipotezadan boshlash kerak? Agar menejerlar «narxini so‘rab, keyin yo‘qolib qoladi» deb shikoyat qilsa — birinchi va ikkinchi gipotezadan. Agar suhbatlar ko‘p, lekin javob kechikadi — avtomatik javobdan. Suhbatlar umuman kam bo‘lsa, muammo ko‘pincha shablonda emas, kreativda: avval [kreativlarni A/B test qiling](/blog/kreativlar-ab-test/).

### Shartli misol: o‘quv markazi uchun ikki variant

*Shartli misol, raqamlarsiz — faqat shablon matni.*

- **A variant.** Salomlashuv: «Assalomu alaykum! Kurslarimiz haqida savolingiz bo‘lsa, yozing.» Tugmalar: «Narxi qancha?», «Qachon boshlanadi?».
- **B variant.** Salomlashuv: «Assalomu alaykum! Sizga mos guruhni topamiz.» Tugmalar: «Bolam uchun (7–12 yosh)», «O‘zim uchun», «Bepul sinov darsi».

B variant birinchi bosishdayoq kim o‘qimoqchi ekanini aytadi. Lekin u kamroq suhbat berishi mumkin — shuning uchun test kerak.

## Salomlashuvni A/B test qilish: 6 qadam

### 1-qadam. Maqsad va o‘lchovni oldindan yozing

Testdan oldin bir qatorda yozib qo‘ying: «B variant maqsadli suhbat ulushini oshiradi, suhbat narxi esa juda qimmatlashmaydi». Asosiy ko‘rsatkich — **maqsadli suhbat ulushi**, ya’ni barcha suhbatlardan nechtasi sizning mezonlaringizga to‘g‘ri keldi. Mezonlar yozma bo‘lishi shart: buni [maqsadli suhbat mezonlari](/blog/maqsadli-suhbat-mezonlari/) maqolasida jadval bilan tushuntirganmiz.

### 2-qadam. Kreativ va auditoriyani bir xil qiling

Ikkala e’londa rasm yoki video, matn, sarlavha, auditoriya, joylashuv va byudjet bir xil. Faqat xabar shabloni farq qiladi. Kreativ ham o‘zgarsa, natija nimadan kelganini bilolmaysiz.

### 3-qadam. Testni Ads Manager’da yig‘ing

Ads Manager’dagi A/B test vositasida o‘zgaruvchi sifatida auditoriya, kreativ, joylashuv va boshqalarni tanlash mumkin. Alohida «xabar shabloni» o‘zgaruvchisi yo‘q, lekin shablon kreativning bir qismi bo‘lgani uchun uni **kreativ** o‘zgaruvchisi orqali sinaysiz: e’lonni nusxalab, nusxada faqat shablonni almashtirasiz. Bu usulda Meta auditoriyani ikkiga bo‘ladi va bir odam ikkala variantni ko‘rmaydi.

Agar A/B test vositasi sizning kabinetingizda bu kampaniya uchun ochilmasa, ikki bir xil reklama to‘plami yarating: bir xil auditoriya, bir xil kunlik byudjet, har birida bittadan e’lon. Bu sof test emas (auditoriyalar kesishadi), lekin taxmindan yaxshiroq. Bitta reklama to‘plamida ikki e’lonni qoldirmang: algoritm tezda bittasiga ko‘proq pul beradi va taqqoslash buziladi.

### 4-qadam. E’lonlarni aniq nomlang

E’lon nomida variant ko‘rinsin: `mebel_dekabr_shablon-A_ochiq`, `mebel_dekabr_shablon-B_xona`. Menejer suhbat qaysi e’londan kelganini Direct’dagi reklama belgisidan yoki botdagi manbadan ko‘radi va CRM’ga yozadi. Bu belgilashsiz test natijasini faqat kabinet raqamlari bo‘yicha o‘qiysiz — bu esa sotuvni ko‘rsatmaydi.

### 5-qadam. Yetarli suhbat to‘planguncha kuting

Har bir variantda kamida bir necha o‘nlab suhbat bo‘lmaguncha xulosa chiqarmang va testni hafta kunlari ta’sirini tekislash uchun kamida 7 kun yuriting. Qancha suhbat kerakligini oldindan hisoblash uchun [test uchun tanlama hajmi](/blog/test-uchun-tanlama-hajmi/) maqolasidagi jadvaldan foydalaning. Test davomida byudjetni, auditoriyani va menejerlar smenasini o‘zgartirmang.

### 6-qadam. G‘olibni tanlang va keyingi gipotezaga o‘ting

G‘olib — bu eng arzon suhbat emas, balki **maqsadli suhbat** va iloji bo‘lsa **sotuv** narxi pastroq variant. G‘olib shablonni barcha e’lonlarga qo‘ying va keyingi gipotezani sinang. Natijalarni test jurnaliga yozib boring: sana, gipoteza, variantlar, raqamlar, qaror.

## Nima bilan o‘lchash: maqsadli suhbat ulushi

Kabinet sizga «boshlangan suhbatlar» va bitta suhbat narxini ko‘rsatadi. Salomlashuv testida bu yetarli emas, chunki aniqlovchi savollar suhbatlar sonini kamaytirib, sifatini oshirishi mumkin. Shuning uchun har bir variant uchun to‘rt raqam kerak:

| Ko‘rsatkich | Qayerdan olinadi | Formula |
|---|---|---|
| Suhbatlar soni | Ads Manager | — |
| Maqsadli suhbatlar | CRM, menejer belgisi | — |
| Maqsadli suhbat ulushi | Hisob | maqsadli ÷ barcha suhbatlar × 100% |
| Maqsadli suhbat narxi | Hisob | sarflangan pul ÷ maqsadli suhbatlar |

### Shartli misol: mebel do‘koni

*Shartli misol — raqamlar tushuntirish uchun o‘ylab topilgan.* Har bir variantga 100 dollardan sarflandi.

| | A: «Narxini bilsam bo‘ladimi?» | B: «Qaysi xona uchun mebel kerak?» |
|---|---|---|
| Suhbatlar | 80 | 60 |
| Bitta suhbat narxi | 1,25 $ | 1,67 $ |
| Maqsadli suhbatlar | 24 | 30 |
| Maqsadli suhbat ulushi | 30% | 50% |
| Maqsadli suhbat narxi | 4,17 $ | 3,33 $ |

Kabinet bo‘yicha A g‘olib: suhbat arzonroq. Lekin maqsadli suhbat B’da arzonroq, menejer esa unda bo‘sh suhbatlarga kamroq vaqt sarflaydi. Agar sotuvlar ham kuzatilsa, yakuniy qarorni sotuv narxi bo‘yicha qiling — bu zanjirni [xabarlar kampaniyasini baholash](/blog/xabarlar-kampaniyasini-baholash/) maqolasida bosqichma-bosqich ko‘rsatganmiz.

## Javob tezligini nazorat qiling

Salomlashuv testi menejerlar ishiga bog‘liq. Agar A variant suhbatlari kunduzi, B variant suhbatlari esa kechasi ko‘proq kelsa va kechasi hech kim javob bermasa, B yutqazadi — shablon tufayli emas, javob kechikkani uchun. Shuning uchun test davomida:

- har ikki variant suhbatlariga bir xil menejerlar javob bersin;
- birinchi javob vaqtini variant bo‘yicha alohida qarang;
- kechasi kelgan suhbatlar uchun avtomatik javob ikkala variantda bir xil bo‘lsin (agar aynan avtomatik javobni sinamayotgan bo‘lsangiz).

Direct’dagi javob muddatlari haqida batafsil — [Direct’ga yo‘naltiruvchi reklama: 7 kunlik oyna](/blog/directga-reklama-7-kunlik-oyna/) maqolasida.

## 6 ta ko‘p uchraydigan xato

1. **Bir vaqtda kreativ va shablonni almashtirish.** Natija nimadan kelgani noma’lum qoladi.
2. **G‘olibni suhbat narxi bo‘yicha tanlash.** Arzon suhbatlar ko‘pincha «shunchaki narx so‘raganlar»dir.
3. **Menejer belgisisiz test.** CRM’da manba va maqsadli belgisi bo‘lmasa, sifatni o‘lchab bo‘lmaydi.
4. **2–3 kunda to‘xtatish.** Hafta kunlari va menejerlar smenasi natijani kuchli silkitadi.
5. **Tayyor savolga noto‘g‘ri javob.** Tugma «Bepul sinov darsi» desa-yu, menejer narx yuborsa, odam ishonchini yo‘qotadi. Har bir tugmaga menejer uchun tayyor javob yozing.
6. **Juda uzun salomlashuv.** Chat oynasida birinchi gap qisqa bo‘lishi kerak; 300 belgilik cheklov — maksimum, maqsad emas.

## Savol-javob

**Salomlashuvni A/B test qilish uchun qancha byudjet kerak?**
Byudjet emas, suhbatlar soni muhim. Hozirgi suhbat narxingizni har bir variantga kerakli suhbatlar soniga ko‘paytiring — bu taxminiy test byudjeti bo‘ladi.

**Instagram, Messenger va WhatsApp uchun bitta shablon ishlaydimi?**
Shablon reklama kreativida sozlanadi, lekin har bir messenjerda imkoniyatlar biroz farq qiladi. Testni bitta yo‘nalishda o‘tkazing, masalan faqat Instagram Direct, aks holda natijalar aralashib ketadi.

**Testdan keyin g‘olib shablonni eski e’lonlarga qo‘ysam bo‘ladimi?**
Ha, lekin e’lonni tahrirlash uni qayta o‘rganishga yuborishi mumkin. Ko‘pincha yangi e’lon sifatida qo‘shib, eskisini to‘xtatish qulayroq.

**Bot ulangan bo‘lsa, test qanday o‘tkaziladi?**
Bot birinchi xabarni o‘zi yuborsa, sinaladigan narsa — botning birinchi savoli. Botda har bir e’lon uchun alohida boshlanish yo‘lini sozlang va manbani CRM’ga yozdiring.

**Shablon testi qachon ma’nosiz?**
Haftasiga bir necha suhbat keladigan kichik kabinetda test haftalab cho‘ziladi. Bunday holda shablonni mantiq bilan tanlang va vaqtingizni kreativ testiga sarflang.

## Xulosa

Xabarlar reklamasida birinchi xabar — bu reklama va sotuv o‘rtasidagi ko‘prik. Kreativni o‘zgartirmasdan, faqat salomlashuv va tayyor savollarni sinab, siz kim yozishini va menejer suhbatni qayerdan boshlashini boshqarasiz. Asosiy qoida — g‘olibni suhbat narxi bo‘yicha emas, maqsadli suhbat va sotuv narxi bo‘yicha tanlash. Level Marketing’da xabarlar reklamasini ishga tushirganda shablonni ham kreativ kabi test rejasiga kiritamiz va natijani CRM’dagi maqsadli suhbatlar bo‘yicha o‘qiymiz.

## Shu mavzuda yana

- [Xabarlar kampaniyasini baholash: suhbat narxidan sotuv narxigacha](/blog/xabarlar-kampaniyasini-baholash/)
- [Instant forma yoki Direct'ga xabar: qaysi biri ko‘proq sotuv olib keladi](/blog/instant-forma-yoki-xabarlar/)
- [Reklama kreativlari uchun A/B test: qanday o‘tkaziladi](/blog/kreativlar-ab-test/)
