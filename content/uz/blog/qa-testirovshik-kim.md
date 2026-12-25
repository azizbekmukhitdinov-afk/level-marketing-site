---
title: QA testirovshik kim: vazifalari, test-keys va bag namunasi
description: QA testirovshik kim va nima ish qiladi: test turlari, test-keys hamda bag hisoboti namunasi, kerakli ko‘nikmalar, o‘rganish yo‘li va yollash maslahati.
date: 2026-12-25
slug: qa-testirovshik-kim
type: article
tags: QA testirovshik, testlash, IT kasblar, test-keys
key: qa-testirovshik-kim
rubric: biznes
cohort: biz
---

QA testirovshik — bu sayt, ilova yoki tizim foydalanuvchiga yetib borishidan oldin xatolarni topadigan va mahsulot sifatini nazorat qiladigan mutaxassis. U talablarni o‘qiydi, sinov rejasini tuzadi, dasturni ataylab «sindirib» ko‘radi va topilgan nuqsonni dasturchi tushunadigan qilib yozadi. QA — inglizcha quality assurance, ya’ni sifatni ta’minlash.

## QA testirovshik nima ish qiladi

Ish faqat tugma bosishdan iborat emas. Asosiy vazifalar:

- talab va maketni o‘qib, noaniq joylarni oldindan so‘rash;
- test-keys va tekshiruv ro‘yxati yozish;
- yangi funksiyani va eski funksiyalarning buzilmaganini tekshirish;
- topilgan xatoni qayd qilish va tuzatilgach qayta sinash;
- turli telefon, brauzer va internet tezligida ko‘rish;
- chiqarishga tayyorlik haqida xulosa berish.

Yaxshi testirovshik «ishlayapti» bilan cheklanmaydi: foydalanuvchi xato raqam kiritsa, internet uzilsa yoki tugmani ikki marta bossa nima bo‘lishini ham tekshiradi.

## Test turlari

| Turi | Nimani tekshiradi | Misol |
|---|---|---|
| Funksional | funksiya talab bo‘yicha ishlashi | buyurtma yaratiladimi |
| Regression | eski qism buzilmaganmi | yangilanishdan keyin kirish |
| Smoke | eng asosiy yo‘l | ochilish, forma, to‘lov |
| Qulaylik | odam tushunadimi | tugma joyi va matni |
| Yuklama | ko‘p foydalanuvchida barqarorlik | aksiya kuni |
| Xavfsizlik | ruxsatsiz kirish | boshqa odamning buyurtmasi ko‘rinmasin |

Qo‘lda testlash (manual) va avtomatlashtirilgan testlash (automation) bir-birini almashtirmaydi. Avtotest takrorlanadigan yo‘llarni tez tekshiradi, odam esa kutilmagan holatlarni sezadi.

## Test-keys namunasi

Shartli misol — Toshkentdagi internet do‘kon buyurtma formasi.

| Qadam | Ma’lumot | Kutilgan natija |
|---|---|---|
| Telefon maydonini bo‘sh qoldirish | — | tushunarli izoh chiqadi |
| Kam raqam kiritish | +998 90 123 | forma yuborilmaydi |
| To‘g‘ri raqam | +998 90 123 45 67 | tasdiq sahifasi |
| Tugmani ikki marta bosish | to‘g‘ri ma’lumot | bitta buyurtma yaratiladi |
| Internetni uzib yuborish | to‘g‘ri ma’lumot | xato xabari, ma’lumot saqlanadi |

Bunday ro‘yxatni har yangilanishdan oldin qayta o‘tish mumkin.

## Level Marketing tajribasi: reklama arizasi yo‘lini sinash

Level Marketing — Toshkentdagi 3 yillik marketing agentligi. Biz Meta kabinetlarida 600 000 dollardan ortiq reklama byudjetini boshqarganmiz. Reklamadan kelgan ariza yo‘lidagi bitta nosozlik sarflangan pulni bekorga ketkazadi, shuning uchun kampaniyani yoqishdan oldin yo‘lni testirovshik kabi o‘tishni maslahat beramiz.

Amaliy ro‘yxat: reklamani telefonda ochish, formani to‘ldirish, ariza CRM yoki jadvalga tushganini va mas’ul xabar olganini tekshirish. Bizda lidga 30 daqiqada javob berish qoidasi bor, shu sababli bildirishnoma kechiksa, buni ham xato deb hisoblash kerak. CRM tizimimizdagi AI yordamchi qo‘ng‘iroqsiz qolgan lidlarni eslatadi, ammo u to‘g‘ri sozlangan yo‘lni almashtirmaydi.

Arizalaringiz yo‘qolmayotganini birga tekshirish uchun [bepul auditga yoziling](/ariza/). Tekshiruvni har kampaniya boshlanishidan va saytdagi har o‘zgarishdan keyin takrorlang.

## Bag hisoboti qanday yoziladi

Quyidagi shablonni ko‘chirib oling:

1. **Sarlavha:** «Buyurtma tugmasi ikki marta bosilsa, ikkita buyurtma yaratiladi».
2. **Muhit:** telefon modeli, brauzer, versiya.
3. **Qadamlar:** raqam bilan, birma-bir.
4. **Kutilgan natija:** bitta buyurtma.
5. **Haqiqiy natija:** ikkita buyurtma.
6. **Dalil:** skrinshot yoki video.
7. **Daraja:** jiddiy, o‘rta yoki kichik.

Daraja xatoning biznesga zarariga qarab belgilanadi: to‘lovni buzadigan nuqson imlo xatosidan muhimroq.

## Kerakli ko‘nikmalar va o‘rganish

Diqqat, sabr, aniq yozish va savol berish odati asosiy. Texnik tomondan veb qanday ishlashi, brauzer asboblari, API so‘rovlari, oddiy SQL va Git foydali. Avtomatlashtirishga o‘tish uchun bitta dasturlash tili va test vositasi kerak bo‘ladi.

Boshlash yo‘li: test-keys yozishni o‘rganing, o‘zingiz foydalanadigan ilovada xatolarni hujjatlashtiring, portfolio qiling. Vositalar bo‘yicha qo‘shimcha: [testirovshik uchun sun’iy intellekt](/blog/testirovshik-uchun-suniy-intellekt/). Daromad tajriba, avtomatlashtirish darajasi va loyihaga bog‘liq; joriy vakansiyalarni bir xil talablar bilan solishtiring.

## Kompaniya testirovshikni qachon oladi

Agar har yangilanishdan keyin mijozlardan shikoyat kelsa, to‘lov yoki buyurtma yo‘li ko‘p o‘zgarsa yoki dasturchi o‘zi yozganini o‘zi tekshirishga majbur bo‘lsa, alohida odam kerak. Kichik loyihada boshida egasi yoki menejer yuqoridagi ro‘yxat bilan tekshirishi mumkin. Vakansiya namunasi: «Sayt va ilovani sinash, test-keys yuritish, bag hisoboti, chiqarishdan oldin xulosa».

## Testirovshik bilan ishlash tartibi

Eng ko‘p vaqt tushunmovchilikka ketadi, shuning uchun uch narsani oldindan kelishing. Birinchidan, «tayyor» degani nima: asosiy yo‘llar tekshirilgan va jiddiy xato qolmagan. Ikkinchidan, xatolar qayerda yoziladi: bitta jadval yoki vazifalar tizimi, chat emas. Uchinchidan, kim qaysi xatoni hozir tuzatishni, qaysinisini keyinga qoldirishni hal qiladi.

| Daraja | Misol | Qachon tuzatiladi |
|---|---|---|
| Jiddiy | to‘lov o‘tmaydi | darhol |
| O‘rta | filtr noto‘g‘ri saralaydi | keyingi chiqarishda |
| Kichik | tugma biroz siljigan | navbat bilan |

Testirovshik mahsulotni to‘xtatish huquqiga ega emas, lekin xavfni aniq aytishi kerak. Yakuniy qarorni mahsulot egasi qabul qiladi va nimani bilib turib chiqarayotganini yozib qo‘yadi.

## Kichik biznes uchun oylik tekshiruv

Alohida mutaxassis bo‘lmasa ham, oyiga bir marta yarim soat ajrating: saytni telefonda oching, sinov arizasi yuboring, telefon raqamini bosib ko‘ring, xarita va ijtimoiy tarmoq havolalarini tekshiring, narx va manzil eskirmaganini ko‘ring. Topilganlarni sana bilan yozib boring va keyingi oyda yopilganini tekshiring.

## Savol-javob

### QA testirovshik bo‘lish uchun dasturlash shartmi?

Qo‘lda testlashni boshlash uchun shart emas, avtomatlashtirish uchun kerak.

### Testirovshik barcha xatoni topadimi?

Yo‘q. Sinov xatoni kamaytiradi, lekin yo‘qligini isbotlamaydi.

### QA va testlash bir xilmi?

Testlash — tekshirish ishi, QA esa sifatni jarayon darajasida ta’minlash.

### Sun’iy intellekt testirovshikni almashtiradimi?

U test-keys qoralamasini tezlashtiradi, ammo nimani sinash va natijani baholash odamda qoladi.

## Xulosa

QA testirovshik mijozdan oldin xatoni topadi. Kichik biznes ham eng muhim yo‘l uchun tekshiruv ro‘yxatini yuritsa, ko‘p muammoning oldini oladi. Ariza yo‘lini [bepul auditda](/ariza/) ko‘rib chiqamiz.

## Shu mavzuda yana

- [Dasturchi kim: vazifalari, yo‘nalishlar va buyurtma berish](/blog/dasturchi-kim/)
- [Testirovshik uchun sun’iy intellekt: test-keys, bag va avtotest](/blog/testirovshik-uchun-suniy-intellekt/)
- [DevOps injener kim: vazifalari, CI/CD va qachon kerak](/blog/devops-injener-kim/)
