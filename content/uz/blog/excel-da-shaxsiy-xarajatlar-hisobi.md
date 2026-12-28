---
title: Excel da shaxsiy xarajatlar hisobi: tayyor jadval
description: Excel da shaxsiy xarajatlar hisobi: toifalar, operatsiyalar jadvali, SUMIFS bilan oylik jamlanma, limit va diagramma — so‘mdagi misol bilan.
date: 2026-12-27
slug: excel-da-shaxsiy-xarajatlar-hisobi
type: article
tags: excel, xarajatlar, byudjet, jadval
key: excel-da-shaxsiy-xarajatlar-hisobi
rubric: biznes
cohort: biz3
---

Excel da shaxsiy xarajatlar hisobi uchun ikki varaq yetadi: birinchisida har bir xarajat bitta qator (sana, toifa, summa, izoh), ikkinchisida toifalar bo‘yicha oylik limit va haqiqiy sarf SUMIFS formulasi bilan jamlanadi. Kuniga bir daqiqa yozib borsangiz, oy oxirida pul qayerga ketgani ko‘rinadi.

## Operatsiyalar varag‘i

«Kirim-chiqim» varag‘i, A1:E5 (shartli misol):

| Sana | Tur | Toifa | Summa | Izoh |
|---|---|---|---|---|
| 01.12.2026 | Kirim | Maosh | 7 000 000 | |
| 02.12.2026 | Chiqim | Oziq-ovqat | 420 000 | bozor |
| 03.12.2026 | Chiqim | Transport | 60 000 | taksi |
| 05.12.2026 | Chiqim | Kommunal | 310 000 | elektr, gaz |

«Tur» va «Toifa» ustunlarini Data Validation orqali ro‘yxatdan tanlanadigan qiling, aks holda «ovqat» va «Ovqat» alohida yig‘iladi. Ctrl+T bilan jadvalni Table ko‘rinishiga keltiring.

## Oylik jamlanma

«Jamlanma» varag‘ida B1 ga oyning birinchi kunini yozing (01.12.2026):

`=SUMIFS('Kirim-chiqim'!$D:$D;'Kirim-chiqim'!$C:$C;A4;'Kirim-chiqim'!$A:$A;">="&$B$1;'Kirim-chiqim'!$A:$A;"<="&EOMONTH($B$1;0))`

Varaq nomida chiziqcha bor, shuning uchun u formulada bittalik qo‘shtirnoqqa olinadi. Jadval:

| Toifa | Limit | Sarf | Qoldiq |
|---|---|---|---|
| Oziq-ovqat | 2 400 000 | =SUMIFS(…) | =B4-C4 |
| Transport | 600 000 | =SUMIFS(…) | =B5-C5 |
| Kommunal | 500 000 | =SUMIFS(…) | =B6-C6 |
| Jamg‘arma | 700 000 | =SUMIFS(…) | =B7-C7 |

Qoldiq manfiy bo‘lsa, shartli format bilan qizil qiling: Home → Conditional Formatting → Less Than 0.

## Ko‘rinishli qilish

Toifa va Sarf ustunlarini belgilab, gorizontal ustunli diagramma qo‘ying — [diagramma yasash](/blog/excel-da-diagramma-va-grafik-yasash/) qadamlari alohida maqolada. Jamg‘arma foizi: =C7/SUMIFS(…kirim…). Ko‘rsatkich oydan-oyga o‘sayaptimi, shuni kuzating. Bank ilovasidagi ko‘chirmani CSV qilib yuklash mumkin bo‘lsa, qo‘lda yozish kamayadi.

## Level Marketing tajribasi: kichik summalar ham hisobda bo‘lsin

Level Marketing — Toshkentdagi marketing agentligi; 3 yildan beri ishlaymiz, Meta reklama kabinetlarida 700 ming dollardan ortiq byudjetni boshqarganmiz. Reklama hisobidan olingan eng muhim saboq shaxsiy pulga ham taalluqli: kichik summalar qo‘shilib katta bo‘ladi va faqat toifaga ajratilganda ko‘rinadi.

Masalan, kabinetlarimiz bo‘yicha asbob va elektronika do‘konlarida lid formasidagi bitta lid o‘rtacha 0,39 dollar — arzimasday. Lekin minglab lid sezilarli sarfga aylanadi. Shuning uchun hisobotda bitta birlik narxini ham, jami summani ham ko‘rsatishni maslahat beramiz. Kundalik kofe yoki taksida ham shunday.

Biznesingiz bo‘lsa, shaxsiy va biznes pulini alohida jadvalda yuritishni maslahat beramiz. Reklama xarajatlaringizni tekshirib chiqish uchun [bepul auditga yoziling](/ariza/).

Toifalarni o‘zgartirmasdan bir necha oy yuritsangiz, taqqoslash ancha ishonchli bo‘ladi.

## Odatni saqlab qolish

- Xarajatni to‘lagan zahoti yozing yoki chekni rasmga olib, kechqurun kiriting.
- Toifa 8–10 tadan oshmasin.
- Har yakshanba 5 daqiqalik ko‘rib chiqish qiling.
- Yirik yillik to‘lovlarni (sug‘urta, to‘y, ta’mir) oyga bo‘lib limitga kiriting.
- Faylda bank karta raqami, parol yoki SMS-kod saqlamang.

Ko‘p toifali byudjet tuzishda [byudjet tushunchasi va turlari](/blog/byudjet-nima/) foydali; sun’iy intellekt yordamida toifalash kerak bo‘lsa, [byudjet uchun neyroset](/blog/byudjet-uchun-neyroset/) maqolasini o‘qing.

## Limitni qanday belgilash

Birinchi oyda limit qo‘ymay, faqat yozib boring. Ikkinchi oydan har toifa uchun o‘tgan oy sarfini asos qiling va bitta-ikkita toifani kamaytiring, hammasini birdan emas. Shartli misol: daromad 7 000 000 so‘m.

| Guruh | Toifalar | Limit | Ulush |
|---|---|---|---|
| Majburiy | ijara, kommunal, transport | 3 100 000 | 44% |
| Kundalik | oziq-ovqat, ro‘zg‘or | 2 400 000 | 34% |
| Jamg‘arma | zaxira, maqsad | 700 000 | 10% |
| Erkin | ko‘ngilochar, sovg‘a | 800 000 | 11% |

Bu tavsiya emas, faqat jadval qanday ko‘rinishini ko‘rsatadi: ulushlar oilaga qarab butunlay boshqacha bo‘ladi.

## Kutilmagan xarajatlar

«Boshqa» toifasi 10% dan oshsa, uni bo‘ling: ichida takrorlanadigan sarf yashiringan bo‘ladi. Har oy takrorlanadigan obuna va to‘lovlarni alohida ro‘yxat qiling: =SUMIFS(D:D;C:C;"Obuna"). Ko‘pincha ishlatilmayotgan xizmat shu yerdan chiqadi.

## Oy yakuni

Oy tugagach, «Jamlanma» varag‘ini nusxalab, nomiga oyni yozing yoki B1 sanasini o‘zgartiring. Yillik ko‘rinish uchun Pivot Table: Insert → PivotTable, qatorlarga toifa, ustunlarga sana (oy bo‘yicha guruhlang), qiymatga summa. Bir qarashda qaysi oyda sarf sakragani ko‘rinadi. Sababini izohlar ustunidan topasiz: to‘y, ta’til, maktab mavsumi yoki isitish.

## Toifalar ro‘yxatini tuzish

Toifa ko‘p bo‘lsa yozish zerikarli, kam bo‘lsa natija foydasiz. Boshlash uchun shu ro‘yxat yetadi: oziq-ovqat, transport, uy-joy, kommunal va aloqa, sog‘liq, ta’lim, kiyim, ko‘ngilochar, yordam va sovg‘a, jamg‘arma. Ro‘yxatni alohida «Toifalar» varag‘ida saqlang va Data Validation manbasi qilib ko‘rsating: yangi toifa bir joyda qo‘shiladi.

## Maqsadli jamg‘arma

Aniq maqsad bo‘lsa, oyiga qancha ajratish kerakligini =ROUNDUP((B1-B2)/B3;-3) bilan chiqaring: B1 — kerakli summa, B2 — bor pul, B3 — oylar soni. Shartli misol: 6 000 000 kerak, 1 500 000 bor, 9 oy qoldi — oyiga 500 000 so‘m. Bu qatorni limitlar jadvaliga «Jamg‘arma» sifatida qo‘ying va maosh tushgan kuniyoq ajrating.

## Birinchi oydan keyin

Oy oxirida uch savolga javob bering: qaysi toifa kutilganidan katta chiqdi, qaysi sarfni takrorlamaslik mumkin edi va keyingi oyda nimani o‘zgartirasiz. Javobni «Jamlanma» varag‘ining pastiga bir-ikki qator qilib yozing. Keyingi oy yakunida shu qatorni o‘qib, va’da bajarilganini tekshiring. Bitta kichik o‘zgarish ko‘p rejadan foydaliroq.

Bir necha kun yozilmay qolsa, tashlab qo‘ymang: yirik sarflarni bank ko‘chirmasidan tiklab, bugungi sanadan davom eting.

Oilada ikki kishi yozsa, toifalar ro‘yxati bitta bo‘lsin va «Kim» ustunini qo‘shing.

## Savol-javob

### Telefonda yuritsa bo‘ladimi?

Ha, Excel yoki Google Sheets ilovasida yangi qator qo‘shish kifoya. Formulalar o‘zi hisoblaydi.

### Naqd pulni qanday hisobga olaman?

Naqd yechishni xarajat deb emas, alohida «o‘tkazma» deb belgilang, keyin har bir sarfni yozing.

### Qarzlar qayerda turadi?

Alohida varaqda: kimga, qancha, qachon qaytariladi. Aks holda oylik natija buziladi.

### Necha oy kuzatish kerak?

Kamida uch oy: bir oylik ma’lumotda tasodifiy xaridlar manzarani buzadi.

## Xulosa

Ikki varaq, o‘zgarmas toifalar va SUMIFS yetarli. Muhimi formula emas, har kuni yozish odati.

## Shu mavzuda yana

- [Byudjet nima: turlari, formulasi va namuna](/blog/byudjet-nima/)
- [Excel da diagramma va grafik yasash: tur tanlash va misol](/blog/excel-da-diagramma-va-grafik-yasash/)
- [Excel da ish vaqti va soatlarni hisoblash: formulalar](/blog/excel-da-ish-vaqti-va-soatlarni-hisoblash/)
