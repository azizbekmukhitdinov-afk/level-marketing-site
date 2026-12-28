---
title: Claude ni reklama kabinetiga ulab hisobot olish
description: Claude ni reklama kabinetiga ulab hisobot olish: Meta’ning rasmiy ulagichi, qadamlar, ruxsatlar, Google Ads varianti, tayyor promptlar va xavfsizlik.
date: 2026-12-27
slug: claude-ni-reklama-kabinetiga-ulab-hisobot-olish
type: article
tags: Claude, Meta reklama, reklama hisoboti, MCP, sun’iy intellekt
key: claude-ni-reklama-kabinetiga-ulab-hisobot-olish
rubric: target
cohort: biz3
---

Claude ni reklama kabinetiga ulab hisobot olish uchun Meta’ning rasmiy reklama ulagichidan foydalaniladi: Claude’da maxsus konnektor qo‘shib, `https://mcp.facebook.com/ads` manzilini kiritasiz va Facebook hisobingiz orqali ruxsat berasiz. Shundan keyin kampaniya ko‘rsatkichlarini oddiy savol bilan so‘rash mumkin. Avval faqat o‘qish huquqini bering.

## Meta ulagichi nima

Meta 2026-yil 29-aprelda reklama uchun AI ulagichlarini ochiq beta sifatida e’lon qildi ([Meta e’loni](https://www.facebook.com/business/news/meta-ads-ai-connectors)). Ular MCP server va buyruq satri vositasiga tayanadi. E’longa ko‘ra MCP ulanishi uchun dasturchi kaliti yoki kod yozish talab qilinmaydi. Imkoniyatlar: hisobot va tahlil, kampaniya yaratish va tahrirlash, katalog, signal holatini tekshirish. MCP nima ekani [MCP server nima: AI’ni CRM va Sheets’ga ulash, xavfsizlik](/blog/mcp-server-nima/) maqolasida.

Beta degani shartlar o‘zgarishi mumkin. Ulashdan oldin e’londagi sozlash havolasini oching.

## Claude’ga ulash qadamlari

Muhim eslatma: aynan «Claude va Meta ulagichi» juftligi uchun qadamma-qadam rasmiy yo‘riqnoma topmadik. Meta hujjati server manzilini beradi va boshqa dasturlar uchun sozlashni ko‘rsatadi, [Claude yordam sahifasi](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) esa maxsus konnektor qo‘shishning umumiy tartibini tushuntiradi. Quyida ikkalasi birlashtirilgan.

1. Claude’da konnektorlar sahifasini oching, «+ Add», so‘ng «Add custom connector»ni bosing. Bepul tarifda bitta maxsus konnektorga ruxsat bor. Team va Enterprise’da uni tashkilot egasi sozlamalarda qo‘shadi.
2. Server manziliga `https://mcp.facebook.com/ads` kiriting ([Meta hujjati](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started)), «Continue»ni bosing va nomini tekshiring.
3. «Sign-in method» qatorida OAuth’ni tanlang, «Add»ni bosing va Facebook orqali kiring.
4. Kerakli reklama kabinetiga allaqachon kirish huquqi bor profilni ishlatishni maslahat beramiz.
5. So‘ralgan ruxsatlarni o‘qib, keraksizlarini rad eting.

Kirish o‘xshamasa, [Meta’ning ulagichlar haqidagi maqolasini](https://www.facebook.com/business/help/1456422242197840) oching: kompaniya qo‘llab-quvvatlanadigan platformalarni o‘sha yerdan qarashni aytadi. Claude Code uchun Meta boshqa yo‘lni ko‘rsatadi: o‘z Meta ilovangiz va serverni qo‘shish buyrug‘ida uning ID raqami. Oddiy tadbirkorga bu yo‘l odatda kerak emas.

## Ruxsatlar va cheklovlar

Hujjatga ko‘ra eng kam ruxsat `ads_mcp_management` va `ads_read` yoki `ads_management`. Hisobot uchun o‘qish ruxsati yetadi, yozish ruxsati esa kampaniya va byudjetni o‘zgartirishga yo‘l ochadi. Meta agent harakatlarini cheklaydigan qoidalarni ham beradi, masalan byudjet oshirishni yoki yaratishni taqiqlash; ammo bu imkoniyat hozircha cheklangan doirada ([qoidalar hujjati](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices.md)).

| Vazifa | Kerakli huquq | Xavf |
|---|---|---|
| Haftalik hisobot | o‘qish | past |
| Kreativlarni taqqoslash | o‘qish | past |
| Kampaniya yaratish | boshqarish | o‘rtacha |
| Byudjet o‘zgartirish | boshqarish | yuqori |

Claude konnektorida yozadigan vositalarni o‘chirib qo‘yish va har chaqiruvni tasdiqlash imkoniyati bor. Yangi boshlaganda «doim ruxsat berish»ni tanlamang.

## Level Marketing tajribasi: raqam manbai muhim

Level Marketing — Toshkentdagi marketing agentligi, Meta reklama kabinetlarida 700 000 dollardan ortiq byudjetni boshqarganmiz. Ishimizda hisobot «reja va fakt» taqqoslashiga tayanadi va oylik hisobot mijoz ofisida shaxsan taqdim etiladi. Shuning uchun AI bergan jadvalni yakuniy hisobot deb qabul qilmaslikni maslahat beramiz: u faqat kabinetni ko‘radi, sotuvni ko‘rmaydi.

Kabinetdagi lid narxi sohaga qarab juda farq qiladi: reklama kabinetlarimiz bo‘yicha klinikalarda o‘rtacha 0,49 dollar, ko‘chmas mulkda 2,02 dollar. Bu reklama ko‘rsatkichlari, sotuv emas. CRM tizimimizdagi AI yordamchi qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadi; sizda ham reklama hisobotini CRM bilan yonma-yon qo‘yishni tavsiya qilamiz. Yana bir qoidamiz: arizaga 30 daqiqa ichida javob beramiz. AI hisobotida lid soni yaxshi ko‘rinsa ham, ular o‘z vaqtida qayta qo‘ng‘iroq qilinganini alohida tekshirishni maslahat beramiz. Hisobotingizni birga tekshirish uchun [bepul auditga yoziling](/ariza/).

## Tayyor promptlar

> Oxirgi 7 kunda har kampaniya bo‘yicha xarajat, lid soni va lid narxini jadval qil. Oldingi 7 kun bilan solishtir. Hech narsani o‘zgartirma.

> Faol e’lonlardan lid narxi eng yuqori 5 tasini ko‘rsat. Har biriga xarajat va ko‘rsatishlar sonini qo‘sh. Xulosa qilishda ma’lumot kam bo‘lganlarini alohida belgila.

> Hisobotni rahbar uchun 10 qatorda yoz: nima o‘zgardi, ehtimoliy sabab, tekshirish kerak bo‘lgan narsa. Sababni faraz ekanini ayt.

Namuna natija (shartli misol): «3 kampaniyadan biri lid narxini 30 000 dan 45 000 so‘mga oshirdi; chastota ko‘tarilgan, kreativ charchagan bo‘lishi mumkin — tekshirish kerak».

## Google Ads uchun variant

Google ham rasmiy ochiq kodli MCP serverini beradi ([hujjat](https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server)). U dasturchi sozlamasini talab qiladi: Google Cloud loyihasi, Python va autentifikatsiya. Muhim nuqta: hujjatga ko‘ra server sukut bo‘yicha faqat o‘qimaydi, ba’zi o‘zgartirish vositalari ham bor. Faqat hisobot kerak bo‘lsa, sozlama faylida o‘zgartirish bo‘limlarini o‘chiring. Buni dasturchiga topshiring.

## Birinchi kuni nimani so‘rash

Avval Claude kerakli kabinetni ko‘rayotganiga ishonch hosil qiling: mavjud reklama hisoblarini sanab berishini so‘rang va nomiga qarab to‘g‘risini tanlang. Keyin faqat kechagi kun uchun kichik hisobot oling va Ads Manager bilan qatorma-qator solishtiring. Raqamlar farq qilsa, atributsiya oynasi, vaqt mintaqasi va «lid» nima sanalayotganini tekshiring. Mos kelgandan keyingina haftalik taqqoslashga o‘ting. To‘g‘ri natija bergan so‘rovni andoza qilib saqlang va faqat sanani almashtiring.

## Natijani tekshirish

Birinchi haftada Claude javobidagi jami xarajat va lid sonini Ads Manager bilan solishtiring. Sana oralig‘i, vaqt mintaqasi va valyutani so‘rovda aniq yozing. Model «sabab shu» desa, bu faraz: tekshiring. Mijozlar telefoni yoki shaxsiy ma’lumotni suhbatga qo‘ymang. Begona ulagich va noma’lum serverlarga kabinet huquqini bermang: Anthropic ham faqat ishonchli serverlarga ulanishni maslahat beradi. Ulanishni ishlatmay qo‘ysangiz, ruxsatni bekor qiling.

## Savol-javob

### Claude kampaniyani o‘zi o‘zgartira oladimi?

Yozish ruxsati berilgan bo‘lsa, mumkin. Hisobot uchun faqat o‘qish huquqini bering.

### Bu bepulmi?

Meta e’lonida narx aytilmagan. Claude tomonida tarifga bog‘liq limitlar bor, bepul tarifda bitta maxsus konnektor.

### O‘zbekistondan ishlaydimi?

Ulagich ochiq beta. Kabinetingiz va Claude hisobingizda mavjudligini o‘zingiz tekshiring.

### Hisobot o‘rniga eksport yetmaydimi?

Ba’zan yetadi: CSV faylni yuklab, Claude’ga tahlil qildirish ulanishsiz ham mumkin.

## Xulosa

Avval o‘qish huquqi bilan boshlang, raqamlarni kabinet bilan solishtiring va sotuvni CRM’dan qo‘shing. AI hisobot tezligini oshiradi, qaror esa sizniki. Kabinetdan sotuvgacha yo‘lda nima yo‘qolayotganini ko‘rish uchun bepul auditdan boshlang.

## Shu mavzuda yana

- [MCP server nima: AI’ni CRM va Sheets’ga ulash, xavfsizlik](/blog/mcp-server-nima/)
- [AI bilan reklama hisoboti tahlili: anomaliyalar, CPL va qarorlar](/blog/ai-bilan-reklama-hisoboti-tahlili/)
- [Reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/)
