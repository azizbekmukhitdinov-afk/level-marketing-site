---
title: Ma’lumotlar bazasi turlari: 6 model va tanlov jadvali
description: Ma’lumotlar bazasi turlari: relyatsion, hujjatli, kalit-qiymat, ustunli, grafli va vektorli. Misollar, taqqoslash jadvali va kichik biznes uchun tanlov.
date: 2026-12-26
slug: malumotlar-bazasi-turlari
type: article
tags: ma’lumotlar bazasi, SQL, NoSQL, biznes
key: malumotlar-bazasi-turlari
rubric: biznes
cohort: biz2
---

Ma’lumotlar bazasi turlari ma’lumot qanday tartibda saqlanishiga qarab ajratiladi: relyatsion (jadvalli), hujjatli, kalit-qiymat, ustunli, grafli va vektorli. Kichik biznesning mijoz, buyurtma va to‘lov ma’lumotlari uchun deyarli har doim relyatsion baza yetadi. Qolgan turlar aniq bir vazifa paydo bo‘lganda qo‘shiladi.

## Ma’lumotlar bazasi turlari: taqqoslash jadvali

Jadval har bir modelning eng kuchli tomonini ko‘rsatadi.

| Tur | Ma’lumot shakli | Qachon mos | Misol vazifa | Tanilgan dastur |
|---|---|---|---|---|
| Relyatsion | bog‘langan jadvallar | aniq tuzilma, hisob-kitob | buyurtma va to‘lov | PostgreSQL, MySQL |
| Hujjatli | moslashuvchan hujjatlar | maydonlar har xil | mahsulot katalogi | MongoDB |
| Kalit-qiymat | kalit va qiymat | juda tez o‘qish | savatcha, sessiya | Redis |
| Ustunli | ustunlar bo‘yicha saqlash | katta hisobotlar | reklama statistikasi | ClickHouse |
| Grafli | tugun va aloqalar | bog‘lanish muhim | tavsiyalar, «kim kimni olib keldi» zanjiri | Neo4j |
| Vektorli | matn yoki rasm vektorlari | ma’no bo‘yicha qidiruv | AI yordamchi bilim bazasi | pgvector, Qdrant |

## Relyatsion baza

Relyatsion baza ma’lumotni qator va ustunli jadvallarda saqlaydi, jadvallar esa kalitlar orqali bog‘lanadi. Mijozlar jadvalidagi ID buyurtmalar jadvalida qayta ishlatiladi, shuning uchun telefon raqamini har buyurtmada qayta yozish shart emas. So‘rovlar SQL tilida yoziladi. Tuzilma va kalitlar haqida: [Ma’lumotlar bazasi nima: turlari, misoli va tuzilishi](/blog/malumotlar-bazasi-nima/).

## NoSQL turlari: hujjatli, kalit-qiymat, ustunli, grafli

NoSQL — bitta texnologiya emas, jadvalli bo‘lmagan modellar umumiy nomi. Hujjatli bazada har bir yozuv o‘z maydonlariga ega bo‘lishi mumkin: telefon uchun xotira hajmi, ko‘ylak uchun o‘lcham. Kalit-qiymat bazasi bitta kalit bo‘yicha javobni tez beradi. Ustunli baza millionlab qatordan bir necha ustunni yig‘ib hisoblashga mo‘ljallangan. Grafli baza «kim kimni olib keldi» kabi aloqalarni qidirishda qulay.

## Vektorli baza

Vektorli baza matn yoki rasmni sonlar qatori sifatida saqlab, ma’nosi yaqin yozuvlarni topadi. Mijoz «yetkazib berasizmi?» desa, bazadagi «dostavka shartlari» parchasi topiladi. AI yordamchi quradigan bizneslarga kerak: [Vektorli ma’lumotlar bazasi nima: ishlashi va misol](/blog/vektorli-malumotlar-bazasi-nima/).

## Level Marketing tajribasi: baza turi emas, tartib muhim

Level Marketing — Toshkentda 3 yildan beri ishlayotgan marketing agentligi, reklama kabinetlarimiz orqali 200 dan ortiq loyiha o‘tgan. Meta lid-formalari bo‘yicha o‘rtacha lid narxi ta’lim sohasida taxminan 1,59 dollar, B2B va ishlab chiqarishda 1,89 dollar. Har bir lid — bazadagi yangi qator, u yo‘qolsa, to‘langan reklama ham yo‘qoladi.

O‘z CRM’imizda AI yordamchi qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatib turadi. Shundan amaliy maslahat: baza turini tanlashdan oldin har bir yozuvda uchta maydon majburiy ekanini belgilang — manba, mas’ul va holat. Ular bo‘lmasa, eng kuchli baza ham «bu mijoz kimniki va qayerdan kelgan» degan savolga javob bermaydi.

Arizalaringiz qanday saqlanayotganini [bepul auditda](/ariza/) ko‘rib chiqamiz.

Bizda arizaga 30 daqiqada javob berish qoidasi ham bor. Yozuv kimniki va qachondan kutayotgani ko‘rinmasa, bunday muddatni nazorat qilib bo‘lmaydi.

## Joylashuv va boshqaruv bo‘yicha turlari

Model bilan birga bazani qayerda saqlash ham tanlanadi.

| Variant | Kim boshqaradi | Afzalligi | E’tibor beriladigan joy |
|---|---|---|---|
| Lokal kompyuter | o‘zingiz | internetga bog‘liq emas | nosozlikda yo‘qolishi mumkin |
| O‘z serveri | dasturchi yoki admin | to‘liq nazorat | xizmat ko‘rsatish xarajati |
| Bulutli xizmat | provayder | zaxira va kengayish oson | oylik to‘lov, joylashuv |

Shaxsiy ma’lumot bilan ishlaganda O‘zbekistonning [«Shaxsga doir ma’lumotlar to‘g‘risida»gi qonuni](https://lex.uz/docs/4396428) talablarini, jumladan saqlash joyiga oid normalarni yurist bilan tekshiring.

## Qaysi birini tanlash kerak

Tanlov savollardan boshlanadi: ma’lumot tuzilmasi qanchalik bir xil, hisob-kitob aniqligi muhimmi, hajm qanday, kim qo‘llab-quvvatlaydi.

| Vaziyat | Boshlash uchun variant |
|---|---|
| 1–2 xodim, kuniga bir necha buyurtma | elektron jadval, tartibli ustunlar bilan |
| Sotuv bo‘limi, qo‘ng‘iroqlar | tayyor CRM (ichida relyatsion baza) |
| Internet-do‘kon yoki ilova | PostgreSQL yoki MySQL |
| Hujjatlar bo‘yicha AI qidiruv | relyatsion baza va vektor kengaytmasi |

Sodda jadvaldan boshlayotgan bo‘lsangiz, ustunlar namunasi: [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/).

## Ko‘p uchraydigan xatolar

Birinchisi — modaga qarab NoSQL tanlash: keyin buyurtma va to‘lovni bog‘lash qiyinlashadi. Ikkinchisi — zaxira nusxani bir marta ham tiklab ko‘rmaslik. Uchinchisi — hamma xodimga to‘liq huquq berish. Oyiga bir marta zaxiradan sinov tiklash qiling va ishdan ketgan xodim kirishini shu kuniyoq yoping.

## Misol: bitta o‘quv markazida turli bazalar

Shartli o‘quv markazini olaylik. Unda o‘quvchilar, guruhlar, to‘lovlar, saytdagi kurs tavsiflari va ko‘p beriladigan savollar bor. Har bir ma’lumot qayerga tushishini ko‘ramiz:

| Ma’lumot | Mos tur | Sababi |
|---|---|---|
| O‘quvchi, guruh, to‘lov | relyatsion | summalar va bog‘lanishlar aniq bo‘lishi shart |
| Kurs sahifasi tavsiflari | hujjatli yoki relyatsion | har kursda maydonlar farqli |
| Kabinetga kirish sessiyasi | kalit-qiymat | tez va vaqtinchalik |
| Savol-javob bo‘yicha AI qidiruv | vektorli | savol boshqacha so‘zlar bilan beriladi |

Amalda boshida bitta relyatsion baza yetadi. Ikkinchi turni faqat u hal qiladigan muammo paydo bo‘lganda qo‘shing: har bir yangi tizim zaxira, parol va nazoratni talab qiladi.

## Bazani topshirib olishda nimani so‘rash kerak

Dasturchi yoki pudratchi tizim qursa, shartnomaga quyidagilarni yozdiring:

1. ma’lumotlar kimga tegishli va kirish huquqlari kimda;
2. zaxira qanchalik tez-tez olinadi va qayerda turadi;
3. to‘liq eksport qaysi formatda beriladi;
4. jadvallar va maydonlar tavsifi hujjat sifatida topshiriladimi;
5. hamkorlik tugasa, kirishlar qanday o‘tkaziladi.

Bu savollar texnik emas, egalik masalasi. Javobi yozma bo‘lmagan loyiha keyin bir odamga bog‘lanib qoladi.

## Savol-javob

### Excel ma’lumotlar bazasimi?

To‘liq ma’noda yo‘q. U jadval dasturi: bir vaqtda ko‘p odam ishlashi, yaxlitlik qoidalari va huquqlar cheklangan.

### SQL va NoSQL farqi nima?

SQL bazalari qat’iy jadval va bog‘lanishlarga tayanadi. NoSQL modellar moslashuvchan tuzilma yoki maxsus yuk uchun yaratilgan.

### Bir loyihada ikki xil baza bo‘ladimi?

Ha. Masalan, asosiy ma’lumot relyatsion bazada, tez kesh kalit-qiymat bazasida turishi mumkin.

### CRM uchun qaysi baza kerak?

Tayyor CRM olsangiz, buni o‘ylashingiz shart emas. Muhimi — ma’lumotni eksport qilish imkoni.

## Xulosa

Ma’lumotlar bazasi turlari ko‘p, lekin ko‘pchilik bizneslarga bitta tartibli relyatsion baza yoki tayyor CRM yetadi. Maxsus turlarni aniq ehtiyoj chiqqanda qo‘shing. Ariza va mijoz ma’lumoti qayerda yo‘qolayotganini aniqlash uchun [audit so‘rang](/ariza/).

## Shu mavzuda yana

- [Ma’lumotlar bazasi nima: turlari, misoli va tuzilishi](/blog/malumotlar-bazasi-nima/)
- [Vektorli ma’lumotlar bazasi nima: ishlashi va misol](/blog/vektorli-malumotlar-bazasi-nima/)
- [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/)
