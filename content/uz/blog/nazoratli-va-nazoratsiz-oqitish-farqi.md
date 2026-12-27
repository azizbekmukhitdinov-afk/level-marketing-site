---
title: Nazoratli va nazoratsiz o‘qitish farqi: misollar
description: Nazoratli va nazoratsiz o‘qitish farqi: belgilangan ma’lumot, klassifikatsiya va klasterlash, do‘kon misoli, tanlash jadvali va sifatni tekshirish.
date: 2026-12-27
slug: nazoratli-va-nazoratsiz-oqitish-farqi
type: article
tags: nazoratli o‘qitish, nazoratsiz o‘qitish, mashinaviy o‘qitish, ma’lumot tahlili
key: nazoratli-va-nazoratsiz-oqitish-farqi
rubric: biznes
cohort: biz3
---

Nazoratli o‘qitishda model to‘g‘ri javobi belgilangan misollardan o‘rganadi va yangi holat uchun javobni bashorat qiladi. Nazoratsiz o‘qitishda javob berilmaydi: algoritm ma’lumot ichidan o‘xshash guruhlar yoki yashirin tuzilmani o‘zi topadi. Birinchisi «bu nima bo‘ladi?», ikkinchisi «bu yerda nimalar bor?» degan savolga javob beradi.

## Ikki usulning asosiy farqi

Farq ma’lumotda belgi bor-yo‘qligida. [Google’ning mashinaviy o‘qitish kursida](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) nazoratli o‘qitish to‘g‘ri javobli ma’lumotdan bog‘lanish topishi, nazoratsiz o‘qitish esa belgilanmagan ma’lumotdagi qonuniyatlarni aniqlashi aytiladi.

| Mezon | Nazoratli | Nazoratsiz |
|---|---|---|
| Ma’lumot | javob (belgi) bor | belgi yo‘q |
| Maqsad | bashorat | guruhlash, tuzilma topish |
| Asosiy vazifalar | klassifikatsiya, regressiya | klasterlash |
| Sifatni o‘lchash | to‘g‘ri javob bilan solishtirish | qiyinroq, odam talqini kerak |
| Do‘konda misol | mijoz qaytadimi | mijozlar qanday guruhga bo‘linadi |

## Nazoratli o‘qitish: klassifikatsiya va regressiya

Javob turiga qarab ikki asosiy vazifa bor. **Klassifikatsiya** toifani tanlaydi: xat spammi, lid sifatlimi. **Regressiya** sonni bashorat qiladi: keyingi oyda qancha buyurtma, uy narxi qancha.

Ikkalasi uchun ham to‘g‘ri javoblar kerak. Belgilash qimmat va sekin bo‘lishi mumkin: 1 000 ta lidni «sotib oldi / olmadi» deb belgilash uchun CRM intizomi shart.

## Nazoratsiz o‘qitish: klasterlash va boshqalar

**Klasterlash** o‘xshash obyektlarni guruhlaydi: ko‘p, lekin arzon oladiganlar; kam, lekin qimmat oladiganlar. Guruhga nomni odam beradi. Yana bir vazifa — ko‘p belgini kamroq belgiga qisqartirish va g‘ayrioddiy yozuvlarni aniqlash.

Natija «to‘g‘ri» yoki «noto‘g‘ri» emas, foydali yoki foydasiz bo‘ladi: klasterlar bo‘yicha aksiya qilsangiz, sotuv o‘zgarishini o‘lchang.

## Level Marketing tajribasi: belgi CRM’dan keladi

Level Marketing — Toshkentdagi marketing agentligi. Kabinetlarimiz bo‘yicha lid formalari orqali ta’limda taxminan 92 000, B2B va ishlab chiqarishda taxminan 20 000 ariza kelgan (reklama raqamlari, sotuv emas). Ariza o‘zi javob belgisi emas: «sotib oldi» yoki «mos emas» degan yozuv sotuv jamoasidan kelishi kerak.

Maslahatimiz: har bir lidga CRM’da natija holatini qo‘ying va sababini yozing. O‘z CRM’imizdagi AI yordamchisi qo‘ng‘iroq qilinmagan lidlarni eslatadi — belgisiz qatorlar kamaysa, keyin har qanday tahlil ishonchli bo‘ladi. Lid yo‘lini birga tekshirishni istasangiz, [bepul auditga ariza bering](/ariza/).

Sotuvchiga holatni tanlash oson bo‘lsin: besh-olti tayyor variant yozilgan ro‘yxat erkin matndan ancha foydali, chunki keyin uni sanash va solishtirish mumkin.

## Do‘kon uchun misol

Shartli misol: Toshkentdagi bolalar kiyimi do‘konida 2 000 mijozning xaridlari bor.

**Nazoratsiz yo‘l:** xarid soni va o‘rtacha chek bo‘yicha klasterlash uch guruhni ko‘rsatadi.

| Guruh | Mijoz | Yiliga xarid | O‘rtacha chek |
|---|---|---|---|
| Doimiy | 300 | 8 | 180 000 so‘m |
| Mavsumiy | 700 | 3 | 250 000 so‘m |
| Bir martalik | 1 000 | 1 | 120 000 so‘m |

Yillik tushum ulushi: 300 × 8 × 180 000 = 432 mln; 700 × 3 × 250 000 = 525 mln; 1 000 × 1 × 120 000 = 120 mln so‘m.

**Nazoratli yo‘l:** o‘tgan yilgi ma’lumotda «qaytib keldi / kelmadi» belgisi bor. Model yangi mijoz qaytish ehtimolini beradi va menejer past ehtimollilarga taklif yuboradi.

## Qaysi birini tanlash kerak

Savolingiz aniq javobga ega bo‘lsa va tarixda javob yozilgan bo‘lsa — nazoratli. Javob yo‘q, ma’lumotni tushunmoqchi bo‘lsangiz — nazoratsiz. Ko‘pincha avval guruhlanadi, keyin har guruh uchun bashorat quriladi.

Kichik bazada murakkab model shart emas: Excel saralash va oddiy qoida ham foydali bo‘lishi mumkin.

## Boshqa turlar

Yarim nazoratli o‘qitishda ozgina belgilangan va ko‘p belgilanmagan ma’lumot birga ishlatiladi. Mustahkamlovchi o‘qitishda tizim harakat qilib, mukofot orqali o‘rganadi. [Chuqur o‘qitish](/blog/chuqur-oqitish-nima/) esa ko‘p qatlamli tarmoqlardan foydalanadi va har uch usulda ham uchraydi.

## Tez-tez uchraydigan xatolar

- Kam yoki bir tomonlama belgilangan ma’lumotdan katta xulosa chiqarish.
- Sinov ma’lumotini o‘qitishga qo‘shib yuborish: natija sun’iy yaxshi chiqadi.
- Klasterga nom berib, uni haqiqat deb qabul qilish.
- Shaxsiy ma’lumotni keraksiz yuklash.

## Sifat qanday tekshiriladi

Nazoratli modelda ma’lumot ikki qismga bo‘linadi: biri o‘qitishga, ikkinchisi sinovga. Sinov qismini model ko‘rmagan bo‘lishi shart. Shartli misol: 1 000 lidning 800 tasida o‘qitildi, 200 tasida sinaldi; 160 tasi to‘g‘ri chiqsa, aniqlik 160 ÷ 200 = 80 %.

Faqat aniqlikka qarash aldashi mumkin. Agar 200 liddan 180 tasi sotib olmasa, «hech kim olmaydi» deydigan model ham 90 % aniqlik ko‘rsatadi, lekin foydasiz. Shuning uchun «sotib oladiganlarning nechtasini topdi» degan ko‘rsatkichni ham hisoblang.

| 200 lid, 20 tasi sotib olgan | Model «oladi» dedi | Model «olmaydi» dedi |
|---|---|---|
| Aslida oldi | 14 | 6 |
| Aslida olmadi | 36 | 144 |

Bu holda aniqlik (14 + 144) ÷ 200 = 79 %, xaridorlarning 14 ÷ 20 = 70 % i topilgan, «oladi» deyilganlarning esa 14 ÷ 50 = 28 % i haqiqatan olgan.

## Nazoratsiz natijani qanday baholash

Klasterlarga to‘g‘ri javob yo‘q, shuning uchun savol boshqacha: guruhlar bir-biridan sezilarli farq qiladimi, ularning har biriga alohida harakat o‘ylab topish mumkinmi, keyingi oyda ham shunday guruhlar chiqadimi. Uchtadan biriga «yo‘q» bo‘lsa, guruhlar sonini yoki belgilarni o‘zgartirib ko‘ring.

## Kichik kompaniya nimadan boshlaydi

Bir yillik sotuvni keraksiz shaxsiy ma’lumotsiz bitta jadvalga chiqaring, takror va bo‘sh kataklarni tuzating. Keyin mijozlarni xarid soni va summasi bo‘yicha saralang.

## Natijani biznesga aylantirish

Har bir guruh yoki bashorat uchun bitta harakat yozing: kimga qo‘ng‘iroq, kimga eslatma, kimga hech narsa. Harakatsiz hisobot foyda keltirmaydi.

## Qayerdan boshlash

Avval CRM’dagi maydonlar to‘ldirilganini tekshiring: bo‘sh va noto‘g‘ri yozuvlar bilan har qanday usul xato beradi.

## Savol-javob

### Spam filtri qaysi usul?

Odatda nazoratli: xatlar «spam / spam emas» deb belgilangan.

### Nazoratsiz o‘qitishga belgi kerakmi?

Yo‘q, lekin natijani tushunish uchun odam kerak.

### Qaysi biri aniqroq?

Taqqoslab bo‘lmaydi: ular har xil savolga javob beradi.

### ChatGPT qaysi turga kiradi?

Katta til modellari bir necha usulni birlashtiradi: matndan o‘zi o‘rganish va odam namunalari bilan moslash.

## Xulosa

Belgi bor bo‘lsa bashorat qiling, yo‘q bo‘lsa guruhlab ko‘ring. Har ikkala yo‘lda natija sifati ma’lumot intizomiga bog‘liq. Kichik boshlang va natijani o‘lchang.

## Shu mavzuda yana

- [Mashinaviy o‘qitish nima: turlari va biznesda misollar](/blog/mashinaviy-oqitish-nima/)
- [Chuqur o‘qitish nima: deep learning oddiy tilda](/blog/chuqur-oqitish-nima/)
- [Neyron tarmoq nima: tuzilishi, turlari va oddiy misol](/blog/neyron-tarmoq-nima/)
