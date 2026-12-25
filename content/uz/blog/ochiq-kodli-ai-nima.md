---
title: Ochiq kodli AI nima: turlari, litsenziya va tanlash
description: Ochiq kodli AI nima: ochiq manba va ochiq vaznlar farqi, mashhur modellar litsenziyasi, yopiq xizmatdan farqi, xarajat hisobi va tanlash jadvali.
date: 2026-12-25
slug: ochiq-kodli-ai-nima
type: article
tags: ochiq kodli ai, open source, ai model, litsenziya
key: ochiq-kodli-ai-nima
rubric: biznes
cohort: biz
---

Ochiq kodli AI — tizimidan istalgan maqsadda foydalanish, uni o‘rganish, o‘zgartirish va boshqalarga tarqatish mumkin bo‘lgan sun’iy intellekt. Amalda ko‘p «ochiq» modellar faqat vaznlarini beradi: faylni yuklab, o‘z serveringizda ishga tushirasiz, ammo o‘qitish ma’lumoti va jarayoni yopiq qolishi mumkin. Shu farqni litsenziyadan tekshiring.

## Ochiq kodli AI ta’rifi: nima ochiq bo‘lishi kerak

Open Source Initiative [ta’rifiga](https://opensource.org/ai/open-source-ai-definition) ko‘ra, ochiq AI to‘rt erkinlik beradi: ishlatish, o‘rganish, o‘zgartirish va ulashish. Buning uchun o‘qitish ma’lumoti haqida batafsil axborot, kod va parametrlar ochiq bo‘lishi talab qilinadi.

Shuning uchun uchta darajani farqlang:

| Turi | Nima ochiq | Siz nima qila olasiz |
|---|---|---|
| Yopiq model | Hech narsa, faqat xizmat yoki API | Faqat so‘rov yuborish |
| Ochiq vaznli model | Model fayllari va litsenziya | O‘z serveringizda ishlatish, sozlash |
| To‘liq ochiq AI | Vaznlar, kod va ma’lumot tavsifi | Qanday yasalganini ham tekshirish |

## Mashhur modellar va ularning litsenziyasi

Litsenziya har modelda boshqa. 2026-yil dekabr holatiga ayrim misollar:

| Model oilasi | Litsenziya (tekshirilgan sahifa) | Eslatma |
|---|---|---|
| DeepSeek-R1 | [MIT](https://huggingface.co/deepseek-ai/DeepSeek-R1) | Erkin litsenziya |
| gpt-oss-20b (OpenAI) | [Apache 2.0](https://huggingface.co/openai/gpt-oss-20b) | Vaznlari ochiq |
| Gemma 4 | [Apache 2.0](https://huggingface.co/google/gemma-4-31B-it) | Google modeli |
| Llama 4 | [Llama Community License](https://www.llama.com/llama4/license/) | Shartlari bor |

Llama 4 litsenziyasida, masalan, «Built with Llama» yozuvini ko‘rsatish talabi va juda yirik (oyiga 700 milliondan ortiq faol foydalanuvchi) kompaniyalar uchun alohida ruxsat sharti bor. Qwen oilasida ham modellar turli litsenziyaga ega, demak aniq model sahifasini o‘qing.

## Ochiq model va yopiq xizmat: farqi

Ochiq modelda nazorat sizda, lekin ish ham sizda. Yopiq xizmatda obuna to‘laysiz va texnik tomonni provayder hal qiladi.

| Mezon | Ochiq model o‘z serverida | Yopiq xizmat (chat, API) |
|---|---|---|
| Ma’lumot | Serveringizda qoladi | Provayderga yuboriladi |
| Xarajat | Uskuna va mutaxassis | Obuna yoki so‘rov hisobi |
| Ishga tushirish | Kunlar, bilim kerak | Daqiqalar |
| Yangilash | O‘zingiz | Provayder |

## Hisob-kitob: o‘z serveri arziydimi (shartli misol)

Solishtirish formulasi: oylik o‘z server xarajati = (uskuna narxi ÷ 36 oy) + elektr + texnik xizmat. Masalan, kompyuter 36 000 000 so‘m, elektr oyiga 300 000 so‘m, mutaxassis vaqti 2 000 000 so‘m bo‘lsa: 1 000 000 + 300 000 + 2 000 000 = 3 300 000 so‘m. Agar jamoaning bulutdagi obunalari oyiga 1 500 000 so‘m bo‘lsa, faqat pul nuqtayi nazaridan obuna arzonroq. O‘z serveri ma’lumot chiqib ketmasligi shart bo‘lganda oqlanadi. Qurilma talablari [Ollama qo‘llanmasida](/blog/ollama-biznes-uchun/) berilgan.

## Level Marketing tajribasi: avval vazifa, keyin model

Biz Toshkentda 3 yildan beri ishlayotgan marketing agentligimiz, jamoamizda 25 dan ortiq mutaxassis bor. AI bizda kundalik ishning bir qismi: CRM’dagi yordamchi qo‘ng‘iroqlar sifatini tekshiradi, qo‘ng‘iroqsiz qolgan lidlarni eslatadi.

Bizning maslahat: modelni «ochiqmi yoki yo‘q» savolidan emas, qaysi ishni qanchalik yaxshi bajarishidan boshlab tanlang. O‘zbekcha matn sifati modeldan modelga farq qiladi, shuning uchun o‘z mahsulotingiz bo‘yicha 20 ta haqiqiy savol tuzib, ikki-uch modelga bering va javoblarni sotuvchingiz baholasin.

Yana bir narsa: biz 3 000 ga yaqin o‘z reklama videolarimizni matnga o‘girib, ko‘rsatkichlarini solishtirganmiz. Bunday ish uchun ma’lumot sifati model nomidan muhimroq. Marketingingizdagi qaysi ish AI’ga loyiqligini aniqlash uchun [bepul auditga ariza qoldiring](/ariza/).

## Ochiq modelni bir haftada sinash tartibi

Sinovsiz uskuna sotib olmang. Tayyor model hostingi yoki oddiy kompyuterdagi kichik versiyadan boshlash mumkin.

1. **1-kun.** Bitta vazifa tanlang: mahsulot savollariga javob, post qoralamasi yoki sharhlar tahlili.
2. **2-kun.** 20 ta haqiqiy misol yig‘ing, mijoz ismi va telefonini olib tashlang.
3. **3–4-kun.** Misollarni ikkita ochiq model va bitta yopiq xizmatdan o‘tkazing.
4. **5-kun.** Xodim javoblarni qaysi modelniki ekanini bilmasdan baholaydi.
5. **6–7-kun.** Xarajatni hisoblab, qaror qiling.

Baholash varaqasi namunasi:

| Mezon | Tekshiruvchiga savol | Ball |
|---|---|---|
| Aniqlik | O‘ylab topilgan narx yoki shart yo‘qmi? | 0–5 |
| Til | O‘zbek va rus matni savodlimi? | 0–5 |
| Ko‘rsatma | Taqiq va ohangga rioya qildimi? | 0–5 |
| Tezlik | Javobni kutish maqbulmi? | 0–5 |
| Narx | Bir oylik ish qanchaga tushadi? | Summa |

Ishga tushirishdan oldin yana uch narsani aniqlang: so‘rovlar qayerda saqlanadi, modelni kim yangilaydi va server to‘xtasa nima qilinadi. Mijoz bilan ishlaydigan vazifada zaxira yo‘l bo‘lsin, masalan suhbatni menejerga o‘tkazish.

## Qaysi biznesga mos: tanlash jadvali

| Vaziyat | Tavsiya |
|---|---|
| Kichik do‘kon, post va javob matni | Tayyor chat xizmati |
| Mijoz ma’lumoti tashqariga chiqmasligi shart | Ochiq model o‘z serverida |
| Dasturchi bor, o‘z mahsulotiga AI qo‘shmoqchi | Ochiq model yoki API, sinab solishtiring |
| Jamoada texnik odam yo‘q | O‘z serverini kechiktiring |

Qurilma va xarajat tafsiloti uchun [lokal AI modellar](/blog/lokal-ai-modellar/) maqolasiga qarang.

## Ochiq modelni ishlatishda ko‘p uchraydigan xatolar

- **«Ochiq» so‘zini «cheklovsiz» deb tushunish.** Litsenziyada nom ko‘rsatish yoki foydalanish taqiqlari bo‘lishi mumkin.
- **Faqat uskuna narxini hisoblash.** Sozlash, yangilash va navbatchilik ham odam vaqtini oladi.
- **Juda katta model tanlash.** Oddiy javob yozishga kichik model yetishi mumkin, avval sinab ko‘ring.
- **Bir marta sozlab unutish.** Narx va shartlar o‘zgaradi, bilim bazasi eskiradi.

## Savol-javob

### Ochiq kodli AI bepulmi?
Modelni yuklab olish odatda pulsiz, ammo server, elektr, sozlash va qo‘llab-quvvatlash pul turadi.

### Ochiq model ma’lumotni xavfsiz saqlaydimi?
O‘z serveringizda internetsiz ishlasa, ma’lumot tashqariga ketmaydi. Uchinchi tomon hostingida esa shartlar boshqa bo‘ladi.

### Ochiq modelni tijoratda ishlatsa bo‘ladimi?
Litsenziyaga bog‘liq. Apache 2.0 va MIT keng ruxsat beradi, ayrim maxsus litsenziyalarda cheklov bor. Huquqshunos bilan tekshiring.

## Xulosa

Ochiq kodli AI nazorat va moslashuv beradi, evaziga texnik mas’uliyat so‘raydi. Litsenziyani o‘qing, kichik sinov o‘tkazing va xarajatni obuna bilan solishtiring. Lidlar va sotuvda AI qayerda foyda berishini bepul auditda ko‘rib chiqamiz.

## Shu mavzuda yana

- [Lokal AI modellar: biznesga qachon kerak va qancha turadi](/blog/lokal-ai-modellar/)
- [Ollama nima: o‘z kompyuteringizda AI, modellar va talablar](/blog/ollama-biznes-uchun/)
- [AI chatbot nima: qanday ishlaydi va biznesda qayerda kerak](/blog/chatbot-nima/)
