---
title: Google Ads’da qo‘ng‘iroq reklamasi: call asset va CRM
description: Google Ads’da qo‘ng‘iroq olish: call ads o‘rniga call asset, ish soatlari jadvali, kim javob beradi va O‘zbekistonda qo‘ng‘iroqlarni CRM orqali qanday hisoblash.
date: 2026-12-01
slug: google-ads-qongiroq-reklamasi
type: article
tags: Google Ads, qo‘ng‘iroqlar, call asset, CRM, kontekst reklama
key: google-ads-qongiroq-reklamasi
rubric: target
---

Ko‘p xizmat bizneslari uchun eng yaxshi lid — forma emas, qo‘ng‘iroq: odam muammosini hoziroq hal qilmoqchi va menejer bilan gaplashishga tayyor. Google Ads bunday odamga telefondan bir bosishda qo‘ng‘iroq qilish imkonini beradi. Lekin 2026-yilda qo‘ng‘iroq reklamasining qoidalari o‘zgardi, O‘zbekistonda esa Google’ning qo‘ng‘iroq hisoboti to‘liq ishlamaydi. Quyida — hozir nima ishlaydi, qanday sozlash va qo‘ng‘iroqlarni qanday qilib pulga bog‘lash.

## Call ads tugayapti: endi faqat call asset

Ilgari Google Ads’da «faqat qo‘ng‘iroq uchun» e’lonlar (call-only ads, keyinroq call ads deb atalgan) bor edi: e’lon bosilganda sayt emas, darhol telefon raqam teriladi. Google [rasmiy yordam sahifasida](https://support.google.com/google-ads/answer/6341403) yozishicha, 2026-yil fevralidan yangi call ads yaratish imkoniyati olib tashlandi, mavjudlari esa 2027-yil fevralida ko‘rsatilishdan to‘xtaydi. Google o‘rniga moslashuvchan qidiruv e’lonlariga **call asset** (qo‘ng‘iroq elementi) qo‘shishni tavsiya qiladi.

Amalda bu nimani anglatadi:

- eski call ads kampaniyangiz bo‘lsa, uni hozirdan qidiruv e’loni + call asset bilan almashtiring, 2027-yil fevralini kutmang — o‘tish davrida statistika uzilib qolmasin;
- yangi kampaniyani boshidan qidiruv kampaniyasi sifatida quring, telefonni esa asset sifatida qo‘shing;
- odam endi tanlaydi: saytga o‘tadimi yoki qo‘ng‘iroq qiladimi. Bu yomon emas — sayt ishonch beradi, qo‘ng‘iroq esa tezlik.

## Call asset qanday ishlaydi

[Google ma’lumotiga ko‘ra](https://support.google.com/google-ads/answer/2453991), telefonda e’lon ostida qo‘ng‘iroq tugmasi chiqadi, kompyuterda esa «Call us» tugmasi bosilganda raqam va QR-kod ko‘rinadi. Asosiy qoidalar:

| Nima | Qoida | Nimaga e’tibor berish |
|---|---|---|
| Raqam formati | Xalqaro E.164, bo‘sh joysiz: +998XXXXXXXXX | Bo‘shliq yoki qavs bo‘lsa, rad etilishi mumkin |
| Raqamni tasdiqlash | Aynan shu raqam sayt kodida ko‘rinishi yoki domen Search Console’da tasdiqlangan bo‘lishi kerak | Aks holda «Unverified phone number» |
| To‘lov | Tugma bosilishi oddiy klik kabi CPC bo‘yicha to‘lanadi | Qo‘ng‘iroq bo‘lmasa ham klik puli ketadi |
| Jadval | Kun va soat bo‘yicha ko‘rsatishni cheklash mumkin | Faqat telefon ko‘tariladigan soatlar |
| Daraja | Akkaunt, kampaniya, e’lonlar guruhi — pastki daraja ustun | Filiallar uchun guruhga alohida raqam |

Muhim: telefon raqamini e’lon matnining o‘ziga yozmang — Google buni rad etishi mumkin. Raqam faqat asset orqali chiqadi. Asset har bir ko‘rsatishda chiqmaydi, Google uni foydali deb hisoblaganda qo‘shadi. Domenni tasdiqlash uchun [Google Search Console](/blog/google-search-console/) eng oson yo‘l.

## O‘zbekistonda qo‘ng‘iroq hisoboti bilan muammo

Google’ning qo‘ng‘iroq hisoboti (call reporting) Google forwarding number — e’londa sizning raqamingiz o‘rniga ko‘rsatiladigan maxsus yo‘naltiruvchi raqam orqali ishlaydi. U qo‘ng‘iroq davomiyligi, vaqti va konversiyasini yozadi. Lekin bunday raqamlar [faqat ro‘yxatdagi mamlakatlarda](https://support.google.com/google-ads/answer/2382961) beriladi, va biz tekshirgan paytda (2026-yil dekabr) O‘zbekiston bu ro‘yxatda yo‘q edi. [Qo‘ng‘iroq konversiyalari haqidagi sahifaga](https://support.google.com/google-ads/answer/6100664) ko‘ra, e’londan qo‘ng‘iroqni, saytdagi raqamga qo‘ng‘iroqni va import qilingan qo‘ng‘iroqlarni kuzatish uchun forwarding number kerak.

Xulosa: +998 raqam bilan Google qo‘ng‘iroq bo‘lganini, qancha davom etganini bilmaydi. U faqat tugma bosilganini ko‘radi. Ro‘yxat o‘zgarishi mumkin, shuning uchun sozlashdan oldin joriy holatni tekshiring.

Unda qanday o‘lchaymiz? Uch qatlam bilan:

- **1. Tugma bosilishi.** Hisobotda kliklarni «klik turi» bo‘yicha segmentlang — qo‘ng‘iroq tugmasi bosilishi alohida ko‘rinadi. Bu qo‘ng‘iroqqa urinish, qo‘ng‘iroqning o‘zi emas.
- **2. Saytdagi raqamni bosish.** Saytda `tel:` havolasi bosilishini [Google Tag Manager](/blog/google-tag-manager/) orqali konversiya sifatida yozing. Bu ham urinish, lekin saytga kelgan odamni ko‘rsatadi.
- **3. CRM’dagi haqiqiy qo‘ng‘iroq.** Reklama uchun alohida raqam oling (IP-telefoniya yoki alohida SIM) va uni faqat call asset hamda reklama landingida ishlating. Shu raqamga tushgan har bir qo‘ng‘iroq — Google Ads’dan, CRM’da yozib olinadi, davomiyligi va natijasi ko‘rinadi.

Uchinchi qatlam eng ishonchli. Telefoniya ko‘pincha CRM bilan ulanadi: qo‘ng‘iroq yozuvi, javobsiz qo‘ng‘iroqlar va menejer avtomatik bog‘lanadi. CRM tanlash haqida — [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/).

## Jadval: ish soatlari va kim javob beradi

Call asset’ning eng katta xatosi — tun yarmida yoki tushlik paytida qo‘ng‘iroq tugmasini ko‘rsatish. Odam qo‘ng‘iroq qiladi, hech kim olmaydi, u esa raqobatchiga o‘tadi. Siz esa klik uchun to‘lagansiz.

Qoidalar:

- asset jadvalini telefon haqiqatan ko‘tariladigan soatlarga qo‘ying (masalan, 9:00–19:00), boshlanishi va oxiridan 15–30 daqiqa zaxira qoldiring;
- ish vaqtidan tashqari kampaniya ishlayversin, lekin faqat sayt va forma bilan — tunda kelgan arizaga ertalab birinchi bo‘lib qo‘ng‘iroq qiling;
- qo‘ng‘iroqni kim olishini aniq belgilang: navbatchi menejer, zaxira odam va tushlik jadvali;
- javobsiz qo‘ng‘iroqqa qayta qo‘ng‘iroq standarti — 30 daqiqadan oshmasin. Nega tezlik muhim — [Arizaga javob berish tezligi sotuvga qanday ta'sir qiladi](/blog/arizaga-javob-tezligi/).

| Vaziyat | Call asset | Nima qilish |
|---|---|---|
| Ish soati, menejer joyida | Yoqilgan | Skript bo‘yicha javob, CRM’ga yozish |
| Tushlik, bitta menejer | Yoqilgan, zaxira odam bilan | Yo‘naltirish yoki ikkinchi raqam |
| Kechqurun, yakshanba | O‘chirilgan | Forma va Telegram, ertalab qo‘ng‘iroq |
| Bayram kunlari | Alohida jadval | Oldindan qisqartirilgan soatlar |

## Qo‘ng‘iroq qachon foyda beradi: hisob-kitob

Shartli misol. Ta’mirlash xizmati, oylik byudjet 6 000 000 so‘m, o‘rtacha klik 3 000 so‘m — 2 000 klik. Shundan 1 700 tasi saytga o‘tish, 300 tasi qo‘ng‘iroq tugmasi.

| Ko‘rsatkich | Sayt va forma | Qo‘ng‘iroq tugmasi |
|---|---|---|
| Klik | 1 700 | 300 |
| Xarajat | 5 100 000 so‘m | 900 000 so‘m |
| Ariza / haqiqiy qo‘ng‘iroq (CRM) | 85 forma (5%) | 180 qo‘ng‘iroq (60%) |
| Bitta lid narxi | 60 000 so‘m | 5 000 so‘m |
| Sotuvga aylandi | 9 (10–11%) | 27 (15%) |
| Bitta sotuv narxi | ~567 000 so‘m | ~33 000 so‘m |

Bu raqamlar shartli, lekin mantiq ko‘p nishalarda takrorlanadi: qo‘ng‘iroq qilgan odam issiqroq. Shu bilan birga 300 tugma bosishdan faqat 180 tasi CRM’da haqiqiy qo‘ng‘iroq bo‘ldi — qolgani o‘ylab qoldi, raqamni noto‘g‘ri bosdi yoki band chiziqqa tushdi. Shuning uchun Google kabinetidagi «tugma bosildi» soni bilan CRM’dagi qo‘ng‘iroqlar sonini har hafta solishtiring. Farq 50% dan oshsa — jadval, band chiziq yoki javobsiz qo‘ng‘iroqlarni tekshiring.

## Qo‘ng‘iroqni Google Ads’ga qaytarish

Avtomatik strategiyalar (masalan, «konversiyalarni maksimallashtirish») faqat o‘zi ko‘rgan konversiyani o‘rganadi. Agar u faqat tugma bosishni ko‘rsa, tugmani ko‘p bosadigan, lekin qo‘ng‘iroq qilmaydigan odamlarni ham olib kelishi mumkin. Variantlar:

- **Asosiy konversiya — forma va saytdagi raqam bosilishi, tugma bosilishi — ikkilamchi.** Kichik byudjet uchun eng xavfsiz yo‘l.
- **Oflayn konversiya importi.** Saytdan kelgan arizalarda GCLID saqlansa, CRM’dagi «sifatli lid» yoki «sotuv» bosqichini Google Ads’ga qayta yuklash mumkin. Bu qo‘ng‘iroqlar uchun emas, forma arizalari uchun ishlaydi.
- **Qo‘lda tahlil.** Har hafta CRM’dagi reklama raqamiga tushgan qo‘ng‘iroqlar soni, sifati va sotuvini kampaniya xarajati bilan solishtiring. Strategiyani shu asosda o‘zgartirasiz.

Qo‘ng‘iroqlar sifatini nazorat qilish uchun yozuvlarni tinglash yoki avtomatik tahlil qilish foydali — [AI bilan qo‘ng‘iroq tahlili: sotuv bo‘limini nazorat qilish](/blog/ai-qongiroq-tahlili/).

## Ko‘p uchraydigan xatolar

- **Raqam saytda yo‘q.** Call asset’dagi raqam saytda ko‘rinmasa, e’lon rad etiladi. Reklama raqamini landing sahifaga ham qo‘ying.
- **Umumiy ofis raqami.** Reklama, Instagram va vizitkalar bitta raqamda bo‘lsa, Google’dan qancha qo‘ng‘iroq kelganini hech qachon bilmaysiz.
- **Jadvalsiz asset.** Tunda tugma ko‘rinadi, qo‘ng‘iroq javobsiz qoladi.
- **Tugma bosilishi asosiy konversiya.** Strategiya «bosuvchilar»ni izlaydi, qo‘ng‘iroq qiluvchilarni emas.
- **Skriptsiz javob.** Reklama qo‘ng‘iroqni olib keladi, sotuvni esa menejer qiladi — [Sotuv skripti: telefon va Telegram uchun tuzilma](/blog/sotuv-skripti/).

## Savol-javob

### Call ads hali ishlayaptimi?

Yangisini yaratib bo‘lmaydi: Google 2026-yil fevralidan bu imkoniyatni olib tashladi. Mavjud call ads 2027-yil fevraligacha ko‘rsatiladi, keyin to‘xtaydi. Hozirdan qidiruv e’loni + call asset’ga o‘ting.

### Qo‘ng‘iroq tugmasi bosilganda qancha to‘layman?

Oddiy klik narxida — sarlavha bosilganidek. Odam keyin qo‘ng‘iroq qilmasa ham, klik hisoblanadi.

### Google Ads’da qo‘ng‘iroq yozuvlarini eshitsa bo‘ladimi?

Bu funksiya forwarding number bilan bog‘liq va O‘zbekiston raqamlari uchun ishlamaydi. Yozuvni o‘zingizning IP-telefoniyangiz va CRM’ingiz orqali saqlang.

### Qo‘ng‘iroq yaxshimi yoki forma?

Ikkalasini ham qoldiring. Qo‘ng‘iroq odatda issiqroq, forma esa ish vaqtidan tashqarida ham ishlaydi. Qaysi biri arzonroq sotuv berishini CRM ko‘rsatadi.

## Xulosa

Google Ads’da qo‘ng‘iroq reklamasi endi call asset orqali ishlaydi. O‘zbekistonda Google qo‘ng‘iroqni o‘zi o‘lchay olmaydi, shuning uchun reklama uchun alohida raqam, CRM va haftalik solishtirish — majburiy. Jadvalni ish soatlariga qo‘ying va javobsiz qo‘ng‘iroqlarga 30 daqiqada qayta qo‘ng‘iroq qiling. Kabinetingiz va qo‘ng‘iroqlar hisobi to‘g‘ri sozlanganini Level Marketing bepul auditda tekshirib beradi.

## Shu mavzuda yana

- [Google Ads sozlash: qidiruv reklamasini ishga tushirish](/blog/google-ads-sozlash/)
- [Lidlar telefon ko‘tarmaydi: «bo‘sh» arizalarning 7 sababi va nima qilish kerak](/blog/lidlar-telefon-kotarmaydi/)
- [Kontekst reklama Toshkentda: Google va Yandex qachon kerak](/blog/kontekst-reklama-toshkent/)
