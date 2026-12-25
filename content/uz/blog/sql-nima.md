---
title: SQL nima: buyruqlari, misollari va kimga kerak
description: SQL nima: ma’lumotlar bazasiga so‘rov tili. SELECT, JOIN va GROUP BY misollari, tayyor so‘rov namunalari, o‘rganish rejasi va xavfsizlik qoidalari.
date: 2026-12-25
slug: sql-nima
type: article
tags: SQL, ma’lumotlar bazasi, so‘rov, analitika
key: sql-nima
rubric: biznes
cohort: biz
---

SQL — bu ma’lumotlar bazasi bilan gaplashish tili (Structured Query Language). U orqali kerakli yozuvni topasiz, jamlanma hisoblaysiz, yangi qator qo‘shasiz yoki o‘zgartirasiz. SQL dasturlash tilidan ko‘ra savol berishga o‘xshaydi: nima kerakligini yozasiz, qanday qidirishni baza o‘zi hal qiladi.

## SQL nima uchun kerak

U sotuv hisobotlari, mijoz ro‘yxati, ombor qoldig‘i va sayt ma’lumotlari bilan ishlashda kerak. Excel sekinlashadigan katta jadvallarda ham so‘rov bir necha soniyada javob beradi. Analitik, marketolog, dasturchi va buxgalterga foydali ko‘nikma. Ma’lumot qanday tuzilganini avval [ma’lumotlar bazasi nima](/blog/malumotlar-bazasi-nima/) maqolasidan bilib oling.

## SQL buyruqlari

Asosiy buyruqlar kam va ularning nomi oddiy inglizcha so‘z.

| Buyruq | Vazifasi |
|---|---|
| SELECT | ma’lumotni o‘qish |
| WHERE | shart bo‘yicha saralash |
| GROUP BY | guruhlab hisoblash |
| ORDER BY | tartiblash |
| JOIN | jadvallarni bog‘lash |
| INSERT, UPDATE, DELETE | qo‘shish, o‘zgartirish, o‘chirish |

## SQL so‘rov misoli

Shartli jadval: buyurtmalar (id, mijoz_id, summa, shahar, sana). Toshkentdagi noyabr buyurtmalarini shahar bo‘yicha jamlash kerak bo‘lsa:

```
SELECT shahar, COUNT(*) AS soni, SUM(summa) AS jami
FROM buyurtmalar
WHERE sana >= '2026-11-01' AND sana < '2026-12-01'
GROUP BY shahar
ORDER BY jami DESC;
```

Ikki jadvalni bog‘lash uchun JOIN ishlatiladi: buyurtmalar va mijozlar jadvalini mijoz_id orqali ulab, kim ko‘p xarid qilganini ko‘rasiz.

## JOIN turlari sodda tilda

JOIN ikki jadvalni umumiy ustun orqali ulaydi. INNER JOIN faqat ikkalasida ham mos kelgan qatorlarni qoldiradi. LEFT JOIN chap jadvalning barcha qatorini saqlaydi, o‘ngda mos kelmasa bo‘sh qiymat qo‘yadi. Shu tufayli «hali hech narsa sotib olmagan mijozlar»ni topish mumkin:

```
SELECT m.ism, m.telefon
FROM mijozlar m
LEFT JOIN buyurtmalar b ON b.mijoz_id = m.id
WHERE b.id IS NULL;
```

Bunday ro‘yxat sotuv bo‘limi uchun tayyor qayta aloqa bazasidir, faqat xabar yuborishdan oldin roziligini tekshiring.

## Qaysi bazalar SQL’ni qo‘llaydi

MySQL, PostgreSQL, Microsoft SQL Server, Oracle va SQLite SQL’ga tayanadi. Har birida kichik farqlar bor, masalan sana funksiyalari boshqacha. Bepul boshlash uchun SQLite yoki PostgreSQL qulay. MySQL haqida [alohida qo‘llanma](/blog/mysql-biznes-uchun/) bor.

## Level Marketing tajribasi: so‘rovdan oldin savol

Level Marketing — Toshkentda ishlaydigan marketing agentligi, bizda 25 dan ortiq mutaxassisimiz bor. Hisobot qurishda birinchi ish so‘rov yozish emas, qaysi qarorni qabul qilishimizni aniqlash. Masalan, o‘z Meta kabinetlarimizda Toshkent auditoriyasi butun mamlakatga nisbatan ko‘p sohalarda qimmatroq chiqadi: asbob-uskuna do‘konlarida 0,68 dollarga qarshi 0,45, kurslarda 1,58 dollarga qarshi 0,55. Klinikalar esa istisno, u yerda deyarli farq yo‘q.

Bunday xulosa faqat hudud ustuni to‘g‘ri yozilganda ko‘rinadi. Maslahatimiz: shahar, manba va sanani bitta formatda saqlang, «Toshkent», «toshkent sh.» va «Tashkent» aralashib ketmasin. Ariza va sotuv ma’lumotingizni qanday yig‘ishni [bepul auditda muhokama qilamiz](/ariza/).

Hisobot so‘rovini bir marta tuzib, har oy bir xil ko‘rinishda ishlatish ham odat bo‘lsin.

## O‘rganish rejasi

1. SELECT va WHERE bilan bitta jadvaldan o‘qish.
2. COUNT, SUM, GROUP BY bilan hisobot.
3. JOIN turlari.
4. Ichki so‘rov va oyna funksiyalari.
5. O‘z biznesingiz ma’lumotida mashq.

AI ham so‘rov yozib beradi, ammo tekshirmasdan ishlatmang: [SQL so‘rovlar uchun neyroset](/blog/sql-sorovlar-uchun-neyroset/).

## Xavfsizlik

UPDATE va DELETE’da WHERE unutilsa, butun jadval o‘zgarishi mumkin. Avval SELECT bilan nechta qator ta’sirlanishini ko‘ring, zaxira nusxa oling. Hisobot uchun faqat o‘qish huquqi bering. Foydalanuvchi kiritgan matnni so‘rovga to‘g‘ridan-to‘g‘ri ulamang, aks holda SQL-inyeksiya xavfi paydo bo‘ladi.

## Biznes uchun foydali so‘rovlar

Eng ko‘p beriladigan savollarni tayyor so‘rovga aylantiring.

| Savol | Kerakli buyruqlar |
|---|---|
| Oylik tushum | SUM, WHERE sana |
| Eng ko‘p sotilgan tovar | GROUP BY, ORDER BY, LIMIT |
| Qaytgan mijozlar | GROUP BY, HAVING COUNT > 1 |
| Manba bo‘yicha sotuv | JOIN, GROUP BY |

HAVING guruhlangan natijani saralaydi, WHERE esa guruhlashdan oldingi qatorlarni. Bu farq boshlovchilar ko‘p adashadigan joy.

## Natijani tekshirish

So‘rov xatosiz ishlagani to‘g‘ri javob berdi degani emas. Natijani kichik qo‘l hisobi bilan solishtiring, qatorlar soni kutilganga yaqinmi qarang, takroriy yozuv JOIN’da summani ko‘paytirib yubormaganini tekshiring. Sana chegaralarini ham aniq yozing: oyning oxirgi kuni tushib qolmasin.

## Qachon SQL shart emas

Kuniga bir necha o‘nlab yozuvli biznesda jadval dasturidagi filtr va pivot kifoya. SQL ma’lumot bazada saqlansa, bir nechta jadvalni bog‘lash kerak bo‘lsa yoki hisobot har hafta takrorlansa o‘zini oqlaydi. Dasturchidan hisobot so‘rayotgan bo‘lsangiz ham asosiy tushunchalarni bilish foydali: savolni aniq qo‘yasiz va javobni tekshira olasiz.

Ishga buyurtma berganda savolni shunday yozing: qaysi davr, qaysi holatdagi buyurtmalar, qaytarilganlar hisobga olinadimi, natija qaysi ustunlar bo‘yicha guruhlanadi. Shu to‘rt javob bo‘lsa, so‘rov bir urinishda to‘g‘ri chiqadi.

## Natija qanday ko‘rinadi: misol va o‘qish

So‘rovni yozish yarim ish, natijani to‘g‘ri o‘qish esa qolgan yarmi. Yuqoridagi shahar bo‘yicha so‘rov shartli ma’lumotda quyidagi jadvalni qaytarishi mumkin.

| shahar | soni | jami, so‘m |
|---|---|---|
| Toshkent | 120 | 54 000 000 |
| Samarqand | 45 | 16 200 000 |
| Farg‘ona | 30 | 15 000 000 |

Bu yerda o‘rtacha chekni hisoblash uchun alohida ustun qo‘shish mumkin: `AVG(summa) AS ortacha`. Raqamlarga qarasangiz, Toshkentda o‘rtacha chek 450 000, Samarqandda 360 000, Farg‘onada 500 000 so‘m. Ya’ni buyurtma soni eng kam shahar eng katta chek beryapti.

Shunday xulosadan keyin keyingi savol tug‘iladi: Farg‘onada qaysi tovarlar ko‘p olinyapti? Uni WHERE shahar = 'Farg‘ona' va tovar bo‘yicha GROUP BY bilan tekshirasiz. SQL bilan ishlash odatda shunday zanjir: javob yangi savol beradi.

Matnli qiymatlar aniq mos kelishi kerakligini unutmang. Bazada apostrof turlicha yozilgan bo‘lsa, filtr ba’zi qatorlarni o‘tkazib yuboradi. Shuning uchun shaharni erkin matn emas, tayyor ro‘yxatdan tanlanadigan qilib yig‘ing.

## Savol-javob

### SQL dasturlash tilimi?

Bu so‘rov tili. Unda dastur mantig‘i cheklangan, asosiy vazifa ma’lumot bilan ishlash.

### SQL’ni qancha vaqtda o‘rganish mumkin?

Har kimda har xil. Oddiy SELECT va GROUP BY’ni bir necha haftalik muntazam mashqda o‘zlashtirsa bo‘ladi.

### Excel biladigan odamga osonmi?

Ha, filtr va pivot mantig‘i WHERE va GROUP BY’ga juda yaqin.

### NoSQL nima?

Jadvalga tayanmaydigan bazalar guruhi. Ular SQL o‘rnini to‘liq bosmaydi.

## Xulosa

SQL — ma’lumotdan javob olishning eng foydali ko‘nikmalaridan biri. Kichik jadvalda boshlang, real savol qo‘ying va har o‘zgartirishdan oldin zaxirani tekshiring.

## Shu mavzuda yana

- [Ma’lumotlar bazasi nima: turlari, misoli va tuzilishi](/blog/malumotlar-bazasi-nima/)
- [Data analitika nima: turlari, vositalari va oddiy misol](/blog/data-analitika-nima/)
- [SQL so‘rovlar uchun neyroset: 8 prompt va xatolarni tekshirish](/blog/sql-sorovlar-uchun-neyroset/)
