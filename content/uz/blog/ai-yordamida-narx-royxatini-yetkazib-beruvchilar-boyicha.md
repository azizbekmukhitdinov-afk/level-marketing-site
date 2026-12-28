---
title: AI yordamida narx ro‘yxatini yetkazib beruvchilar bo‘yicha
description: AI yordamida narx ro‘yxatini yetkazib beruvchilar bo‘yicha solishtirish: birlikni tenglashtirish, umumiy tannarx formulasi, promptlar va so‘mdagi misol.
date: 2026-12-27
slug: ai-yordamida-narx-royxatini-yetkazib-beruvchilar-boyicha
type: article
tags: AI, yetkazib beruvchi, narx ro‘yxati, xarid
key: ai-yordamida-narx-royxatini-yetkazib-beruvchilar-boyicha
rubric: biznes
cohort: biz3
---

AI yordamida narx ro‘yxatini yetkazib beruvchilar bo‘yicha solishtirish — turli formatdagi prayslarni bitta jadvalga keltirib, har bir tovarning yetkazib kelingan tannarxini hisoblash. Model nomlarni moslaydi va farqlarni ko‘rsatadi, lekin yakuniy tanlovda sifat, muddat va shartlarni xaridor o‘zi baholaydi.

## Nima uchun oddiy taqqoslash adashtiradi

Eng past narxli qator har doim eng arzon taklif emas. Bir yetkazib beruvchi quti narxini, boshqasi dona narxini yozadi; biri yetkazishni narxga qo‘shadi, ikkinchisi alohida oladi. Shuning uchun solishtirishdan oldin hammasini bitta o‘lchovga keltirish kerak: bir dona yoki bir kilogramm, bir xil valyuta, soliq bilan yoki soliqsiz.

| Farq turi | Misol | Qanday tuzatiladi |
|---|---|---|
| Qadoq hajmi | 12 donalik va 20 donalik quti | narxni dona soniga bo‘ling |
| Valyuta | dollar va so‘m | bir xil sanadagi kurs bilan so‘mga o‘tkazing |
| Soliq | QQS bilan yoki usiz | bir xil asosga keltiring |
| Yetkazish | bepul yoki alohida | partiya xarajatini donaga bo‘ling |
| Minimal buyurtma | 5 quti yoki 50 quti | omborda turib qolish narxini hisobga oling |

Kurs uchun [Markaziy bank sahifasi](https://cbu.uz/uz/arkhiv-kursov-valyut/) mos manba; to‘lov qaysi kurs bo‘yicha bo‘lishini shartnomadan aniqlang.

## Umumiy tannarx formulasi

Bir dona tannarxi = (tovar summasi + yetkazish + boshqa xarajat − chegirma) ÷ sog‘lom dona soni. Shartli misol, bir xil idish uchun ikki taklif:

| Ko‘rsatkich | A yetkazib beruvchi | B yetkazib beruvchi |
|---|---|---|
| Quti narxi | 240 000 so‘m, 20 dona | 132 000 so‘m, 12 dona |
| Buyurtma | 10 quti = 200 dona | 17 quti = 204 dona |
| Tovar summasi | 2 400 000 so‘m | 2 244 000 so‘m |
| Yetkazish | 0 | 200 000 so‘m |
| Jami | 2 400 000 so‘m | 2 444 000 so‘m |
| Dona tannarxi | 12 000 so‘m | taxminan 11 980 so‘m |

B taklifi dona hisobida 20 so‘m arzon, lekin umumiy to‘lov 44 000 so‘m ko‘p, chunki dona soni ham ko‘p. Agar sizga 200 dona yetarli bo‘lsa, farq deyarli yo‘q va hal qiluvchi mezon muddat yoki to‘lov sharti bo‘ladi.

## AI ga beriladigan promptlar

Fayllarni yuklashdan oldin ustun nomlarini ko‘rsating va taxmin qilishni taqiqlang:

1. «Ikki praysdagi tovarlarni moslab chiq. Ishonchli moslik bo‘lmasa, “tekshirish kerak” deb belgilab, alohida ro‘yxat qil.»
2. «Har bir tovar uchun dona narxini hisobla. Qadoqdagi dona soni ko‘rsatilmagan bo‘lsa, taxmin qilma, so‘ra.»
3. «Yetkazish summasini buyurtma donalariga taqsimlab, yetkazib kelingan tannarxni ustun qil.»
4. «Muddat, to‘lov sharti va minimal buyurtmani alohida jadvalga chiqar. Farqlarni yoz, g‘olibni tanlama.»

Natija namunasi (shartli): «“Stakan 250 ml” — A: 1 200 so‘m, B: tekshirish kerak, chunki hajm 240 ml deb yozilgan».

## Level Marketing tajribasi: narx reklamaga ham ta’sir qiladi

Level Marketing — 3 yillik Toshkent agentligi, 25 dan ortiq mutaxassis va 200 dan ortiq loyiha. B2B va ishlab chiqarish bo‘yicha reklama kabinetlarimizda taxminan 37 000 dollarga 20 000 ga yaqin lid olingan, o‘rtacha 1,89 dollar; viloyatlarda 1,33, Toshkentda 2,18 dollar. Bu yo‘nalishda ko‘pincha forma emas, qo‘ng‘iroq tugmasi yaxshiroq ishlaydi. Yetkazib beruvchidan kelgan tannarx esa reklamada qancha to‘lay olishingizni belgilaydi: marja torayganda qimmat lid foyda qoldirmaydi. Shuning uchun xarid jadvalini yangilagach, reklama byudjetini ham qayta ko‘rishni maslahat beramiz. Ulgurji asbob savdosi bo‘yicha ochiq misol: [TEH keysi: elektr asboblari ulgurjichisi onlayn savdoga chiqdi — $0,51 dan 18 661 ta murojaat](/blog/keys-teh-elektr-asboblar/). Marja va reklama xarajatini birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

## Xatolarni qanday ushlash

Model nom o‘xshashligiga aldanib, turli o‘lchamdagi tovarlarni birlashtirishi mumkin. Har bir hisobdan uchta qatorni qo‘lda tekshiring va quyidagilarni qarang:

- artikul yoki shtrix-kod bo‘yicha moslik bormi;
- o‘lcham, rang va sinf bir xilmi;
- narx amal qilish sanasi o‘tmaganmi;
- yig‘indilar asl fayllar bilan mos keladimi.

Maxfiy shartnoma narxlarini tashqi xizmatga yuklashdan oldin kompaniya qoidasini va tarifdagi ma’lumot sozlamalarini tekshiring; yetkazib beruvchi nomini “A”, “B” deb almashtirish mumkin.

## Tanlovni rasmiylashtirish

Oxirgi jadvalga sana, manbalar va qaror sababini yozing. Narxni pasaytirish haqida gaplashishga tayyorlanayotganda [Narx bo‘yicha muzokara: chegirma o‘rniga almashinuv](/blog/narx-boyicha-muzokara/) maqolasi yordam beradi. Kerakli tovar miqdori va qachon buyurtma qilishni [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/) dan hisoblang. Prays shaklini tartibga solish uchun [Prays-list shabloni: xizmat, chakana va B2B uchun tuzilma](/blog/prays-list-shablon/) bor.

## Narxdan tashqari mezonlar

Ikki taklif tannarxi yaqin bo‘lsa, qaror boshqa mezonlarga o‘tadi. Ularni ham jadvalga qo‘shing va har biriga 1 dan 5 gacha baho bering. Bahoni AI emas, tovar bilan ishlagan xodim qo‘yadi.

| Mezon | Nimani so‘rash | Og‘irligi (misol) |
|---|---|---|
| Sifat namunasi | yig‘ma namuna, brak ulushi | 35 % |
| Yetkazish muddati | o‘rtacha va eng uzoq muddat | 25 % |
| To‘lov sharti | oldindan yoki keyin | 20 % |
| Qaytarish | brak qanday almashtiriladi | 20 % |

Shartli misol: A yetkazib beruvchi 4, 5, 3, 4 baho olsa, og‘irlikli ball 4 × 0,35 + 5 × 0,25 + 3 × 0,20 + 4 × 0,20 = 4,05. B 4, 3, 5, 3 olsa: 1,4 + 0,75 + 1,0 + 0,6 = 3,75. Narx teng bo‘lganda A afzal. Og‘irliklarni o‘z biznesingizga moslang: tez buziladigan mahsulotda muddat eng muhim bo‘lishi mumkin.

## Eski praysni yangisi bilan solishtirish

Bitta yetkazib beruvchining ikki sanadagi faylini yuklab, narxi o‘zgargan tovarlarni foiz bilan chiqarishni so‘rang. Formula: (yangi narx − eski narx) ÷ eski narx × 100. Masalan, 12 000 so‘mdan 13 200 so‘mga chiqqan tovar 10 % qimmatlashgan. O‘zgarish sababini yetkazib beruvchidan so‘rang va sotuv narxini marjaga qarab qayta hisoblang. Har bir faylni sanasi bilan arxivlang: muzokarada “o‘tgan oy qancha edi” savoliga aniq javob bo‘ladi.

## Savol-javob

### PDF yoki rasm ko‘rinishidagi praysni ham solishtirsa bo‘ladimi?
Bo‘ladi, lekin avval raqamlar to‘g‘ri o‘qilganini tekshiring. Skan sifati past bo‘lsa, xato ko‘payadi.

### Eng arzon taklifni AI tanlab bersinmi?
Yo‘q. U jadval tuzsin, tanlovni sifat namunasi, muddat va ishonchlilikni bilgan odam qiladi.

### Qanchalik tez-tez solishtirish kerak?
Asosiy tovarlar uchun har yangi prays kelganda va narx yoki kurs sezilarli o‘zgarganda.

## Xulosa

Avval birlik va shartlarni tenglashtiring, keyin modelga hisob qildiring va uch qatorni qo‘lda tekshiring. Tannarx o‘zgarsa, reklama rejasini ham qayta ko‘ring.

## Shu mavzuda yana

- [Prays-list shabloni: xizmat, chakana va B2B uchun tuzilma](/blog/prays-list-shablon/)
- [Narx bo‘yicha muzokara: chegirma o‘rniga almashinuv](/blog/narx-boyicha-muzokara/)
- [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/)
