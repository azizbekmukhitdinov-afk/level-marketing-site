---
title: Excel da diagramma va grafik yasash: tur tanlash va misol
description: Excel da diagramma va grafik yasash bo‘yicha qadamlar: qaysi tur qachon mos, Recommended Charts, ikki o‘qli grafik va so‘mdagi sotuv misoli.
date: 2026-12-27
slug: excel-da-diagramma-va-grafik-yasash
type: article
tags: excel, diagramma, grafik, hisobot
key: excel-da-diagramma-va-grafik-yasash
rubric: biznes
cohort: biz3
---

Excel da diagramma yasash uchun sarlavhalari bilan ma’lumotlarni belgilang va Insert → Recommended Charts ni bosing, keyin mos turni tanlab OK qiling. Vaqt bo‘yicha o‘zgarishga chiziqli grafik, toifalarni solishtirishga ustunli, ulushlarga doiraviy diagramma to‘g‘ri keladi.

## Qaysi diagramma turi qachon kerak

Turni ma’lumot emas, savol tanlaydi: «nima o‘sdi», «kim ko‘p», «qancha ulush».

| Savol | Diagramma | Misol |
|---|---|---|
| Vaqt bo‘yicha qanday o‘zgardi | Line (chiziq) | Oylik tushum |
| Qaysi biri katta | Column yoki Bar | Filiallar sotuvi |
| Butunning ulushi | Pie (5 bo‘lakkacha) | Kanallar ulushi |
| Ikki ko‘rsatkich bog‘liqmi | Scatter | Byudjet va arizalar |
| Ikki xil o‘lchov birga | Combo | Tushum va buyurtma soni |

## Qadamma-qadam: ustunli diagramma

Shartli misol, A1:C5 diapazoni:

| Oy | Tushum (mln so‘m) | Buyurtma |
|---|---|---|
| Sentabr | 84 | 210 |
| Oktabr | 97 | 236 |
| Noyabr | 121 | 301 |
| Dekabr | 143 | 355 |

1. A1:B5 ni sarlavhalari bilan belgilang.
2. Insert → Recommended Charts ni bosing ([Microsoft qo‘llanmasi](https://support.microsoft.com/en-us/office/create-a-chart-from-start-to-finish-0baf399e-dd61-4e18-8a73-b3fd5d5680c2)).
3. Clustered Column ni tanlab, OK bosing.
4. Sarlavhani bosib, mazmunli nom yozing: «Oylik tushum, mln so‘m».
5. Chart Design → Add Chart Element orqali Data Labels qo‘shing.

Tez yo‘l: ma’lumotni belgilab Alt+F1 bosilsa, diagramma shu varaqda darhol paydo bo‘ladi. All Charts yorlig‘ida barcha turlar ko‘rinadi.

## Tushum va buyurtma bitta grafikda: ikkinchi o‘q

Tushum mln so‘mda, buyurtma donada — bitta o‘qda ikkinchisi yassilanib qoladi. A1:C5 ni belgilang, Insert → All Charts → Combo ni tanlang, «Buyurtma» qatori uchun Line turini va Secondary Axis belgisini qo‘ying. Endi chap o‘q pulni, o‘ng o‘q buyurtma sonini ko‘rsatadi. Misolda o‘rtacha chek 400 ming so‘mga yaqin: dekabrda =B5*1000000/C5 formulasi taxminan 402 817 so‘m beradi.

## Trend chizig‘i va o‘qni to‘g‘ri sozlash

Grafikni tanlab Chart Design → Add Chart Element → Trendline bandidan Linear yoki Moving Average qo‘shish mumkin. Trend yo‘nalishni ko‘rsatadi, lekin kelajakni kafolatlamaydi: to‘rt oylik ma’lumot bilan bayram mavsumini ajratib bo‘lmaydi.

Ustunli diagrammada vertikal o‘q noldan boshlanishi kerak. Aks holda 97 va 121 orasidagi farq bir necha barobardek ko‘rinadi. O‘qni ikki marta bosib, Minimum qiymatini tekshiring.

Formulali yo‘l ham bor: katak ichida kichik grafik uchun Insert → Sparklines. Har bir filialning olti oylik harakatini bitta ustunda ko‘rsatish mumkin.

## Level Marketing tajribasi: egaga ko‘rsatiladigan hisobot

Level Marketing Toshkentda 3 yildan beri ishlaydigan marketing agentligi bo‘lib, Meta reklama kabinetlarida 700 ming dollardan ortiq byudjetni boshqargan. Bizda oylik hisobot mijozning ofisida shaxsan taqdim etiladi, shuning uchun grafik bir qarashda tushunarli bo‘lishi shart.

Masalan, reklama kabinetlarimiz bo‘yicha elektronika va asbob do‘konlarida lid o‘rtacha 0,39 dollar, ta’limda 1,59, mebelda 4,39 dollar. Bunday solishtirish uchun gorizontal ustunli diagramma eng qulay: nomlar to‘liq o‘qiladi, tartib esa farqni darrov ko‘rsatadi. Doiraviy diagramma bu yerda noto‘g‘ri, chunki narxlar butunning ulushi emas.

Maslahatimiz: bitta slaydda bitta savol, grafik ustiga esa raqam emas, xulosa yozing — «Arizalar o‘sdi, chek o‘zgarmadi». Reklama natijalaringizni qanday o‘qishni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Grafikni mijozga yuborishdan oldin uni hamkasbingizga ko‘rsatib, qanday xulosa chiqarganini so‘rang.

## Ko‘p uchraydigan xatolar

| Xato | Nega yomon | To‘g‘risi |
|---|---|---|
| 3D diagramma | Ustun balandligi aldaydi | Tekis (2D) tur |
| Pie’da 9 bo‘lak | Ranglar aralashadi | Bar yoki «Boshqalar» guruhi |
| Jami qatori ham belgilangan | Bitta ulkan ustun chiqadi | Jamini diapazondan chiqaring |
| O‘q imzosi yo‘q | Birlik noma’lum | Sarlavhaga «mln so‘m» |
| Yangi oy grafikka tushmaydi | Diapazon qotib qolgan | Ctrl+T bilan Table qiling |

Oxirgi usul eng foydali: ma’lumot Table (jadval) ko‘rinishida bo‘lsa, yangi qator qo‘shilganda diagramma o‘zi kengayadi. Grafik uchun ma’lumotni oldindan tanlab olish kerak bo‘lsa, [filtr va saralash](/blog/excel-da-filtr-va-saralash/) yordam beradi. Ko‘rsatkichlarning o‘zini tanlashda esa [KPI hisoblash](/blog/kpi-hisoblash/) formulasi asqotadi.

## Diagrammani taqdimotga tayyorlash: besh daqiqalik tekshiruv

Tayyor diagrammani yuborishdan oldin uni faylni birinchi marta ko‘rayotgan odam kabi o‘qing. Uch soniyada asosiy xulosa ko‘rinmasa, soddalashtirish kerak.

1. Sarlavha xulosani aytadimi? «Tushum» o‘rniga «Tushum uch oyda 84 dan 143 mln so‘mga chiqdi».
2. Birlik yozilganmi: mln so‘m, dona yoki foiz.
3. Keraksiz chiziqlar olinganmi: ortiqcha panjara, soya, chegara.
4. Legenda kerakmi? Bitta qator bo‘lsa, o‘chirib tashlang.
5. Raqamlar formati bir xilmi: hamma joyda mingliklar ajratilganmi.

Sozlamasi yoqqan diagrammani o‘ng tugma bilan bosib Save as Template qilib saqlang. Keyingi oy xuddi shu ko‘rinishni All Charts → Templates bo‘limidan tanlaysiz va hisobotlar bir uslubda chiqadi.

## Diagramma chiqmasa yoki noto‘g‘ri chiqsa

Eng ko‘p uchraydigan holat — qator va ustun almashib ketishi: oylar o‘rniga ko‘rsatkichlar pastga tushadi. Chart Design → Switch Row/Column tugmasi buni tuzatadi. Ikkinchi holat — son matn holida yozilgani: ustunlar nol bo‘lib ko‘rinadi. Bunday kataklarni songa aylantirib, diagrammani qayta oching. Uchinchisi — yashirilgan qatorlar grafikdan ham yo‘qoladi; filtr yoqilganini tekshiring.

## Do‘kon egasi uchun uchta tayyor ko‘rinish

Kichik savdo uchun har oy uchta rasm yetarli. Birinchisi — oylik tushum chizig‘i: mavsum va pasayish ko‘rinadi. Ikkinchisi — tovar guruhlari bo‘yicha gorizontal ustunlar: omborda nimaga pul bog‘langanini ko‘rsatadi. Uchinchisi — kanal bo‘yicha arizalar va buyurtmalar yonma-yon turgan ustunlar: qaysi manba ko‘p yozadi-yu kam sotib olishini bir qarashda bilasiz. Uchalasini bitta «Hisobot» varag‘iga joylab, ma’lumotni boshqa varaqda saqlang.

## Savol-javob

### Diagramma bilan grafik farqi nima?

Kundalik tilda grafik deb ko‘pincha chiziqli ko‘rinish aytiladi. Excelda hammasi Chart, chiziqlisi esa Line turi.

### Telefonda diagramma yasasa bo‘ladimi?

Excel mobil ilovasida oddiy diagrammalar yaratiladi, lekin ikkinchi o‘q kabi nozik sozlamalar uchun kompyuter qulayroq.

### Diagrammani Word yoki taqdimotga qanday o‘tkazaman?

Diagrammani belgilab Ctrl+C, hujjatda Ctrl+V bosing. Paste Options orqali ma’lumot bilan bog‘langan yoki rasm holida qo‘yishni tanlaysiz.

### Ranglarni qanday tanlash kerak?

Asosiy qatorni bitta yorqin rangda, qolganini kulrangda qoldiring. Shunda o‘quvchi nimaga qarashni biladi.

## Xulosa

Avval savolni aniqlang, keyin turni tanlang: o‘zgarish — chiziq, solishtirish — ustun, ulush — doira. Ma’lumotni Table qilib, o‘qlarni imzolang, shunda oylik hisobot har safar qaytadan chizilmaydi.

## Shu mavzuda yana

- [Excel da filtr va saralash: qadamlar va tayyor misol](/blog/excel-da-filtr-va-saralash/)
- [Excel jadvalni bir sahifaga sig‘dirib chop etish: 5 usul](/blog/excel-jadvalni-bir-sahifaga-sigdirib-chop-etish/)
- [KPI hisoblash: formula, oylik misoli va tayyor jadval](/blog/kpi-hisoblash/)
