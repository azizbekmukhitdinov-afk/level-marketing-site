---
title: Amplitude nima va qanday ishlatiladi: analitika
description: Amplitude — mahsulot va sayt ichidagi harakatlarni kuzatadigan analitika xizmati. Bepul tarif limiti, hodisalar rejasi, voronka va retention misoli.
date: 2026-12-26
slug: amplitude-nima-va-qanday-ishlatiladi
type: article
tags: Amplitude, mahsulot analitikasi, retention, hodisalar
key: amplitude-nima-va-qanday-ishlatiladi
rubric: target
cohort: biz2
---

Amplitude — ilova yoki sayt ichida foydalanuvchi nima qilayotganini hodisalar asosida o‘rganadigan analitika xizmati. U voronka, qaytib kelish (retention), kohorta va sessiya yozuvini ko‘rsatadi. Kimlar kirganini emas, ular nima qilganini va qayerda to‘xtaganini bilmoqchi bo‘lgan jamoaga kerak.

## Amplitude nimani o‘lchaydi

Asos — hodisa: «ro‘yxatdan o‘tdi», «savatga qo‘shdi», «to‘ladi». Har hodisaga xususiyat qo‘shiladi, masalan mahsulot turi yoki kanal. Shu hodisalardan voronka, saqlanish va guruhlar quriladi. [Google Analytics 4](/blog/google-analytics-4/) ham hodisaga asoslanadi, ammo Amplitude mahsulot ichidagi xatti-harakat tahliliga yo‘naltirilgan.

## Tariflar va bepul limit

[Narxlar sahifasiga](https://amplitude.com/pricing) ko‘ra 2026-yil dekabr holatiga:

| Tarif | Narx | Asosiy limit |
|---|---|---|
| Free | bepul | oyiga 2 million hodisa, oyiga 10 000 sessiya yozuvi |
| Plus | 0 dollardan | birinchi 2 million hodisa bepul, 70 milliongacha |
| Growth va Enterprise | alohida kelishiladi | kengaytirilgan imkoniyatlar |

Free tarifida foydalanuvchi o‘rni soni cheklanmagan va karta so‘ralmaydi; Plus uchun karta kerak. Limit va narx o‘zgaradi, ro‘yxatdan o‘tishdan oldin tekshiring. 10 million dollardan kam moliya jalb qilgan va 20 kishidan kam startaplar uchun alohida dastur ham e’lon qilingan.

## Amplitude qanday ishlatiladi: boshlash

1. Akkaunt oching va loyiha yarating.
2. O‘lchanadigan 8–12 hodisani oldindan qog‘ozga yozing.
3. Dasturchi SDK yoki teg menejeri orqali hodisalarni ulaydi.
4. Test foydalanuvchisi bilan har hodisa yozilayotganini tekshiring.
5. Birinchi voronka va retention grafigini yarating.
6. Haftada bir marta natijani ko‘rib, bitta qaror qabul qiling.

## Hodisalar rejasi: tayyor shablon

| Hodisa | Qachon yoziladi | Xususiyat |
|---|---|---|
| `signup_completed` | ro‘yxat tugadi | manba, shahar |
| `product_viewed` | mahsulot ochildi | toifa, narx |
| `lead_submitted` | ariza yuborildi | xizmat |
| `payment_success` | to‘lov o‘tdi | summa, usul |

Nomlarni bir xil uslubda yozing va hujjatda saqlang. Telefon raqami, ism yoki pasport ma’lumotini hodisa xususiyati qilib yubormang.

## Level Marketing tajribasi: raqam qarorga olib kelsin

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25+ mutaxassis, 30+ brend, 200 dan ortiq loyiha. Ishni 6 bosqichda olib boramiz va oylik hisobotni mijozning ofisida shaxsan ko‘rsatamiz. O‘z CRM tizimimizda AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan arizalar haqida eslatadi.

Saboq: analitika faqat grafik emas. Meta lid-formalarida kabinetlarimiz bo‘yicha o‘rtacha lid narxi elektronika do‘konlarida 0,39 dollar, ko‘chmas mulkda 2,02 dollar (sayt hodisalari emas). Arzon arizaning keyin nima bo‘lishini faqat ichki hodisalar ko‘rsatadi. O‘lchashni birga rejalash uchun [bepul audit so‘rang](/ariza/).

Arizaga 30 daqiqa ichida javob berishni maqsad qilamiz, shuning uchun «ariza keldi» va «birinchi qo‘ng‘iroq bo‘ldi» hodisalarini alohida ko‘rish foydali: ular orasidagi vaqt sotuvga qancha ta’sir qilishini ko‘rsatadi. Qaror qabul qilinmaydigan grafikni doskadan olib tashlang.

## Voronka misoli

Misol (shartli): 1 000 foydalanuvchi ilovani ochdi, 400 tasi mahsulot ko‘rdi, 100 tasi savatga qo‘shdi, 30 tasi to‘ladi. Umumiy konversiya 3 %. Ko‘rishdan savatga o‘tish 25 %, savatdan to‘lovga 30 %. Agar to‘lov bosqichi 45 % ga chiqsa, 45 ta buyurtma bo‘ladi: 15 tasi qo‘shimcha. O‘rtacha chek 200 000 so‘m bo‘lsa, bu 3 000 000 so‘m.

## Retention nima ko‘rsatadi

Retention — foydalanuvchilarning necha foizi ma’lum vaqtdan keyin qaytganini ko‘rsatadi. 1-kun, 7-kun va 30-kunni alohida kuzating. Kanallar bo‘yicha kohorta solishtirilsa, arzon reklama qaytmaydigan foydalanuvchi keltirayotgani ko‘rinishi mumkin. Jadvalda qanday o‘qilishi: [kohorta tahlili](/blog/kogorta-tahlili/).

## Kimga kerak va kimga emas

Ilova, obuna xizmati yoki onlayn do‘koni bo‘lgan va haftada qaror qabul qiladigan jamoaga foydali. Oddiy vizitka sayti uchun Google Analytics yetarli. Hodisalarni ulaydigan odam bo‘lmasa, xizmat bo‘sh qoladi. Tanlashdan oldin uchta savol bering: qaysi qarorni kuzatamiz, kim hodisalarni saqlaydi, hisobotni kim o‘qiydi.

## Ma’lumot va maxfiylik

Foydalanuvchi ma’lumotini yig‘ishda shaxsiy ma’lumotlar qonunchiligi talablarini yurist bilan aniqlang, rozilikni ko‘rsating va keraksiz maydonlarni yubormang. Ma’lumot qayerda saqlanishini shartnoma bo‘yicha tekshiring.

## Birinchi oy rejasi

Birinchi haftada faqat asosiy yo‘lni ulang: kirish, asosiy harakat, ariza yoki to‘lov. Ikkinchi haftada har hodisani tekshirib, dublikat va noto‘g‘ri nomlarni tuzating. Uchinchi haftada bitta voronka va bitta retention grafigini doskaga chiqaring. To‘rtinchi haftada eng zaif bosqich uchun bitta o‘zgarish rejalashtiring va uni kuzating. Hodisalar ro‘yxati o‘sib ketsa, har biriga «bu qaysi savolga javob beradi» degan izoh yozing; javobi yo‘q hodisani o‘chiring. Jadvalni yangi xodim ham tushunadigan tilda yozing: ichki qisqartmalar keyin chalkashlik keltiradi.

## Ko‘p uchraydigan xatolar

| Xato | Oqibati | Qanday tuzatish |
|---|---|---|
| Hamma bosishni hodisa qilish | ma’lumot ko‘p, ma’no yo‘q | faqat qarorga aloqador hodisalar |
| Nomlar har xil yozilgan | bitta harakat ikkiga bo‘linadi | yagona nomlash qoidasi |
| Test trafigi aralashgan | konversiya noto‘g‘ri | test loyihasini alohida ochish |
| Mas’ul yo‘q | buzilgan hodisa sezilmaydi | oyiga bir marta tekshiruv |

Har yangi versiya chiqarilganda asosiy hodisalarni qayta sinang: dasturchi tugma nomini o‘zgartirsa, hisob jimgina to‘xtab qolishi mumkin. Grafikdagi keskin tushish ko‘pincha mijoz emas, o‘lchash muammosidan bo‘ladi. Shu sababli sanalar bo‘yicha o‘zgarishlar jurnalini yuriting.

## Alternativalar

Faqat sayt trafigi kerak bo‘lsa, Google Analytics 4 yetarli. Xatti-harakatni sahifada ko‘rish uchun issiqlik xaritasi va sessiya yozuvi vositalari bor. Juda kichik loyihada esa CRM va Google Sheets’dagi oddiy jadval ham birinchi savollarga javob beradi. Murakkab vositani faqat savol paydo bo‘lganda qo‘shing.

Natijani haftalik qisqa uchrashuvda muhokama qiling: marketolog manbalar, dasturchi hodisalar to‘g‘riligi uchun javob bersin.

Bir oyda bitta aniq savolga javob topish ham yaxshi natija.

## Savol-javob

### Amplitude bepulmi?
Free tarifi bor: oyiga 2 million hodisagacha.

### Google Analytics’dan farqi nima?
Amplitude mahsulot ichidagi xatti-harakat va qaytishga chuqurroq qaratilgan.

### Dasturchi kerakmi?
Ha, odatda hodisalarni ulash uchun.

### Kichik biznesga kerakmi?
Ilova yoki obuna bo‘lsa — ha, oddiy saytga shart emas.

## Xulosa

Amplitude foydalanuvchi yo‘lini hodisalar orqali ko‘rsatadi. Avval hodisalar rejasini tuzing, keyin ulang. O‘lchashni marketing bilan bog‘lashda [bepul audit](/ariza/) yordam beradi.

## Shu mavzuda yana

- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish](/blog/kogorta-tahlili/)
- [Google Tag Manager: teglar, triggerlar va xatolarsiz o‘rnatish](/blog/google-tag-manager/)
