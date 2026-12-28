---
title: SQL so‘rovlar uchun neyroset: 8 prompt va xatolarni tekshirish
description: SQL so‘rovlar uchun neyroset: jadval tavsifidan so‘rov olish, 8 ta prompt, namunaviy sxema, JOIN xatolari, faqat o‘qish huquqi va mijoz ma’lumotini yubormaslik qoidasi.
date: 2026-12-12
slug: sql-sorovlar-uchun-neyroset
type: article
tags: SQL so‘rov, neyroset, CRM hisobot, prompt, ma’lumotlar bazasi
key: sql-sorovlar-uchun-neyroset
rubric: biznes
---

SQL so‘rovlar uchun neyroset — jadvallar tavsifi va savolingiz bo‘yicha SELECT so‘rovini yozib beradigan va mavjud so‘rovni tushuntirib beradigan chat-yordamchi. Dasturchi bo‘lmagan egasi yoki marketolog lidlarni manba bo‘yicha, takroriy xaridlarni va menejerlar konversiyasini oladi. Faqat jadval tuzilishini yuboring, mijoz ma’lumotini emas; so‘rovni faqat o‘qish huquqi bilan ishga tushiring.

## Neyroset SQL so‘rov uchun nima qila oladi

«SQL so‘rov uchun neyroset» deb qidirgan tadbirkor odatda bir narsani xohlaydi: «CRM bazasidan raqamni olay, dasturchini kutmay». Bu mumkin, lekin to‘g‘ri tartibda.

| Bosqich | Vosita turi | Inson nimani tekshiradi |
|---|---|---|
| Savolni aniqlash («nima sanaymiz?») | siz | lid nima, sotuv nima — ta’rif bir xilmi |
| Jadval tavsifi | siz (nomlar, ustunlar, bog‘lanishlar) | maxfiy ma’lumot qo‘shilmaganmi |
| SQL qoralamasi | chat-yordamchi | ustun va jadval nomlari haqiqatan mavjudmi |
| Tushuntirish | chat-yordamchi | mantiq savolingizga mos keladimi |
| Ishga tushirish | SQL-klient yoki hisobot vositasi, faqat o‘qish huquqi | natija mantiqiy raqammi |
| Tekshirish | qo‘lda, kichik tanlanma bilan | takrorlar va bo‘sh qiymatlar |

Bu maqola «ma’lumotlar bazasidan hisobot olish» ni qamrab oladi. Jadval va Excel bilan ishlash uchun [Ma’lumotlar tahlili uchun sun’iy intellekt: jadval va tekshiruv](/blog/analitik-uchun-suniy-intellekt/) va [Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi](/blog/excel-uchun-promptlar/) maqolalariga qarang.

## Neyrosetga bazani qanday tasvirlash kerak: namunaviy sxema

Neyroset sizning jadvallaringizni ko‘rmaydi. U ustun nomini o‘ylab topadi — bu eng ko‘p uchraydigan xato. Shuning uchun har suhbat boshida sxemani bering. Quyida shartli sxema (o‘z bazangizdagi nomlarni qo‘ying):

```
leads(id, created_at, source, campaign, manager_id, status)
managers(id, name)
orders(id, lead_id, amount, created_at)
```

Bu yerda `source` — manba (Instagram, Telegram, sayt), `status` — lid holati, `amount` — buyurtma summasi so‘mda. Hech qanday ism, telefon va manzil ustuni kerak emas: so‘rov yozish uchun ularning nomi yetarli, qiymati emas.

Lid holatlari va ta’riflarini bir xil yuritish uchun [CRM’da lid statuslari: har birining ta’rifi va o‘tish qoidasi](/blog/crm-lid-statuslari/) maqolasidan foydalaning.

## 8 ta tayyor prompt: SQL so‘rov uchun neyroset

**1. Rolni va sxemani o‘rnatish.**

> Sen SQL bo‘yicha yordamchisan. Men dasturchi emasman. Mana bazamning tuzilishi: [yuqoridagi 3 qator]. Faqat shu jadvallar va ustunlardan foydalan, yangi nom to‘qima. Agar savolim uchun ma’lumot yetmasa, qaysi ustun yo‘qligini ayt. Faqat SELECT yoz, INSERT/UPDATE/DELETE yozma.

**2. Manba bo‘yicha lidlar.**

> Joriy oy uchun har bir manba bo‘yicha lidlar sonini chiqar. Natija: manba, lidlar soni, ulushi foizda. Tartib: lidlar soni kamayish bo‘yicha. Qo‘llanilgan sana filtrini izohla.

**3. Menejerlar konversiyasi.**

> Har bir menejer uchun: nechta lid oldi, ulardan nechtasi «sotuv» holatiga yetdi, konversiya foizda. Bo‘linish nolga teng bo‘lsa xato chiqmasin.

**4. Takroriy xaridlar.**

> Bir xil lid uchun 2 va undan ortiq buyurtma bo‘lganlar ro‘yxatini chiqar: lid id, buyurtmalar soni, jami summa. Buyurtmalarni ikki marta sanamaslik uchun nimaga e’tibor berganingni yoz.

**5. Mavjud so‘rovni tushuntirish.**

> Mana so‘rov: [kod]. Uni oddiy tilda 5 jumlada tushuntir: nimani hisoblaydi, qaysi jadvallarni bog‘laydi, qaysi sana oralig‘i, qaysi qatorlar tashlab yuboriladi. Keyin 3 ta ehtimoliy xatoni ayt.

**6. Xatoni topish.**

> Bu so‘rov natijasi kutganimdan 2 barobar ko‘p lid ko‘rsatyapti: [kod]. JOIN yoki takrorlar sababi bo‘lishi mumkinmi? Tuzatilgan variantni ber va nima o‘zgarganini yoz.

**7. Xavfsizlik tekshiruvi.**

> Yuqoridagi so‘rovda bazani o‘zgartiradigan yoki juda og‘ir yuklaydigan qism bormi? Agar bo‘lsa, LIMIT yoki sana filtri qo‘shib xavfsiz variantini ber.

**8. Natijani tushuntirish.**

> Mana so‘rov natijasi (mijoz ma’lumotisiz, faqat jamlama raqamlar): [jadval]. Egasi uchun 5 jumlada xulosa yoz va qaysi raqamga ishonmaslik kerakligini ayt (kichik tanlanma, sana chegarasi).

## So‘rov namunalari va ularning xatolari

Birinchi prompt va sxema bo‘yicha oddiy so‘rov shunday bo‘lishi mumkin (shartli misol, nomlar sizniki bilan almashtiriladi):

```sql
SELECT source,
       COUNT(*) AS leads,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct
FROM leads
WHERE created_at >= DATE '2026-11-01'
  AND created_at <  DATE '2026-12-01'
GROUP BY source
ORDER BY leads DESC;
```

Sintaksis bazaga qarab biroz farq qiladi (PostgreSQL, MySQL va boshqalar): neyrosetga qaysi turdagi bazadan foydalanayotganingizni ayting.

Eng ko‘p uchraydigan xato — lidga buyurtmalarni JOIN qilganda takror qatorlar paydo bo‘lishi. Shartli misol: 1 200 lid, shulardan 150 tasida 2 tadan buyurtma bor. Oddiy `JOIN` bilan `COUNT(*)` qilsangiz, 1 350 chiqadi, ya’ni 150 ortiqcha. To‘g‘risi: `COUNT(DISTINCT leads.id)`.

| Xato | Belgi | Tuzatish |
|---|---|---|
| Takrorlar (JOIN) | lid soni haqiqiydan ko‘p | `COUNT(DISTINCT id)` |
| To‘qilgan ustun nomi | so‘rov xato beradi | sxemani qayta bering |
| Noto‘g‘ri sana oralig‘i | oxirgi kun tushmaydi | `>= boshi` va `< keyingi kun boshi` |
| NULL qiymatlar | summa kam chiqadi | `COALESCE` yoki alohida ko‘ring |
| Noto‘g‘ri ta’rif | «sotuv» deb noto‘g‘ri holat sanaladi | statuslar ro‘yxatini bering |

## Level Marketing tajribasi: CRM raqamlari va hisobot qoidalari

Hisobotda raqam sotuvga yetganini ko‘rsatmasa, u reklama haqidagi hikoya bo‘lib qoladi. Level Marketing — Toshkentdagi marketing agentligi, bozorda 3 yil, 25 dan ortiq mutaxassis (target, SMM, video, analitika) va 200 dan ortiq loyiha bilan; Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet boshqarganmiz. Ma’lumotlar bazasidan hisobot olishda shu amaliy qoidalar bor.

Birinchisi: reklama raqami va sotuv raqami alohida narsa. Bizning o‘rtacha lid narxlarimiz Meta lid-forma reklamalari bo‘yicha ko‘rsatkichlar, sotuv emas. Shuning uchun SQL’da «lid» va «sotuv» ni alohida holat sifatida sanang va ikkalasini yonma-yon ko‘ring: manba bo‘yicha lidlar soni, uning ichida sotuvga yetganlari.

Ikkinchisi: raqamni reja bilan solishtiring. Bizning 6 bosqichli jarayonimizdan biri — strategiya, ya’ni reja va fakt. SQL natijasi ham xuddi shunday bo‘lsin: «oyiga 300 lid rejasi — 240 fakt» ko‘rinishida, yakka raqamsiz. Hisobotni mijozga biz oyiga bir marta uning ofisida shaxsan taqdim etamiz, shuning uchun raqamlar «bir kun oldin o‘zgarib ketmasligi» kerak: sana oralig‘ini qotiring.

Uchinchisi: lid va qo‘ng‘iroq bog‘lanishi. CRM’imizdagi AI-yordamchi qo‘ng‘iroqlar sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Siz ham so‘rov bilan «oxirgi 24 soatda qo‘ng‘iroqsiz lidlar» ro‘yxatini oling; lidga 30 daqiqa ichida javob berish — bizning qoidamiz.

| Savol | SQL’da nimani sanash kerak |
|---|---|
| Qaysi manba ishlayapti? | manba bo‘yicha lid va sotuv, alohida |
| Menejer sustmi? | menejer bo‘yicha lid → sotuv konversiyasi |
| Kimga javob berilmadi? | qo‘ng‘iroqsiz lidlar, 30 daqiqadan ortiq |

Arizalar va sotuvlar manba bo‘yicha qanday hisoblanayotganini birga ko‘rib chiqmoqchi bo‘lsangiz, [bepul auditga ariza qoldiring](/ariza/).

## Biznes uchun SQL: egasi va marketolog nimani so‘raydi

**Lidlar manba bo‘yicha.** Qaysi kanal (Instagram, Telegram, sayt) lid beryapti. Foydalanish: byudjetni qayta taqsimlash. Hisobot tuzilishi: [CRM’dagi marketing hisobotlari: 6 ta hisobot va kerakli maydonlar](/blog/crm-marketing-hisobotlari/).

**Takroriy xarid.** Mijozning 2-buyurtmasiga necha kun qoladi. Foydalanish: eslatma va chegirma vaqtini aniqlash.

**Menejerlar konversiyasi.** Lid → sotuv foizi. Formula va ta’rif: [Konversiya nima: formulasi, hisoblash va oddiy misollar](/blog/konversiya-nima/). Lid ta’rifi: [Lid nima: turlari, lid narxi va 100 ta liddan sotuv hisobi](/blog/lid-nima/).

Raqamlar bilan ishlayotganda neyrosetga ishonmang, tekshiring: natijani kichik tanlanmada qo‘lda sanang (masalan, 10 ta lid). Agar farq bo‘lsa, so‘rov noto‘g‘ri. Neyroset noto‘g‘ri javobni ham ishonchli ohangda beradi, bunga qarshi qoidalar: [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/).

## So‘rovni bosqichma-bosqich yaxshilash

Hammasini bir yo‘la so‘ramang. Quyidagi tartib ishlaydi: avval bitta jadval bo‘yicha oddiy so‘rov, keyin davr, keyin ikkinchi jadval, oxirida guruhlash. Har bosqichdan so‘ng natijani o‘zingiz bilgan raqam bilan solishtiring: CRM hisobotidagi yoki qo‘lda sanalgan. JOIN qo‘shgandan keyin lidlar soni oshib ketsa, takror qatorlar paydo bo‘lgan, demak aynan shu bosqichni tekshirish kerak. Bu yondashuv neyroset bir martada bergan 40 qatorli so‘rovdan xatoni qidirishdan ancha oson.

Yana bir qoida: neyrosetdan so‘rovda tushunarli nomlar va qisqa izohlar yozishni so‘rang. Bir oydan keyin siz yoki hamkasbingiz faylni ochganda nima va qaysi davr uchun sanalayotganini tushunadi.

## Xavfsizlik: faqat o‘qish huquqi va ma’lumotni yubormaslik

1. **Faqat o‘qish.** So‘rovni ishga tushiradigan akkauntga faqat SELECT huquqini bering. Shunda neyroset yozgan xato so‘rov ma’lumotni o‘zgartira yoki o‘chira olmaydi.
2. **Avval nusxada sinang.** Ishchi bazaga emas, hisobot nusxasi yoki sinov bazasiga ulaning.
3. **Mijoz ma’lumotini yubormang.** Ism, telefon, summa va suhbat matni chatga tushmasin. Neyrosetga faqat jadval tuzilishi (nomlar) yetadi. Qoidalar: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).
4. **Natijani yuborishdan oldin tozalang.** Agar 8-promptda natija yuborsangiz, faqat jamlama raqamlar: «Instagram — 410 lid», «Telegram — 290 lid».
5. **Parol va kalitlar.** Baza paroli, API kaliti yoki ulanish satrini neyrosetga hech qachon yozmang.

## Mutaxassis qachon kerak

Quyidagi holatlarda dasturchi yoki ma’lumotlar analitigi kerak: bazaga yozish (yangilash, o‘chirish), katta jadvallarda sekin ishlaydigan so‘rovlar, bir nechta bazani birlashtirish, hisobotni avtomatik jo‘natish, mijozlarning shaxsiy ma’lumotlari bilan ishlash. Neyroset oddiy hisobotga yetarli, lekin bazani o‘zgartirish huquqini unga bermang. Vazifalarning to‘liq chegarasi: [AI’ga nima topshirilmaydi: biznesdagi 7 ta qimmat xato](/blog/ai-ga-topshirmaslik-kerak/).

## Savol-javob

### Dasturchi bo‘lmagan odam SQL yoza oladimi?

Oddiy hisobot so‘rovlarini ha: jadval tavsifini bersangiz, neyroset SELECT yozadi. Lekin natijani kichik tanlanmada tekshirishni o‘rganish shart, aks holda noto‘g‘ri raqamga asoslanib qaror qilasiz.

### Qaysi neyroset SQL uchun yaxshi?

Bitta «eng yaxshi» yo‘q: tushunarli javob, sxemani eslab qolish va xato tushuntirishi muhim. Bir xil promptni 2–3 yordamchiga bering, natijani bir xil tanlanmada tekshiring. Tarif va limitlarni rasmiy saytdan ko‘ring.

### Neyrosetga bazamdagi mijoz ma’lumotini yuborsam bo‘ladimi?

Yo‘q. Faqat jadval va ustun nomlarini yuboring. Mijozning ismi, telefoni va buyurtma tafsilotlari chatga tushmasin.

### Neyroset yozgan so‘rov bazani buzib qo‘yishi mumkinmi?

Agar akkauntda yozish huquqi bo‘lsa, ha. Shuning uchun faqat o‘qish huquqini bering va avval nusxada sinang.

## Xulosa

Neyroset SQL so‘rovni tez yozadi va tushuntiradi, lekin ustun nomlarini to‘qishi va JOIN’da takror qatorlar yaratishi mumkin. Qoidalar sodda: sxemani bering, faqat o‘qish huquqi, mijoz ma’lumotini yubormang, natijani qo‘lda tekshiring. Hisobotlaringizdagi raqamlar sotuvga qanday bog‘lanishini birga ko‘rib chiqish uchun Level Marketing’ning bepul auditiga [ariza qoldiring](/ariza/).

## Shu mavzuda yana

- [Ma’lumotlar tahlili uchun sun’iy intellekt: jadval va tekshiruv](/blog/analitik-uchun-suniy-intellekt/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
- [CRM’dagi marketing hisobotlari: 6 ta hisobot va kerakli maydonlar](/blog/crm-marketing-hisobotlari/)
