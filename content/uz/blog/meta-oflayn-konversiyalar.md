---
title: Meta oflayn konversiyalar: CRM sotuvlarini reklamaga qaytarish
description: CRM’dagi sotuvlarni Meta’ga qanday yuborish: nima uchun kerak, Conversions API orqali ulanishning 4 yo‘li, ma’lumot moslash sifati va tez-tez uchraydigan xatolar.
date: 2026-12-01
slug: meta-oflayn-konversiyalar
type: article
tags: conversions api, crm, meta ads, oflayn konversiya
key: meta-oflayn-konversiyalar
rubric: target
---

Ko‘p biznesda reklama ariza olib keladi, sotuv esa keyin — telefonda, ofisda yoki do‘konda bo‘ladi. Meta faqat arizani ko‘radi va shuning uchun eng arzon arizani olib keladigan odamlarni qidiradi, ular sotib oladimi-yo‘qmi — bilmaydi. Oflayn konversiyalar bu bo‘shliqni yopadi: CRM’dagi sotuvlar Meta’ga qaytariladi va algoritm «ariza qoldiradiganlar»ni emas, «sotib oladiganlar»ni qidirishni o‘rganadi. Quyida nima uchun bu kerak, qanday ulash mumkin va ma’lumot sifatini qanday tekshirishni ko‘rib chiqamiz.

## Muammo: Meta sotuvni ko‘rmaydi

Tasavvur qiling: ikki ad set bor. Birinchisi arizani 15 000 so‘mdan, ikkinchisi 25 000 so‘mdan olib keladi. Kabinetga qaraganda birinchisi yaxshiroq. Lekin CRM’da birinchi ad setdan kelgan arizalarning 3 foizi sotuvga aylangan, ikkinchisidan esa 12 foizi. Haqiqatda ikkinchisi ancha foydali, Meta esa byudjetni birinchisiga suradi.

Bu [arzon lid tuzog‘i](/blog/arzon-lid-tuzogi/) deb ataladigan holat. Uning sababi oddiy: algoritm faqat o‘zi ko‘rgan natijani optimallashtiradi. Agar unga «bu odam sotib oldi» degan signal bermasangiz, u buni bilmaydi.

Oflayn konversiyalar uchta narsani beradi:

- **Optimizatsiya.** Algoritm sotib oladigan odamlarga o‘xshaganlarni qidiradi.
- **Hisobot.** Kabinetda qaysi kampaniya va kreativ haqiqiy sotuv olib kelgani ko‘rinadi.
- **Auditoriyalar.** Xaridorlarni retargetingdan istisno qilish va ularga o‘xshash auditoriya yaratish osonlashadi.

## Hozirgi holat: hammasi Conversions API orqali

Ilgari Meta’da alohida «oflayn hodisalar to‘plami» va Offline Conversions API bor edi. Meta ularni Conversions API bilan almashtirdi: endi oflayn hodisalar ham [Conversions API orqali datasetga yuboriladi](https://developers.facebook.com/documentation/ads-commerce/conversions-api/offline-events). Agar biror qo‘llanmada «offline event set yarating» deyilgan bo‘lsa — u eskirgan.

Ikki asosiy ssenariy bor:

| Ssenariy | Qachon mos | Asosiy identifikator |
|---|---|---|
| Lid-formalar uchun CRM integratsiyasi (Conversion Leads) | Arizalar Meta lid-formasidan keladi, sotuv CRM’da | Meta lead ID |
| Oflayn hodisalar (do‘kon, ofis, telefon orqali sotuv) | Arizalar sayt, Direct, qo‘ng‘iroq orqali; sotuv oflayn | Telefon, email, ism, shahar |

### Lid-formalar uchun CRM integratsiyasi

Agar arizalar Meta lid-formasidan kelsa, bu eng aniq yo‘l. Meta hujjatiga ko‘ra [CRM integratsiyasi uchun](https://developers.facebook.com/docs/marketing-api/conversions-api/conversion-leads-integration) CRM’da 15–17 xonali Meta lead ID saqlanishi kerak, ma’lumot kamida kuniga bir marta yuklanishi kerak. «Conversion Leads» optimizatsiyasi uchun esa qo‘shimcha shartlar bor: oyiga kamida 200 ta lid, optimallashtiriladigan bosqich liddan keyin 28 kun ichida sodir bo‘lishi va bu bosqichga o‘tish darajasi 1–40 foiz oralig‘ida bo‘lishi. Bu optimizatsiya faqat lid-formalar bilan ishlaydi.

Lead ID CRM’ga tushishi uchun lid-forma to‘g‘ri ulanishi kerak — bu haqda [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/) maqolasida yozganmiz.

### Oflayn hodisalar

Agar ariza sayt yoki qo‘ng‘iroq orqali kelsa va sotuv ofisda bo‘lsa, CRM’dan «Purchase» hodisasi mijozning kontakt ma’lumotlari bilan yuboriladi. Do‘kon va oflayn hodisalar uchun Meta `action_source` qiymatini `physical_store` qilib yuborishni talab qiladi va ma’lumotni real vaqtda yoki har kuni yuklashni tavsiya qiladi. Eski hodisalarni yuborish cheklangan, shuning uchun bir oyda bir marta «yig‘ib» yuklash yaramaydi.

## Ulashning 4 yo‘li

| Yo‘l | Kimga mos | Afzallik | Kamchilik |
|---|---|---|---|
| CRM’ning tayyor Meta integratsiyasi | CRM’da shunday modul bo‘lsa | Tez, dasturchisiz | Hamma CRM’da yo‘q, bosqichlarni sozlash cheklangan |
| Events Manager’dagi hamkor integratsiyasi | Mashhur CRM’lar | Interfeysdan sozlanadi | Ro‘yxat cheklangan |
| Make, Zapier kabi vositachi xizmatlar | O‘z CRM’i yoki Google Sheets | Kod deyarli yo‘q | Oylik to‘lov, xatolarni kuzatish kerak |
| To‘g‘ridan-to‘g‘ri Conversions API | O‘z CRM’i, dasturchi bor | To‘liq nazorat, arzon | Dasturchi vaqti, xeshlashni to‘g‘ri qilish kerak |

Qaysi yo‘lni tanlasangiz ham, savol bir xil: CRM’dagi qaysi bosqich Meta’ga qaysi hodisa sifatida ketadi. Oddiy sxema: «sifatli lid» (menejer tasdiqlagan), «uchrashuv bo‘ldi», «to‘lov». Bosqichlar ta’rifi hamma uchun bir xil bo‘lishi kerak — aks holda Meta tartibsiz signal oladi. Saralash mezonlari haqida — [sifatli lid](/blog/sifatli-lid/) maqolasida.

## Moslash sifati: Meta mijozni taniydimi

Meta CRM’dagi sotuvni reklama ko‘rgan odamga bog‘lashi kerak. Buning uchun siz yuborgan ma’lumotlar (telefon, email, ism, lead ID) Meta foydalanuvchisi bilan solishtiriladi. Events Manager’da buning ko‘rsatkichi bor — hodisalar moslash sifati (Event Match Quality), 10 ballik shkala.

Moslashni oshiradigan qoidalar:

- **Telefon to‘liq formatda.** Davlat kodi bilan, faqat raqamlar: 998901234567. «90 123-45-67» yoki «+998 (90)…» ko‘rinishida emas.
- **Email kichik harflarda, bo‘sh joysiz.**
- **Shaxsiy ma’lumot xeshlanadi.** Telefon va email SHA-256 bilan xeshlanib yuboriladi, lead ID esa xeshlanmaydi.
- **Bir nechta identifikator.** Faqat telefon emas: ism, shahar, mamlakat, agar bo‘lsa — email va lead ID.
- **Takrorlanishni oldini olish.** Har bir sotuvga yagona buyurtma raqami bering. [CRM’dagi dubllar](/blog/crmda-dubllar/) bitta sotuvni ikki marta yuborib, hisobotni buzadi.

Mijozlar ma’lumotlari bilan ishlashda qonun talablarini ham unutmang: kim ma’lumotga kira olishi, qanday saqlanishi va rozilik — [mijozlar bazasi va shaxsga doir ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasiga qarang.

## Shartli misol: o‘quv markazi

Shartli misol. O‘quv markazi Meta lid-formalaridan oyiga 600 ta ariza oladi, reklama byudjeti 18 mln so‘m.

| Ko‘rsatkich | Ulashdan oldin | Ulashdan keyin (2–3 oy) |
|---|---|---|
| Arizalar | 600 | 480 |
| Ariza narxi | 30 000 so‘m | 37 500 so‘m |
| Sifatli lidlar (menejer tasdiqlagan) | 180 (30%) | 216 (45%) |
| Kursga yozilganlar | 54 | 72 |
| Bitta o‘quvchi narxi | 333 000 so‘m | 250 000 so‘m |

Bu misolda ariza qimmatlashdi va soni kamaydi — kabinetga qaragan odam «yomonlashdi» deyishi mumkin. Lekin bitta o‘quvchi narxi taxminan 25 foizga tushdi. Qaror qoidasi: CRM ulanganidan keyin kampaniyalarni ariza narxi bilan emas, sifatli lid va sotuv narxi bilan baholang. Shartlarni ham tekshiring: 600 ta lid, sifatli lidga o‘tish 30 foiz — bu Conversion Leads talablariga mos keladi.

## Ishga tushirishdan oldin tekshiruv ro‘yxati

- CRM’da har bir arizada manba belgilanadi: lid-forma, sayt, Direct yoki qo‘ng‘iroq.
- Lid-formadan kelgan arizalarda lead ID saqlanadi.
- Bosqichlar ro‘yxati yozilgan va menejerlar bir xil tushunadi.
- Telefon raqamlari bitta formatga keltirilgan.
- Har bir sotuvning yagona raqami bor.
- Events Manager’da sinov hodisasi yuborilib, qabul qilingani ko‘rilgan.
- Birinchi haftadan keyin moslash sifati va qabul qilingan hodisalar soni CRM bilan solishtiriladi.

## Tez-tez uchraydigan xatolar

- **Oyiga bir marta yuklash.** Signal kechikadi, eski hodisalar qabul qilinmasligi mumkin. Kamida har kuni.
- **Bosqichlar menejerga qarab o‘zgaradi.** Biri «qiziqdi»ni sifatli lid deb belgilaydi, boshqasi faqat to‘lovni. Avval bosqichlar ta’rifini yozib qo‘ying.
- **Telefon raqami har xil formatda.** Moslash sifati past bo‘ladi va sotuvlarning katta qismi «yo‘qoladi».
- **Faqat to‘lov yuboriladi.** Sotuv kam bo‘lsa, algoritmga signal yetmaydi. Oraliq bosqichni ham yuboring.
- **Kabinet va CRM raqamlarini taqqoslamaslik.** Ulanishdan keyin ham farq bo‘ladi — sabablari [kabinetdagi lidlar va CRM](/blog/kabinet-va-crm-lidlar/) maqolasida. Hisobotdagi sotuvlar qaysi kunga yozilishi esa [atributsiya oynasi](/blog/meta-atributsiya-oynasi/)ga bog‘liq.

## Savol-javob

### Sayt orqali sotuv bo‘lsa, oflayn konversiya kerakmi?

Agar to‘lov saytda bo‘lsa va Pixel bilan Conversions API Purchase hodisasini yuborayotgan bo‘lsa — alohida oflayn integratsiya shart emas. U sotuv saytdan tashqarida — telefon, ofis, do‘konda — yakunlanganda kerak.

### Oyiga 200 dan kam lid bo‘lsa, ma’nosi bormi?

Ha. Conversion Leads optimizatsiyasi ishlamasa ham, sotuvlar hisobotda ko‘rinadi va siz kampaniyalarni sotuv bo‘yicha solishtira olasiz. Xaridorlarni retargetingdan istisno qilish ham osonlashadi.

### Direct va Telegram’dan kelgan sotuvlarni yuborsa bo‘ladimi?

Agar CRM’da mijozning telefoni bo‘lsa — oflayn hodisa sifatida yuborish mumkin. Lekin moslash faqat telefon bo‘yicha bo‘lgani uchun natija lid-formadagi lead ID’ga qaraganda kamroq aniq bo‘ladi.

### Ulash qancha vaqt oladi?

Tayyor integratsiyada bir necha soat, vositachi xizmat orqali bir-ikki kun, o‘z API ulanishida — dasturchi bandligiga qarab. Asosiy vaqt CRM’dagi bosqichlarni tartibga keltirishga ketadi.

## Xulosa

Meta faqat ko‘rgan narsasini optimallashtiradi. Sotuvlarni CRM’dan qaytarib yubormasangiz, u arzon arizalar qidirishda davom etadi. Bosqichlarni aniqlang, telefon formatini tartibga keltiring, ma’lumotni har kuni yuboring va kampaniyalarni sotuv narxi bilan baholang. Kabinetingiz va CRM’ingiz qanchalik bog‘langanini tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/)
- [Kabinetdagi lidlar va CRM mos kelmasa: 7 sabab va tekshiruv](/blog/kabinet-va-crm-lidlar/)
- [Arzon lid tuzog‘i: arizalar ko‘p va arzon, tushum esa o‘smaydi](/blog/arzon-lid-tuzogi/)
