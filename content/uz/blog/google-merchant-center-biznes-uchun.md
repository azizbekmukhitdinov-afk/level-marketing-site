---
title: Google Merchant Center nima: feed, talablar va O‘zbekiston
description: Google Merchant Center nima, mahsulot feedi qanday to‘ldiriladi, rasm va narx talablari, O‘zbekiston ro‘yxatdami va kimga kerak — to‘ldirilgan feed namunasi bilan.
date: 2026-12-13
slug: google-merchant-center-biznes-uchun
type: article
tags: Google Merchant Center, mahsulot feedi, Google Shopping, onlayn do‘kon, Google Ads
key: google-merchant-center-biznes-uchun
rubric: sotuv
---

Google Merchant Center — bu Google’ning bepul hisobi bo‘lib, unga do‘kon o‘z mahsulotlari ro‘yxatini (feed) yuklaydi: nom, narx, rasm, mavjudlik. Shu ma’lumotlar asosida tovar Google Shopping bo‘limida, qidiruv natijalarida va Shopping reklamalarida ko‘rinadi. Hisob o‘zi sotuv qilmaydi — u tovaringizni Google tushunadigan tilga o‘giradi.

## Google Merchant Center nima uchun kerak

Oddiy qidiruvda odam «sport krossovka 42 o‘lcham» deb yozadi va natijada matnli havolalar ko‘radi. Merchant Center ulangan do‘kon esa rasm, narx va do‘kon nomi bilan kartochka ko‘rsatishi mumkin. Odam bosishdan oldin narxni ko‘radi, shuning uchun bosishlar kamroq, lekin «tayyor» bo‘ladi.

Merchant Center uch ishni bajaradi:

- mahsulot ma’lumotlarini saqlaydi va tekshiradi (xato va cheklovlarni ko‘rsatadi);
- bepul ro‘yxatlarda (free listings) tovarni ko‘rsatish imkonini beradi — agar hudud va qoidalar mos kelsa;
- Google Ads’dagi Shopping reklamalari uchun mahsulot manbasi bo‘ladi. Reklamaning o‘zi haqida — [Google Ads sozlash](/blog/google-ads-sozlash/) maqolasida.

## Google Merchant Center Next nima (va nomi nega o‘zgardi)

Google Merchant Center Next — 2024-yilda eski interfeysni almashtirgan yangi versiya. Google yordam markazining 2026-yil iyul e’lonida yozilishicha, «Next» so‘zi interfeys, maqola va xatlardan olib tashlanmoqda va platforma oddiy «Google Merchant Center» deb ataladi; hisob, ma’lumot va kampaniyalar o‘zgarmaydi ([Merchant Center Next is now Merchant Center](https://support.google.com/merchants/answer/17252069)). Demak, «Next» deb qidirsangiz ham, bugun gap bitta mahsulot haqida.

## O‘zbekistonda Google Merchant Center ishlaydimi

Qisqa javob: rasmiy sahifalar bo‘yicha O‘zbekiston ro‘yxatda bor, lekin Shopping bo‘limi mavjudligi alohida belgilanmagan, shuning uchun hech narsa va’da qilib bo‘lmaydi.

Aniq nimani ko‘rish mumkin. Google’ning [Supported languages and currencies](https://support.google.com/merchants/answer/160637) sahifasi Shopping reklamalari va bepul ro‘yxatlar uchun nishon mamlakatlar jadvalini beradi. O‘zbekiston u yerda «Uzbekistani Som (UZS)» valyutasi bilan ko‘rsatilgan. Shu jadvalda ba’zi mamlakatlar yonida «Shopping tab bu mamlakat foydalanuvchilari uchun mavjud» degan † belgisi bor; O‘zbekiston qatorida bu belgi yo‘q.

Bundan chiqadigan xulosa ehtiyotkor bo‘lishi kerak:

- «Google Shopping Toshkentdagi xaridorga albatta ko‘rinadi» deb aytish mumkin emas;
- sahifa nishon mamlakat sifatida UZS’ni qo‘llab-quvvatlashini ko‘rsatadi, ammo xaridorlar real natijalarda tovaringizni ko‘rishini hisob ichidagi hisobotlardan (ko‘rsatishlar, bosishlar) tekshirish kerak;
- qoidalar o‘zgaradi, shuning uchun qaror qilishdan oldin sahifani qayta oching.

Eksport qilayotgan bo‘lsangiz, ish boshqacha: nishon mamlakatni (masalan, ro‘yxatda belgisi bor bozorni) o‘zingiz tanlaysiz, valyuta va til shu mamlakatga mos bo‘lishi kerak. Reklama uchun to‘lov muammosi alohida: [Google Ads uchun to‘lov O‘zbekistondan: karta, valyuta, xatolar](/blog/google-ads-tolov-ozbekiston/).

## Google Merchant Center feed: atributlar jadvali

Google Merchant Center feed — bu har bir mahsulot bitta qator bo‘lgan jadval yoki avtomatik eksport. Majburiy atributlar Google’ning [Product data specification](https://support.google.com/merchants/answer/7052112) sahifasida berilgan. Eng muhimlari:

| Atribut | Nima yoziladi | Qoida |
|---|---|---|
| id | SKU yoki ichki kod | noyob va doimiy, 50 belgigacha |
| title | mahsulot nomi | 150 belgigacha, reklama so‘zlarisiz, bosh harflarsiz |
| description | tavsif | 5000 belgigacha, sahifadagiga mos |
| link | tovar sahifasi | tasdiqlangan domen, http/https |
| image_link | asosiy rasm | toza ko‘rinish, vatermarksiz |
| price | narx va valyuta | `15.00 USD` shaklida, nuqta bilan |
| availability | mavjudlik | in_stock, out_of_stock, preorder, backorder |
| brand | brend | brendsiz tovarda bo‘sh qoldiriladi, «N/A» yozilmaydi |
| gtin / mpn | shtrix-kod / ishlab chiqaruvchi kodi | gtin 8, 12, 13 yoki 14 raqam; faqat aniq bo‘lsa |

Narxda soliq qoidasi mamlakatga bog‘liq: AQSH va Kanadada soliqsiz, boshqa mamlakatlarda QQS (VAT) bilan ko‘rsatiladi. O‘zbekiston bo‘yicha aniq qoidani sahifadan tekshiring va soliq masalasini buxgalteringiz yoki soliq.uz bilan aniqlang.

### To‘ldirilgan feed namunasi

Shartli misol: ro‘yxatga olingan bozor uchun eksportga tayyor qo‘lda tikilgan charm hamyon sotuvchi do‘kon.

| Atribut | Qiymat |
|---|---|
| id | HAM-014-BK |
| title | Charm hamyon, qora, 11 × 9 sm, 6 ta karta uchun |
| description | Tabiiy charm, 6 ta karta cho‘ntagi, tangalar uchun cho‘ntak. Qo‘lda tikilgan. |
| link | https://example.uz/hamyon-qora |
| image_link | https://example.uz/img/ham-014-bk-1.jpg |
| price | 24.00 USD |
| availability | in_stock |
| brand | (do‘kon o‘z brendi bo‘lsa — brend nomi) |
| condition | new |
| identifier_exists | no |

E’tibor bering: nomda «ARZON!» yoki «-30%» yo‘q, narx sayt narxi bilan bir xil, rasmda yozuv yo‘q. Shu uchta qoida eng ko‘p rad etishlarning oldini oladi.

## Mahsulot rasmi talablari

Google’ning [image_link qoidalari](https://support.google.com/merchants/answer/6324350) bo‘yicha rasmda tovarning toza, to‘siqsiz ko‘rinishi bo‘lishi kerak. Rasmga chegirma, narx, «yetkazib berish bepul», vatermark, QR-kod va keyin qo‘shilgan logotip qo‘yib bo‘lmaydi. Hajm: sahifada 500 × 500 pikselning minimal talabi 2027-yil 31-yanvardan kuchga kirishi yozilgan, eng yaxshi natija uchun 1500 × 1500 yoki kattaroq tavsiya etiladi; fayl 16 MB gacha. Tovar kadrning taxminan 75–90 foizini egallashi kerak. robots.txt Googlebot va Googlebot-image’ni to‘smasligi lozim.

Instagram uchun chiroyli «reklama» rasmi bu yerda xato bo‘ladi: Merchant Center uchun alohida, sof rasm tayyorlang.

## Tekshiruv misoli: 120 ta tovar

Shartli misol. Do‘konda 120 ta tovar bor, feed ilk yuklanganda 18 tasi rad etildi. Sabablar: 9 tasida rasmda yozuv, 5 tasida sayt narxi bilan feed narxi farq qiladi, 4 tasida mavjudlik eskirgan. Hisob: 18 ÷ 120 = 15 % tovar ko‘rinmaydi. Tuzatishdan keyin 120 ta tovar qatnashadi. Bu raqam sizniki bo‘lmaydi — lekin tartib shunday: avval rad etishlar sababini guruhlang, eng ko‘p takrorlanganini birinchi tuzating.

## Level Marketing tajribasi: katalog tartibi reklama narxini tushiradi

Biz Toshkentdagi marketing agentlikmiz: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjetni boshqargan. Quyidagi raqamlar reklama kabinetlarimiz bo‘yicha o‘rtacha, lid-forma reklamalari uchun; bular reklama ko‘rsatkichlari, sotuv emas.

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asbob do‘konlari | $0,39 |
| Mebel va interer | $4,39 |

Elektronika do‘konlarida muddatli to‘lov (rassrochka) taklifi bilan lid narxi $0,16–0,47 oralig‘ida bo‘ladi. Asbob do‘koni bo‘yicha Toshkent auditoriyasi $0,68, butun mamlakat bo‘yicha $0,45 chiqqan. Amaliy xulosa: tovar ma’lumoti qanchalik aniq bo‘lsa (narx, mavjudlik, rasm), taklif shunchalik tushunarli bo‘ladi, shuning uchun reklama kuchi tovar kartochkasidagi tartibga ham bog‘liq.

Bizning xulosamiz oddiy: mahalliy sotuvchi uchun asosiy kanal ko‘pincha Meta va Instagram reklamasi, va u yerda ham xuddi shu ma’lumot kerak — toza rasm, to‘g‘ri narx, haqiqiy qoldiq. Feed tuzishni o‘rganish shu tartibni majbur qiladi. Do‘kon uchun natija qanday bo‘lishi mumkinligini [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/) maqolasida ko‘rishingiz mumkin.

Reklama yoki katalog bo‘yicha savolingiz bo‘lsa, [bepul audit uchun ariza qoldiring](/ariza/): biz brif va reja tuzishdan boshlaymiz, so‘ng reklamani ishga tushiramiz va oyiga bir marta hisobotni mijoz ofisida shaxsan taqdim etamiz.

## Feedni yuborishdan oldin 6 ta tekshiruv

1. Sayt narxi feeddagi narx bilan bir xilmi (valyuta va yaxlitlash ham)?
2. Qoldiq bo‘yicha `availability` haqiqatga mosmi? Tugagan tovarni `out_of_stock` qiling.
3. Har bir tovarning o‘z sahifasi ochiladimi (404 yo‘qmi)?
4. Rasmlarda yozuv, ramka va vatermark yo‘qmi?
5. Nomlar 150 belgidan oshmaydimi va variantlarda rang yoki o‘lcham bormi?
6. Saytda aloqa ma’lumotlari, yetkazib berish va to‘lov shartlari ochiq yozilganmi? (Google siyosatlari talabini joriy sahifadan tekshiring.)

Bu ro‘yxat Google qoidalarining qisqartmasi, lekin kunlik ish tartibi sifatida yaxshi ishlaydi: feedni haftada bir marta shu oltita savol bo‘yicha ko‘rib chiqing.

## Kimga kerak, kimga kerak emas

| Vaziyat | Merchant Center kerakmi |
|---|---|
| Eksport qiladigan do‘kon, nishon mamlakat ro‘yxatda | Ha, tekshirib ko‘rishga arziydi |
| Faqat Toshkent bo‘yicha sotadigan kichik do‘kon | Hozircha kam foyda: avval mahalliy kanallar |
| Xizmat ko‘rsatuvchi biznes (klinika, ta’lim) | Yo‘q, mahsulot feedi yo‘q |
| Sayti yo‘q do‘kon | Yo‘q: avval sayt kerak |

Mahalliy kanallar tur bo‘yicha: Instagram va Telegram katalogi, marketplace’lardagi kartochkalar, o‘z sayt (masalan, [WooCommerce](/blog/woocommerce-biznes-uchun/)) va Google qidiruvidagi oddiy reklama. Qaysi biri sizga mosligini [Google Ads yoki Meta Ads](/blog/google-ads-yoki-meta-ads/) maqolasidagi mezonlar bo‘yicha taqqoslang. Saytingiz Google’da qanday ko‘rinishini esa [Google Search Console](/blog/google-search-console/) ko‘rsatadi.

## Google Merchant Center’ga kirish (login) va birinchi qadamlar

Kirish Google hisobi orqali amalga oshadi. Tartib: 1) hisob yaratish, biznes ma’lumotlari; 2) sayt domenini tasdiqlash; 3) nishon mamlakat va valyutani tanlash; 4) feed yuklash (qo‘lda, jadval yoki sayt platformasi orqali); 5) rad etishlarni tuzatish. Sayt qurilgan platformada tayyor ulanish bo‘lishi mumkin — platformaning o‘z yordamini tekshiring.

AI haqida: Merchant Center’ning o‘zida yordamchi vositalar bor (masalan, rasmni avtomatik yaxshilash opsiyasi), ammo ularni tasdiqlangan darajada faqat Google sahifasidan o‘qing. Tavsif va nomlarni yozishda ChatGPT, Claude yoki Gemini kabi tashqi AI yordam beradi. Namuna so‘rov: «Quyidagi 10 ta tovar nomini Google feed qoidasiga keltir: 150 belgigacha, reklama so‘zlarisiz, rang va o‘lcham bilan». Natijani tovarga solishtirib tekshiring: AI xarakteristikani to‘qib qo‘yishi mumkin.

## Savol-javob

### Google Merchant Center bepulmi?

Hisob ochish va mahsulotlarni bepul ro‘yxatlarga yuklash uchun haq ko‘rsatilmagan. Reklama (Shopping) Google Ads orqali pullik. Joriy shartlarni sahifada tekshiring.

### Feed nima uchun rad etiladi?

Eng ko‘p sabablar: rasmda yozuv, narx farqi, mavjudlik eskirgan, sahifa ochilmaydi. Hisobdagi «Muammolar» bo‘limi aniq sababni ko‘rsatadi.

### Google Merchant Center Next bilan farqi bormi?

Yo‘q: 2026-yil iyul e’loniga ko‘ra «Next» nomi olib tashlanmoqda, platforma bitta.

### O‘zbekistondagi do‘konga kerakmi?

Faqat siz eksport yoki nishon bozorda Shopping ko‘rinishini sinab ko‘rmoqchi bo‘lsangiz. Aks holda mahalliy kanallardan boshlang.

## Xulosa

Merchant Center — mahsulot ma’lumotlarini tartibga soladigan vosita. O‘zbekiston bo‘yicha rasmiy sahifa valyutani ko‘rsatadi, lekin Shopping bo‘limi belgisi yo‘q — shuning uchun real ko‘rinishni hisobda tekshirmay turib reja tuzmang. Reklama strategiyasi bo‘yicha [bepul audit uchun ariza qoldiring](/ariza/).

## Shu mavzuda yana

- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
- [WooCommerce nima: narxi, 12 oylik xarajat va to‘lov ulash](/blog/woocommerce-biznes-uchun/)
- [Performance Max: kichik biznesga qachon mos va qachon yo‘q](/blog/performance-max-kampaniya/)
