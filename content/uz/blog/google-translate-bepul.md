---
title: Google Translate bepulmi: ilova, hujjat va API limitlari
description: Google Translate bepulmi: ilova va sayt, matn va hujjat cheklovlari, oflayn rejim, sayt tarjimasi va API’ning oyiga 500 000 bepul belgisi, so‘mda hisob.
date: 2026-12-24
slug: google-translate-bepul
type: article
tags: Google Translate, google translate bepul, tarjimon, Translation API, tarjima
key: google-translate-bepul
rubric: biznes
cohort: reach
---

Ha, [translate.google.com](https://translate.google.com/) sayti va Google Translate ilovasi oddiy foydalanish uchun bepul: matn, rasm, ovoz va hujjat tarjimasiga obuna kerak emas. Pul faqat dasturga tarjimani ulaganda, ya’ni Cloud Translation API’da, bepul chegaradan oshsangiz olinadi. Quyida cheklovlar, bepul ishlatish qadamlari va so‘mdagi hisob.

Bu mustaqil qo‘llanma, Google sahifasi emas. Pasport, karta yoki parolni tarjimonga yozmang.

## Nima bepul, nima pullik

| Xizmat | Narx | Chegara |
|---|---|---|
| Sayt va ilova | bepul | bir marta nusxa qo‘yishda 5 000 belgi (kompyuterda) |
| Hujjat tarjimasi (sayt) | bepul | .docx, .pdf, .pptx, .xlsx, 10 MB, PDF 300 betgacha |
| Oflayn tillar | bepul | faqat yuklab olinadigan tillar |
| Google Sheets’da `GOOGLETRANSLATE` | bepul akkauntda ishlaydi | formula |
| Cloud Translation API | 500 000 belgigacha tekin | keyin pullik |

Cheklovlar [matn tarjimasi](https://support.google.com/translate/answer/6142478) va [hujjat hamda sayt tarjimasi](https://support.google.com/translate/answer/2534559) yordam sahifalaridan (2026-yil dekabr).

## Bepul ishlatish

Kompyuterda:

1. translate.google.com’ni oching.
2. Yuqorida **From** va **To** tillarini tanlang.
3. Matnni chap oynaga yozing yoki qo‘ying.
4. Hujjat uchun **Documents** bo‘limini tanlab, faylni yuklang va **Download translation** bilan oling.

Telefonda ilovani rasmiy do‘kondan o‘rnating ([yuklab olish qo‘llanmasi](/blog/google-translate-yuklab-olish/)). Akkaunt ochish shart emas.

Uzun matn 5 000 belgidan oshsa, qismlarga bo‘ling yoki hujjat sifatida yuklang.

## Katalogni Google Sheets’da tekin tarjima qilish

Mahsulot nomlari ko‘p bo‘lsa, bittalab nusxa ko‘chirmang. [GOOGLETRANSLATE funksiyasi](https://support.google.com/docs/answer/3093331) jadval ichida ishlaydi:

1. A ustuniga ruscha nomlarni qo‘ying.
2. B2 katagiga `=GOOGLETRANSLATE(A2;"ru";"uz")` yozing; ajratgich nuqta-vergul yoki vergul bo‘lishi jadval sozlamasiga bog‘liq.
3. Formulani pastga torting.
4. Natijani tekshirib, «faqat qiymat» sifatida joylang, aks holda u qayta hisoblanib o‘zgarishi mumkin.

Model nomlari, o‘lcham va narxlarni tarjimaga bermang: alohida ustunda qoldiring.

## Telefonda qayerda asqotadi

Ilova yozish noqulay joyda foydali. Kamerani yorliq, ta’minotchining narx ro‘yxati yoki yo‘riqnomaga tutish, ovoz bilan notanish tildagi mijoz savolini tushunish, ko‘rgazmada suhbat rejimida gaplashish mumkin. Bu rejimlar uchun to‘lov yo‘q, lekin imkoniyatlar tilga qarab farq qiladi, shuning uchun kerakli juftlikni uchrashuv paytida emas, oldindan sinab ko‘ring. Raqam, artikul va to‘lov shartlarini har doim yozma tasdiqlang.

## Biznes saytini «bepul tarjima qilish»

Brauzerdagi tarjima mijozga kerak bo‘lsa ishlaydi. Saytga qo‘yiladigan **Website Translator** tugmasi esa, Google yozishicha, faqat ta’lim, davlat, notijorat va tijorat maqsadi bo‘lmagan saytlar uchun. Do‘kon yoki xizmat sayti uchun bu yo‘l mos emas: sahifalarni alohida tarjima qilib, tekshirib joylang.

## API: dasturchilar uchun hisob

[Cloud Translation narxlari](https://cloud.google.com/translate/pricing) sahifasida oyiga dastlabki 500 000 belgi bepul ($10 kredit), keyin million belgiga $20 (NMT modeli). API ishlashi uchun Google Cloud’da [to‘lov hisobini yoqish shart](https://cloud.google.com/translate/docs/setup), ya’ni «bepul API kalit» degani kartasiz degani emas. Ishlatilmagan kredit keyingi oyga o‘tmaydi va formatlangan hujjat tarjimasiga tatbiq etilmaydi.

Shartli misol: bot oyiga 1 200 000 belgi tarjima qiladi. 500 000 belgi tekin, 700 000 belgi pullik: 0,7 × $20 = $14. Markaziy bankning 24.12.2026 kursi 12 064,88 so‘m bilan ([cbu.uz](https://cbu.uz/uz/arkhiv-kursov-valyut/)) bu taxminan 168 908 so‘m.

## Level Marketing tajribasi: tekin tarjima, qimmat xato

Biz Toshkentdagi marketing agentligimiz: 3 yil, 25 dan ortiq mutaxassis, 50 dan ortiq loyiha. Ikki tilda reklama beradigan biznesga bir odatni tavsiya qilamiz: mashina tarjimasi qoralama, e’lon matnini esa o‘sha tilda gapiradigan odam o‘qiydi.

Sabab: tarjimon narxni o‘zi bepul qiladi, lekin reklamada bitta noto‘g‘ri sana yoki «chegirma» so‘zi byudjetni behuda sarflaydi. Lidga 30 daqiqa ichida javob beriladigan bizda javob shablonlari oldindan ikki tilda tayyor bo‘lishi qulay. Katalog yoki narxlar ro‘yxatini tarjima qilsangiz, bitta kishi tasodifiy 10 ta qatorni asl nusxa bilan solishtirsin; xato chiqsa, hammasini tekshiring. Reklama matnlaringizni [bepul auditda ko‘rib chiqamiz](/ariza/).

## Muammo, sabab va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| Matn kesilib qoldi | 5 000 belgidan uzun | qismlarga bo‘ling |
| Hujjat yuklanmaydi | 10 MB yoki 300 betdan katta | faylni bo‘ling |
| Internetsiz ishlamaydi | paket yuklanmagan | Wi-Fi’da tilni yuklab oling |
| API 403 xatosi | hisobda billing yoqilmagan yoki API yoqilmagan | Cloud konsolida tekshiring |
| Sifat past | tushuncha chalkash | qisqa gaplar yozing, qayta tekshiring |

Ilova umuman ishlamasa: [Google Translate ishlamayapti](/blog/google-translate-ishlamayapti/).

## Soxta «bepul» takliflarni tanish

- «Pro versiya» yoki faollashtirish uchun pul so‘ragan sayt Google’niki emas.
- API kalit sotadigan yoki tekin kalit tarqatadigan kanallarga ishonmang.
- Telegram’dan APK yuklamang.
- Manzil `translate.google.com` bo‘lsin.

Sifat va o‘zbekchadagi tipik xatolar [Google Translate o‘zbek tilida](/blog/google-translate-ozbek-tili/) maqolasida. Boshqa tarjimon kerak bo‘lsa, [Yandex Tarjimon](/blog/yandex-tarjimon-biznes-uchun/).

## Savol-javob

### Google Translate ilovasi pullikmi?

Yo‘q, ilova va sayt bepul.

### Kompyuter uchun bepul dastur bormi?

Alohida dastur kerak emas: brauzerda sayt ochiladi.

### API kalit tekinmi?

Kalit uchun alohida to‘lov yo‘q, lekin billing yoqilishi kerak va 500 000 belgidan keyin hisoblanadi.

### Tijorat matnini tarjima qilsa bo‘ladimi?

Tarjimani ishlatishdan oldin odam tekshirsin, maxfiy ma’lumotni kiritmang.

## Shu mavzuda yana

- [Google Translate yuklab olish: telefon va kompyuterga 2026](/blog/google-translate-yuklab-olish/)
- [Google Translate o‘zbekcha: inglizcha, ruscha, turkcha juftlik](/blog/google-translate-ozbekcha/)
- [Google Translate o‘zbek tilida: sifat, xatolar va tekshiruv](/blog/google-translate-ozbek-tili/)
