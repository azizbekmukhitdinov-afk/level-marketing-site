---
title: Google BigQuery nima va qanday ishlatiladi: narxi
description: Google BigQuery — bulutdagi ma’lumotlar ombori: bepul limit va narx, sandbox bilan boshlash, so‘rov xarajatini kamaytirish va reklama ma’lumoti misoli.
date: 2026-12-26
slug: google-bigquery-nima-va-qanday-ishlatiladi
type: article
tags: BigQuery, Google Cloud, analitika, SQL
key: google-bigquery-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Google BigQuery — Google Cloud’dagi server sozlashni talab qilmaydigan ma’lumotlar ombori: katta hajmdagi jadvallarni SQL bilan tahlil qilasiz. To‘lov asosan so‘rov o‘qigan ma’lumot hajmi va saqlash uchun olinadi; har oy bepul limit bor, shuning uchun kichik biznes ham sinab ko‘rishi mumkin.

## BigQuery nima uchun kerak

Reklama kabinetlari, sayt statistikasi, CRM va kassadan keladigan ma’lumotlarni bitta joyda yig‘ib, savol berish uchun. Masalan: qaysi kampaniya lidlari sotib oldi, qaysi filialda qaytishlar ko‘p. Bunday savollar uchun oddiy jadval qatori sekinlashadi yoki chalkashadi. Tushunchalar uchun [data analitika](/blog/data-analitika-nima/) maqolasini o‘qing.

## Narx: bepul limit va on-demand

[Rasmiy narxlar](https://cloud.google.com/bigquery/pricing) bo‘yicha 2026-yil dekabr holatiga: on-demand hisobida har oyda birinchi 1 TiB so‘rov ma’lumoti bepul, undan keyingisi TiB uchun $6,25; saqlashda dastlabki 10 GiB bepul. Mintaqaga qarab stavkalar farqlanishi mumkin, o‘z mintaqangiz jadvalini tekshiring. Quvvat (slot) bo‘yicha to‘lov ham bor.

| Holat (shartli) | So‘rov hajmi oyiga | Xarajat |
|---|---|---|
| Kichik do‘kon hisoboti | 20 GiB | $0 (limit ichida) |
| Agentlik hisoboti | 1 TiB | $0 |
| Faol analitika | 3 TiB | 2 TiB × $6,25 = $12,50 |

Saqlash va boshqa xizmatlar alohida qo‘shiladi.

## Sandbox: karta kiritmasdan boshlash

[BigQuery sandbox](https://cloud.google.com/bigquery/docs/sandbox) kredit karta va billing hisobisiz sinash imkonini beradi. Limitlar: umrbod 10 GiB saqlash, oyiga 1 TiB so‘rov, jadvallar 60 kundan keyin avtomatik o‘chadi; DML va streaming kabi imkoniyatlar yopiq.

Boshlash tartibi:

1. Google hisobi bilan [BigQuery Studio](https://console.cloud.google.com/bigquery)ga kiring.
2. Mamlakatni tanlab, shartlarni qabul qiling.
3. Loyiha yarating.
4. Ochiq ma’lumotlar to‘plamida so‘rov sinang.
5. CSV yuklab, o‘z jadvalingizni yarating.

O‘zbekistondan to‘lovli billing ochish imkoniyatini hisob yaratishda tekshiring.

## BigQuery oddiy bazadan nimasi bilan farq qiladi

Sayt yoki CRM ortidagi baza tez-tez kichik yozuvlar qo‘shadi va o‘zgartiradi: buyurtma ochildi, holat yangilandi. BigQuery esa katta hajmni o‘qib, umumlashtirish uchun: oylik tushum, kampaniyalar bo‘yicha xarajat. U ustunlar bo‘yicha saqlaydi, shuning uchun bitta ustunni million qatordan yig‘ish tez bo‘ladi. Ilovaning kundalik bazasi sifatida uni ishlatmang; baza uchun [PostgreSQL](/blog/postgresql-nima-va-qanday-ishlatiladi/) kabi tizim mos.

## Kichik biznes uchun amaliy sxema

Toshkentdagi mebel do‘koni misolida (shartli): reklama xarajati haftada bir CSV bilan yuklanadi, CRM’dan lidlar va sotuvlar ham CSV bilan keladi. BigQuery’da ikkalasi kampaniya nomi orqali ulanadi, natija Data Studio’da ko‘rsatiladi (bu sobiq Looker Studio: [2026-yil aprelida nom o‘zgardi](https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio)). Shunda «lid narxi» yoniga «sotuv narxi» qo‘shiladi. Ulanish ishlashi uchun kampaniya nomlari ikkala manbada bir xil yozilishi kerak, aks holda qatorlar topilmaydi.

## Loyihadan oldin savollar ro‘yxati

Avval qaysi qarorni qabul qilmoqchisiz, ma’lumot qayerdan keladi, kim yangilaydi, xato bo‘lsa kim tuzatadi va natijani kim o‘qiydi — shularni yozing. Javob bo‘lmasa, ombor qurish erta. Birinchi hisobotni bitta savol atrofida qiling va ishlashini tasdiqlagach kengaytiring.

## Level Marketing tajribasi: reklama raqamlarini solishtirish

Level Marketing — Toshkentdagi marketing agentligi; reklama kabinetlarimizda $600 000 dan ortiq byudjet boshqarilgan va 3 000 ga yaqin reklama videosini tahlil qilganmiz: hook rate, hold rate va lid narxini solishtirdik. Bunday tahlilda har bir videoni bir xil ustunlarda yozish shart.

Maslahat: BigQuery’ga o‘tishdan oldin bitta jadvalni tartibga keltiring: sana, kabinet, kampaniya, xarajat, lid, sotuv holati. Reklama kabinetlarimizda Toshkent va butun mamlakat auditoriyasi narxi farq qilgan: kurslarda $1,58 va $0,55. Bunday farqni ko‘rish uchun hudud ustuni kerak. Ta’lim bo‘yicha 25 dan ortiq loyiha tajribamiz bor. Ma’lumotlaringiz qaror uchun yetarlimi — [bepul auditda](/ariza/) ko‘rib chiqamiz.

Boshlanishda bitta hafta davomida shu jadvalni qo‘lda to‘ldirib ko‘ring: qaysi ustun yetishmayotgani tez bilinadi.

Bitta «manba» ustuni xaridor qayerdan kelgani haqidagi bahsni tugatadi.

## Narxni nazorat qilish usullari

- `SELECT *` o‘rniga faqat kerakli ustunlarni yozing: BigQuery ustunlar bo‘yicha o‘qiydi.
- So‘rov bajarishdan oldin o‘qiladigan hajm taxminini ko‘ring.
- Jadvalni sana bo‘yicha partitsiyalang va `WHERE` bilan davrni cheklang.
- Loyihada kunlik kvota va byudjet ogohlantirishini sozlang.

Misol so‘rov:

```
SELECT campaign, SUM(spend) AS xarajat, SUM(leads) AS lid
FROM `loyiha.marketing.ads`
WHERE date >= '2026-12-01'
GROUP BY campaign
ORDER BY xarajat DESC;
```

## Qachon BigQuery kerak emas

Ma’lumot bir necha ming qator bo‘lsa, Google Sheets yoki Data Studio yetarli ([hisobot yig‘ish qo‘llanmasi](/blog/looker-studio-hisobot/) eski nom bilan yozilgan). BigQuery SQL bilimi va tartibli ma’lumot talab qiladi. [SQL nima](/blog/sql-nima/) va [Google Cloud](/blog/google-cloud-biznes-uchun/) bo‘yicha boshlang‘ich maqolalar bor. Dashboard uchun esa GA4 eksporti yoki ulagichlar kerak bo‘lishi mumkin.

## Jamoada ishlash va huquqlar

Loyihaga kirishni rol bo‘yicha bering: tahlilchi o‘qiydi va so‘rov yozadi, rahbar faqat dashboard ko‘radi. Mijoz shaxsiy ma’lumotlarini yuklamasdan oldin kerakligini va ruxsatni aniqlang; telefon o‘rniga identifikator ishlatish xavfni kamaytiradi.

## Ma’lumotni yuklash yo‘llari

Eng oson yo‘l — CSV faylni interfeys orqali yuklash: ustun turlarini o‘zingiz belgilaysiz. Keyingi bosqichda Google Sheets jadvalini tashqi manba sifatida ulash mumkin, lekin katta hajmda bu sekinroq. Doimiy oqim uchun ulagich yoki dasturchi yozgan skript kerak bo‘ladi. GA4 ma’lumotini BigQuery’ga eksport qilish imkoniyati alohida sozlanadi, shartlarini Google hujjatlaridan tekshiring. Har yuklashdan keyin qator sonini manba bilan solishtiring: bitta tushib qolgan kun butun hisobotni buzadi.

## Bir oydan keyin foydani baholash

Hisobot asosida qanday qaror qabul qilinganini yozib boring: sust kampaniya to‘xtatildimi, byudjet hududlar orasida qayta taqsimlandimi. Hech narsa o‘zgarmasa, hisobotni soddalashtiring.

## Savol-javob

### BigQuery bepulmi

Limit ichida bepul bo‘lishi mumkin; limitdan tashqarisi pulli.

### SQL bilmasam bo‘ladimi

Sodda so‘rovlarni o‘rganish mumkin, [SQL uchun AI promptlari](/blog/sql-sorovlar-uchun-neyroset/) yordam beradi, natijani tekshiring.

### Excel faylni yuklasa bo‘ladimi

CSV ko‘rinishida yuklash eng oson.

### Ma’lumot qayerda saqlanadi

Dataset yaratishda mintaqa tanlanadi; talablarga mosini tanlang.

## Xulosa

BigQuery ko‘p manbali ma’lumotni SQL bilan tahlil qiladi. Sandbox’da sinang, xarajatni ustun va davr bo‘yicha cheklang, savolni aniq qo‘ying.

## Shu mavzuda yana

- [SQL nima: buyruqlari, misollari va kimga kerak](/blog/sql-nima/)
- [Data analitika nima: turlari, vositalari va oddiy misol](/blog/data-analitika-nima/)
- [Looker Studio’da biznes egasi uchun hisobot: qadamma-qadam](/blog/looker-studio-hisobot/)
