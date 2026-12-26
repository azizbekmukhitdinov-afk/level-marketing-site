---
title: Bank ko‘chirmasidagi xarajatlarni AI bilan turkumlash
description: Bank ko‘chirmasidagi xarajatlarni AI bilan turkumlash: maxfiy ustunlarni tozalash, moddalar ro‘yxati, tayyor prompt, Excel jamlanmasi va tekshiruv.
date: 2026-12-27
slug: bank-kochirmasidagi-xarajatlarni-ai-bilan-turkumlash
type: article
tags: xarajatlar, bank ko‘chirmasi, Excel, sun’iy intellekt
key: bank-kochirmasidagi-xarajatlarni-ai-bilan-turkumlash
rubric: biznes
cohort: biz3
---

Bank ko‘chirmasidagi xarajatlarni AI bilan turkumlash uchun ko‘chirmani Excel formatida yuklab olasiz, hisob raqami va ismlarni olib tashlaysiz, o‘zingizning xarajat moddalari ro‘yxatini berasiz va modeldan har bir to‘lovga modda hamda ishonch darajasini yozishni so‘raysiz. Shubhali qatorlarni qo‘lda tekshirib, keyin jamlaysiz.

## Turkumlashdan oldin moddalar ro‘yxati kerak

AI o‘zicha modda o‘ylab topsa, har oy boshqa nom chiqadi va oylarni solishtirib bo‘lmaydi. Shuning uchun 8–12 ta moddadan iborat doimiy ro‘yxat tuzing. Turlar haqida [xarajat turlari](/blog/xarajat-turlari/) maqolasida batafsil.

| Modda | Nima kiradi | Turi |
|---|---|---|
| Tovar xaridi | Yetkazib beruvchiga to‘lov | O‘zgaruvchan |
| Ijara | Do‘kon, ofis, ombor | Doimiy |
| Ish haqi va soliqlar | Xodimlar, budjetga to‘lov | Asosan doimiy |
| Reklama | Target, bloger, bosma | Boshqariladigan |
| Logistika | Yetkazib berish, yoqilg‘i | O‘zgaruvchan |
| Aloqa va dasturlar | Internet, obunalar | Doimiy |
| Bank xizmati | Komissiya, ekvayring | O‘zgaruvchan |
| Xarajat emas | O‘z hisoblar o‘rtasida o‘tkazma, qarz qaytarish | Alohida |

Oxirgi qator muhim: o‘z kartangizga o‘tkazma yoki kreditning asosiy qismini xarajatga qo‘shsangiz, foyda noto‘g‘ri chiqadi.

## Ko‘chirmani tayyorlash

- Bankingizning internet-banking yoki ilovasidan ko‘chirmani imkon bo‘lsa Excel yoki CSV da oling.
- Hisob raqami, karta raqami, STIR, jismoniy shaxslar ismini o‘chiring yoki “Yetkazib beruvchi 1” kabi kod qo‘ying.
- Sana, summa, to‘lov izohi va ID ustunlarini qoldiring.
- Kirim va chiqimni alohida ustunga ajrating.

Qaysi ma’lumotni umuman yubormaslik haqida: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## Tayyor prompt

`Quyida to‘lovlar: ID, izoh, summa. Har biriga faqat shu ro‘yxatdan bitta modda yoz: Tovar xaridi, Ijara, Ish haqi va soliqlar, Reklama, Logistika, Aloqa va dasturlar, Bank xizmati, Xarajat emas. Ishonch: yuqori, o‘rta yoki past. Tushunarsiz bo‘lsa "Aniqlash kerak" deb yoz, taxmin qilma. Natija: ID | modda | ishonch | sabab.`

Keyin ikkinchi so‘rov: `Ishonchi past va "Aniqlash kerak" qatorlarni alohida ro‘yxat qil va har biri uchun menga beriladigan savolni yoz.`

Kompaniya qoidasi bo‘lsa, uni promptga qo‘shing: masalan, “izohda ijara shartnomasi raqami bo‘lsa — Ijara”.

## Misol: bir oylik jamlanma (shartli misol)

| Modda | Summa, so‘m | Ulushi |
|---|---|---|
| Tovar xaridi | 62 000 000 | 62 % |
| Ijara | 12 000 000 | 12 % |
| Ish haqi va soliqlar | 16 000 000 | 16 % |
| Reklama | 6 000 000 | 6 % |
| Logistika | 2 500 000 | 2,5 % |
| Aloqa, dasturlar, bank | 1 500 000 | 1,5 % |
| Jami | 100 000 000 | 100 % |

Jamlanmani AI dan emas, Exceldan oling: `=SUMIF(C:C;"Reklama";D:D)` yoki pivot. Shunda arifmetik xato bo‘lmaydi. Ko‘chirmadagi chiqim jami bilan jamlanma va “Xarajat emas” summasi yig‘indisi teng chiqishi shart.

## Level Marketing tajribasi: reklama moddasini alohida yuriting

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, Meta kabinetlarida 600 000 dollardan ortiq boshqarilgan reklama byudjeti. Reklama xarajati boshqa to‘lovlar ichida yo‘qolmasligi kerak: kabinet bo‘yicha sarflangan summa va bankdan chiqqan pul har xil sanada ko‘rinishi mumkin. Shu sababli ikkalasini solishtirish uchun “kampaniya” yoki “kanal” ustunini saqlang.

Kabinetlarimiz bo‘yicha o‘rtacha lid narxi sohaga qarab keskin farq qiladi — masalan, klinika va tibbiyotda 0,49 dollar, B2B va ishlab chiqarishda 1,89 dollar. Sizda reklama moddasi alohida bo‘lsagina, o‘z lid narxingizni hisoblay olasiz: xarajatni arizalar soniga bo‘lasiz. Raqamlaringizni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/). Kichik amaliy tavsiya: reklama to‘lovlarini imkon qadar bitta karta yoki hisobdan qiling, shunda ko‘chirmada ular darhol ko‘rinadi va shaxsiy xaridlar bilan aralashib ketmaydi.

## Natijani tekshirish

1. Jami chiqim ko‘chirmadagi summaga tengligini tekshiring.
2. Eng katta 10 ta to‘lovni ko‘zdan kechiring — xato shu yerda qimmatga tushadi.
3. Ishonchi past qatorlarni hujjat bilan solishtiring.
4. Bir xil yetkazib beruvchi har oy bir moddaga tushayotganini filtr bilan ko‘ring.
5. Hal qilingan qatorlarni “izoh so‘zi — modda” lug‘atiga qo‘shing.

Lug‘at to‘lgan sari AI ga kam ish qoladi: ko‘p to‘lovni formula o‘zi turkumlaydi. Soliq hisobi uchun esa buxgalteringiz tasniflashi asos bo‘ladi, bu jadval boshqaruv hisobi uchun.

## Izoh so‘zlari lug‘ati: AI ni asta-sekin formulaga almashtirish

Birinchi oyda model taklif qilgan va siz tasdiqlagan qarorlarni alohida varaqqa yozing. Bu lug‘at keyingi oylarda qatorlarning katta qismini o‘zi turkumlaydi.

| Izohdagi so‘z | Modda | Eslatma |
|---|---|---|
| ijara | Ijara | Uy ijarasi bo‘lsa, biznesga aloqasini tekshiring |
| elektr, gaz, suv | Ijara yoki alohida “Kommunal” | Ro‘yxatda modda ochsangiz, aniqroq |
| reklama, target | Reklama | Valyutadagi to‘lovda so‘mga o‘girilgan summani oling |
| komissiya | Bank xizmati | Har oy tekshirib boring |
| qarz, kredit | Aniqlash kerak | Foiz va asosiy qarzni ajrating |

Excelda lug‘atni qo‘llash uchun izohda so‘z bor-yo‘qligini `=ISNUMBER(SEARCH("ijara";B2))` bilan tekshirib, `IFS` funksiyasiga qo‘yish mumkin. Lug‘atda topilmagan qatorlargina AI ga yuboriladi: maxfiy ma’lumot kamroq chiqadi va tekshiruv hajmi qisqaradi.

## Jamlanmadan qanday xulosa chiqarish kerak

Turkumlash o‘zi maqsad emas. O‘tgan oy bilan solishtirib, quyidagi savollarga javob yozing.

- Qaysi modda ulushi tushumga nisbatan tez o‘sdi?
- Qaysi muntazam to‘lov endi ishlatilmayotgan xizmatga ketyapti?
- Sotuv bo‘lmagan oyda ham to‘lanadigan doimiy xarajat qancha?
- “Aniqlash kerak” qatorlari kamayyaptimi?

Oxirgi savolga javob “yo‘q” bo‘lsa, to‘lov izohini yozish qoidasini o‘zgartiring: nima uchun va kim uchun to‘langani bir qatorda ko‘rinsin. Javoblarni jadval ostiga qisqa izoh qilib yozib qo‘ying, keyingi oy shu izohga qaytasiz.

Naqd xarajatlar ko‘chirmada ko‘rinmaydi, shuning uchun ularni alohida kassa daftaridan yoki forma orqali yig‘ib, oxirida shu jadvalga qo‘shing. Aks holda jamlanma haqiqiy xarajatdan kichik chiqadi va foyda bor deb o‘ylab qolasiz.

## Savol-javob

### ChatGPT ga butun ko‘chirmani yuklasam bo‘ladimi?

Maxfiy ustunlarsiz va kompaniya ruxsati bilan. Bank ma’lumoti sir hisoblanadi, ehtiyot bo‘ling.

### AI turkumlashda qanchalik aniq?

Izoh tushunarli bo‘lsa yaxshi ishlaydi, qisqa yoki umumiy izohda adashadi. Shuning uchun ishonch darajasini so‘rang.

### Kirim tushumlarini ham turkumlash kerakmi?

Ha, savdo tushumi, qarz va o‘z pulingizni ajratsangiz, pul oqimi aniq ko‘rinadi.

### Qancha vaqtda bir qilish kerak?

Operatsiya ko‘p bo‘lsa har hafta, kichik biznesda oyiga bir marta.

## Xulosa

Doimiy moddalar ro‘yxati, tozalangan ko‘chirma va formulada jamlash — ishonchli boshqaruv hisobining uch tayanchi. Tayyor shablon [xarajatlar jadvali namunasida](/blog/xarajatlar-jadvali-namuna/).

## Shu mavzuda yana

- [Xarajat turlari: doimiy, o‘zgaruvchan va boshqalar](/blog/xarajat-turlari/)
- [Xarajatlar jadvali namuna: ustunlar va formulalar](/blog/xarajatlar-jadvali-namuna/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
