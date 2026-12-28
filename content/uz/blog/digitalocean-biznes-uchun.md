---
title: DigitalOcean nima: droplet narxi va egasi uchun nazorat
description: DigitalOcean nima, droplet (VPS) qancha turadi, zaxira nusxa va hisob ogohlantirishi qanday sozlanadi, dasturchi «droplet» so‘rasa egasi nimani tekshiradi.
date: 2026-12-13
slug: digitalocean-biznes-uchun
type: article
tags: DigitalOcean, droplet, VPS, bulut, hosting
key: digitalocean-biznes-uchun
rubric: biznes
---

DigitalOcean — dasturchilar uchun bulutli platforma: u oddiy virtual serverni (VPS), ya’ni «droplet»ni soatbay yoki oylik narxda ijaraga beradi, shuningdek tayyor ilova joyi, boshqariladigan ma’lumotlar bazasi va fayl ombori (Spaces) ham bor. Tadbirkor uchun asosiy savol — texnik emas, tashkiliy: akkaunt kimning nomida, zaxira nusxa bormi, hisob nazoratda ushlanganmi.

## DigitalOcean nima va kim uchun

Platforma AQShda joylashgan DigitalOcean kompaniyasiniki. U Amazon yoki Google bulutiga qaraganda soddaroq: xizmatlar kam, narxlar ro‘yxati qisqa. Shu sabab uni ko‘pincha bot, kichik veb-ilova, CRM yoki sayt ortidagi serverni ishga tushirishda dasturchilar tanlaydi.

Oddiy hosting bilan farqi: hostingda sayt uchun tayyor paket olasiz, dropletda esa bo‘sh server beriladi — dasturni o‘rnatish, yangilash va xavfsizlik sizning (aniqrog‘i dasturchingizning) mas’uliyati. Farqni chuqurroq ko‘rish uchun [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/) maqolasini o‘qing.

## DigitalOcean asosiy xizmatlari

| Xizmat | Nima | Qachon kerak |
|---|---|---|
| Droplet | virtual server (VPS) | bot, ilova, yopiq CRM, o‘z sayti |
| App Platform | kodni yuklasangiz o‘zi ishga tushiradi | dasturchi serverni qo‘lda sozlamoqchi bo‘lmasa |
| Managed Databases | boshqariladigan ma’lumotlar bazasi | mijozlar va buyurtmalar bazasi |
| Spaces | fayl ombori | rasm, video, zaxira |
| AI Platform | AI agent va modellarga serversiz kirish | o‘z mahsulotingizga AI qo‘shish |

## DigitalOcean VPS narxi qancha (2026-yil dekabr holatiga)

Rasmiy [Droplet narxlar sahifasi](https://www.digitalocean.com/pricing/droplets)da eng kichik Basic planlar shunday ko‘rsatilgan:

| Xotira | vCPU | Disk | Trafik | Oyiga |
|---|---|---|---|---|
| 512 MiB | 1 | 10 GiB | 500 GiB | $4 |
| 1 GiB | 1 | 25 GiB | 1 000 GiB | $6 |
| 2 GiB | 1 | 50 GiB | 2 000 GiB | $12 |
| 2 GiB | 2 | 60 GiB | 3 000 GiB | $18 |
| 4 GiB | 2 | 80 GiB | 4 000 GiB | $24 |

Sahifada hisob soniyalar bo‘yicha yuritilishi (kamida 60 soniya) va oylik tarif «shift»i borligi yozilgan: oy davomida plan narxidan ortiq to‘lamaysiz. Tashqariga chiqadigan trafik plan ichiga kiradi, kiruvchi trafik bepul. Narxlar o‘zgaradi, shuning uchun qaror oldidan sahifani qayta tekshiring.

## DigitalOcean AI: nima tasdiqlangan

Rasmiy mahsulot sahifasi AI yo‘nalishini «DigitalOcean AI Platform» deb ataydi. Unda AI agent yaratish va kuzatish, OpenAI va Anthropic kabi provayderlarning modellariga serversiz kirish, bilimlar bazasi (RAG) va AI uchun GPU Droplet bor. Hisob foydalanishga qarab yuritiladi, aniq narxlar alohida sahifada. Eski «GradientAI» nomi rasmiy sahifada uchramadi, shuning uchun nomni faqat joriy rasmiy atama bilan ishlating. DigitalOcean o‘zi tayyor «Uzbek tilidagi chatbot» bermaydi: bu platforma — dasturchi uchun qurilish materiali.

## O‘zbekistondan ro‘yxatdan o‘tish va to‘lov

Rasmiy hisob-kitob hujjatida karta, PayPal, Google Pay, Apple Pay, kripto hamyon va bank hisobi to‘lov usullari sifatida sanalgan. O‘zbekistondan ro‘yxatdan o‘tish yoki mahalliy karta bilan to‘lash ishlashiga kafolat berib bo‘lmaydi: DigitalOcean rasmiy sahifasida O‘zbekiston bo‘yicha alohida ma’lumot yo‘q. To‘lov o‘tishi va akkaunt tasdiqlanishi uchun xizmatning o‘z yordam markazi va qoidalariga qarang, aylanib o‘tish yo‘llarini qidirmang.

## Dasturchi «droplet kerak» desa: egasining 7 savoli

Bu bo‘lim maqolaning asosiy qiymati: dasturchi odatda texnik tomonini biladi, biroq biznes xavfini egasi nazorat qilishi kerak.

1. **Akkaunt kimning nomida?** Akkaunt kompaniya elektron pochtasida ochilishi, egasi esa siz bo‘lishingiz kerak. Dasturchi o‘z pochtasida ochsa va ketsa, bot yoki sayt serveriga kira olmay qolasiz.
2. **Ikkinchi administrator bormi?** Kamida ikkita ishonchli odam kira olishi kerak; jamoa (team) akkaunti shu uchun.
3. **Zaxira nusxa yoqilganmi?** Rasmiy narxlar sahifasida zaxira: haftalik — droplet narxining 20 %, kunlik — 30 %. Snapshot narxi oyiga $0,06/GB. Bu dropletdan bir necha dollar arzon sug‘urta.
4. **Hisob ogohlantirishi (spend alert) qo‘yilganmi?** Rasmiy yordamga ko‘ra oylik byudjet belgilanadi va xarajat foiz chegarasiga yetganda xat keladi. Byudjetni haqiqiy rejadan 1,5 baravar yuqori qo‘ying.
5. **Server qayerda va qanday ochiladi?** Parol o‘rniga SSH kalit, ikki bosqichli tasdiqlash. Bu haqda [Biznes akkaunt xavfsizligi](/blog/biznes-akkaunt-xavfsizligi/) maqolasida umumiy qoidalar bor.
6. **Domen kimning nomida?** Domen alohida ro‘yxatdan o‘tadi; uni ham o‘zingiz egallang ([Domen tanlash: .uz yoki .com, nom va egalik qoidalari](/blog/domen-tanlash/)).
7. **Hujjat bormi?** Server IP, nima o‘rnatilgan, yangilash tartibi, zaxirani tiklash — bir sahifada, sizning papkangizda.

## Misol: Telegram bot uchun server (shartli misol)

Aytaylik, do‘kon buyurtma yig‘uvchi Telegram bot qurdi. Dasturchi 1 GiB / 1 vCPU dropletni oyiga $6 ga so‘raydi. Zaxira kunlik bo‘lsa +30 %: $6 × 0,30 = $1,80. Jami taxminan $7,80 oyiga, ya’ni yiliga ≈ $94. Bot to‘xtasa kuniga bir nechta buyurtma yo‘qolishi mumkin, shuning uchun $1,80 zaxira va ogohlantirish arzon sug‘urta. Ko‘rsatilgan sonlar — shartli misol; real narxni rasmiy sahifadan tekshiring.

## Level Marketing tajribasi: texnik buyurtmani egasi qanday nazorat qiladi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis (target, SMM, video, tahlil) bor, 30 dan ortiq brend va 200 dan ortiq loyiha bilan ishlaganmiz, reklama byudjetlarida $700 000 dan ortiq mablag‘ni boshqarganmiz. Har qanday pudratchi bilan ishlaganda bitta qoidani ushlang: mutaxassis sizning nomingizdan ishlasa ham, hisob egasi — siz.

Server uchun ham shunday yuring. Akkauntni kompaniya pochtasida oching, dasturchini jamoa a’zosi sifatida qo‘shing va unga faqat kerakli huquqni bering. Dasturchi almashsa, parollarni emas, faqat ruxsatni olib tashlaysiz.

Ikkinchi maslahat: server xarajatini oylik hisobotga qo‘shing. Biz mijozga oylik hisobotni ofisida shaxsan taqdim etamiz, chunki raqam ko‘z oldida turganda qaror tez qabul qilinadi. Server uchun ham bitta qator yetadi: tarif, zaxira, yillik jami.

Uchinchi maslahat lidlar haqida. Bot, sayt yoki ariza formasi ortidagi server to‘xtasa, birinchi bo‘lib lidlar yo‘qoladi. Shuning uchun lidga javob berish qoidasi (bizda — 30 daqiqa ichida) serverning ishlashiga bog‘liq: ariza tushishini haftasiga bir marta o‘zingiz sinab ko‘ring. O‘z CRM’imizda AI yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi — shunday nazorat qatlami sizda ham bo‘lsin.

| Nazorat | Qancha vaqt oladi | Nimadan saqlaydi |
|---|---|---|
| Akkaunt kompaniya nomida | 10 daqiqa | dasturchi ketganda yo‘qotish |
| Byudjet ogohlantirishi | 5 daqiqa | kutilmagan hisob |
| Ariza formasini sinash | 3 daqiqa har hafta | sezilmay yo‘qolgan lidlar |

Bot, sayt yoki ariza yo‘lini rejalayotgan bo‘lsangiz, [bepul auditga ariza qoldiring](/ariza/): lid yo‘lini birga ko‘rib chiqamiz.

## DigitalOcean yoki oddiy hosting: qaysi biri kerak

| Holat | Tavsiya |
|---|---|
| Vizitka yoki kichik sayt, dasturchi yo‘q | oddiy hosting, masalan [Ahost.uz](/blog/ahost-uz-biznes-uchun/) tarif tanlash chek-listi |
| Telegram bot, CRM, maxsus ilova | VPS yoki App Platform |
| Katta global xizmat, ko‘p tarmoq | AWS yoki Google Cloud |
| Faqat DNS va himoya kerak | [Cloudflare](/blog/cloudflare-biznes-uchun/) |

Agar dasturchi sayt uchun «droplet» desa-yu, sayt oddiy bo‘lsa, so‘rang: nega hosting yetmaydi? Yaxshi javob — aniq texnik sabab (maxsus dastur, fon jarayonlari). Katta bulutlarni [AWS](/blog/aws-biznes-uchun/) va [Google Cloud](/blog/google-cloud-biznes-uchun/) maqolalarida ko‘rib chiqdik.

## AI bu yerda qayerda yordam beradi (DigitalOcean’dan tashqarida)

DigitalOcean serverning o‘zi AI emas. Egasi uchun AI yordamchi (ChatGPT, Claude yoki Gemini) boshqa joyda foydali: dasturchining so‘zlarini tushunarli tilga o‘giradi. Quyidagi promptni nusxalang:

> Men tadbirkorman, texnik bilimim yo‘q. Dasturchi menga shuni yozdi: «[uning xabarini qo‘ying]». Oddiy o‘zbek tilida tushuntir: 1) bu nima, 2) qancha pul ketadi, 3) xavfi nima, 4) unga qanday 5 ta aniqlashtiruvchi savol bersam bo‘ladi. Hech narsani o‘ylab topma, bilmasang «bilmayman» de.

Hisob-faktura uchun ham ishlaydi: oylik hisobni (shaxsiy ma’lumotsiz) yopishtirib, «qaysi qator eng qimmat va nega» deb so‘rang. Parol, kalit va mijoz ro‘yxatini AI’ga yubormang.

## Birinchi sozlash tartibi: egasi uchun 10 qadam

1. Kompaniya pochtasini tayyorlang va ikki bosqichli tasdiqlashni yoqing.
2. Akkauntni siz ro‘yxatdan o‘tkazing, dasturchini jamoaga taklif qiling.
3. To‘lov kartasini kompaniya nomiga bog‘lang (kartani kimgadir bermang).
4. Spend alert qo‘ying: oylik byudjetning 50 %, 80 % va 100 % chegarasida xat kelsin.
5. Dasturchi droplet yaratsin; xotira va vCPU ni uning talabi bilan kelishing, kichikdan boshlang — keyin kattalashtirish mumkin.
6. Zaxira nusxani yoqing va narxini oldindan hisoblang.
7. Server IP, domen va foydalanuvchilar ro‘yxatini sizning papkangizga yozdiring.
8. Zaxirani tiklashni bir marta sinab ko‘ring.
9. Har oyning boshida hisobni oching va yuqoridagi jadval bilan solishtiring.
10. Loyiha tugasa, keraksiz dropletlarni o‘chirishni unutmang: ular to‘xtatilgan bo‘lsa ham haq olinishi mumkin, aniq qoidani yordam markazidan tekshiring.

## Maxfiylik va xavfsizlik

- Serverda mijozlar telefon raqami bo‘lsa, kirish huquqini cheklang.
- AI Platform orqali modellarga mijoz ma’lumotini yuborishdan oldin qaysi ma’lumot ketishini dasturchidan yozma so‘rang.
- Server parolini messenjerda yubormang, parol menejeridan foydalaning.
- Zaxirani tiklashni kamida bir marta sinab ko‘ring.

## Savol-javob

### DigitalOcean nima?

Dasturchilar uchun bulutli server platformasi: droplet (VPS), ilova joyi, ma’lumotlar bazasi, fayl ombori va AI xizmatlari. Oddiy tadbirkorga odatda dasturchi orqali kerak bo‘ladi.

### DigitalOcean VPS qancha turadi?

Rasmiy sahifada eng kichik Basic droplet oyiga $4 dan boshlanadi (2026-yil dekabr holatiga), zaxira nusxa esa qo‘shimcha 20–30 %. Aniq narxni sahifadan tekshiring.

### DigitalOcean LLC nima?

Bu kompaniyaning yuridik nomi bilan bog‘liq qidiruv; ro‘yxatdan o‘tishda siz xizmatning rasmiy shartlari va hisob egasi ma’lumotlarini o‘qishingiz kerak. Soliq masalasi bo‘yicha buxgalter yoki soliq.uz bilan maslahatlashing.

### O‘zbekistondan to‘lov ishlaydimi?

Kafolat yo‘q: rasmiy sahifada O‘zbekiston bo‘yicha alohida ma’lumot ko‘rsatilmagan. Xizmatning yordam markazini tekshiring.

## Xulosa

DigitalOcean — kuchli, ammo texnik vosita: egasining ishi uni sozlash emas, nazorat qilish — akkaunt, zaxira, byudjet ogohlantirishi, hujjat. Server, bot yoki ariza yo‘lini rejalayotgan bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [AWS nima: Free Tier, EC2, S3, Lightsail va hisob nazorati](/blog/aws-biznes-uchun/)
- [Google Cloud nima: konsol, bepul sinov, BigQuery va TTS](/blog/google-cloud-biznes-uchun/)
- [Ahost.uz nima: xosting, .uz domen va tarif tanlash chek-listi](/blog/ahost-uz-biznes-uchun/)
