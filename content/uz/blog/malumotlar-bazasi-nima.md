---
title: Ma’lumotlar bazasi nima: turlari, misoli va tuzilishi
description: Ma’lumotlar bazasi nima: jadval, qator va kalit tushunchasi, relyatsion va NoSQL turlari, Excel’dan farqi va do‘kon uchun tayyor bazaning namunasi.
date: 2026-12-25
slug: malumotlar-bazasi-nima
type: article
tags: ma’lumotlar bazasi, MBBT, CRM, biznes
key: malumotlar-bazasi-nima
rubric: biznes
cohort: biz
---

Ma’lumotlar bazasi — bu ma’lumotlar tartib bilan saqlanadigan, tez qidiriladigan va bir vaqtda ko‘p odam ishlata oladigan elektron ombor. Internet-do‘kondagi tovarlar, klinikadagi bemorlar yozuvi yoki CRM’dagi arizalar — hammasi bazada turadi. Bazani boshqaradigan dastur MBBT, ya’ni ma’lumotlar bazasini boshqarish tizimi deyiladi.

## Ma’lumotlar bazasi qanday tuzilgan

Eng ko‘p uchraydigan bazada ma’lumot jadvallarga bo‘linadi. Har bir jadval bitta narsani saqlaydi: mijozlar, tovarlar yoki buyurtmalar.

- Qator (yozuv): bitta mijoz yoki bitta buyurtma.
- Ustun (maydon): ism, telefon, sana.
- Birlamchi kalit: har qatorning takrorlanmas raqami.
- Tashqi kalit: bir jadvaldan boshqasiga havola.

## Ma’lumotlar bazasi turlari

Turi ma’lumot shakliga qarab tanlanadi.

| Turi | Nima uchun qulay | Mashhur misol |
|---|---|---|
| Relyatsion | buyurtma, to‘lov, ombor | MySQL, PostgreSQL |
| Hujjatli (NoSQL) | o‘zgaruvchan tuzilmali yozuv | MongoDB |
| Kalit-qiymat | tezkor kesh va sessiya | Redis |
| Ustunli | katta hajmli analitika | ClickHouse |

Relyatsion bazalarga so‘rov [SQL](/blog/sql-nima/) tilida yoziladi. MySQL bilan ishlash tafsilotlari [alohida maqolada](/blog/mysql-biznes-uchun/).

## Excel’dan nimasi bilan farq qiladi

Excel hisob uchun qulay, lekin bir necha xodim bir vaqtda yozsa va jadvallar bog‘lansa, xato ko‘payadi. Baza esa huquqlarni ajratadi, noto‘g‘ri qiymatni qabul qilmaydi, o‘zgarishlarni saqlaydi va millionlab qator ichidan tez qidiradi. Kuniga o‘nlab yozuv bo‘lsa jadval yetadi, sotuv bo‘limi ko‘paysa CRM yoki baza kerak bo‘ladi.

## Ma’lumot yaxlitligi qoidalari

Baza foydali bo‘lishi uchun undagi ma’lumot to‘g‘ri qolishi kerak. Buni cheklovlar ta’minlaydi: telefon maydoni bo‘sh qolmaydi, narx manfiy bo‘lmaydi, mavjud bo‘lmagan tovarga buyurtma yozilmaydi. Tranzaksiya esa bir nechta amalni birgalikda bajaradi: pul yechilsa-yu, buyurtma saqlanmasa, hammasi bekor qilinadi.

Yana bir tushuncha indeks. U kitob oxiridagi ko‘rsatkichga o‘xshaydi: ko‘p qidiriladigan ustun, masalan telefon, indekslansa, qidiruv tezlashadi. Lekin har bir ustunga indeks qo‘yish yozishni sekinlashtiradi.

## Namuna: kichik do‘kon bazasi

Quyidagi uch jadvallik tuzilmani o‘zingizga moslab ko‘chiring.

| Jadval | Maydonlar |
|---|---|
| mijozlar | id, ism, telefon, manba, rozilik sanasi |
| tovarlar | id, nom, narx_som, qoldiq |
| buyurtmalar | id, mijoz_id, tovar_id, soni, summa_som, sana, holat |

Buyurtmada mijozning ismi qayta yozilmaydi, faqat mijoz_id turadi. Telefon raqami o‘zgarsa, bitta joyda tuzatasiz va hamma buyurtmada to‘g‘ri ko‘rinadi.

## Level Marketing tajribasi: bazadagi unutilgan lid

Level Marketing — Toshkentdagi 3 yillik marketing agentligi. Ichki ishimizda o‘z CRM’imizdan foydalanamiz: undagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi. Bu shuni ko‘rsatadiki, baza faqat saqlash joyi emas, u harakatni ham boshlashi mumkin.

Maslahatimiz: reklamani yoqishdan oldin har bir ariza qayerga tushishini hal qiling. Telefon, manba, sana va holat — kamida shu to‘rt maydon bo‘lsin. Ariza telegramdagi xabarlar orasida qolib ketsa, reklama puli behuda ketadi. Lidga 30 daqiqa ichida javob berishni ham qoida qilib oling. Sizdagi ariza oqimini [bepul auditda ko‘rib chiqamiz](/ariza/).

Bundan tashqari, CRM’dagi holatlar ro‘yxatini qisqa tutishni maslahat beramiz: «yangi», «bog‘landik», «uchrashuv», «sotildi», «rad». Har holat uchun keyingi qadam va muddat yozilsa, lid egasiz qolmaydi.

## Bazani himoya qilish

Har xodimga o‘z logini, faqat kerakli huquq va muntazam zaxira nusxa. Nusxadan tiklashni ham sinab ko‘ring. Mijoz ma’lumoti saqlansa, [shaxsga doir ma’lumotlar qoidalariga](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) amal qiling.

## Bazani tanlashda savollar

1. Kuniga nechta yozuv qo‘shiladi?
2. Bir vaqtda necha xodim ishlaydi?
3. Qaysi hisobotlar kerak bo‘ladi?
4. Sayt, Telegram-bot va kassa bilan ulanadimi?
5. Kim zaxira va yangilanishga javob beradi?

Shartli misol: kuniga 30 buyurtma va 3 xodimli do‘konga tayyor CRM yoki hisob dasturi odatda yetadi. O‘z bazangizni noldan qurish faqat tayyor vosita jarayoningizga sig‘masa mantiqli.

## Migratsiya: eskisidan ko‘chish

Excel’dan yangi tizimga o‘tganda avval ustunlarni tozalang, takroriy mijozlarni birlashtiring va 100 qatorlik sinov yuklang. Ko‘chirgandan keyin jami summa va mijozlar sonini eskisi bilan solishtiring. Eski faylni o‘chirmang: kamida bir necha oy arxivda, faqat o‘qish uchun saqlang.

## Ko‘p uchraydigan xatolar

Birinchi xato — bitta katakka bir nechta qiymat yozish, masalan ikki telefon raqamini vergul bilan. Ikkinchisi — bir mijozni har buyurtmada qayta kiritish: keyin hisobotda u besh xil odam bo‘lib chiqadi. Uchinchisi — hamma xodimga bitta login berish: kim nimani o‘chirganini bilib bo‘lmaydi. To‘rtinchisi — zaxira bor, lekin uni hech kim tiklab ko‘rmagan.

Bularning oldini olish oson: har maydonga bitta qiymat, mijozga yagona identifikator, har xodimga o‘z hisobi va oyda bir marta nusxadan sinov tiklash. Shuningdek, maydon nomlarini tushunarli yozing va qaysi maydon majburiy ekanini belgilang.

### Bazani qachon yangilash kerak

Quyidagi belgilar eski tartib yetmay qolganini ko‘rsatadi: xodimlar bir faylning turli nusxalari bilan ishlaydi, mijoz ikki marta qo‘ng‘iroq qilinadi yoki umuman unutiladi, hisobotni yig‘ishga yarim kun ketadi, kim qaysi yozuvni o‘zgartirgani noma’lum. Shulardan ikki-uchtasi takrorlansa, CRM yoki bazaga o‘tishni rejalang. O‘tishni sotuv kam bo‘lgan davrga qo‘ying va bir hafta eski faylni ham parallel yuriting.

## Jadvallar qanday bog‘lanadi: shartli yozuvlar

Kalitlar qanday ishlashini real ko‘rinishdagi qatorlarda ko‘rish osonroq. Quyida do‘kon bazasidan shartli parcha.

| buyurtma id | mijoz_id | tovar_id | soni | summa_som |
|---|---|---|---|---|
| 101 | 7 | 3 | 2 | 240 000 |
| 102 | 7 | 5 | 1 | 90 000 |
| 103 | 12 | 3 | 1 | 120 000 |

Mijozlar jadvalida id 7 bo‘lgan qatorda ism va telefon bir marta yozilgan. Tovarlar jadvalida id 3 bo‘lgan tovarning nomi va narxi ham bir joyda turadi. Buyurtma faqat raqam orqali ularga ishora qiladi.

Endi savollarga javob berish oson: 7-mijoz ikki marta buyurtma bergan va jami 330 000 so‘m sarflagan; 3-tovardan 3 dona sotilgan, tushum 360 000 so‘m.

Bitta nozik joyga e’tibor bering. Tovar narxi ertaga o‘zgarsa, eski buyurtma summasi o‘zgarmasligi kerak. Shuning uchun summa (yoki sotilgan paytdagi narx) buyurtmaning o‘zida saqlanadi. Mijozning telefoni esa aksincha, faqat bitta joyda tursin, chunki har doim oxirgi qiymati kerak. Baza loyihalashda har bir maydon uchun shu savolni bering: tarixiy qiymat kerakmi yoki joriysi?

## Savol-javob

### Mijozlar bazasi ham ma’lumotlar bazasimi?

Ha, agar u tartibli saqlansa. Telefondagi kontaktlar ro‘yxati esa to‘liq baza o‘rnini bosmaydi.

### MBBT va baza farqi nima?

Baza — ma’lumotlarning o‘zi, MBBT — ularni yozadigan, qidiradigan va himoya qiladigan dastur.

### Bazani o‘zim yarata olamanmi?

Oddiy variantni Google Sheets yoki kodsiz konstruktorlarda qurish mumkin. Murakkab tizimga dasturchi kerak.

### Baza qayerda saqlanadi?

O‘z serveringizda yoki bulut xizmatida. Tanlashda narx, zaxira va qonun talablarini hisobga oling.

## Xulosa

Baza tartib, kalitlar va huquqlar orqali ma’lumotni ishonchli qiladi. Avval qaysi savollarga javob kerakligini yozing, keyin jadvallarni shunga qarab tuzing.

## Shu mavzuda yana

- [SQL nima: buyruqlari, misollari va kimga kerak](/blog/sql-nima/)
- [Server nima: turlari, vazifasi va biznesga qaysi biri](/blog/server-nima/)
- [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/)
