---
title: PostgreSQL nima va qanday ishlatiladi: sodda qo‘llanma
description: PostgreSQL — bepul ochiq kodli ma’lumotlar bazasi: versiyalar, o‘rnatish, birinchi jadval va so‘rov, zaxira nusxa, MySQL bilan farqi va biznes misoli.
date: 2026-12-26
slug: postgresql-nima-va-qanday-ishlatiladi
type: article
tags: PostgreSQL, ma’lumotlar bazasi, SQL, server
key: postgresql-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

PostgreSQL — bepul, ochiq kodli relyatsion ma’lumotlar bazasi boshqaruv tizimi: ma’lumot jadvallarda saqlanadi, SQL so‘rovlari bilan o‘qiladi va o‘zgartiriladi. U sayt, CRM, onlayn do‘kon va hisob-kitob tizimlarining «ombori» bo‘lib ishlaydi: mijozlar, buyurtmalar va to‘lovlar aloqali va ishonchli turadi.

## PostgreSQL nima uchun kerak

Ko‘p odam bir vaqtda yozadigan, aloqali ma’lumot bor dasturlar uchun. Misol: o‘quv markazda o‘quvchi, guruh, dars va to‘lov alohida jadvalda, lekin bir-biriga bog‘langan. Baza shu bog‘lanishni nazorat qiladi: mavjud bo‘lmagan guruhga o‘quvchi yozib bo‘lmaydi. [Ma’lumotlar bazasi nima](/blog/malumotlar-bazasi-nima/) maqolasi asosiy tushunchalarni beradi.

Rasmiy [litsenziya](https://www.postgresql.org/about/licence/) erkin va ochiq: dasturdan foydalanish uchun litsenziya puli to‘lanmaydi. Pul server, sozlash va mutaxassisga ketadi.

## Versiyalar va qo‘llab-quvvatlash

2026-yil dekabr holatiga eng yangi yirik versiya 19 (2026-yil 19-noyabrda chiqqan). Har bir yirik versiya 5 yil qo‘llab-quvvatlanadi ([rasmiy siyosat](https://www.postgresql.org/support/versioning/)).

| Versiya | Holat | Yakuniy sana |
|---|---|---|
| 19 | qo‘llab-quvvatlanadi | 2031-yil noyabr |
| 18 | qo‘llab-quvvatlanadi | 2030-yil noyabr |
| 17 | qo‘llab-quvvatlanadi | 2029-yil noyabr |
| 14 | tugagan | 2026-yil 12-noyabr |

Eski versiyada turgan bo‘lsangiz, ko‘chirishni rejalang va oldin sinov serverida tekshiring.

## Birinchi jadval va so‘rov

O‘rnatgach, `psql` yoki grafik mijoz orqali ulanasiz. Do‘kon uchun eng sodda misol:

```
CREATE TABLE customers (
  id serial PRIMARY KEY,
  name text NOT NULL,
  phone text UNIQUE
);
INSERT INTO customers (name, phone) VALUES ('Aziza', '+998900000000');
SELECT name, phone FROM customers WHERE name = 'Aziza';
```

Telefon raqami takrorlansa, baza xato qaytaradi: `UNIQUE` cheklovi dublikat mijozdan himoya qiladi. SQL buyruqlari [SQL nima](/blog/sql-nima/) maqolasida.

## Jadvallar qanday bog‘lanadi: o‘quv markaz misoli

Bog‘lanish tashqi kalit orqali o‘rnatiladi: bir jadvaldagi ustun boshqa jadvalning kalitiga ishora qiladi. Shartli tuzilma quyidagicha.

| Jadval | Muhim ustunlar | Bog‘lanish |
|---|---|---|
| students | id, ism, telefon | — |
| groups | id, nom, o‘qituvchi | — |
| enrollments | student_id, group_id, sana | ikkalasiga |
| payments | id, student_id, summa, sana | o‘quvchiga |

Shunday tuzilmada bitta o‘quvchi bir nechta guruhda o‘qiy oladi, to‘lov esa doim kimga tegishli ekani ma’lum. «Bu oy kim to‘lamagan?» degan savol bitta so‘rov bilan javob topadi. Bir xil ma’lumotni bir necha joyga yozmang: ism o‘zgarsa, faqat bitta qatorni tuzatasiz.

## Indeks va tezlik

Jadval kattalashganda qidiruv sekinlashishi mumkin. Ko‘p qidiriladigan ustunga indeks qo‘yiladi, masalan telefon yoki sana bo‘yicha: `CREATE INDEX ON payments (sana);`. Har ustunga indeks qo‘ymang — yozish sekinlashadi va joy egallaydi. So‘rov nima uchun sekinligini `EXPLAIN` buyrug‘i ko‘rsatadi.

## Level Marketing tajribasi: mijoz ma’lumoti tartibsiz bo‘lsa

Level Marketing — Toshkentdagi marketing agentligi; 3 yil ichida 200 dan ortiq loyiha qildik va o‘z CRM tizimimizdan foydalanamiz. Undagi AI-yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Shunday tekshiruvlar tartibli bazasiz mumkin emas.

Maslahat: texnologiyani tanlashdan oldin qaysi maydonlar majburiy ekanini yozing — telefon, manba, sana, holat, mas’ul. Reklamadan kelgan lidda manba yozilmasa, qaysi reklama ishlaganini bilmaysiz. B2B va ishlab chiqarishda reklama kabinetlarimizda lid narxi taxminan $1,89 bo‘lgan, hududlarda $1,33, Toshkentda $2,18 — bunday taqqoslash uchun bazada hudud maydoni bo‘lishi shart. Ma’lumot yig‘ish jarayoningizni ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

Ma’lumotlar bazasini tanlashdan oldin kim uni har kuni to‘ldirishini va kim tekshirishini yozib qo‘ying.

## O‘rnatish va ishga tushirish bosqichlari

1. Rasmiy saytdan operatsion tizimingizga mos paketni yoki bulutli xizmatni tanlang.
2. Administrator parolini kuchli qiling va xavfsiz saqlang.
3. Alohida baza va alohida foydalanuvchi yarating: ilova superuser bilan ulanmasin.
4. Tashqi tarmoqdan kirishni faqat kerak bo‘lsa oching.
5. Zaxirani sozlang va tiklab sinab ko‘ring.

## Zaxira nusxa

Zaxirani `pg_dump` yordamida olasiz; bu bazaning mantiqiy nusxasini beradi:

```
pg_dump -Fc shop_db > shop_2026-12-26.dump
pg_restore -d shop_test shop_2026-12-26.dump
```

Nusxani boshqa serverda yoki omborda saqlang. Zaxira tiklab ko‘rilmaguncha bor deb hisoblamang.

## PostgreSQL va MySQL farqi

| Mezon | PostgreSQL | MySQL |
|---|---|---|
| Murakkab so‘rov va turlar | Boy imkoniyat (JSON, geografiya uchun PostGIS) | Oddiyroq holatlarga qulay |
| Hosting’da tarqalishi | Ko‘pincha VPS kerak | Arzon hostinglarda ko‘p |
| Litsenziya | PostgreSQL License | GPL va tijoriy |
| Qachon tanlash | Hisob-kitob, analitika, o‘sayotgan loyiha | Tayyor CMS saytlar |

[MySQL nima](/blog/mysql-biznes-uchun/) maqolasida batafsil. Tanlov ko‘pincha dasturchi bilimiga va tayyor tizim talabiga bog‘liq.

## Qachon PostgreSQL ortiqcha

100 mijozli kichik ro‘yxat uchun Google Sheets yetadi. Tayyor CRM ishlatsangiz, bazani o‘zingiz boshqarmaysiz. Alohida baza o‘z dasturi bor, texnik xodim yoki pudratchi mavjud biznesga kerak. Kodni yozish uchun [Python](/blog/python-nima/) kabi til ishlatiladi.

## Huquqlar: kim nimani ko‘radi

Bazada rollar yaratiladi va har biriga faqat kerakli huquq beriladi. Hisobot oluvchi xodimga faqat o‘qish (`SELECT`), ilovaga yozish va o‘zgartirish, administratorga esa tuzilmani boshqarish. Shunda xato so‘rov yoki sizib chiqqan parol butun bazani buzmaydi. Xodim ketganda rolini o‘chiring. Parollarni kod ichida ochiq yozmang, alohida sozlama faylida saqlang.

## Bulutli xizmat yoki o‘z server

Bulutli boshqariladigan PostgreSQL’da zaxira va yangilanishlarning bir qismini provayder bajaradi, evaziga oylik to‘lov olinadi. O‘z serveringizda arzonroq bo‘lishi mumkin, ammo yangilash, xavfsizlik va zaxira sizning zimmangizda. Texnik mas’ul bo‘lmasa, boshqariladigan variant ko‘pincha xavfsizroq. Narx va ma’lumot joylashuvi talablarini provayderning rasmiy sahifasidan tekshiring.

## Dasturchidan nimani so‘rash kerak

Jadvallar tavsifini sodda tilda, o‘qish uchun kirish huquqini, zaxira jadvalini va oxirgi muvaffaqiyatli tiklash sanasini so‘rang. Ijrochi almashsa, mijozlar qayerda saqlanishini va ma’lumotni qanday qaytarishni bilasiz.

## Savol-javob

### PostgreSQL bepulmi

Dasturning o‘zi bepul, server va mutaxassis uchun to‘laysiz.

### O‘zbek harflari saqlanadimi

UTF-8 kodlashli baza tanlansa, lotin va kirill harflari to‘g‘ri saqlanadi.

### Qayerda o‘rganaman

Rasmiy hujjatlar va sinov bazasi yaxshi boshlanish.

### Postgres va PostgreSQL bir narsami

Ha, Postgres — qisqa nom.

## Xulosa

PostgreSQL ishonchli va bepul asos. Biznes egasi uchun eng muhimi: qaysi maydonlar yig‘ilishini hal qilish, huquqlarni cheklash va zaxirani tiklab tekshirish.

## Shu mavzuda yana

- [SQL nima: buyruqlari, misollari va kimga kerak](/blog/sql-nima/)
- [MySQL nima: ma’lumotlar bazasi, phpMyAdmin va zaxira nusxa](/blog/mysql-biznes-uchun/)
- [Ma’lumotlar bazasi nima: turlari, misoli va tuzilishi](/blog/malumotlar-bazasi-nima/)
