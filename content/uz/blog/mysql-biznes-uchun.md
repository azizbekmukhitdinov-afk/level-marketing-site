---
title: MySQL nima: ma’lumotlar bazasi, phpMyAdmin va zaxira nusxa
description: MySQL tadbirkor uchun: mijoz va buyurtmalar qayerda saqlanadi, Community va pullik versiya, phpMyAdmin’da 6 qadamli zaxira, SELECT hisobot va dasturchiga 7 savol.
date: 2026-12-13
slug: mysql-biznes-uchun
type: article
tags: MySQL, phpMyAdmin, ma’lumotlar bazasi, sayt zaxirasi, SQL
key: mysql-biznes-uchun
rubric: biznes
---

MySQL — bu bepul, ochiq kodli ma’lumotlar bazasi tizimi: sayt yoki CRM ma’lumotlarini (mijozlar, buyurtmalar, narxlar, xabarlar) jadvallarda saqlaydigan va so‘rov bo‘yicha qaytaradigan dastur. Uni Oracle kompaniyasi boshqaradi. Tadbirkor uchun bitta sabab muhim: baza zaxirasiz yo‘qolsa, biznes mijozlar ro‘yxati va buyurtmalar tarixini yo‘qotadi.

## Ma’lumotlar bazasi oddiy so‘zlar bilan

Minglab odam bir vaqtda ochsa ham buzilmaydigan Excel faylini tasavvur qiling. Baza ham shunday: satr va ustunli jadvallar, lekin qat’iy qoidalar va juda tez qidiruv bilan. Jadvallarni boshqaradigan dastur ma’lumotlar bazasini boshqarish tizimi deyiladi, MySQL esa eng keng tarqalganlaridan biri.

WordPress’dagi deyarli barcha saytlar, ko‘pchilik onlayn do‘konlar va ichki CRM’larning bir qismi ma’lumotni MySQL’da yoki unga yaqin MariaDB’da saqlaydi. Siz uni ko‘rmaysiz: mijoz «Buyurtma» tugmasini bosadi, sayt `orders` jadvaliga bitta yangi satr yozadi, menejer esa uni admin panelda ko‘radi.

Domen, hosting va server farqi hali tushunarsiz bo‘lsa, avval [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/) maqolasini o‘qing.

## Mijozlar va buyurtmalar aslida qayerda turadi

| Siz ko‘rgan narsa | Orqasida nima bor | Odatiy jadval |
|---|---|---|
| Do‘kon adminkasidagi buyurtma | bazadagi bitta satr | orders |
| Saytdagi mijoz kabineti | telefon va email bilan satr | users / customers |
| Sayt formasidan kelgan lid | ism, telefon, vaqt bilan satr | leads |
| Mahsulot sahifasi | narx va qoldiq bilan satr | products |
| Blog maqolasi | matn bilan satr | posts |

Sayt fayllari (rasmlar, dizayn) va baza — ikki xil narsa. Faqat fayllarning zaxirasi saytning ko‘rinishini tiklaydi, lekin bitta ham buyurtmani qaytarmaydi. Egasi va dasturchi o‘rtasidagi eng keng tarqalgan tushunmovchilik shu.

Bu jadvallarda mijozlarning shaxsiy ma’lumotlari bor, shuning uchun [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasidagi qoidalar bazaga ham tegishli.

## MySQL Community va pullik versiyalar

Rasmiy saytda (mysql.com) MySQL bir necha ko‘rinishda taklif qilinadi. Community — GNU General Public License ostidagi bepul, ochiq kodli versiya; ko‘pchilik hosting kompaniyalari aynan shuni o‘rnatadi. Xuddi shu saytda yirik tizimlar uchun pullik mahsulotlar ham bor: Standard va Enterprise versiyalar hamda Oracle’ning bulutli xizmati HeatWave. Rasmiy sahifada narxlar ro‘yxati yo‘q, xaridor MySQL savdo bo‘limiga yo‘naltiriladi, shuning uchun boshqa joyda ko‘rgan narxni shu yerdan tekshiring.

Kichik biznes uchun amaliy javob oddiy: sayt, do‘kon yoki CRM uchun bepul Community serveri yetarli. Pullik versiyalarni ishlab chiqaruvchi qo‘llab-quvvatlashi, maxsus xavfsizlik vositalari yoki juda katta hajm kerak bo‘lgan kompaniyalar oladi. 2026-yil dekabr holatiga rasmiy sahifalar shunday ko‘rsatadi.

## MySQL Workbench, «mysql online» va yuklab olish

Odamlar «mysql download», «mysql workbench» va «mysql online compiler» deb qidiradi. Qisqa javob:

- **MySQL Community Server** — bazaning o‘zi. Faqat mysql.com saytidan yuklang; oddiy hostingda ishlaydigan sayt egasi uni umuman o‘rnatishi shart emas.
- **MySQL Workbench** — bazaga ulanish, sxema chizish va so‘rov yuborish uchun MySQL’ning grafik dasturi. Bu dasturchi yoki analitik vositasi, egasining kundalik ishi emas.
- **Onlayn SQL kompilyatorlar** — test ma’lumotlarda SQL mashq qilish uchun veb-sahifalar. Ulardan o‘rganish va soxta jadvallarda so‘rovni sinash uchun foydalaning; haqiqiy mijoz ma’lumotini hech qachon qo‘ymang.

## phpMyAdmin’da zaxira nusxa: 6 qadam

phpMyAdmin — MySQL uchun bepul veb-interfeys. Ko‘pchilik hosting panellarida (masalan, cPanel) mavjud. Eksport funksiyasi bazani qayta tiklay oladigan SQL buyruqlari faylini yaratadi. Qadamlar odatiy ko‘rinishga mos; menyu nomlari panelga qarab biroz farq qiladi.

1. Hosting paneliga kiring va phpMyAdmin’ni oching.
2. Chap ro‘yxatdan saytingiz bazasini tanlang (`information_schema` emas).
3. **Export** (Eksport) yorlig‘ini oching.
4. Variantlarni ko‘rish uchun **Custom** usulini, **SQL** formatini tanlang; kichik fayl uchun siqishni (zip yoki gzip) belgilang.
5. **Export** tugmasini bosib, faylni kompyuterga saqlang.
6. Faylni ikkinchi joyga (ofis diski yoki korporativ bulut) nusxalang va nomiga sanani yozing: `shop_2026-12-13.sql`.

Bu ishning cPanel tomoni [cPanel nima: hosting paneli, kirish va 8 ta kerakli bo‘lim](/blog/cpanel-biznes-uchun/) maqolasida yozilgan. Dasturchilar odatda zaxirani buyruq satridan rasmiy `mysqldump` utilitasi bilan oladi; MySQL hujjatiga ko‘ra u mantiqiy zaxira beradi: jadval va ma’lumotni qayta yaratadigan SQL buyruqlari to‘plami ([dev.mysql.com](https://dev.mysql.com/doc/refman/8.4/en/mysqldump.html)).

Hech qachon tiklanmagan zaxira — faqat umid. Chorakda bir marta dasturchidan faylni sayt test nusxasiga tiklashni va oxirgi buyurtma o‘sha yerda ekanini ko‘rsatishni so‘rang.

## Jonli bazada hech qachon qilmaslik kerak bo‘lganlar

- **O‘sha kuni olingan zaxirasiz `DELETE`, `UPDATE` yoki `DROP` bermang.** `WHERE` shartisiz `DELETE` jadvaldagi barcha satrni o‘chiradi.
- **Jonli saytda tajriba qilmang.** Test nusxa so‘rang.
- **Baza parolini messenjerda yubormang.** Har bir odamga alohida foydalanuvchi oching va shartnoma tugaganda o‘chiring.
- **phpMyAdmin’ni taxmin qilish oson manzilda hamma uchun ochiq qoldirmang;** hosterdan kirishni cheklash va ikki bosqichli kirish haqida so‘rang.
- **Karta raqami va parollarni ochiq matnda saqlamang.** Parollar xesh ko‘rinishida saqlanishi kerak.
- **«Faqat bitta maydon» deb jadvalni phpMyAdmin’da qo‘lda tahrirlamang,** agar o‘zgarishni CRM’dan qilish mumkin bo‘lsa: qo‘lda tahrir tizim tekshiruvi va tarixini aylanib o‘tadi.

## Sun’iy intellekt oddiy SQL hisobotni qanday yozadi

«O‘tgan haftada manbalar bo‘yicha nechta buyurtma keldi?» degan savolga qisqa `SELECT` so‘rovi kerak. ChatGPT, Claude yoki Gemini jadval tuzilmasini bersangiz (haqiqiy ma’lumotsiz) uni yozib beradi. Prompt:

> Jadval: `orders(id, created_at, source, amount, status)`. MySQL so‘rovi yoz: oxirgi 7 kunda faqat status = 'paid' bo‘lgan buyurtmalar soni va summasi manba bo‘yicha. Har qatorni oddiy so‘zlar bilan tushuntir.

Odatiy javob:

```sql
SELECT source, COUNT(*) AS orders, SUM(amount) AS total
FROM orders
WHERE status = 'paid'
  AND created_at >= NOW() - INTERVAL 7 DAY
GROUP BY source
ORDER BY total DESC;
```

Qoidalar: faqat `SELECT` so‘rovlarini ishga tushiring; natijani o‘zingiz biladigan raqam bilan solishtiring (masalan, adminkadagi kunlik buyurtmalar); chatga mijozlarning telefon raqami va haqiqiy eksportni joylamang. Ko‘proq promptlar va xatolarni tekshirish: [SQL so‘rovlar uchun neyroset: 8 prompt va xatolarni tekshirish](/blog/sql-sorovlar-uchun-neyroset/).

## Level Marketing tajribasi: lid sifatini baza hal qiladi

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, 25+ mutaxassis. 200 dan ortiq loyihada 700 000 dollardan ko‘p reklama byudjetini boshqarganmiz va hammasi bir xil tugaydi: reklamadan kelgan lid jadvalga tushadi, o‘sha satr bilan nima bo‘lishi byudjet o‘zini oqlaganini hal qiladi.

Shu sababli lidga 30 daqiqa ichida javob berish kerak, o‘z CRM’imizda esa sotuv qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlarni eslatadigan AI yordamchi bor. Bunday eslatma har bir lid statusli toza satr bo‘lgandagina mumkin. Siz uchun amaliy xulosalar:

- Dasturchidan forma lidlari qaysi jadvalga tushishini so‘rang va telefondan yuborilgan test lid bir daqiqa ichida o‘sha yerda paydo bo‘lishini tekshiring.
- Lid statusi, birinchi qo‘ng‘iroq sanasi va manbani erkin matnli izohda emas, alohida ustunlarda saqlang; aks holda manba bo‘yicha hisobot mumkin emas.
- Telefon raqamiga takrorlanmaslik qoidasini qo‘shing, shunda bir odam beshta bo‘lib chiqmaydi.
- Lidlar va buyurtmalarning oylik eksportini o‘zingiz ocha oladigan formatda talab qiling.

Oylik hisobotimiz mijoz ofisida shaxsan taqdim etiladi, 6 bosqichli jarayonimiz (brif, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot) esa B nuqtasi bo‘yicha hisobot bilan tugaydi, buning uchun manba, lid va qo‘ng‘iroq qayerdadir yozib borilishi kerak. O‘z lidlaringiz qayerga tushishini bilmoqchi bo‘lsangiz, bepul audit so‘rang: [ariza qoldiring](/ariza/). CRM tanlash haqida: [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/).

## Zaxira haqida dasturchiga 7 ta savol

| Savol | Yaxshi javob |
|---|---|
| Baza qanchalik tez-tez zaxiralanadi? | har kuni, do‘konda tez-tez |
| Nusxalar qayerda saqlanadi? | kamida bittasi hosting akkauntidan tashqarida |
| Nechta nusxa saqlanadi? | kamida 7 kunlik va bir necha oylik |
| Oxirgi marta qachon tiklash sinalgan? | oxirgi chorakda |
| Bazaga kim kira oladi? | ismi aniq odamlar, alohida foydalanuvchilar |
| Bazaga ulanish shifrlanganmi? | ha, yoki baza tashqaridan yopiq |
| Hosting akkaunti bloklansa nima bo‘ladi? | undan tashqarida nusxa bor va egasida |

## Shartli misol: yo‘qolgan hafta narxi

Shartli misol: onlayn do‘kon kuniga 20 ta buyurtma oladi, o‘rtacha chek 400 000 so‘m. Oxirgi zaxira 7 kunlik, baza ishdan chiqadi. 140 tagacha buyurtma (taxminan 56 000 000 so‘m aylanma) faqat chat tarixi va to‘lov ko‘chirmalarida qoladi va qo‘lda tiklanadi, mijozlar esa tasdiq kutadi. Kunlik zaxira zararni bir kunga qisqartirardi. Raqamlar hisobni ko‘rsatish uchun o‘ylab topilgan; o‘zingiznikini qo‘ying.

## Hisobotlar uchun jonli bazaga tegmasdan raqam olish yo‘li

Egasi ko‘pincha «bazadan raqam kerak» deb dasturchini kutib qoladi. Muqobil: dasturchidan faqat o‘qish huquqi bo‘lgan alohida foydalanuvchi (u ma’lumotni o‘zgartira olmaydi) yoki har kuni yangilanadigan tayyor hisobot jadvalini so‘rang. Shunda siz yoki analitik `SELECT` so‘rovlarini xavfsiz ishga tushiradi, asosiy buyurtmalar esa tasodifiy tahrirdan himoyalangan bo‘ladi. Looker Studio kabi vositalar ham bazaga aynan shunday cheklangan kirish orqali ulanadi; qarang: [Looker Studio’da biznes egasi uchun hisobot: qadamma-qadam](/blog/looker-studio-hisobot/).

## Savol-javob

### MySQL tijorat uchun bepulmi?

Community versiyasi GPL litsenziyasi ostida tarqatiladi va mysql.com’dan bepul yuklanadi. Qo‘llab-quvvatlash kerak bo‘lgan kompaniyalar uchun pullik versiyalar bor. Agar saytingiz hostingda bo‘lsa, serverni hoster allaqachon sozlagan.

### MySQL va phpMyAdmin farqi nima?

MySQL ma’lumotni saqlaydi. phpMyAdmin — uni ko‘rish, eksport va import qilish uchun veb-oyna. MySQL’siz ochadigan narsa yo‘q; phpMyAdmin’siz esa buyruq satri orqali ishlash mumkin.

### ChatGPT’ga mijozlar ro‘yxatini tahlil uchun bersam bo‘ladimi?

Ommaviy chatbotga haqiqiy shaxsiy ma’lumotni yuklamang. Jadval ustunlarini tasvirlang, so‘rov yozdiring, o‘zingiz ishga tushirib, natijani mahalliy ko‘ring.

### Qanchalik tez-tez zaxira olish kerak?

Ma’lumotni qancha yo‘qotishga chidasangiz, shuncha tez-tez. Har kuni buyurtma oladigan do‘konga kamida kunlik nusxa kerak; vizitka saytiga haftalik ham yetadi.

## Xulosa

Ma’lumotlar bazasi saytning eng ko‘rinmas, lekin eng qimmatli qismi. Uning qayerdaligini biling, hosting akkauntidan tashqarida yangi nusxa saqlang va chorakda bir marta tiklashni sinang. Reklamadan kelgan lidlar jadvallaringizga qanday tushishini tashqaridan ko‘rishni istasangiz, Level Marketing bepul audit taklif qiladi.

## Shu mavzuda yana

- [cPanel nima: hosting paneli, kirish va 8 ta kerakli bo‘lim](/blog/cpanel-biznes-uchun/)
- [SQL so‘rovlar uchun neyroset: 8 prompt va xatolarni tekshirish](/blog/sql-sorovlar-uchun-neyroset/)
- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
