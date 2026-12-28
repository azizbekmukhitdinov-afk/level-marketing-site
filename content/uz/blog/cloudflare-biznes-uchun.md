---
title: Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash
description: Cloudflare nima ish qiladi: bepul tarif, DNS, SSL, CDN va himoya. Domenni Cloudflare’ga ko‘chirish qadamlari va saytni o‘chirib qo‘yadigan 5 xato.
date: 2026-12-13
slug: cloudflare-biznes-uchun
type: article
tags: Cloudflare, DNS, SSL, sayt tezligi, domen
key: cloudflare-biznes-uchun
rubric: biznes
---

Cloudflare — bu sizning domeningiz bilan saytingiz serveri orasida turadigan xizmat: u DNS’ni boshqaradi, trafikni tezlashtiradi (CDN), bepul SSL sertifikat beradi va hujumlardan himoya qiladi. Kichik biznes sayti uchun asosiy qismi bepul tarifda mavjud. Quyida nimani sozlash kerakligi, narxi va xato qilsangiz sayt yoki pochta qanday to‘xtab qolishi tushuntirilgan.

## Cloudflare nima ish qiladi

Oddiy tilda: mijoz brauzerga manzil yozadi, brauzer DNS orqali serveringiz manzilini so‘raydi. Cloudflare’da DNS’ni ularga topshirsangiz, so‘rovlar avval ularning tarmog‘idan o‘tadi. Shu yerda sahifalarning nusxasi saqlanadi (kesh), g‘alati so‘rovlar filtrlanadi, sertifikat ulanadi.

Biznes egasi uchun amaliy foyda to‘rtta:

- **DNS boshqaruvi** — barcha yozuvlar (sayt, pochta, tasdiqlash) bitta panelda.
- **CDN** — rasm va skriptlar mijozga yaqinroq nuqtadan yuboriladi; [sayt tezligi](/blog/sayt-tezligi/) reklama lidlariga bevosita ta’sir qiladi.
- **SSL** — brauzerda «xavfsiz emas» ogohlantirishi chiqmasligi uchun.
- **Himoya** — ommaviy so‘rovlar (DDoS) va xavfli trafikka qarshi filtr.

Hosting va domen farqini bilmasangiz, avval [domen va hosting nima](/blog/domen-va-hosting-nima/) maqolasini ko‘ring: Cloudflare ularning o‘rnini bosmaydi, ular orasiga qo‘shiladi.

## Cloudflare tarifi: bepul va pullik (2026-yil dekabr holatiga)

Cloudflare’ning [rasmiy tariflar sahifasi](https://www.cloudflare.com/plans/) bo‘yicha sayt (domen) tariflari quyidagicha:

| Tarif | Oyiga (oylik to‘lov) | Oyiga (yillik to‘lov) |
|---|---|---|
| Free | $0 | $0 |
| Pro | $25 | $20 |
| Business | $250 | $200 |
| Enterprise (Contract) | kelishuv bo‘yicha | kelishuv bo‘yicha |

Rasmiy sahifada barcha to‘rt tarifda cheklanmagan DDoS himoyasi, Universal SSL sertifikat, WAF (veb-ilova xavfsizlik devori) va CDN bor deb ko‘rsatilgan. Pullik tariflar qo‘shimcha sozlamalar va qo‘llab-quvvatlash beradi; kichik vizitka sayt yoki landing uchun odatda bepul tarif yetarli bo‘ladi. Joriy narxni to‘lashdan oldin sahifaning o‘zida tekshiring: tariflar o‘zgaradi. Uzbekiston kartasi bilan to‘lov ishlashi kafolatlanmaydi — buni bilish uchun to‘lov bosqichini o‘zingiz sinab ko‘rishingiz kerak.

Alohida narsa — dasturchilar uchun xizmatlar. Rasmiy sahifaga ko‘ra Workers (kod ishlatish) kuniga 100 ming so‘rovgacha, R2 (fayl ombori) 10 GB gacha bepul qismga ega, undan oshganda foydalanish bo‘yicha to‘lov bor. Bu «cloudflare workers» va «cloudflare r2» deb qidiriladigan mahsulotlar; oddiy sayt egasiga ular kerak emas, dasturchingiz so‘rasa bilib qo‘ying.

## Cloudflare Pages nima

Cloudflare Pages — statik saytni (landing, vizitka, blog) bevosita Cloudflare tarmog‘ida joylashtirish xizmati. Kod GitHub’da turadi, har o‘zgarishda sayt yangilanadi. Oddiy WordPress yoki bazali sayt uchun u mos kelmaydi. Agar saytingiz Tilda, Wix yoki WordPress’da bo‘lsa, Pages haqida o‘ylash shart emas.

## Domenni Cloudflare’ga ko‘chirish: qadam-baqadam

Ko‘pchilik «Cloudflare domenlari» deganda ikki xil narsani aralashtiradi: domenni Cloudflare’dan sotib olish va mavjud domenning DNS’ini Cloudflare’ga ulash. Ikkinchisi oddiyroq va ko‘p uchraydi — domen ro‘yxatdan o‘tgan joyda qoladi, faqat nameserver o‘zgaradi. Rasmiy [sozlash yo‘riqnomasi](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/) bo‘yicha qadamlar:

1. Cloudflare’da hisob oching va domenni (masalan, kompaniya.uz) qo‘shing, tarifni tanlang.
2. Cloudflare avtomatik skanerlagan DNS yozuvlarini **qo‘lda tekshiring**. Rasmiy sahifada skaner ba’zi yozuvlarni o‘tkazib yuborishi mumkinligi aytilgan: asosiy domen, www, pochta yozuvlari (MX, SPF, DKIM, DMARC) bor-yo‘qligini eski DNS panelingiz bilan solishtiring.
3. Proksi holatini belgilang (pastda).
4. Agar domeningizda DNSSEC yoqilgan bo‘lsa, nameserver almashtirishdan oldin registratorda o‘chiring — rasmiy yo‘riqnomada aks holda domen ochilmay qolishi mumkinligi yozilgan.
5. Registrator panelida eski nameserver’larni o‘chirib, Cloudflare bergan ikkita nameserver’ni aynan yozilganidek kiriting.
6. Faollashishini kuting: rasmiy sahifada 24 soatgacha deyilgan. Faollashganda Cloudflare xat yuboradi.
7. Kerak bo‘lsa, DNSSEC’ni Cloudflare orqali qayta yoqing.

Ko‘chirishdan oldin eski DNS yozuvlarining ekran nusxasini oling. Bu eng arzon sug‘urta.

## Proksi holati: to‘q sariq va kulrang bulut

Har bir yozuvda ikki holat bor. Rasmiy [hujjatga](https://developers.cloudflare.com/dns/proxy-status/) ko‘ra proksi (to‘q sariq bulut) faqat A, AAAA va CNAME yozuvlarida mumkin; MX va TXT kabi yozuvlar doim «faqat DNS» rejimida. Proksili yozuvda HTTP/HTTPS trafik Cloudflare orqali o‘tadi, kulrang bulutda esa to‘g‘ridan-to‘g‘ri serveringizga boradi.

## Saytni yoki pochtani o‘chirib qo‘yadigan 5 xato

| Xato | Nima bo‘ladi | Qanday oldini olish |
|---|---|---|
| Pochta uchun A/CNAME yozuvini (masalan, mail.kompaniya.uz) proksiga qo‘yish | Pochta serveriga ulanish uzilishi mumkin | Pochta bilan bog‘liq yozuvlarni kulrang qoldiring |
| Eski DNS yozuvlarini ko‘chirmaslik | Sayt yoki pochta topilmay qoladi (NXDOMAIN) | Ko‘chirishdan oldin ro‘yxatni solishtiring |
| DNSSEC yoqilgan holda nameserver almashtirish | Domen ochilmay qoladi | Avval o‘chiring, keyin qayta yoqing |
| Uchinchi tomon tasdiqlash CNAME’ini proksiga qo‘yish | Servis domenni tasdiqlamaydi | Tasdiqlash yozuvlari — faqat DNS |
| Bitta odamning shaxsiy hisobida saqlash | Xodim ketsa, DNS’ga kirish yo‘qoladi | Kompaniya pochtasi + 2 bosqichli himoya |

Oxirgi qatorni jiddiy oling: DNS — saytingiz va pochtangizning kalitlari. Kirishni qanday himoyalash kerakligi [biznes akkaunt xavfsizligi](/blog/biznes-akkaunt-xavfsizligi/) maqolasida yozilgan.

## Cloudflare tezlik testi va saytga ta’siri

«Cloudflare speed test» deb qidirilganda odatda ikki xil narsa nazarda tutiladi: Cloudflare’ning internet tezligi testi (sizning ulanishingiz tezligi) va saytingiz tezligi. Ikkinchisini [PageSpeed Insights](/blog/pagespeed-insights-biznes-uchun/) bilan o‘lchang: Cloudflare’ni yoqishdan oldin va keyin bir xil sahifani sinab, LCP o‘zgarganini ko‘rasiz. Natija sizning hosting joyingizga bog‘liq; CDN har doim mo‘jiza bermaydi, ayniqsa sayt og‘ir rasmlar bilan to‘la bo‘lsa.

## Cloudflare WARP: bu boshqa mahsulot

WARP — Cloudflare’ning alohida iste’molchi ilovasi (shaxsiy qurilmadagi ulanish uchun). U sayt egasining DNS sozlamasi bilan bog‘liq emas va sayt tezligini yaxshilamaydi. Undan foydalanish yoki foydalanmaslik masalasida mamlakatingiz qoidalari va ilovaning rasmiy shartlarini o‘zingiz tekshiring; bu maqola ulanish cheklovlarini aylanib o‘tish bo‘yicha maslahat bermaydi.

## Shartli misol: 12 yozuvli domenni ko‘chirish

Shartli misol: kompaniya.uz domenida 12 ta DNS yozuvi bor — asosiy sayt (A), www (CNAME), 2 ta pochta MX, SPF va DKIM (TXT), Google qidiruv tasdiqlashi (TXT), CRM uchun crm.kompaniya.uz (CNAME) va yana bir nechta xizmat yozuvi. Cloudflare skaneri 9 tasini topdi. Siz eski panel bilan solishtirib, 3 ta yetishmayotganini (DKIM va ikkita xizmat yozuvi) qo‘lda qo‘shasiz. Bu solishtirish 10 daqiqa oladi; qilinmasa, nameserver almashgach pochta xatlari DKIM tekshiruvidan o‘tmay, spamga tushishi yoki qaytishi mumkin.

Proksi holatlari: asosiy sayt va www — to‘q sariq; MX, SPF, DKIM, tasdiqlash — faqat DNS; crm.kompaniya.uz — CRM provayderi aytganiga qarab (ko‘p hollarda kulrang). Natijani tekshirish: saytni telefondan, boshqa tarmoqdan oching; o‘zingizga va Gmail’dagi manzilga xat yuborib, javob oling.

## Boshlashdan oldingi chek-list

- Registrator va hosting panellariga kirish bor, parol kompaniya menejerida saqlanadi.
- DNS yozuvlarining ekran nusxasi olingan.
- Pochta qayerda (Gmail, Yandex, hosting pochtasi) ma’lum.
- Ko‘chirishni ish vaqtidan tashqarida, reklama kampaniyasi bo‘lmagan kunda qiling — 24 soatgacha kutish mumkin.
- Cloudflare hisobida 2 bosqichli himoya yoqilgan, zaxira kodlari saqlangan.
- Natijani PageSpeed Insights bilan oldin/keyin o‘lchash rejalashtirilgan.

## Level Marketing tajribasi: sayt tezligi va reklama

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi; 200 dan ortiq loyiha va 700 000 dollardan ortiq reklama byudjetini boshqargan (Meta reklama kabinetlari). Bu raqamlardan sayt egasi uchun bitta qoida chiqadi: reklama pulini sarflaganingizdan keyin odam sahifaga tushadi va u yerda kutsa, pul behuda ketadi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi sohaga qarab keskin farq qiladi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asbob do‘konlari | $0.39 |
| Klinikalar va tibbiyot | $0.49 |
| Ta’lim | $1.59 |
| Mebel va interyer | $4.39 |

Bu Meta lid-forma reklamasi raqamlari, sotuv emas. Mebel yoki interyer kabi qimmat lidli sohada har bir yo‘qolgan tashrif qimmatroq turadi, shuning uchun sahifa tezligi va ishonchliligi (SSL, to‘g‘ri ishlaydigan forma) bu yerda ko‘proq o‘ynaydi. Amaliy tavsiyamiz: reklama havolasini sinab ko‘ring — telefondan, mobil internetda, so‘rovnoma shaklini to‘ldirib ko‘ring.

Ikkinchi qoida — kirishlar egasi kompaniya bo‘lsin. Agentlik sifatida biz mijozlar bilan ishlaganda hisobotni ofisda shaxsan taqdim etamiz va lidga 30 daqiqa ichida javob berishni talab qilamiz; bu javob tezligi saytingiz va pochtangiz ishlab turgandagina mazmunli. Domen ishdan chiqsa, lid formasi ham, pochta ham bir vaqtda to‘xtaydi.

Saytingiz, reklamangiz yoki sahifangiz tezligini birga ko‘rishni xohlasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Cloudflare kimga kerak, kimga yo‘q

| Vaziyat | Cloudflare kerakmi |
|---|---|
| Landing yoki vizitka sayt, reklama olib keladi | Ha, bepul tarif, DNS + SSL + CDN |
| Pochta o‘z domeningizda | Ha, lekin pochta yozuvlari kulrang |
| Hosting allaqachon CDN va SSL bergan, DNS’ni ham u boshqaradi | Shart emas |
| Sayt Tilda/Wix’da, domenni konstruktor boshqaradi | Avval konstruktor shartlarini o‘qing |
| Saytga ommaviy sun’iy so‘rovlar kelmoqda | Ha, himoya qatlami foydali |

## Sun’iy intellekt haqida

Cloudflare’ning o‘z platformasida AI mahsulotlari bor (masalan, Workers AI — rasmiy sahifada neyronlar bo‘yicha narx ko‘rsatilgan), lekin bu dasturchilar uchun. Oddiy sayt egasi uchun foydali ishlatish: ChatGPT yoki Claude’ga eski va yangi DNS yozuvlari ro‘yxatini tashlab, tafovutni so‘rash.

Namuna so‘rov: «Quyida eski DNS yozuvlarim va Cloudflare skaneri topganlari. Qaysi yozuvlar yetishmayapti? Pochta (MX, SPF, DKIM, DMARC) alohida belgilab ber». Parollar va API kalitlarini bunday so‘rovlarga yozmang.

## Savol-javob

### Cloudflare bepulmi?

Rasmiy sahifaga ko‘ra Free tarif $0 va unda DDoS himoyasi, SSL va CDN bor. Pro $25 (yillik to‘lovda $20) dan boshlanadi. 2026-yil dekabr holatiga; to‘lashdan oldin sahifani tekshiring.

### Cloudflare’ni yoqsam sayt tezlashadimi?

Ko‘pincha statik fayllar tezroq yetkaziladi, lekin natija hosting va sahifa og‘irligiga bog‘liq. Oldin va keyin PageSpeed Insights bilan o‘lchang.

### Pochtam ishlamay qolishi mumkinmi?

Ha, agar DNS yozuvlari ko‘chirilmasa yoki pochta bilan bog‘liq A/CNAME yozuvi proksiga qo‘yilsa. MX yozuvlari doim «faqat DNS» rejimida.

### Domenni Cloudflare’ga ko‘chirish qancha davom etadi?

Rasmiy yo‘riqnomada nameserver o‘zgarishi 24 soatgacha davom etishi mumkinligi yozilgan.

## Xulosa

Cloudflare kichik biznes uchun foydali qatlam: bepul tarifda DNS, SSL va CDN beradi, lekin sozlashdagi bitta xato pochtani yoki saytni o‘chirib qo‘yishi mumkin. Ko‘chirishdan oldin yozuvlarni saqlang, pochta yozuvlarini proksiga qo‘ymang, kirishni kompaniya hisobiga bog‘lang. Saytingiz qanday ishlayotganini Level Marketing’ning bepul auditida ko‘rib chiqamiz.

## Shu mavzuda yana

- [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/)
- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
- [PageSpeed Insights nima: hisobotni o‘qish va 5 tuzatish](/blog/pagespeed-insights-biznes-uchun/)
