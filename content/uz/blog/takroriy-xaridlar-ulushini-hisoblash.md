---
title: Takroriy xaridlar ulushini hisoblash: formula va misol
description: Takroriy xaridlar ulushini hisoblash: formula, buyurtmalar jadvalidan hisoblash, Sheets formulasi, so‘mdagi misol, nisha bo‘yicha davr tanlash va oshirish yo‘llari.
date: 2026-12-27
slug: takroriy-xaridlar-ulushini-hisoblash
type: article
tags: takroriy xarid, sotuv metrikalari, Google Sheets, mijozlar
key: takroriy-xaridlar-ulushini-hisoblash
rubric: sotuv
cohort: biz3
---

Takroriy xaridlar ulushi — tanlangan davrda ikki va undan ko‘p marta xarid qilgan mijozlarning barcha xaridorlarga nisbati. Formula: ikki va undan ko‘p xarid qilganlar ÷ jami xaridorlar × 100. Masalan, 600 xaridordan 150 nafari qayta kelgan bo‘lsa, ulush 25 foiz.

## Formulasi va uchta yaqin ko‘rsatkich

Ko‘rsatkich odamlarni sanaydi, buyurtmalarni emas. Shu sababli uni boshqa raqamlar bilan adashtirmang.

| Ko‘rsatkich | Formula | Misolda (600 xaridor, 840 buyurtma, 150 qaytgan) |
|---|---|---|
| Takroriy xaridorlar ulushi | qaytgan ÷ jami xaridor | 150 ÷ 600 = 25% |
| Takroriy buyurtmalar ulushi | (buyurtma − xaridor) ÷ buyurtma | 240 ÷ 840 ≈ 28,6% |
| O‘rtacha xarid chastotasi | buyurtma ÷ xaridor | 840 ÷ 600 = 1,4 |

Ikkinchi qatorda har mijozning birinchi buyurtmasi «birinchi», qolgan barchasi takroriy hisoblangan. Hisobotda qaysi birini ishlatayotganingizni yozib qo‘ying.

## Buyurtmalar jadvalidan qanday hisoblash

Kerakli narsa: mijozni ajratadigan maydon (telefon raqami) va buyurtma sanasi. Google Sheets’da A ustuni sana, B ustuni telefon, C ustuni summa bo‘lsa:

1. Telefonlarni bir ko‘rinishga keltiring: barchasi +998 bilan, bo‘shliqlarsiz. Aks holda bitta odam ikki mijoz bo‘lib ko‘rinadi.
2. E2 katakka =UNIQUE(B2:B) yozing — noyob telefonlar ro‘yxati chiqadi.
3. F2 katakka =IF(E2="";"";COUNTIF(B:B;E2)) yozib pastga torting — har kimning xaridlar soni.
4. Ulush: =COUNTIF(F2:F;">1")/COUNT(F2:F).

Jadvalingiz sozlamasida argument ajratuvchi vergul bo‘lsa, nuqtali vergul o‘rniga vergul qo‘ying. Bir oy ichidagi ulushni bilish uchun avval shu oyga tegishli qatorlarni alohida varaqqa oling.

## Davrni qanday tanlash

Davr mahsulot qayta sotib olinadigan muddatdan uzun bo‘lishi kerak, aks holda ulush sun’iy ravishda past chiqadi.

| Nisha (namuna) | Odatiy qayta xarid oralig‘i (o‘zingiz tekshiring) | Tavsiya etiladigan davr |
|---|---|---|
| Suv yetkazib berish | bir necha hafta | 3 oy |
| Dorixona, kosmetika | 1–3 oy | 6 oy |
| Kiyim | mavsumga bog‘liq | 12 oy |
| Mebel | bir necha yil | 12 oydan ko‘p, aksessuarlar alohida |

Jadvaldagi oraliqlar faraz: o‘z buyurtmalaringizdan birinchi va ikkinchi xarid orasidagi kunlarni hisoblab, haqiqiy raqamni toping.

## Pulda qiymati: shartli misol

Do‘konda o‘rtacha chek 200 000 so‘m, oyiga 600 xaridor bor deylik. Qaytganlar ulushi 25 foizdan 30 foizga ko‘tarilsa, yana 30 kishi ikkinchi marta keladi: 30 × 200 000 = 6 000 000 so‘m qo‘shimcha tushum. Bundan chegirma va xabar yuborish xarajatini ayiring. Mijozning uzoq muddatli qiymatini [takroriy sotuv va LTV](/blog/takroriy-sotuv-ltv/) maqolasi bilan hisoblang.

## Level Marketing tajribasi: yangi ariza narxi qayta xaridni qimmatli qiladi

Level Marketing — Toshkentdagi marketing agentlik; Meta reklama kabinetlarimiz orqali 700 000 dollardan ortiq byudjet boshqarilgan. O‘sha kabinetlardagi lid-forma reklamasida o‘rtacha lid narxi ta’limda 1,59 dollar, klinika va tibbiyotda 0,49 dollar, mebel va interyerda 4,39 dollar. Bu ariza narxi, sotuv emas: sotuvga aylangan har bir mijoz undan qimmatroqqa tushadi.

Shu sababli tavsiyamiz: reklama byudjetini oshirishdan oldin mavjud xaridorlarning qanchasi qaytayotganini biling. CRM’imizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan arizalarni jamoaga eslatadigan AI yordamchi bor; siz ham oddiy jadvalda «oxirgi aloqa sanasi» ustunini yuriting. Hisobingizni birga ko‘rish uchun [bepul audit so‘rang](/ariza/).

Amalda boshlash uchun uch qadam yetadi: kassada telefon yozilishini tartibga soling, oy oxirida yuqoridagi formulani hisoblang va qaytmagan xaridorlardan bir nechtasidan sababini so‘rang. Javoblar reklama matni va tovar tanlovi uchun ham foydali bo‘ladi.

## Qayta xaridni qanday oshirish

Har bir harakatni alohida sinang va natijani shu formula bilan o‘lchang.

- Xariddan keyin foydali eslatma: mahsulotni qanday ishlatish kerakligi.
- Tugash muddatiga yaqin xabar (suv, dori, kosmetika).
- Keyingi xarid uchun aniq taklif, masalan to‘ldiruvchi tovar.
- Muammoni tez hal qilish: shikoyat javobsiz qolsa, qaytish ehtimoli kamayadi.

SMS orqali reklama yuborsangiz, [yangi qoidalarga](/blog/sms-reklama-yangi-qoidalar/) e’tibor bering: rozilik va yuborish vaqti cheklangan.

## Birinchi va ikkinchi xarid orasini o‘lchash

Ulush qancha odam qaytganini aytadi, lekin qachon qaytganini aytmaydi. Ikkinchi savol eslatma xabarini qaysi kuni yuborishni belgilaydi. Qaytgan har bir mijoz uchun ikkinchi xarid sanasidan birinchisini ayiring va o‘rtadagi qiymatni (medianani) oling: bitta juda uzoq tanaffus o‘rtachani buzadi, medianani deyarli buzmaydi.

| Mijoz (shartli) | 1-xarid | 2-xarid | Oraliq |
|---|---|---|---|
| 1 | 3-sentabr | 24-sentabr | 21 kun |
| 2 | 5-sentabr | 3-oktabr | 28 kun |
| 3 | 8-sentabr | 7-dekabr | 90 kun |

Bu yerda o‘rtacha 46 kundan oshadi, mediana esa 28 kun. Eslatmani mediana muddatidan bir necha kun oldin yuborishni sinab ko‘ring, masalan 24–25-kuni. Keyin natijani solishtiring: bir guruhga xabar yuboring, boshqasiga yubormang va ikkala guruhda qaytganlar ulushini hisoblang.

## Guruhlab ko‘rish

Umumiy foiz yangi va eski mijozlarni aralashtiradi. Xaridorlarni birinchi xarid oyiga ko‘ra ajrating: sentabrda birinchi marta kelganlarning qanchasi uch oy ichida qaytdi, oktabrda kelganlarning-chi. Agar yangi guruh yomonroq qaytayotgan bo‘lsa, sababni o‘sha oydagi taklif, chegirma yoki xizmatdan qidiring. Chegirma bilan kelganlar to‘la narxda qaytmasligi mumkin, buni alohida belgilab boring. Mahsulot toifasi bo‘yicha ham ajratib ko‘ring: bir toifa odamni qayta olib kelishi, boshqasi esa bir martalik bo‘lishi mumkin. Shu ko‘rinish qaysi tovarni birinchi xarid uchun tavsiya qilishni ko‘rsatadi.

## Natijani kim ko‘radi

Raqam bitta odamning jadvalida qolib ketmasin. Oyda bir marta sotuvchi, administrator va egasi birga ko‘rsin va bitta harakatni tanlasin.

## Hisob hali yo‘q bo‘lsa

Kichikdan boshlang: har xaridda telefon va summani umumiy jadvalga yozing. Bir necha oydan keyin birinchi qaytganlar ko‘rinadi va hisob ma’noli bo‘ladi.

## Savol-javob

### Bitta mijoz bir kunda ikki marta xarid qilsa, qaytgan hisoblanadimi?

Qoida yozing. Ko‘pincha bir kundagi buyurtmalar bitta tashrif deb olinadi.

### Ulush ushlab qolish darajasi bilan bir xilmi?

Yo‘q. Ushlab qolish davr boshidagi bazaning saqlanishini o‘lchaydi, bu yerda esa davr ichidagi xaridorlarning takrorlanishi.

### Naqd sotuvda mijozni qanday aniqlash mumkin?

Kassada telefon raqamini so‘rang va nima uchun kerakligini ochiq ayting. Kimki bermasa, hisobga kirmaydi.

### Ko‘rsatkich past chiqsa nima qilish?

Avval davr yetarli uzunligini tekshiring, so‘ng birinchi va ikkinchi xarid orasidagi kunlarni ko‘ring.

## Xulosa

Ulushni hisoblash uchun toza telefon bazasi va buyurtma sanasi yetarli. Davrni mahsulot aylanishiga moslang, bir xil qoida bilan har oy hisoblang va har harakat natijasini shu raqamda ko‘ring.

## Shu mavzuda yana

- [Takroriy sotuv va LTV: mavjud mijozlardan ko‘proq daromad](/blog/takroriy-sotuv-ltv/)
- [Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish](/blog/kogorta-tahlili/)
- [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/)
