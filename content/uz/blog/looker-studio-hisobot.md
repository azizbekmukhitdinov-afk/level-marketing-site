---
title: Looker Studio’da biznes egasi uchun hisobot: qadamma-qadam
description: Looker Studio’da rahbar hisobotini qurish: GA4, reklama va CRM jadvallarini ulash, sahifa tuzilmasi, blended data, ruxsatlar va yangilanish chastotasi.
date: 2026-12-01
slug: looker-studio-hisobot
type: article
tags: Looker Studio, hisobot, analitika, Google Sheets, GA4
key: looker-studio-hisobot
rubric: target
---

Ko‘p biznes egalari oyiga bir marta uchta faylni ochadi: reklama kabinetidan skrinshot, CRM’dan eksport va menejerning Excel jadvali. Raqamlar bir-biriga mos kelmaydi, solishtirishga esa vaqt yo‘q. Looker Studio — Google’ning bepul vositasi bo‘lib, shu manbalarni bitta havolada, har safar yangilanib turadigan hisobotga yig‘adi. Bu maqolada qaysi ma’lumot manbalarini ulash, sahifalarni qanday joylashtirish, reklama va CRM ma’lumotini qanday birlashtirish va hisobotni kimga qanday ulashishni ko‘rib chiqamiz.

**Nom o‘zgardi:** 2026-yil aprelidan Google bu vositani yana [Data Studio](https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio) deb ataydi. Quyida eski, ko‘pchilikka tanish «Looker Studio» nomini ishlatamiz.

## Looker Studio nima beradi va nima bermaydi

Looker Studio ma’lumotni saqlamaydi va hisoblamaydi — u boshqa joyda turgan ma’lumotni grafik va jadvalga aylantiradi. Agar CRM’da manba maydoni bo‘sh bo‘lsa yoki reklama sarfi jadvalga kiritilmagan bo‘lsa, eng chiroyli hisobot ham noto‘g‘ri xulosa beradi. Shuning uchun ish hisobotdan emas, ma’lumot tartibidan boshlanadi.

Vosita nimaga yaxshi:

- bir nechta manbani bitta sahifada ko‘rsatish (GA4, Google Sheets, Google Ads va boshqalar);
- davr va kanal bo‘yicha filtrlar, rahbar o‘zi tanlaydigan sana oralig‘i;
- havola orqali ulashish, har kim o‘z huquqi bo‘yicha ko‘radi;
- qo‘lda nusxalash yo‘q: manba yangilansa, hisobot ham yangilanadi.

Nimaga yaramaydi: murakkab hisob-kitoblar, katta jadvallarni tozalash va dublikatlarni olib tashlash. Bularni Google Sheets yoki CRM ichida qilish kerak. Panelda qaysi metrikalar bo‘lishi haqida umumiy mantiq [marketing dashboard](/blog/marketing-dashboard/) maqolasida yozilgan, bu yerda esa aniq qurilish tartibi.

## Ma’lumot manbalari: minimal to‘plam

Kichik va o‘rta biznes uchun odatda uchta manba yetarli.

| Manba | Nima beradi | Qanday ulanadi | Yangilanish |
|---|---|---|---|
| GA4 | Saytga tashriflar, manba, konversiya voqealari | Google Analytics konnektori | Standart holda 12 soatda bir |
| Google Sheets: reklama | Kun, kanal, kampaniya, sarf, ko‘rsatuv, klik | Google Sheets konnektori | Standart holda 15 daqiqada bir |
| Google Sheets: CRM eksporti | Ariza sanasi, manba, kampaniya, status, summa | Google Sheets konnektori | Standart holda 15 daqiqada bir |

Yangilanish chastotalari Google’ning [ma’lumot yangiligi bo‘yicha yordam sahifasida](https://docs.cloud.google.com/looker/docs/studio/manage-data-freshness) keltirilgan; sozlamalar o‘zgarishi mumkin, shuning uchun ishga tushirishdan oldin joriy qoidani tekshiring. GA4’ni to‘g‘ri sozlash haqida — [Google Analytics 4](/blog/google-analytics-4/) maqolasida.

Nega Meta reklama sarfini to‘g‘ridan-to‘g‘ri emas, jadval orqali? Looker Studio’da Google mahsulotlari uchun konnektorlar bor, Meta uchun esa faqat uchinchi tomon pullik konnektorlari. Kichik biznes uchun haftasiga bir marta kabinetdan eksport qilib, jadvalga qo‘shish ko‘pincha arzonroq va ishonchliroq.

### Jadvallar uchun qoidalar

Google Sheets konnektori birinchi qatorni maydon nomlari sifatida oladi. Shuning uchun:

- sarlavha — bitta qator, birlashtirilgan katakchalarsiz;
- har bir ustunda bitta turdagi ma’lumot: sana ustunida faqat sana, summada faqat raqam;
- bir qator = bitta voqea (bir kun bitta kampaniya yoki bitta ariza);
- jadval ichida «Jami» qatorlari yo‘q, jamini Looker Studio o‘zi hisoblaydi;
- kanal va kampaniya nomlari ikkala jadvalda bir xil yoziladi — bu uchun [UTM-belgilar](/blog/utm-belgilar/) bo‘yicha yagona lug‘at kerak.

## Hisobot sahifalarining tuzilmasi

Rahbar hisobotni 2–3 daqiqada o‘qib chiqishi kerak. Biz uch sahifali tuzilmani tavsiya qilamiz.

**1-sahifa: «Umumiy holat».** Tepada 6 ta raqam kartochkasi: sarf, arizalar, CPL, sotuvlar, tushum, ROMI. Har birining yonida o‘tgan oy bilan solishtirish (Looker Studio’da «comparison date range» sozlamasi). Pastda — kunlar bo‘yicha arizalar va sarf grafigi. Sahifaning yuqori o‘ng burchagida sana tanlagich.

**2-sahifa: «Kanallar».** Bitta jadval: kanal, sarf, arizalar, CPL, sotuvlar, CAC, tushum. Shart bo‘yicha rang berish: CAC rejadan yuqori bo‘lsa — qizil. Kanal filtri butun sahifaga ta’sir qiladi.

**3-sahifa: «Sotuv bo‘limi».** CRM jadvalidan: statuslar bo‘yicha arizalar, rad etish sabablari, menejerlar bo‘yicha konversiya, birinchi javob vaqti. Bu raqamlarni qanday yig‘ish haqida — [CRM’dagi marketing hisobotlari](/blog/crm-marketing-hisobotlari/) maqolasida.

Dizayn bo‘yicha uchta qoida: bitta sahifada 8 tadan ko‘p vizual element bo‘lmasin; aylana diagramma o‘rniga ustunli diagramma ishlating; har bir grafik sarlavhasi savol ko‘rinishida bo‘lsin, masalan «Qaysi kanal sotuvni arzonroq beradi?».

## Blended data: reklama va CRM’ni birlashtirish

Eng foydali raqam — kanal bo‘yicha CAC — ikki manbadan olinadi: sarf reklama jadvalida, sotuvlar CRM jadvalida. Looker Studio’da buni «blend» (birlashtirish) qiladi. Google [yordam sahifasiga](https://docs.cloud.google.com/looker/docs/studio/how-blends-work-in-looker-studio) ko‘ra, bitta blend’da beshtagacha jadval bo‘lishi mumkin; inner, left outer, right outer, full outer va cross join turlari bor, bog‘lash shartida esa faqat tenglik ishlaydi.

Amalda bunday qiling:

1. Chap jadval — reklama sarfi. O‘lchovlar: sana, kanal, kampaniya. Metrika: sarf.
2. O‘ng jadval — CRM. O‘lchovlar: ariza sanasi, kanal, kampaniya. Metrikalar: arizalar soni, sotuvlar soni, tushum.
3. Bog‘lash kaliti: sana + kanal + kampaniya.
4. Join turi: left outer — sarf bo‘lgan barcha qatorlar qoladi, CRM’da arizasi yo‘q kampaniyalar ham ko‘rinadi.
5. Hisoblangan maydon: CAC = SUM(sarf) / SUM(sotuvlar).

Ikki muhim tuzoq. Birinchisi — nomlar farqi: reklama jadvalida «Instagram», CRM’da «instagram» yoki «IG» bo‘lsa, kalit mos kelmaydi va sotuvlar yo‘qoladi. Ikkinchisi — sana mantiqi: sotuv arizadan bir necha hafta keyin bo‘lishi mumkin. Blend’da CRM jadvali bo‘yicha ariza sanasini ishlating, sotuv sanasini emas, aks holda oktabr reklamasining sotuvi noyabrga tushadi.

### Shartli misol: blend natijasi

Quyidagi raqamlar shartli misol, real mijoz ma’lumoti emas. Oyiga reklama sarfi 40 mln so‘m.

| Kanal | Sarf, mln so‘m | Arizalar | CPL, ming so‘m | Sotuvlar | CAC, ming so‘m |
|---|---|---|---|---|---|
| Instagram | 22 | 520 | 42 | 26 | 846 |
| Google qidiruv | 12 | 150 | 80 | 21 | 571 |
| Telegram kanallari | 6 | 130 | 46 | 5 | 1 200 |
| Jami | 40 | 800 | 50 | 52 | 769 |

Faqat kabinet raqamiga qaralsa, Instagram eng arzon ariza beradi. Blend’dan keyin ko‘rinadiki, Google qidiruvi sotuvni 1,5 baravar arzonroq olib keladi, Telegram kanallari esa eng qimmat. Qaror: Telegram’dagi joylashuvlarni qayta ko‘rib chiqish va qidiruv byudjetini bosqichma-bosqich oshirish. Agar kabinetdagi va CRM’dagi arizalar soni sezilarli farq qilsa, avval [kabinet va CRM farqi](/blog/kabinet-va-crm-lidlar/) sabablarini tekshiring.

## Ulashish va huquqlar

Looker Studio hisobotini Google Docs kabi ulashasiz: ko‘ruvchi yoki tahrirlovchi sifatida. Ma’lumot manbasida esa alohida sozlama bor — qaysi hisob ma’lumotiga kirishga ruxsat beradi. Google [ma’lumot kirish huquqlari](https://docs.cloud.google.com/looker/docs/studio/data-credentials-article) sahifasida ikki asosiy variantni tushuntiradi: egasining huquqi (ko‘ruvchiga manbaning o‘ziga kirish kerak emas) va ko‘ruvchining huquqi (har bir odamga manbaga o‘z ruxsati kerak).

Amaliy qoidalar:

- rahbar va hamkorlarga — egasining huquqi bilan, faqat ko‘rish;
- ma’lumot manbalarining egasi — kompaniyaning umumiy Google hisobi, xodimning shaxsiy pochtasi emas, aks holda xodim ketganda hisobot to‘xtaydi;
- tahrirlash huquqi — bitta-ikkita odamda;
- CRM jadvalida telefon raqamlari va ismlar bo‘lsa, hisobot uchun ularsiz alohida varaq tayyorlang.

## Ishga tushirish rejasi

| Qadam | Nima qilinadi | Kim | Vaqt |
|---|---|---|---|
| 1 | Kanal va kampaniya nomlari lug‘ati | Marketolog | 1 kun |
| 2 | Reklama sarfi jadvali, eksport tartibi | Marketolog | 1 kun |
| 3 | CRM eksporti jadvali, maydonlarni tekshirish | Sotuv rahbari | 1–2 kun |
| 4 | Manbalarni ulash, blend, hisoblangan maydonlar | Analitik yoki marketolog | 1 kun |
| 5 | Uch sahifa, filtrlar, solishtirish | Analitik | 1 kun |
| 6 | Rahbar bilan tekshirish: raqamlar kassaga mosmi | Rahbar | 1 soat |

Oxirgi qadamni o‘tkazib yubormang. Hisobotdagi tushum buxgalteriya yoki kassa raqamidan sezilarli farq qilsa, rahbar unga ishonmay qo‘yadi. Reklamadan to‘lovgacha zanjirni qanday bog‘lash haqida to‘liq qo‘llanma — [uchdan-uchgacha analitika](/blog/uchdan-uchgacha-analitika/) maqolasida.

## Savol-javob

### Looker Studio pullikmi?

Asosiy versiyasi bepul. Pullik Looker Studio Pro versiyasi jamoa boshqaruvi va korporativ funksiyalar uchun mo‘ljallangan; kichik biznesga odatda bepul versiya yetadi. Narx va shartlarni Google’ning joriy sahifasida tekshiring.

### Hisobot nega sekin ochiladi?

Ko‘pincha sabab — juda katta jadval yoki bitta sahifada ko‘p blend. Eski davr ma’lumotini alohida varaqqa oy bo‘yicha jamlab qo‘ying, sahifadagi grafiklar sonini kamaytiring.

### Meta reklamasini to‘g‘ridan-to‘g‘ri ulash mumkinmi?

Rasmiy Google konnektori yo‘q, uchinchi tomon konnektorlari pullik. Oylik sarf katta bo‘lmasa, kabinetdan haftalik eksport va jadval yetarli.

### Hisobotni kim yuritishi kerak?

Ma’lumotni marketolog va sotuv rahbari kiritadi, hisobot egasi esa bitta odam bo‘lishi kerak. Agar raqam noto‘g‘ri bo‘lsa, kim tuzatishi oldindan aniq bo‘lsin.

## Xulosa

Looker Studio hisoboti tartibli ma’lumot ustiga quriladi: yagona nomlar, bitta qator — bitta voqea, CRM’dagi to‘liq manba maydoni. Shundan keyin uch sahifa va bitta blend rahbarga asosiy savolga javob beradi: qaysi kanal sotuvni qanday narxda olib kelyapti. Level Marketing’da biz har oy hisobotni mijozning ofisida taqdim qilamiz va reja bilan faktni solishtiramiz. Raqamlaringiz qayerda yo‘qolayotganini bilmoqchi bo‘lsangiz, bepul auditga yoziling.

## Shu mavzuda yana

- [Marketing dashboard: biznes egasi uchun bir sahifalik panel](/blog/marketing-dashboard/)
- [Tadbirkor dashbordi: butun biznes uchun 15 ko‘rsatkich](/blog/tadbirkor-dashbordi/)
- [Reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/)
