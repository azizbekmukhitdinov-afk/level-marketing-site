---
title: Token AI nima: ta’rif, hisoblash va so‘mdagi narx
description: Token — sun’iy intellekt matnni o‘qiydigan va yozadigan bo‘lak. Token qanday hisoblanadi, o‘zbekcha matnda nega ko‘payadi va API xarajati qanday chiqadi.
date: 2026-12-25
slug: token-ai-nima
type: article
tags: token, sun’iy intellekt, API, LLM, xarajat
key: token-ai-nima
rubric: biznes
cohort: biz
---

Token — sun’iy intellekt modeli matnni o‘qiydigan va yozadigan eng kichik bo‘lak: butun so‘z, so‘zning bir qismi, tinish belgisi yoki bo‘sh joy. Model harf yoki so‘z bilan emas, tokenlar bilan ishlaydi. Suhbat hajmi limiti ham, API orqali to‘lov ham aynan tokenlarda o‘lchanadi.

## Token qanday hosil bo‘ladi

Matn modelga berilishidan oldin maxsus dastur — tokenizator — uni bo‘laklarga ajratadi va har bir bo‘lakni raqamga aylantiradi. Tez-tez uchraydigan so‘z bitta token bo‘lishi mumkin, kam uchraydigan yoki qo‘shimchasi ko‘p so‘z esa bir nechtaga bo‘linadi.

[OpenAI yordam markazi](https://help.openai.com/en/articles/4936856) ingliz tili uchun taxminiy qoida beradi (2026-yil dekabr holatiga): 1 token taxminan 4 ta belgi yoki so‘zning to‘rtdan uch qismi. O‘zbek tilida qo‘shimchalar zanjiri uzun («mijozlarimizdan»), shuning uchun bir xil mazmun ko‘pincha inglizchadagidan ko‘proq token oladi. Aniq sonni bilishning yagona yo‘li — o‘z matningizni tanlagan modelingiz tokenizatorida sanash.

## Kirish va chiqish tokenlari farqi

Kirish tokenlari — siz yuborgan hamma narsa, chiqish tokenlari — model yozgan javob. Narx jadvallarida ikkalasi alohida ko‘rsatiladi va odatda chiqish qimmatroq turadi.

| Tur | Nima kiradi | Qanday kamaytiriladi |
|---|---|---|
| Kirish | ko‘rsatma, savol, hujjat, suhbat tarixi | keraksiz matnni yubormaslik |
| Chiqish | model javobi | javob uzunligini belgilash |
| Kesh | qayta-qayta yuboriladigan bir xil matn | doimiy qismni boshiga qo‘yish (xizmat qo‘llasa) |

Suhbat tarixi har safar qayta yuboriladi, shu sababli uzun chatning oxirgi savoli birinchisidan ancha «og‘ir» bo‘ladi.

## Token xarajati qanday hisoblanadi: so‘mda misol

Formula oddiy: xarajat = (kirish tokenlari × kirish narxi + chiqish tokenlari × chiqish narxi) ÷ 1 000 000.

Shartli misol: chatbot kuniga 100 ta savolga javob beradi. Har savolda 2 000 kirish va 300 chiqish tokeni ketadi. Narxni shartli ravishda 1 million kirish tokeni uchun $1, chiqish uchun $4, kursni 1 dollar = 12 500 so‘m deb olamiz (haqiqiy kursni Markaziy bankdan, narxni xizmat saytidan oling).

1. Kirish: 100 × 2 000 × 30 = 6 million token = $6.
2. Chiqish: 100 × 300 × 30 = 900 ming token = $3,6.
3. Jami: $9,6, ya’ni oyiga taxminan 120 000 so‘m.

Jadvalga o‘z raqamlaringizni qo‘ying. Obuna va API farqi hamda yashirin xarajatlar haqida [AI xarajatlari](/blog/ai-xarajatlari/) maqolasida yozganmiz.

## Level Marketing tajribasi: tokendan oldin vazifani sanang

Level Marketing — Toshkentdagi marketing agentligi, jamoamizda 25 dan ortiq mutaxassis ishlaydi, 200 dan ortiq loyiha qilganmiz. CRM tizimimizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan va javobsiz qolgan lidlarni eslatadigan AI-yordamchi bor. Bundan olgan umumiy maslahatimiz: xarajatni «model qancha turadi» deb emas, «bitta bajarilgan ish qancha turadi» deb o‘lchang.

Masalan, javob beriladigan har bir murojaatga token narxi bir necha so‘m bo‘lishi mumkin, lekin o‘sha murojaatni reklama orqali olib kelish ancha qimmat. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi ta’limda $1,59, B2B va ishlab chiqarishda $1,89. Demak, tokenni tejab javob sifatini pasaytirish ko‘pincha foydasiz: yo‘qotilgan lid tejalgan tokendan qimmatroq. Avval javob to‘g‘riligini tekshiring, keyin ko‘rsatmani qisqartiring.

Reklama va sotuv zanjirida AI qayerga kerakligini [bepul auditda](/ariza/) birga ko‘rib chiqamiz.

## Token nima uchun kerak bo‘ladi: limit va kontekst

Token soni modelning bir vaqtda qancha matnni «ko‘rishini» belgilaydi. Bu chegara kontekst oynasi deyiladi. Hujjat juda katta bo‘lsa, u oynaga sig‘maydi yoki javob sifati tushadi. Bunday holda matnni bo‘laklarga ajratish yoki faqat kerakli parchani topib beradigan [RAG](/blog/rag-nima/) usuli ishlatiladi.

Tokenni tejash uchun tayyor nusxa:

> Javobni 5 gapdan oshirma. Faqat quyidagi parchaga tayan. Parchada javob bo‘lmasa, «ma’lumot yo‘q» deb yoz.

Dasturga ulanishni rejalashtirsangiz, [AI API biznes uchun](/blog/ai-api-biznes-uchun/) qo‘llanmasida xarajatni nazorat qilish tartibi bor.

## Token sarfini kamaytirish: tekshiruv ro‘yxati

Sarfni kamaytirishning eng oson yo‘li — modelga faqat vazifaga kerakli narsani berish. Quyidagi ro‘yxat oyiga bir marta ko‘rib chiqishga yetadi:

- doimiy ko‘rsatma qisqami va takroriy gaplardan tozalanganmi;
- har savolga butun narx kitobi emas, faqat tegishli bo‘lim yuborilyaptimi;
- yangi mavzu boshlanganda yangi suhbat ochilyaptimi;
- javob uzunligi cheklanganmi;
- oddiy vazifa (toifalash, qisqa javob) uchun arzonroq model sinab ko‘rilganmi;
- xizmat kabinetida oylik xarajat limiti qo‘yilganmi.

Masalan, shartli misolimizda har savol uchun kirish 2 000 dan 1 000 tokenga qisqarsa, kirish xarajati $6 dan $3 ga tushadi. Lekin har o‘zgarishdan keyin 20 ta haqiqiy savolda javobni qayta tekshiring: tejash uchun olib tashlangan bir gap narx yoki kafolat shartini yo‘qotib qo‘yishi mumkin.

## Qachon token hisobini o‘ylash shart emas

Agar xodim yordamchidan oylik obuna orqali kuniga bir necha marta foydalansa, har bir tokenni sanashning hojati yo‘q. Hisob dastur avtomatik ishlaganda, ya’ni minglab so‘rov odamsiz yuborilganda muhim bo‘ladi. Shu holatda birinchi haftani sinov sifatida o‘tkazing va haqiqiy sarfni kabinetdan yozib oling.

## Savol-javob

### 1 000 token nechta so‘z?

Ingliz tilida taxminan 750 so‘z. O‘zbek va rus tilida odatda kamroq so‘z sig‘adi, aniq soni modelga bog‘liq.

### Token va belgi bir xil narsami?

Yo‘q. Belgi — bitta harf yoki raqam, token esa bir yoki bir nechta belgidan iborat bo‘lak.

### Bepul tarifda ham token hisoblanadimi?

Ha, limit ko‘rinmasa ham ichkarida hisoblanadi: shuning uchun uzun suhbatda limit tezroq tugaydi.

### Rasm va ovoz ham tokenga aylanadimi?

Ko‘p modellarda ha. Qanday sanalishi har bir xizmat hujjatida ko‘rsatiladi.

## Xulosa

Token — AI xizmatining o‘lchov birligi. Xarajatni bilish uchun bitta vazifaga ketadigan kirish va chiqish tokenlarini sanang, oylik hajmga ko‘paytiring va natija qiymati bilan solishtiring. Sotuv jarayoniga AI qo‘shishdan oldin [bepul auditga](/ariza/) yoziling.

## Shu mavzuda yana

- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi](/blog/ai-xarajatlari/)
- [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/)
