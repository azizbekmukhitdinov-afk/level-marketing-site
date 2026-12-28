---
title: NPV nima: sof joriy qiymat formulasi va so‘mda misol
description: NPV nima va qanday hisoblanadi: formula, so‘mdagi to‘liq misol, diskont stavkasini tanlash, Excel funksiyasi va qaror qabul qilish jadvali.
date: 2026-12-25
slug: npv-nima
type: article
tags: NPV, investitsiya tahlili, biznes, moliya
key: npv-nima
rubric: biznes
cohort: biz
---

NPV (sof joriy qiymat) — loyihadan kutilayotgan kelajakdagi pul tushumlarini bugungi qiymatga keltirib, ulardan boshlang‘ich sarmoyani ayirib chiqilgan summa. NPV noldan katta bo‘lsa, loyiha siz talab qilgan daromaddan ortig‘ini beradi; noldan kichik bo‘lsa, pulni boshqa joyga qo‘ygan ma’qul.

## NPV formulasi qanday o‘qiladi

Formula har yilgi sof pul oqimini diskontlab qo‘shadi va sarmoyani ayiradi:

NPV = CF1 / (1 + r) + CF2 / (1 + r)² + … + CFn / (1 + r)ⁿ − I0

| Belgi | Ma’nosi | Qayerdan olinadi |
|---|---|---|
| CF | Yillik sof pul oqimi | Tushum minus to‘lovlar va soliqlar |
| r | Diskont stavkasi | Muqobil daromad va tavakkal |
| n | Yillar soni | Uskuna yoki loyiha muddati |
| I0 | Boshlang‘ich sarmoya | Xarid, ta’mir, aylanma mablag‘ |

Foyda va pul oqimi bir narsa emas: nasiyaga sotilgan tovar foydada ko‘rinadi, ammo hisobga hali kelmagan bo‘ladi. Bu farqni [pul oqimi hisoboti](/blog/pul-oqimi-hisoboti/) maqolasida ko‘rish mumkin.

## NPV misoli: nonvoyxonaga yangi liniya

Shartli misol: tadbirkor 220 mln so‘mga qo‘shimcha liniya olmoqchi. U uch yilda mos ravishda 100, 120 va 140 mln so‘m sof pul keltiradi, talab qilingan daromad esa yiliga 24%.

| Yil | Pul oqimi, mln so‘m | Bo‘luvchi (1,24ⁿ) | Bugungi qiymat, mln so‘m |
|---|---|---|---|
| 1 | 100 | 1,2400 | 80,6 |
| 2 | 120 | 1,5376 | 78,0 |
| 3 | 140 | 1,9066 | 73,4 |
| Jami | 360 | — | 232,1 |

NPV = 232,1 − 220 = **12,1 mln so‘m**. Qog‘ozda 140 mln so‘m ortiqcha pul ko‘rinadi (360 − 220), lekin vaqt va tavakkalni hisobga olganda zaxira atigi 12 mln. Sotuv rejadan ozgina past bo‘lsa, loyiha chiziq ostiga tushadi.

## Diskont stavkasi qanday tanlanadi

Stavka — shu pulni boshqa, xavfi o‘xshash joyda ishlatganda oladigan daromadingiz. Tayanch nuqta sifatida kredit foizingiz yoki omonat daromadini oling va biznes tavakkali uchun ustama qo‘shing. Markaziy bankning asosiy stavkasi 2026-yil dekabr holatiga [yillik 14%](https://cbu.uz/uz/monetary-policy/publications/press-releases/5204267/), biroq bu tadbirkor uchun tayyor diskont stavkasi emas: tijorat kreditlari odatda boshqacha narxlanadi.

Yuqoridagi misolda stavka NPV’ni keskin o‘zgartiradi: 14% da 54,6 mln, 20% da 27,7 mln, 30% da esa −8,3 mln so‘m. Shuning uchun bitta raqam emas, uchta ssenariy hisoblang.

## Level Marketing tajribasi: pul oqimi prognozini reklama raqamlaridan boshlash

NPV’ning eng zaif joyi — tushum prognozi: u ko‘pincha «bozor katta» degan taxminga quriladi. Level Marketing — Toshkentdagi marketing agentligi, biz 3 yildan beri ishlaymiz va 200 dan ortiq loyiha o‘tkazganmiz. Meta reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi sohaga qarab juda farq qiladi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Mebel va interyer | $4,39 |

Bular reklama ko‘rsatkichlari, sotuv emas. Ammo ular prognozga pastdan hisoblash usulini beradi: nechta lid kerak, lidlarning qanchasi xaridga aylanadi va buning reklama xarajati qancha. Bizning maslahat: liniya yoki filial uchun NPV hisoblashdan oldin kichik test reklamasini yuriting va haqiqiy lid narxini jadvalga qo‘ying. Sohangiz bo‘yicha boshlang‘ich nuqtani aniqlash uchun [bepul auditga yozilishingiz](/ariza/) mumkin.

## NPV va IRR, qoplanish muddati farqi

NPV pulda javob beradi, [IRR](/blog/irr-nima/) foizda, qoplanish muddati esa vaqtda. Har biri boshqa savolga javob beradi.

| Ko‘rsatkich | Savol | Kamchiligi |
|---|---|---|
| NPV | Qancha qiymat qo‘shiladi? | Stavkaga sezgir |
| IRR | Loyiha necha foiz beradi? | Loyiha hajmini ko‘rsatmaydi |
| Qoplanish muddati | Pul qachon qaytadi? | Keyingi tushumlarni hisoblamaydi |

Ikki loyiha orasida tanlayotganda, odatda NPV kattaroq bo‘lgani afzal, chunki u qo‘shiladigan pulni ko‘rsatadi.

## Excel’da NPV qanday hisoblanadi

Excel va Google Sheets’da NPV funksiyasi bor, lekin u birinchi summani bir davr keyin kelgan deb oladi. Shu sababli boshlang‘ich sarmoyani funksiya ichiga qo‘ymang:

=NPV(24%; B2:D2) − A2

Bu yerda A2 — sarmoya (220), B2:D2 — uch yillik oqim. Ba’zi sozlamalarda ajratuvchi vergul bo‘ladi. Diskontlash mantig‘i esa [diskontlash nima](/blog/diskontlash-nima/) maqolasida bosqichma-bosqich tushuntirilgan.

## NPV hisoblash uchun nusxa olinadigan shablon

Qarordan oldin quyidagi jadvalni to‘ldiring; har bir qator alohida tekshiriladigan taxmin bo‘lsin.

| Qator | Nimani yozasiz | 1-yil | 2-yil | 3-yil |
|---|---|---|---|---|
| Sotuv | Dona × o‘rtacha narx | | | |
| O‘zgaruvchan xarajat | Xomashyo, yetkazish | | | |
| Doimiy xarajat | Ijara, ish haqi, reklama | | | |
| Soliq | Buxgalter bergan baho | | | |
| Sof oqim | Sotuv minus xarajat va soliq | | | |

Shablonni to‘ldirgach, uch narsani tekshiring. Birinchisi, aylanma mablag‘: yangi liniya xomashyo zaxirasi va nasiyaga sotilgan tovar uchun ham pul talab qiladi, uni I0 ga qo‘shmasangiz, NPV sun’iy ravishda yuqori chiqadi. Ikkinchisi, ishga tushish davri: birinchi oylarda quvvat to‘liq ishlamaydi, shuning uchun birinchi yil tushumini past oling. Uchinchisi, o‘rnini bosish effekti: yangi liniya eski mahsulot sotuvini kamaytirsa, faqat qo‘shimcha pul oqimini hisoblang.

## Qaror qabul qilishda tez-tez uchraydigan xatolar

Eng ko‘p xato — foydani pul oqimi o‘rnida ishlatish va sarmoyadan ta’mir, o‘rnatish, o‘qitish xarajatlarini tushirib qoldirish. Ikkinchi xato — loyiha muddatini uskunaning xizmat muddatidan uzun qilib olish. Uchinchisi — bitta optimistik ssenariy bilan cheklanish. Pessimistik variantda sotuvni, masalan, 20 foizga kamaytirib ko‘ring (bu shartli misol) va NPV ishorasi o‘zgaradimi, kuzating. Ishora o‘zgarsa, avval shu taxminni bozorda sinab ko‘ring.

## Savol-javob

### NPV nolga teng bo‘lsa, nima qilish kerak?
Loyiha aynan talab qilingan daromadni beradi, ortiqcha zaxira yo‘q. Strategik sabab bo‘lmasa, shartlarni yaxshilang yoki boshqa variant qidiring.

### NPV faqat katta korxonalar uchunmi?
Yo‘q. Ikkinchi do‘kon, yangi uskuna yoki franshiza olishda ham uch qatorli jadval yetarli. Aniqlik pul oqimi taxminining halolligiga bog‘liq.

### Inflyatsiyani qanday hisobga olaman?
Pul oqimi va stavka bir xil asosda bo‘lsin: ikkalasi ham inflyatsiya bilan yoki ikkalasi ham inflyatsiyasiz. Aralashtirish natijani buzadi.

### Loyiha oxirida uskuna sotilsa-chi?
Kutilayotgan sotuv summasini oxirgi yil oqimiga qo‘shing va soliqni ayiring. Ehtiyot bo‘lish uchun past bahoni oling.

## Xulosa

NPV kelajak pulini bugungi pul bilan solishtirishga majbur qiladi. Uch ssenariy tuzing, sarmoyaga aylanma mablag‘ni ham kiriting va tushum prognozini haqiqiy sotuv ma’lumotiga tayantiring. Talab reklamadan keladigan bo‘lsa, [bepul audit](/ariza/) orqali lid narxi taxminini tekshirib oling.

## Shu mavzuda yana

- [Investitsiya nima: turlari, ROI formulasi va misol](/blog/investitsiya-nima/)
- [Biznes reja namuna: 10 bo‘lim va to‘ldirilgan misol](/blog/biznes-reja-namuna/)
- [Zararsizlik nuqtasi: dona va so‘mda hisoblash, reklama byudjeti](/blog/zararsizlik-nuqtasi/)
