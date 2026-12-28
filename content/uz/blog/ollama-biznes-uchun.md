---
title: Ollama nima: o‘z kompyuteringizda AI, modellar va talablar
description: Ollama nima, qaysi kompyuter kerak, qaysi modellar bor va bulut tarifi qancha (2026-yil dekabr holatiga). Shartnoma va mijozlar bazasi uchun tayyor prompt.
date: 2026-12-11
slug: ollama-biznes-uchun
type: article
tags: ollama, lokal AI, maxfiy ma’lumotlar, ochiq modellar, ofis uchun AI
key: ollama-biznes-uchun
rubric: biznes
---

Ollama — sun’iy intellekt modellarini internetga ulanmasdan, o‘zingizning kompyuteringizda ishga tushiradigan dasturdir. Dastur bepul, modellar ochiq, so‘rovlaringiz esa ofisingizdan tashqariga chiqmaydi. Evaziga siz kompyuter quvvatini ishlatasiz va javob sifati odatda ChatGPT yoki Claude’dan past bo‘ladi.

## Ollama nima va kim qiladi

Ollama — ochiq modellarni yuklab olib, bitta buyruq bilan ishga tushiradigan dastur. O‘z saytida (ollama.com) u o‘zini ochiq modellar bilan ishlashning eng ommabop yo‘li deb ataydi va modellarni lokal yoki bulutda ishlatish mumkinligini yozadi. Dastur macOS, Windows va Linux uchun mavjud.

Oddiy qilib aytganda: ChatGPT’da model OpenAI serverida turadi, siz esa so‘rov yuborasiz. Ollama’da model fayli sizning kompyuteringizga tushadi va hisob-kitob o‘sha yerda bajariladi. Shuning uchun internet o‘chsa ham ishlayveradi.

Bu usulning umumiy tushunchasi, qachon arziydi va qachon yo‘q — [Lokal AI modellar: biznesga qachon kerak va qancha turadi](/blog/lokal-ai-modellar/) maqolasida. Bu yerda esa aynan Ollama haqida gaplashamiz.

## Ollama download: qanday o‘rnatiladi

Ollama download uchun rasmiy sahifa ollama.com/download: u yerda macOS (.dmg), Windows (OllamaSetup.exe) va Linux uchun o‘rnatish buyrug‘i bor. Windows’da dastur Windows 10 22H2 yoki yangiroq versiyani talab qiladi, administrator huquqi shart emas ([Ollama Windows hujjati](https://docs.ollama.com/windows)).

Ollama for Mac va Windows’da o‘rnatish bir xil: yuklab olasiz, ochasiz, keyin model tanlaysiz. Birinchi model bir necha GB bo‘ladi, shuning uchun disk va internet tezligini oldindan hisoblang. Windows’da o‘rnatish uchun kamida 4 GB, modellar uchun esa o‘nlab GB joy kerak.

Ishga tushgandan so‘ng Ollama kompyuteringizda `localhost:11434` manzilida dasturiy interfeys (API) ochadi. Boshqa dasturlar — chat oynasi, Excel skripti yoki ichki bot — aynan shu manzil orqali modelga murojaat qiladi.

## Ollama models: qaysi modellar bor

Ollama models ro‘yxati ollama.com/library sahifasida turadi va u tez-tez o‘zgaradi. 2026-yil dekabr holatiga ro‘yxat boshida quyidagi oilalar turibdi: Llama, Qwen, Gemma, DeepSeek-R1, Mistral, gpt-oss, shuningdek matnni vektorga aylantiruvchi embedding modellar (masalan, nomic-embed-text).

Har bir oila bir nechta o‘lchamda chiqadi. Masalan, Qwen3 uchun 0,6 milliarddan 235 milliard parametrgacha variantlar ko‘rsatilgan, gpt-oss uchun 20b va 120b. Raqam qancha katta bo‘lsa, javob odatda aqlliroq, lekin kompyuter ham shuncha kuchli bo‘lishi kerak.

Kerakli model nomini yangilangan ro‘yxatdan o‘zingiz tanlang: bir oy ichida yangi versiyalar chiqib qolishi mumkin.

## Qanday kompyuter kerak

Qisqa qoida: model xotirada turadi, shuning uchun uning hajmi sizning operativ xotirangiz (yoki videokarta xotirasi) bilan cheklanadi. Quyidagi jadval taxminiy qoida, aniq o‘lchov emas — 4-bitli siqilgan modellar uchun, hajmlar modelga qarab farq qiladi.

| Model o‘lchami | Taxminan xotira | Qaysi kompyuter | Nimaga yetadi |
|---|---|---|---|
| 3–4 mlrd parametr | 3–4 GB | 8 GB li noutbuk | qisqa matn, tasniflash, oddiy javoblar |
| 7–9 mlrd | 5–7 GB | 16 GB RAM | xat yozish, qisqartirish, sodda tahlil |
| 14 mlrd | 9–11 GB | 24–32 GB RAM | hujjatlar bilan ishlash, yaxshiroq mantiq |
| 30 mlrd va undan katta | 20 GB+ | 32–64 GB yoki kuchli videokarta | murakkab tahlil |
| 70 mlrd | 40 GB+ | ishchi stansiya | sifat bulutga yaqinlashadi |

Apple Silicon (M-seriyali) Mac’larda xotira umumiy, shuning uchun 16–32 GB li Mac mini kichik ofis uchun qulay variant. Windows’da NVIDIA videokarta drayveri 551.61 yoki yangiroq bo‘lishi kerak (rasmiy hujjat bo‘yicha). Videokarta bo‘lmasa ham model protsessorda ishlaydi, faqat sekinroq.

## Ollama cloud: bulut ham bor

Ollama cloud — o‘z kompyuteringiz yetmaydigan katta modellarni Ollama serverlarida ishlatish imkoniyati. 2026-yil dekabr holatiga ollama.com/pricing sahifasida: «Pay as you go» — oylik to‘lovsiz, token uchun to‘lov; Pro — oyiga 20 dollar (60 dollarlik xizmat kreditlari bilan); Max — oyiga 100 dollar. Lokal ishlash esa barcha tariflarda cheksiz va bepul.

Muhim nuqta: bulut modeldan foydalansangiz, so‘rovingiz Ollama serveriga ketadi. Saytda so‘rovlar saqlanmaydi va o‘qitish uchun ishlatilmaydi deyilgan, lekin «ma’lumot ofisdan chiqmasin» degan vazifa uchun bu baribir lokal rejim emas. Maxfiy fayllar uchun faqat lokal modelni tanlang. Umumiy qoidalar: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).

## Level Marketing tajribasi: AI’ni nomiga emas, ma’lumotga qarab tanlang

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis, 200 dan ortiq loyiha va 700 000 dollardan ortiq reklama byudjetini boshqarganmiz. Mijozlarga maslahatimiz bir xil: AI’ni modelning nomidan emas, vazifadan va ma’lumot turidan boshlab tanlang.

Reklama kabinetlarimiz bo‘yicha o‘rtacha ko‘rsatkichlar shuni ko‘rsatadi: klinikalarda lid narxi taxminan 0,49 dollar, o‘quv markazlarida 1,59 dollar. Lid arzon bo‘lgani uchun mijozning har bir arizasi ishlanishi kerak, ariza bazasi esa ism va telefon raqamlaridan iborat. Aynan shunday ro‘yxatni bulutdagi chatga yuklashdan oldin ikki marta o‘ylash kerak.

| Nisha | Reklamadagi o‘rtacha lid narxi (bizning kabinetlar) | Bazada nima turadi |
|---|---|---|
| Klinikalar | ≈ 0,49 $ | ism, telefon, xizmat |
| O‘quv markazlari | ≈ 1,59 $ | ism, telefon, yosh, kurs |
| B2B va ishlab chiqarish | ≈ 1,89 $ | kompaniya, narx so‘rovi |

Uchta amaliy qoidani tavsiya qilamiz: birinchidan, mijoz bazasini yuklashdan oldin ism va telefonni olib tashlang yoki maxfiy ma’lumot uchun lokal modelni ishlating. Ikkinchidan, tayyor matnni, ya’ni reklama sarlavhasi yoki skriptni, bulutdagi kuchli modelda yozish qulayroq. Uchinchidan, lokal model hech qachon yakuniy qaror emas, faqat qoralama beradi.

CRM’imizdagi AI yordamchi qo‘ng‘iroqlar sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi, ya’ni asosiy ish baribir odamda qoladi. Sizning vazifangiz uchun qaysi yo‘l mos ekanini birga ko‘rib chiqamiz: [bepul audit uchun ariza qoldiring](/ariza/).

## Biznesda Ollama bilan 3 ta amaliy ish

Maxfiy ma’lumot kompyuterdan chiqmasligi kerak bo‘lgan uchta vazifani ko‘ramiz. Har birida tayyor prompt bor.

### 1. Shartnomani birinchi marta o‘qib chiqish

Matnni o‘zingizning Ollama modelingizga bering va xavfli bandlarni belgilashni so‘rang. Natija yurist xulosasi emas, savollar ro‘yxati. Batafsil usul: [AI bilan shartnoma tekshirish: xavfli bandlar, yuristga savollar](/blog/ai-bilan-shartnoma-tekshirish/).

```
Sen tadbirkorga yordam beruvchi yordamchisan. Quyidagi ta’minot shartnomasini o‘qi.
1) To‘lov muddati, jarima, shartnomani bekor qilish shartlarini jadvalga yoz.
2) Menga zarar keltirishi mumkin bo‘lgan 5 ta bandni ko‘rsat va sababini ayt.
3) Yuristga beradigan 5 ta savol yoz.
Matnda yo‘q narsani o‘ylab topma; topolmasang «yo‘q» deb yoz.
[matn]
```

Shartli misol: oyiga 40 ta shartnoma, har birida dastlabki o‘qishga 15 daqiqa tejalsa, bu oyiga 10 soat. Soatiga 40 000 so‘m deb hisoblasak, 400 000 so‘m. Lekin yakuniy xulosani baribir yurist beradi.

### 2. Mijozlar bazasini tahlil qilish

Excel’dan CSV saqlang va modelga bering. Model kichik bo‘lsa, hisob-kitobni unga ishonmang: yig‘indi va foizlarni jadvalda o‘zingiz tekshiring.

```
Quyida mijozlar jadvali (CSV): oxirgi xarid sanasi, summa, mahsulot turi.
1) Mijozlarni 3–4 guruhga ajrat (masalan: yangi, doimiy, uxlab qolgan).
2) Har guruh uchun mezonni aniq yoz.
3) «Uxlab qolgan» guruhga 3 qatorli qaytarish xabari tayyorla.
Raqamlarni o‘zing hisoblama, faqat mezon va matn ber.
[CSV]
```

### 3. Ichki yordamchi

Xodimlar uchun ichki qoidalar, narx ro‘yxati va ish tartibini model bilan bog‘lash uchun odatda dasturchi kerak bo‘ladi: Ollama API orqali hujjatlarni ulaydi. Tayyor chat oynasi kerak bo‘lsa, [LM Studio](/blog/lm-studio-biznes-uchun/) qulayroq boshlanish nuqtasi. Ichki yordamchi nima haqida javob bermasligini ham oldindan yozib qo‘ying.

## Ollama ChatGPT’dan nimasi bilan yomon

Eng katta farq — sifat. Kompyuteringizga sig‘adigan modellar bulutdagi eng kuchli modellardan zaifroq: uzun fikr zanjiri, murakkab hisob va fakt aniqligida kam ushlaydi. Shuning uchun lokal modelga eng avval soddaroq vazifalarni bering: qisqartirish, tasniflash, qoralama.

O‘zbek tili sifati — alohida masala. Biz «yaxshi yozadi» deb va’da bermaymiz: modelga qarab farq juda katta, kichik modellar o‘zbekchada xato qiladi va rus yoki ingliz tiliga o‘tib ketadi. Bitta real matningiz bilan 2–3 modelni sinab ko‘ring va natijani ikki xodimga baholatib qo‘ying. Boshqa ochiq modellar haqida: [Qwen AI nima: bepul chat, o‘zbek tili va ochiq modellar](/blog/qwen-biznes-uchun/), [DeepSeek biznes uchun: narx, xavfsizlik va 3 ish](/blog/deepseek-biznes-uchun/).

Yana bir xavf: lokal model ham «gallyutsinatsiya» qiladi, ya’ni ishonch bilan noto‘g‘ri gapiradi ([AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/)). Maxfiylik yaxshilanadi, lekin to‘g‘rilik o‘z-o‘zidan yaxshilanmaydi.

## Kimga Ollama kerak, kimga yo‘q

| Vaziyat | Qaror |
|---|---|
| Shartnoma, bazalar, ichki hujjatlar bilan ishlaysiz va ularni bulutga chiqarmoqchi emassiz | Ollama mos keladi |
| Kompyuter 8 GB va undan kam, vazifa murakkab | Bulutdagi AI yaxshiroq |
| Sifat birinchi o‘rinda (reklama matni, strategiya) | Bulutdagi kuchli model |
| Jamoada texnik odam bor | Ollama + ichki yordamchi |
| Texnik odam yo‘q, tayyor chat kerak | LM Studio yoki bulut |

## Savol-javob

### Ollama bepulmi?

Ha, dasturning o‘zi va lokal ishlash bepul, cheksiz. To‘lov faqat Ollama’ning bulut modellari uchun (2026-yil dekabr holatiga Pro oyiga 20 dollar). Narxlarni ollama.com/pricing sahifasida tekshiring.

### Ollama o‘zbek tilida ishlaydimi?

Modelga bog‘liq. Dasturning o‘zi tilga bog‘liq emas, lekin kichik modellar o‘zbekchani zaif tushunadi. O‘zingizning matn bilan sinab ko‘rmasdan va’da bermang.

### Ollama internetsiz ishlaydimi?

Model yuklab olingandan keyin ha. Faqat yuklash va yangilash uchun internet kerak.

### Ollama xavfsizmi?

Lokal rejimda so‘rovlaringiz kompyuteringizdan chiqmaydi. Lekin kompyuterning o‘zi himoyalangan bo‘lishi, modelni faqat ishonchli manbadan yuklashingiz va API’ni tashqi tarmoqqa ochmasligingiz kerak.

## Xulosa

Ollama — maxfiy ma’lumot bilan ishlaydigan va texnik jihatdan biroz tayyor jamoa uchun foydali vosita. Kuchli kompyuter va sabr bor bo‘lsa, shartnoma, baza va ichki hujjatlar uchun yaxshi qoralama beradi. Sifat va o‘zbek tili sizning real vazifangizda sinab ko‘rilgandan keyingina hal bo‘ladi. Biznesingizda AI qayerda foyda berishini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Lokal AI modellar: biznesga qachon kerak va qancha turadi](/blog/lokal-ai-modellar/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
- [AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi](/blog/ai-xarajatlari/)
