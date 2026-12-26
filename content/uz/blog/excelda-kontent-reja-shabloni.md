---
title: Excelda kontent reja shabloni: ustunlar va formulalar
description: Excelda kontent reja shabloni: tayyor ustunlar, to‘ldirilgan hafta, ro‘yxat va formulalar, rang qoidasi va jadvalni jamoa bilan yuritish.
date: 2026-12-26
slug: excelda-kontent-reja-shabloni
type: article
tags: kontent reja, Excel, shablon, SMM
key: excelda-kontent-reja-shabloni
rubric: smm
cohort: biz2
---

Excelda kontent reja shabloni — har bir qatori bitta post bo‘lgan jadval: sana, platforma, rukn, format, mavzu, birinchi jumla, mas’ul, holat va natija ustunlari. Uni 20 daqiqada tuzish mumkin, ochiladigan ro‘yxat va ikki-uchta formula esa oyni bir qarashda ko‘rsatadi.

## Kontent reja shabloni ustunlari

Ustun qancha ko‘p bo‘lsa, jadval shuncha tez tashlab qo‘yiladi. Boshlash uchun quyidagilar yetarli, umumiy tushuncha [kontent-reja nima](/blog/kontent-reja-nima/) maqolasida.

| Ustun | Nima yoziladi | Turi |
|---|---|---|
| A. Sana | chiqish kuni | sana |
| B. Platforma | Instagram, Telegram, TikTok | ro‘yxat |
| C. Rukn | foyda, mahsulot, fikr, taklif | ro‘yxat |
| D. Format | Reels, karusel, post, Stories | ro‘yxat |
| E. Mavzu | bitta aniq gap | matn |
| F. Birinchi jumla | videoning ochilishi | matn |
| G. Mas’ul | ism | ro‘yxat |
| H. Holat | g‘oya, tayyorlanmoqda, tayyor, chiqdi | ro‘yxat |
| I. Natija | ko‘rish, saqlash, ariza | son |

## To‘ldirilgan hafta namunasi

Mebel salonining shartli misoli:

| Sana | Platforma | Rukn | Format | Mavzu | Holat |
|---|---|---|---|---|---|
| 04.01 | Instagram | foyda | Reels | tor oshxonaga shkaf tanlash | tayyor |
| 05.01 | Telegram | taklif | post | o‘lchovga yozilish | g‘oya |
| 06.01 | Instagram | mahsulot | karusel | 3 xil fasad farqi | tayyorlanmoqda |
| 08.01 | Instagram | fikr | Reels | mijoz uyiga o‘rnatish | g‘oya |
| 09.01 | Telegram | foyda | post | mato va yog‘ochni parvarishlash | g‘oya |

## Excelda shablonni qadamma-qadam tuzish

1. Birinchi qatorga ustun nomlarini yozing va «Ko‘rinish» bo‘limidan yuqori qatorni qotiring.
2. Alohida «Ro‘yxatlar» varag‘ida platforma, rukn, format, mas’ul va holat qiymatlarini kiriting.
3. B, C, D, G, H ustunlariga «Ma’lumotlar tekshiruvi» (Data Validation) orqali ro‘yxat ulang.
4. Butun diapazonni jadvalga aylantiring: yangi qatorda ro‘yxat va format o‘zi davom etadi.
5. «Holat» ustuniga shartli formatlash qo‘ying: tayyor — yashil, kechikkan — qizil.
6. Har oy uchun yangi varaq oching, ustunlar tartibini o‘zgartirmang.

## Turli biznes uchun rukn va ustunlarni moslash

Shablon hamma uchun bir xil bo‘lishi shart emas. «Ro‘yxatlar» varag‘idagi ruknlarni sohangizga moslang va faqat haqiqatan kerak bo‘lgan bitta qo‘shimcha ustun oching.

| Biznes | Ruknlar | Qo‘shimcha ustun |
|---|---|---|
| Oziq-ovqat do‘koni | yangi mahsulot, narx, retsept | omborda bormi |
| O‘quv markazi | dars lavhasi, o‘qituvchi, savol-javob | guruh boshlanish sanasi |
| Xizmat ko‘rsatish | oldin–keyin, jarayon, maslahat | mijoz roziligi |
| Ishlab chiqarish | sex, sifat tekshiruvi, buyurtma | texnik tasdiq |

Qo‘shimcha ustun xatodan saqlaydi: omborda yo‘q mahsulot reklama qilinmaydi, o‘tib ketgan guruh sanasi e’lon qilinmaydi.

## Level Marketing tajribasi: rejadagi «natija» ustuni

Level Marketing — Toshkentdagi marketing agentligi, jamoamizda 25 dan ortiq mutaxassis ishlaydi va har oy hisobotni mijoz ofisida shaxsan taqdim etamiz. Ishimiz olti bosqichdan iborat bo‘lib, ikkinchi bosqich strategiya: unda reja bilan fakt solishtiriladi. Shu sababli jadvalga faqat «nima chiqadi» emas, «nima berdi» ustunini ham qo‘shishni maslahat beramiz. O‘zimizning 3 000 ga yaqin reklama videomizni matnga o‘girib, birinchi soniyada ushlab qolish va ariza narxini solishtirganmiz, shuning uchun shablonda birinchi jumla alohida katakda turishi foydali: keyin qaysi ochilish ishlaganini ko‘rasiz. Reels’ni 48 soat ichida tayyorlash tartibimiz bor, o‘zingizda ham chiqishdan ikki kun oldingi muddatni belgilang. Rejangizni birga tekshirish uchun [bepul auditga yoziling](/ariza/). Jadvalni oy oxirida shu ikki ustun bo‘yicha saralab ko‘rsangiz, keyingi oy uchun qaror o‘z-o‘zidan chiqadi: nimani takrorlash va nimani to‘xtatish.

## Foydali formulalar

Formulalarda ustun harflari yuqoridagi jadvalga mos. Ba’zi kompyuterlarda argumentlar vergul o‘rniga nuqtali vergul bilan ajratiladi.

| Savol | Formula |
|---|---|
| Nechta post tayyor? | `=COUNTIF(H:H,"tayyor")` |
| Nechta Reels rejalangan? | `=COUNTIF(D:D,"Reels")` |
| Instagramdagi tayyor postlar | `=COUNTIFS(B:B,"Instagram",H:H,"tayyor")` |
| Jami ariza | `=SUM(I:I)` (faqat ariza yoziladigan ustun bo‘lsa) |
| Kechikkan qatorni topish | `=AND($A2<TODAY(),$H2<>"chiqdi")` |

Oxirgi formula shartli formatlash qoidasiga qo‘yiladi. Ko‘rish, saqlash va arizani bitta katakka aralashtirmang: har biriga alohida ustun oching.

## Excel yoki Google Sheets

Bir kishi yuritsa, Excel fayli qulay. Bir necha kishi bir vaqtda ishlasa, onlayn jadval qulayroq: fayl nusxalari ko‘paymaydi va o‘zgarishlar ko‘rinib turadi. Telefondan ko‘rish kerak bo‘lsa ham onlayn variant yengil. Formulalarni AI yordamida tuzish usuli [Excel va Sheets uchun AI](/blog/ai-bilan-excel-jadvallar/) maqolasida; mijozlar ma’lumotini begona xizmatga yuklamang.

## Jadval ishlashi uchun uch qoida

Birinchidan, holatni har kuni bir odam yangilaydi. Ikkinchidan, haftada bir marta 30 daqiqa kechikkan qatorlarni ko‘rib chiqing: sanani suring yoki g‘oyani o‘chiring. Uchinchidan, kamida ikkita zaxira post tayyor tursin. Telegram uchun alohida rubrikalar kerak bo‘lsa, [Telegram kontent-reja shabloni](/blog/telegram-kontent-reja-shablon/) mos keladi.

Jadvalga «G‘oyalar» nomli alohida varaq ham qo‘shing. Unga mijoz savollari, sotuvchilar eshitgan e’tirozlar va mavsumiy sanalar tushadi. Oy boshida bo‘sh kataklarni shu ro‘yxatdan to‘ldirasiz va noldan o‘ylab o‘tirmaysiz. Har g‘oya yoniga manbasini yozing: keyin qaysi manba eng foydali mavzu berayotgani ko‘rinadi.

## Jamoada jadval bilan ishlash tartibi

Kim qaysi katakni o‘zgartirishi oldindan kelishilsin. Muharrir mavzu va birinchi jumlani yozadi, videograf holatni yangilaydi, rahbar faqat «tasdiqlandi» belgisini qo‘yadi. Izohlarni alohida «Izoh» ustunida qoldiring, matnni yozishmalarda yuritsangiz, oxirgi variant yo‘qoladi. Fayl nomida yil va oyni yozing, eski varaqlarni o‘chirmang: o‘tgan yilgi mavsumiy postlar keyingi yil uchun tayyor g‘oya bo‘ladi. Haftalik yig‘ilishda jadvalni ekranga chiqarib, faqat qizil qatorlardan boshlang.

## Savol-javob

### Shablonni necha haftaga to‘ldirish kerak?

Mavzularni bir oyga, matn va videoni bir-ikki hafta oldinga tayyorlang. Uzoqroq batafsil reja ko‘pincha o‘zgaradi.

### Har platforma uchun alohida varaq kerakmi?

Shart emas. «Platforma» ustuni va filtr yetarli, shunda bir g‘oyaning turli joyga moslanishi ko‘rinadi.

### Natijani qachon yozish kerak?

Post chiqqandan 7 kun o‘tib. Hammasi bir xil muddatda o‘lchansa, solishtirish adolatli bo‘ladi.

### Excel bo‘lmasa nima qilsa bo‘ladi?

Bepul onlayn jadvallar ham shu ustunlar va ro‘yxatlarni qo‘llaydi, qoidalar o‘zgarmaydi.

## Xulosa

Yaxshi shablon sodda: to‘qqiz ustun, bir nechta ro‘yxat va haftalik tekshiruv. Avval bir oy sinab ko‘ring, keyin ishlatilmagan ustunni o‘chiring.

## Shu mavzuda yana

- [Kontent-reja nima: tuzilishi, namuna jadval, qadamlar](/blog/kontent-reja-nima/)
- [Telegram kanal uchun kontent-reja: rubrikalar va oylik jadval](/blog/telegram-kontent-reja-shablon/)
- [Kontent-reja uchun promptlar: 20 ta tayyor shablon va tekshiruv](/blog/kontent-reja-uchun-promptlar/)
