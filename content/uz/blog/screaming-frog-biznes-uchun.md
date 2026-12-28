---
title: Screaming Frog nima: birinchi crawl, narx va xatolar jadvali
description: Screaming Frog SEO Spider nima, bepul 500 URL chegarasi, litsenziya narxi va birinchi crawl bosqichlari. Xatolar ustuvorlik jadvali va uz/ru hreflang tekshiruvi.
date: 2026-12-13
slug: screaming-frog-biznes-uchun
type: article
tags: Screaming Frog, SEO audit, texnik SEO, crawler, hreflang
key: screaming-frog-biznes-uchun
rubric: biznes
---

Screaming Frog SEO Spider — kompyuterga o‘rnatiladigan dastur bo‘lib, saytingiz sahifalarini qidiruv roboti kabi birma-bir aylanib chiqadi va har bir sahifaning manzili, javob kodi, sarlavhasi, tavsifi va havolalarini jadvalga yig‘adi. Bepul versiyada 500 tagacha URL tekshiriladi, shuning uchun kichik biznes sayti uchun u ko‘pincha yetarli. Quyida birinchi crawlni qadam-baqadam ko‘rasiz va topilgan xatolarni qaysi tartibda tuzatishni hal qilasiz.

## Screaming Frog SEO Spider nima ish qiladi

Dastur sizning saytingizga uyingizdagi kompyuterdan kiradi, ichki havolalar bo‘ylab yuradi va har bir sahifa haqida bir qator ma’lumot yozib oladi. Natijada 300 sahifali saytni qo‘lda ochib chiqish o‘rniga bitta jadvalga ega bo‘lasiz va filtr bilan "sarlavhasi yo‘q sahifalar" yoki "404 beradigan havolalar"ni bir soniyada ajratib olasiz.

Muhim farq: bu vosita raqobatchilar yoki so‘rovlar bazasi emas, balki **sizning saytingizning ichki ko‘zgusi**. Ahrefs yoki Semrush kabi xizmatlar tashqi ma’lumot (backlink, so‘rov hajmi) beradi; Screaming Frog esa saytning o‘zida nima noto‘g‘ri ekanini ko‘rsatadi. Ikkalasi bir-birini to‘ldiradi — [Ahrefs haqida maqolada](/blog/ahrefs-biznes-uchun/) tashqi tomon yozilgan.

Dastur Windows, macOS va Linux uchun mavjud, rasmiy sayti screamingfrog.co.uk. Faqat shu rasmiy manzildan yuklab oling: "screaming frog download" deb qidirganda ko‘pincha boshqa saytlar chiqadi, buzilgan o‘rnatuvchi fayllardan saqlaning.

## Screaming Frog narxi va bepul versiya chegarasi

Rasmiy sayt ma’lumotiga ko‘ra (2026-yil dekabr holatiga), bepul versiyada 500 ta URL tekshiriladi, pulli litsenziya esa yiliga 199 funt sterling (1–4 litsenziya uchun, bitta foydalanuvchi uchun). Litsenziya bir yilga beriladi va keyin yangilanadi. Narx valyutasi va chegirmalar o‘zgarishi mumkin, shuning uchun [rasmiy narxlar sahifasini](https://www.screamingfrog.co.uk/seo-spider/pricing/) tekshiring. O‘zbekistondan to‘lov ishlashiga kafolat bermaymiz: kartangiz bilan to‘lovni avval tekshiring.

Qaysi variant sizga mos kelishini mana bu jadval ko‘rsatadi:

| Holat | Bepul versiya | Pulli litsenziya |
|---|---|---|
| Vizitka-sayt, 30–100 sahifa | Yetadi | Kerak emas |
| Onlayn do‘kon, 1 000+ mahsulot | Yetmaydi (500 URL chegarasi) | Kerak |
| Bir martalik audit | Ko‘pincha yetadi | Faqat katta sayt uchun |
| Agentlik, ko‘p mijoz | Yetmaydi | Kerak |

Eslatma: 500 URL ga rasm, CSS va skript fayllari ham kirishi mumkin. Sozlamalarda ularni o‘chirib qo‘ysangiz, chegara faqat HTML sahifalarga sarflanadi.

## Birinchi crawl: 7 qadam

Screaming Frog yuklab olingach, quyidagi tartibda ishlang.

1. Dasturni oching, yuqoridagi maydonga sayt manzilini to‘liq yozing (masalan, `https://example.uz/`) va **Start** bosing.
2. Crawl tugaguncha kuting. Pastdagi progress 100 % bo‘lganda sahifalar soni chiqadi.
3. O‘ngdagi "Overview" panelida **Response Codes** bo‘limini oching: 2xx, 3xx, 4xx, 5xx guruhlarini ko‘rasiz.
4. **Page Titles** va **Meta Description** bo‘limlarida "Missing", "Duplicate", "Over 60 characters" filtrlarini ketma-ket bosing.
5. **Canonicals** bo‘limida "Missing" va "Non-Indexable Canonical" filtrlarini tekshiring.
6. **Hreflang** bo‘limida (agar saytingiz ko‘p tilli bo‘lsa) til juftliklarini tekshiring.
7. Har bir filtr uchun **Export** bilan CSV oling.

Agar sayt ro‘yxatdan o‘tish orqasida bo‘lsa yoki skript bilan chizilsa (JavaScript render), sozlamalarda render rejimini yoqish kerak bo‘ladi. Oddiy kompaniya saytlari uchun boshlang‘ich rejim yetadi.

## Birinchi navbatda nimani tekshirish kerak

Topilgan muammolarning hammasi bir xil muhim emas. Quyidagi ustuvorlik jadvali tuzatishlarni tartiblashga yordam beradi.

| Muammo | Nima uchun xavfli | Ustuvorlik | Kimga topshiriladi |
|---|---|---|---|
| 404 beradigan ichki havolalar | Mijoz va robot o‘lik sahifaga tushadi | Yuqori | Dasturchi / kontent |
| 5xx xatolar | Sayt vaqti-vaqti bilan ishlamaydi | Juda yuqori | Dasturchi |
| Uzun redirect zanjirlari (301 → 301 → 200) | Tezlik va signal yo‘qoladi | O‘rta | Dasturchi |
| Takroriy sarlavhalar | Sahifalar bir-biriga o‘xshab ketadi | O‘rta | Kontent |
| Tavsifi yo‘q sahifalar | Snippet tasodifiy matndan olinadi | Past–o‘rta | Kontent |
| Canonical xato yoki yo‘q | Takroriy sahifalar indeksga tushadi | Yuqori | Dasturchi |
| Noindex bo‘lib qolgan muhim sahifa | Sahifa qidiruvda umuman chiqmaydi | Juda yuqori | Dasturchi |

Xato "Noindex" bo‘lgan sahifa tahrir paytida yopib qo‘yilib, keyin ochish unutilganda tez-tez uchraydi. Buni crawl bir daqiqada topadi; [sayt indeksatsiyasi haqida maqola](/blog/sayt-indeksatsiyasi/)da bunday holatning boshqa sabablari ham bor.

## Screaming Frog 404 xatolarni qanday topadi

"Response Codes" ichida "Client Error (4xx)" filtrini tanlang. Pastdagi **Inlinks** ustuni qaysi sahifada o‘lik havola borligini ko‘rsatadi. Havolani u joylashgan sahifada tuzatasiz, shunda muammo ildizidan yo‘qoladi. Faqat redirect qo‘yish yetarli emas: ichki havola to‘g‘ridan-to‘g‘ri yangi manzilga olib borishi kerak.

## O‘zbek va rus tilli saytda hreflang tekshiruvi

Agar saytingizda `/` (o‘zbekcha) va `/ru/` (ruscha) versiyalari bo‘lsa, har bir sahifada ikkala versiyaga ham `hreflang` havolasi bo‘lishi kerak va ular o‘zaro qaytishi shart: o‘zbekcha sahifa ruscha sahifani ko‘rsatsa, ruscha sahifa ham o‘zbekchani ko‘rsatishi lozim. Dasturdagi Hreflang bo‘limi aynan shu "return links" yo‘qligini va noto‘g‘ri til kodlarini filtrlaydi. Nazariya va sozlash tartibi [ko‘p tilli sayt va hreflang](/blog/kop-tilli-sayt-hreflang/) maqolasida yozilgan.

Amaliy qoida: har til juftligida jadvalni "Missing Return Links" bo‘yicha filtrlang va natija nolga teng bo‘lguncha tuzating. Ro‘yxatda bitta xato ham ko‘p tilli signalni buzishi mumkin.

## Level Marketing tajribasi: audit jadvalini ishga aylantirish

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi. 25 dan ortiq mutaxassis (targetolog, SMM, video, analitika) 200 dan ortiq loyihada ishlagan va Meta reklama kabinetlarida $700 000 dan ortiq byudjetni boshqargan. Bu raqamlar reklama bo‘yicha, sayt SEO natijalari emas.

Shu tajribadan bitta qoida: crawl jadvali o‘z-o‘zidan natija bermaydi, uni topshiriq ro‘yxatiga aylantirish kerak. Reklama yo‘nalishida biz 6 qadamli jarayonga amal qilamiz: brif va A nuqta, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqta. Texnik audit uchun ham shu mantiq ishlaydi: avval A nuqtani yozib qo‘ying (nechta sahifa, nechta 404, nechta takroriy sarlavha), tuzatgandan keyin xuddi shu raqamlarni qayta oling.

Ikkinchi qoida — sayt reklama sahifasi bo‘lib xizmat qilsa, texnik xatolar to‘g‘ridan-to‘g‘ri lid narxiga ta’sir qiladi. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi ta’lim yo‘nalishida $1,59, klinika va tibbiyotda $0,49 atrofida; bu raqamlar faqat lead-forma reklamasi bo‘yicha. Sayt sekin yoki sahifa 404 bersa, shu byudjet behuda sarflanadi.

Uchinchi qoida: topilgan xatolarni bir yig‘ilishda emas, hafta bo‘yicha taqsimlang. Birinchi hafta — 5xx, noindex va canonical; ikkinchi hafta — 404 va redirect; uchinchi hafta — sarlavha va tavsiflar. Biz hisobotni mijoz ofisida shaxsan taqdim etamiz va mutaxassislarning bonusi mijoz shartnomani yangilashiga bog‘liq, shuning uchun maslahatimiz oddiy: hisobotda "xatolar soni" emas, o‘zgarish ko‘rinsin.

Saytingizni birinchi marta tekshirtirmoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Jadvalni Google Sheets ga o‘tkazish va ustuvorlik berish

Crawl natijasini CSV qilib eksport qilgach, Google Sheets ga import qiling va quyidagi ustunlarni qo‘shing: "Muammo turi", "Sahifa soni", "Ustuvorlik", "Mas’ul", "Muddat". Eksport qilingan fayllarni bitta jadvalning alohida varaqlariga qo‘ying.

Namuna (shartli misol): 220 sahifali klinika saytida crawl quyidagini topdi.

| Topilma | Soni | Ustuvorlik | Muddat |
|---|---|---|---|
| 404 beradigan ichki havola | 14 | Yuqori | 1-hafta |
| Takroriy sarlavha | 31 | O‘rta | 2-hafta |
| Tavsifi yo‘q sahifa | 48 | Past | 3-hafta |
| Canonical yo‘q | 9 | Yuqori | 1-hafta |

Oddiy hisob: eng yuqori ustuvorlikdagi 23 ta tuzatish (14 + 9) bir kunlik ish bo‘ladi, qolgan 79 tasi ikki hafta ichida kontent menejeriga beriladi. Natijada 220 sahifalik saytda 102 muammo bor edi, lekin ulardan faqat 23 tasi to‘g‘ridan-to‘g‘ri sahifa ko‘rinishiga xalaqit beradi. Shuni bilish uchun jadvalga ustuvorlik ustuni kerak. Klinika sayti tuzilmasi haqida [klinika uchun sayt](/blog/klinika-uchun-sayt/) maqolasida yozilgan.

## Screaming Frog va sun’iy intellekt

Screaming Frog o‘zi sun’iy intellekt mahsuloti emas, u crawler. Dasturning sun’iy intellektga oid imkoniyatlari bo‘lsa (masalan, tashqi AI xizmatlarini ulash), ular yangi versiyalarda o‘zgarib turadi; joriy ro‘yxatni rasmiy saytdagi yangiliklar (release notes) sahifasidan tekshiring va tasdiqlanmagan imkoniyatga tayanmang.

Tashqaridan ChatGPT, Claude yoki Gemini bilan ishlash oddiy: CSV dan sarlavhalar ustunini ko‘chirib, quyidagicha so‘rang: "Quyida 30 ta sahifa sarlavhasi bor. Har biri 60 belgidan oshmasin, asosiy so‘rov boshida tursin, takrorlanmasin. Har biriga yangi variant yoz". Natijani sahifa mazmuniga solishtirmay joylamang va maxfiy ma’lumot (mijoz bazasi, shartnoma) yubormang, faqat ochiq saytdagi matn va manzillarni yuboring.

## Screaming Frog kimga kerak va kimga kerak emas

- **Kerak:** saytini o‘zi yuritadigan egasi, SEO bilan shug‘ullanuvchi marketolog, saytni qabul qilib olayotgan buyurtmachi (dasturchi ishini tekshirish uchun).
- **Kerak emas:** sayti yo‘q, faqat Instagram va Telegram orqali sotadigan biznes.
- **Ehtiyot bo‘ling:** katta saytni crawl qilganda server yuklanadi, ish vaqtida emas, kechqurun ishga tushiring.

Dasturni ishlatish uchun texnik bilim shart emas, lekin topilgan xatolar ko‘pincha dasturchi bilan gaplashishni talab qiladi. Shuning uchun ustuvorlik jadvali va aniq havola ro‘yxati qo‘lingizda bo‘lishi muhim. Umumiy tekshiruv tartibi uchun [sayt SEO auditi chek-listi](/blog/seo-audit-chek-list/) bilan birga ishlating, qidiruvdagi real holatni esa [Google Search Console](/blog/google-search-console/) ko‘rsatadi.

## Savol-javob

### Screaming Frog bepulmi?

Bepul versiyasi bor, 500 tagacha URL ni tekshiradi. Cheksiz crawl va ko‘p qo‘shimcha funksiyalar pulli litsenziyada. Joriy narx rasmiy saytda.

### Screaming Frog yuklab olish qayerdan xavfsiz?

Faqat screamingfrog.co.uk rasmiy saytidan. Boshqa "skachat" saytlaridagi fayllarni o‘rnatmang.

### Screaming Frog sayt tezligini ham o‘lchaydimi?

Asosiy vazifasi tezlik emas. Tezlik uchun alohida xizmat kerak, masalan [sayt tezligi](/blog/sayt-tezligi/) maqolasida tushuntirilgan vositalar.

### Screaming Frog Google dan jarima olib kelmaydimi?

Yo‘q, u faqat sizning saytingizni ochib o‘qiydi, qidiruv tizimiga hech narsa yubormaydi. Faqat o‘z yoki ruxsat berilgan saytlarni crawl qiling.

## Xulosa

Screaming Frog sayt ichidagi texnik muammolarni bir jadvalda ko‘rsatadi: o‘lik havolalar, takroriy sarlavhalar, noto‘g‘ri canonical va hreflang. Bepul 500 URL kichik biznes uchun yetarli. Asosiy ish esa topilmalarni ustuvorlik bilan tartiblash va tuzatganni qayta crawl qilib tekshirishdir. Agar o‘zingiz tahlil qilishga vaqt topolmasangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Sayt SEO auditi: kichik biznes uchun bosqichma-bosqich chek-list](/blog/seo-audit-chek-list/)
- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
- [Ahrefs nima: narx, bepul vositalar va DR/UR ni o‘qish misoli](/blog/ahrefs-biznes-uchun/)
