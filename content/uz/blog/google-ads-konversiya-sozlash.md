---
title: Google Ads konversiyalari: harakatlar, hisob va tekshiruv
description: Google Ads konversiyalari: forma, qo‘ng‘iroq, Telegram va WhatsApp bosishlari, GA4 importi, asosiy va ikkilamchi, «bitta» yoki «har biri», qiymat va dubllar.
date: 2026-12-01
slug: google-ads-konversiya-sozlash
type: article
tags: Google Ads, konversiya, analitika, kuzatuv
key: google-ads-konversiya-sozlash
rubric: target
---

Google Ads siz konversiya deb belgilagan narsaga qarab optimallashadi. Agar akkaunt sahifa ko‘rishni lid deb hisoblasa yoki bitta formani ikki marta sanasa, tizim noto‘g‘ri narsani ko‘proq sotib oladi, hisobotlar esa sotuvdan chiroyliroq ko‘rinadi. Ushbu maqolada O‘zbekistondagi xizmat biznesi yoki do‘konga qaysi konversiyalar kerakligi, hisob va qiymatni qanday sozlash hamda kichik akkauntlarda raqamlarni ko‘pincha shishiradigan ikki marta sanashni qanday topish haqida gaplashamiz. Kampaniya hali yo‘q bo‘lsa, avval [Google Ads sozlash](/blog/google-ads-sozlash/) maqolasidan boshlang.

## Konversiya harakati nima va sozlamalar nega muhim

Konversiya harakati — o‘z sozlamalariga ega bitta kuzatiladigan hodisa: manba (sayt, qo‘ng‘iroqlar, ilova, import), kategoriya, asosiy yoki ikkilamchi, hisoblash usuli, qiymat va konversiya oynasi. Ulardan uchtasi stavka algoritmi nimani «ko‘rishini» hal qiladi:

- **Asosiy yoki ikkilamchi.** [Google Ads yordam markaziga](https://support.google.com/google-ads/answer/11461796) ko‘ra, asosiy harakatlar «Konversiyalar» ustunida ko‘rinadi va stavkalar uchun ishlatiladi (agar ularning maqsadi stavkalarda qatnashsa); ikkilamchilar faqat «Barcha konversiyalar» ustunida ko‘rinadi va stavkaga ta’sir qilmaydi. Istisno — maxsus (custom) maqsad: unda ikkala turi ham ishlatiladi.
- **Hisob: «bitta» yoki «har biri».** Google [hisoblash variantlari sahifasida](https://support.google.com/google-ads/answer/3438531) lidlar uchun «bitta»ni (har bir bosishdan bitta noyob lid qimmatli), sotuvlar uchun «har biri»ni tavsiya qiladi. Standart holatda saytdagi harakatlar «har biri», e’londan qo‘ng‘iroqlar esa «bitta» deb sanaladi.
- **Konversiya oynasi.** Bosishdan keyingi standart oyna — 30 kun, manbaga qarab uni 1 kundan 30, 60 yoki 90 kungacha qo‘yish mumkin ([Google Ads yordami](https://support.google.com/google-ads/answer/3123169)). Mijozlar bir hafta ichida qaror qilsa, uzun oyna ko‘p narsani o‘zgartirmaydi; qimmat xizmatlar (mebel, ta’lim, ko‘chmas mulk) uchun standartini qoldiring.

Avtomatik stavka strategiyalarida bu sozlamalar hisobot bezagi emas, balki algoritmga to‘g‘ridan-to‘g‘ri ko‘rsatma.

## O‘zbekistondagi oddiy biznesga qaysi harakatlar kerak

Ko‘pchilik mahalliy kompaniyalar murojaatni to‘rt «eshik» orqali oladi: saytdagi forma, qo‘ng‘iroq, Telegram’ga o‘tish va WhatsApp’ga o‘tish. Har bir eshikka alohida harakat yarating — shunda qaysi biri sotuvga aylanishini ko‘rasiz.

| Harakat | Qanday kuzatiladi | Asosiymi? | Hisob | Izoh |
|---|---|---|---|---|
| Forma yuborildi | Muvaffaqiyatli yuborishda Google teg hodisasi yoki «rahmat» sahifasi | Ha | Bitta | Server formani qabul qilgandan keyingina ishlasin |
| E’londan qo‘ng‘iroq | Google yo‘naltirish raqami, davomiylik chegarasi | Ha, mavjud bo‘lsa | Bitta | Mamlakatingiz uchun mavjudligini akkauntda tekshiring |
| Saytdagi raqamni bosish | tel: havolasini bosish | Odatda ikkilamchi | Bitta | Bosish hali qo‘ng‘iroq emas, ko‘pchilik terib ko‘rmaydi |
| Telegram / WhatsApp’ga o‘tish | t.me yoki wa.me havolasini bosish | Avval ikkilamchi | Bitta | Chatlar lid bersagina asosiyga o‘tkazing |
| CRM’da tasdiqlangan lid | CRM’dan oflayn import | Ha, hajm yetarli bo‘lsa | Bitta | Eng yaxshi signal, bosish identifikatori saqlanishi kerak |
| Skroll, vaqt, ko‘rishlar | GA4 hodisalari | Ikkilamchi yoki import qilinmaydi | — | Hech qachon asosiy emas |

Eng bahsli qator — messenjerlar. Toshkentda ko‘p mijozlar Telegram’da yozishni afzal ko‘radi, shuning uchun bosish muhim, lekin bosish — bu niyat, ariza emas. Amaliy qoida: birinchi oy messenjerga bosishlarni ikkilamchi qilib qo‘ying, ularni haqiqiy chatlar bilan solishtiring va kamida yarmi haqiqiy suhbatga aylansagina asosiyga o‘tkazing. Aks holda algoritm tugma bosadigan odamlarni qidirishni o‘rganadi. Sotuv kam bo‘lganda yumshoq signallar haqida — [mikrokonversiyalar](/blog/mikrokonversiyalar/) maqolasida.

## Google teg, Tag Manager yoki GA4’dan import

Saytdagi konversiyani Google Ads’ga uch yo‘l bilan uzatish mumkin:

- **Google tegi to‘g‘ridan-to‘g‘ri**, hodisa snippeti bilan. Bitta formali oddiy sayt uchun qulay.
- **Google Tag Manager** — konversiya tegi trigger bo‘yicha ishlaydi (muvaffaqiyatli yuborish, havolani bosish). Forma va messenjer tugmalari bir nechta bo‘lsa eng yaxshi variant; sozlash — [Google Tag Manager](/blog/google-tag-manager/) maqolasida.
- **GA4’dan import**: hodisa GA4’da asosiy hodisa (key event) deb belgilanadi, resurslar bog‘lanadi va hodisa Google Ads’ga import qilinadi. GA4 toza sozlangan bo‘lsa qulay ([GA4 sozlash](/blog/google-analytics-4/)).

Har bir hodisa uchun **bitta** manba tanlang. Juda keng tarqalgan xato — bitta forma Google Ads tegi bilan ham kuzatiladi, GA4’dan ham import qilinadi va ikkalasi ham asosiy. Natijada har bir lid ikki marta sanaladi, lid narxi esa haqiqiydan ikki baravar arzon ko‘rinadi.

## Qiymat: algoritmga pul tushunchasini bering

Qiymatga asoslangan strategiyadan foydalanmasangiz ham, qiymat kiriting. Bu harakatlarni solishtirishga va keyinchalik qiymat strategiyalariga o‘tishga imkon beradi. Lid qiymatining oddiy formulasi:

lid qiymati = o‘rtacha birinchi buyurtma × xarid qiladigan lidlar ulushi

Shartli misol: o‘rtacha buyurtmasi 12 000 000 so‘m va sotuvga konversiyasi 10% bo‘lgan mebel sexi uchun lid qiymati 1 200 000 so‘m. Yarim holatda haqiqiy chatga aylanadigan, chati esa 6% holatda sotuv bilan yopiladigan Telegram bosishi taxminan 12 000 000 × 0,5 × 0,06 = 360 000 so‘m turadi. Taxminiy raqamlar ham akkauntga bosishni tasdiqlangan lid bilan tenglashtirishga yo‘l qo‘ymaydi.

## Raqamli misol: ikki marta sanashni topamiz

Shartli misol. Klinika qidiruv reklamasiga oyiga 6 000 000 so‘m sarflaydi. Google Ads 120 konversiya ko‘rsatadi, konversiya narxi — 50 000 so‘m. CRM’da esa shu oy Google’dan 70 ta lid bor (manba [UTM-belgilar](/blog/utm-belgilar/) bilan belgilangan). Farq kechikish bilan izohlanadigan darajadan katta.

Tekshiruv uchta sababni topdi:

| Sabab | Ortiqcha konversiya | Tuzatish |
|---|---|---|
| Forma Ads tegi va GA4 importi bilan kuzatiladi, ikkalasi asosiy | 34 | GA4 importi ikkilamchiga o‘tkazildi |
| «Rahmat» sahifasi har qayta yuklashda sanaladi, hisob «har biri» | 9 | Hisob «bitta»ga o‘zgartirildi |
| Telefon raqamini bosish asosiy harakat | 9 | Ikkilamchiga o‘tkazildi |

Tuzatishlardan keyin Google Ads 68 konversiya ko‘rsatdi, CRM’da esa 70 ta lid. Haqiqiy lid narxi — 6 000 000 / 68 ≈ 88 000 so‘m, 50 000 emas. Bu qarorlarni o‘zgartiradi: qaysi kalit so‘zlar foydali, byudjetni oshirish kerakmi, maqsadli konversiya narxini qancha qo‘yish kerak. E’tibor bering: hisob sozlamalarini o‘zgartirish faqat kelajakdagi ma’lumotlarga ta’sir qiladi, shuning uchun butun oyni emas, «toza» haftalarni solishtiring.

Kabinet va CRM o‘rtasidagi kichik farq (5–15%) normal: atributsiya turlicha, takroriy arizalar, bosishdan keyin telefon orqali qo‘ng‘iroq qilgan lidlar. Sabablarning to‘liq ro‘yxati — [kabinetdagi lidlar va CRM mos kelmasa](/blog/kabinet-va-crm-lidlar/) maqolasida.

## Sozlash uchun chek-list

- Saytdan siz bilan bog‘lanishning barcha usullarini yozib chiqing.
- Har bir eshikka bitta harakat yarating va tushunarli nomlang: «Lid — forma», «Lid — e’londan qo‘ng‘iroq», «Bosish — Telegram».
- Nima asosiy ekanini hal qiling: faqat haqiqiy lidlar asosiy bo‘ladi.
- Barcha lidlar uchun hisob «bitta»; «har biri» — faqat xaridlar uchun.
- Har bir hodisaga bitta manba (teg, GTM yoki GA4 importi), hech qachon ikkita asosiy nusxa emas.
- Taxminiy bo‘lsa ham qiymat kiriting.
- Tekshiring: formani o‘zingiz yuboring, Tag Assistant yoki GTM ko‘rib chiqish rejimiga qarang, bir kundan keyin harakat holatini tekshiring.
- Birinchi oy har hafta CRM bilan solishtiring.
- Lidlar yetarli bo‘lganda, CRM’dan sifatli lid yoki sotuvlarning oflayn importini qo‘shing.

## Stavka strategiyalarini buzadigan xatolar

- **Sahifa ko‘rishni asosiy konversiya qilish.** Kontaktlar sahifasiga kirish — ariza emas. Algoritm mijozlarni emas, tashrifchilarni qidira boshlaydi.
- **Muvaffaqiyatli yuborish emas, tugma bosishda ishlash.** Bo‘sh va xato formalar konversiyaga aylanadi.
- **Asosiy harakatlarni har hafta almashtirish.** Avtostrategiyalarga barqaror signal kerak; har bir o‘zgarish o‘qishni qayta boshlaydi.
- **Lid-formada standart «har biri».** Formani uch marta yuborgan bitta odam uchta lidga aylanadi.
- **Atributsiyani tushunmaslik.** Data-driven atributsiya qiymatni bosishlar orasida taqsimlaydi; kampaniyalarni solishtirishdan oldin buni tushunib oling — [data-driven atributsiya](/blog/data-driven-atributsiya/).

## Savol-javob

### Kichik akkauntga nechta asosiy konversiya kerak?

Odatda ikki–to‘rtta: forma, e’londan qo‘ng‘iroq va, ehtimol, messenjerdagi chatlar yoki CRM’da tasdiqlangan lid. Qolgani kuzatuv uchun ikkilamchi.

### Konversiyani GA4’dan import qilish kerakmi yoki Google Ads tegini qo‘yishmi?

Ikkalasi ham ishlaydi; asosiysi — ikkalasini bir vaqtda asosiy qilmaslik. Ads tegi stavkalar uchun biroz «to‘g‘ridanroq», GA4 importi esa hodisalar u yerda allaqachon sozlangan bo‘lsa qulay.

### WhatsApp yoki Telegram’ga bosish konversiya bo‘la oladimi?

Ha, havolani bosish hodisasi sifatida. Ikkilamchidan boshlang va bosishlar haqiqiy chat va arizaga aylanishiga ishonch hosil qilgandagina asosiyga o‘tkazing.

### Google Ads’da konversiya CRM’dagidan ko‘p bo‘lsa nima qilish kerak?

Avval manba dubllarini, lid-formalardagi «har biri» hisobini va asosiy deb belgilangan bosishlarni qidiring. Keyin lidlar umuman CRM’ga tushayotganini tekshiring.

## Xulosa

Konversiyalarni kuzatish — Google Ads akkauntining rul’i. «Bitta» hisobli bir nechta toza asosiy harakat, taxminiy qiymat va har haftalik CRM bilan solishtirish kalit so‘zlardagi har qanday hiyladan muhimroq. Level Marketing bepul auditida konversiyalaringiz va ularning haqiqiy arizalarga mosligi ham tekshiriladi.

## Shu mavzuda yana

- [Google Tag Manager: teglar, triggerlar va xatolarsiz o‘rnatish](/blog/google-tag-manager/)
- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [Kabinetdagi lidlar va CRM mos kelmasa: 7 sabab va tekshiruv](/blog/kabinet-va-crm-lidlar/)
