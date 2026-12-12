---
title: GTmetrix nima: sayt tezligi testi, hisobot va 5 tuzatish
description: GTmetrix nima, bepul va pullik tariflar (2026-yil dekabr), LCP, TBT, CLS va waterfall’ni o‘qish, PageSpeed bilan farqi, dasturchiga beriladigan 5 ta tuzatish.
date: 2026-12-13
slug: gtmetrix-biznes-uchun
type: article
tags: GTmetrix, sayt tezligi, LCP, waterfall, Core Web Vitals
key: gtmetrix-biznes-uchun
rubric: biznes
---

GTmetrix — sayt sahifasini haqiqiy brauzerda yuklab, tezligini o‘lchaydigan onlayn test xizmati: u ball (grade), LCP, TBT, CLS ko‘rsatkichlarini va har bir fayl qachon yuklanganini ko‘rsatuvchi waterfall jadvalini beradi. Quyida hisobotni o‘qish, tariflar va dasturchiga beriladigan 5 ta aniq tuzatish.

## GTmetrix nima qiladi

GTmetrix manzilni kiritganingizda tanlangan serverdan sahifani brauzerda ochadi va nima, qancha vaqtda yuklanganini yozib oladi. Natijada sizda bir sahifaning «tibbiy tekshiruvi» bo‘ladi: umumiy baho, asosiy ko‘rsatkichlar, tuzatish ro‘yxati va waterfall.

GTmetrix’ni WP Media SAS (group.one tarkibida) yuritadi. Ro‘yxatdan o‘tish bepul, karta talab qilinmaydi: rasmiy sahifada «Try for FREE – No credit card required» deb yozilgan.

### GTmetrix speed test: nima ko‘rsatiladi

Hisobotda quyidagilar bo‘ladi:

- **Performance va Structure ballari** — umumiy baho; Structure bo‘limida auditlar ta’siri bo‘yicha tartiblangan;
- **Web Vitals** — LCP, TBT, CLS;
- **Waterfall** — har bir so‘rov vaqt o‘qida;
- **Video va grafiklar** — sahifa qanday «chizilishi».

Rasmiy FAQ’da yozilishicha, 100% real maqsad emas: yashil ball odatda sayt yaxshi optimallashtirilganini bildiradi, hammasini tuzatish shart emas. Avval Summary tabidagi auditlardan boshlang.

## LCP, TBT va CLS: oddiy tilda

| Ko‘rsatkich | Nimani o‘lchaydi | Yaxshi chegara |
|---|---|---|
| LCP (Largest Contentful Paint) | eng katta element (odatda bosh rasm yoki sarlavha) qachon ko‘rinadi | 2,5 soniya yoki kamroq |
| TBT (Total Blocking Time) | sahifa JavaScript tufayli qancha vaqt «qotib» turadi | 200 millisekunddan kam |
| CLS (Cumulative Layout Shift) | sahifa yuklanayotganda elementlar qanchalik «sakraydi» | 0,1 yoki kamroq |

Chegaralar Google’ning web.dev rasmiy maqolalarida keltirilgan (LCP: web.dev/articles/lcp, CLS: web.dev/articles/cls, TBT: web.dev/articles/tbt). TBT — laboratoriya ko‘rsatkichi; Google’ning haqiqiy foydalanuvchilar o‘lchovi INP deb ataladi. Bu uchtalik haqida batafsil: [Core Web Vitals](/blog/core-web-vitals/).

Oddiy talqin: LCP katta bo‘lsa — og‘ir rasm yoki sekin server; TBT katta bo‘lsa — ortiqcha skriptlar (chat, piksellar); CLS katta bo‘lsa — rasm va banner o‘lchamlari ko‘rsatilmagan.

## GTmetrix va PageSpeed Insights farqi: lab va maydon

GTmetrix FAQ’sida farq tushuntirilgan: PageSpeed Insights Chrome foydalanuvchilarining haqiqiy ma’lumotini (CrUX) ko‘rsatadi, GTmetrix esa nazorat qilingan muhitdagi sintetik (laboratoriya) test. Shuning uchun ikkala xizmatdagi ball bir xil chiqmaydi, bu xato emas.

| Savol | GTmetrix | PageSpeed Insights |
|---|---|---|
| Ma’lumot turi | laboratoriya testi | laboratoriya + haqiqiy foydalanuvchilar (CrUX) |
| Test joyi | siz tanlagan server | Google serveri |
| Waterfall | batafsil | soddalashtirilgan |
| Qachon foydali | muammoni topish va tuzatishni tekshirish | foydalanuvchilar real ko‘rayotgan natija |

Amaliy qoida: haqiqatni PageSpeed’dagi maydon ma’lumotidan oling, sababni GTmetrix waterfall’dan toping. PageSpeed haqida alohida maqola bor: [PageSpeed Insights nima](/blog/pagespeed-insights-biznes-uchun/).

## GTmetrix tariflari va bepul limitlar (2026-yil dekabr holatiga)

Rasmiy narx sahifasi (gtmetrix.com/pricing.html) to‘rtta pullik PRO tarifni ko‘rsatadi (narxlar USD, yillik to‘lov bilan oyiga):

| Tarif | Narx | Qo‘lda testlar | Kuzatuv | Joylar |
|---|---|---|---|---|
| Lite | $4.99 | 50 / oy | 1 slot | 5 |
| Core | $9.99 | 150 / oy | 3 slot | 10 |
| Advanced | $24.99 | cheksiz* | 10 slot, soatlik | 33 |
| Expert | $49.99 | cheksiz* | 50 slot, soatlik | 33 |

*«Cheksiz» adolatli foydalanish siyosati bilan. Sahifada oylik va yillik to‘lov tugmasi bor; yillikda «2 oy bepul». 14 kunlik pulni qaytarish kafolati yozilgan. To‘lov kartalar va PayPal orqali; O‘zbekistondan to‘lash mumkinligi sahifada ko‘rsatilmagan, shuning uchun sinab ko‘ring.

Bepul (Basic) hisobda, FAQ’ga ko‘ra, faqat 1 ta URL’ni kuniga, haftada yoki oyda bir marta kuzatish mumkin. Bepul hisobda qaysi test joylari ochiqligi «Standard» va «Premium» joylar ro‘yxatida belgilangan: tanlashdan oldin rasmiy joylar sahifasini ko‘ring.

Qo‘shimcha: GTmetrix MCP serveri bor — u AI yordamchilariga testni bevosita ishga tushirish imkonini beradi (rasmiy tavsif). Tariflarda API/MCP kreditlari ko‘rsatilgan.

## Qaysi joydan test qilish kerak

GTmetrix’da 33 joyda 126 test serveri bor, ammo ro‘yxatda Markaziy Osiyo shahri yo‘q. Eng yaqinlari: Dubay, Tel-Aviv, Frankfurt, Varshava, Pune va Chennay. Mijozlaringiz O‘zbekistonda bo‘lsa, bitta joyga ishonmang: Dubay yoki Frankfurt’dan, so‘ng yana bir yoki ikki joydan test qiling va o‘rtachasini oling. Server uzoq bo‘lsa, ko‘rsatkichlar haqiqatdagidan sekinroq chiqishi mumkin; shuning uchun «oldin–keyin» taqqoslashda joyni o‘zgartirmang.

## Level Marketing tajribasi: reklamadan keyin sahifa kutib oladi

Biz Toshkentdagi marketing agentligimiz: 3 yil ishlaymiz, 25 dan ortiq mutaxassis (target, SMM, video, analitika), 50 dan ortiq loyiha, Meta kabinetlarida $600 000 dan ortiq reklama byudjeti.

Reklamada har bir lid pul turadi: reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lid-forma reklamasi) ta’limda $1,59, elektronika va asbob-uskuna do‘konlarida $0,39, biznes va ishlab chiqarishda (B2B) $1,89. Agar reklama saytga olib borsa, sekin sahifa shu pulni to‘g‘ridan-to‘g‘ri yo‘qotadi: foydalanuvchi bosgan, to‘lov ketgan, lekin forma ochilmagan.

| Yo‘nalish | Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Elektronika va asbob-uskuna do‘konlari | $0,39 |

Bundan amaliy qoida: reklamani ishga tushirishdan oldin reklama olib boradigan sahifani GTmetrix’da (bir marta mobil, bir marta kompyuter profili bilan) tekshiring; LCP 4 soniyadan oshsa, byudjetni oshirishdan avval sahifani tuzating. Agar sayt tayyor bo‘lmasa, Meta’dagi ichki lid-forma ham ishlaydi: u sayt tezligiga bog‘liq emas. Sayt tezligining reklamaga ta’siri bo‘yicha batafsil: [sayt tezligi](/blog/sayt-tezligi/).

Reklamangiz qaysi sahifaga olib borayotganini va u qanday ishlayotganini bepul auditda ko‘rib chiqamiz, [ariza qoldiring](/ariza/).

## Birinchi test: 15 daqiqalik reja

1. gtmetrix.com’da hisob oching va reklama olib boradigan sahifa manzilini kiriting (bosh sahifa emas).
2. Analysis Options’da joyni (masalan, Dubay) va mobil profilni tanlang; shu sozlamani qayta testlar uchun yozib qo‘ying.
3. Natijani saqlang: ball, LCP, TBT, CLS va sahifa hajmini jadvalga yozing.
4. Waterfall’dagi eng og‘ir 5 faylni belgilang.
5. Dasturchiga topshiriq bering, tuzatishdan keyin o‘sha sozlama bilan qayta tekshiring.

Bu tartib «oldin–keyin» taqqoslashni halol qiladi: sozlama o‘zgarsa, ko‘rsatkichlarni solishtirib bo‘lmaydi.

## Waterfall’ni o‘qish: 6 qadam

Waterfall — har bir fayl (HTML, CSS, rasm, skript) uchun gorizontal chiziq. Chiziq qancha uzun bo‘lsa, fayl shuncha vaqt oldi. O‘qish tartibi:

1. **Birinchi qatorga qarang** — asosiy HTML. Uning kutish vaqti (TTFB) uzun bo‘lsa, muammo server yoki hostingda.
2. **Hajm bo‘yicha saralang** — eng og‘ir 5 fayl odatda rasmlar va skriptlar.
3. **Sahifani to‘sayotganlarni toping** — birinchi chizishdan oldin yuklanadigan CSS va JS.
4. **LCP elementini toping** — bosh rasm qachon so‘raladi va qachon tugaydi.
5. **Uchinchi tomon domenlarini sanang** — chat vidjeti, piksellar, shriftlar, xaritalar.
6. **Bo‘sh joylarga e’tibor bering** — chiziqlar orasidagi uzilishlar nimanidir kutayotganini bildiradi.

## Dasturchiga beriladigan 5 ta tuzatish

| № | Tuzatish | Nimani yaxshilaydi | Tekshirish |
|---|---|---|---|
| 1 | Bosh rasmni kichraytirish va WebP/AVIF formatiga o‘tkazish | LCP | rasm hajmi 200 KB atrofida |
| 2 | Uchinchi tomon skriptlarini kechiktirish yoki olib tashlash | TBT | so‘rovlar soni kamayadi |
| 3 | Keshlash va siqish (Brotli yoki gzip) yoqish | umumiy yuklanish | qayta tashrifda tez ochiladi |
| 4 | Server javobini tezlashtirish (kesh, yaxshiroq hosting) | TTFB, LCP | waterfall’da birinchi qator qisqa |
| 5 | Rasm va bannerlarga o‘lcham berish, shriftlarni oldindan yuklash | CLS | sahifa «sakramaydi» |

Dasturchiga yuboriladigan topshiriq namunasi:

> Sahifa: [manzil]. GTmetrix, Dubay serveri, mobil profil. Hozir: LCP 5,8 s, TBT 900 ms, CLS 0,32, sahifa hajmi 6,2 MB, 112 so‘rov. Maqsad: LCP ≤ 2,5 s, CLS ≤ 0,1. Qilinadigan ishlar: 1) bosh rasmni 2,8 MB’dan 200 KB’ga, WebP; 2) chat va ikkita piksel skriptini sahifa yuklangandan keyin yuklash; 3) kesh va siqish; 4) rasmlarga width/height; 5) server javobi (TTFB) hisoboti. Tuzatishdan keyin o‘sha joydan, o‘sha profil bilan qayta test.

Agar matnni ChatGPT, Claude yoki Gemini’da tuzatmoqchi bo‘lsangiz, waterfall’dan eng og‘ir 10 qator nomi va hajmini ko‘chirib, «dasturchi uchun qisqa topshiriq yoz, ustuvorlik bo‘yicha tartibla» deb so‘rang. Bu yerda AI faqat matn tayyorlaydi; test va tuzatish GTmetrix va dasturchi ishi.

## Oldin va keyin: shartli misol

Quyidagi raqamlar shartli misol, haqiqiy tadqiqot emas.

| Ko‘rsatkich | Oldin | Keyin |
|---|---|---|
| LCP | 5,8 s | 2,4 s |
| TBT | 900 ms | 180 ms |
| CLS | 0,32 | 0,04 |
| Sahifa hajmi | 6,2 MB | 1,8 MB |
| So‘rovlar | 112 | 48 |

Endi pul hisobi (shartli): reklama bir bosish uchun $0,50 turadi, 1 000 bosish = $500. Sahifa konversiyasi 2% bo‘lsa, 20 ta ariza, bir ariza $25. Tezlashgandan keyin konversiya 3% ga ko‘tarilsa, 30 ta ariza va bir ariza taxminan $16,7. Konversiya sayt tezligidan tashqari ham ko‘p narsaga bog‘liq, shuning uchun bu hisob faqat tartibni ko‘rsatadi; o‘z raqamlaringizni Google Analytics’da tekshiring: [Google Analytics 4](/blog/google-analytics-4/).

## GTmetrix alternativalari

GTmetrix o‘rniga yoki yonida PageSpeed Insights, Chrome DevTools ichidagi Lighthouse va WebPageTest ishlatiladi. Ularni «yaxshi–yomon» deb baholash o‘rniga, vazifa bo‘yicha tanlang: haqiqiy foydalanuvchi ma’lumoti uchun PageSpeed, chuqur waterfall va joy tanlash uchun GTmetrix yoki WebPageTest. Sayt yasash yoki yangilash rejangiz bo‘lsa, [sayt dizayni chek-listi](/blog/sayt-dizayni-chek-list/)ga tezlik bandlarini qo‘shing.

## Savol-javob

### GTmetrix bepulmi?

Ro‘yxatdan o‘tish va oddiy test bepul, karta talab qilinmaydi. Kuzatuv, ko‘proq joylar va katta test hajmi uchun PRO tariflar bor (Lite $4.99 dan, yillik to‘lovda).

### GTmetrix balli nima uchun PageSpeed’dan farq qiladi?

PageSpeed haqiqiy foydalanuvchilar ma’lumotini (CrUX) ko‘rsatadi, GTmetrix esa laboratoriya testi. Test joyi, qurilma va tarmoq tezligi ham natijaga ta’sir qiladi.

### Ball 100 bo‘lishi shartmi?

Yo‘q. GTmetrix FAQ’iga ko‘ra 100% real maqsad emas; avval LCP, TBT va CLS’ni yaxshilang.

### GTmetrix mobil testni o‘tkazadimi?

Ha, PRO tariflarda mobil test ko‘rsatilgan va tahlil parametrlarida qurilma tanlanadi. Bepul hisobdagi imkoniyatlarni hisob ichida tekshiring.

## Xulosa

GTmetrix sahifa nima uchun sekin ekanini ko‘rsatadi: LCP, TBT, CLS ko‘rsatkichlari va waterfall dasturchiga aniq topshiriq berishga yetadi. Bepul hisob boshlash uchun yetarli; PageSpeed bilan birga ishlating, test joyini o‘zgartirmang. Reklamangiz olib boradigan sahifa tezligini tekshirishni xohlasangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [PageSpeed Insights nima: hisobotni o‘qish va 5 tuzatish](/blog/pagespeed-insights-biznes-uchun/)
- [Core Web Vitals: LCP, INP va CLS oddiy tilda](/blog/core-web-vitals/)
- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
