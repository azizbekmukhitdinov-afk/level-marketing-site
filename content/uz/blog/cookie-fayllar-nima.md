---
title: Cookie fayllar nima: turlari, xavfi va qanday o‘chiriladi
description: Cookie fayllar nima: saytning brauzerda saqlaydigan kichik yozuvi. Turlari, reklama bilan bog‘liqligi, o‘chirish yo‘li va sayt egasi uchun ro‘yxat.
date: 2026-12-25
slug: cookie-fayllar-nima
type: article
tags: cookie, brauzer, maxfiylik, veb-analitika
key: cookie-fayllar-nima
rubric: biznes
cohort: biz
---

Cookie fayllar — bu sayt brauzeringizda saqlab qo‘yadigan kichik matnli yozuvlar. Ular orqali sayt sizni keyingi sahifada yoki keyingi tashrifda taniydi: savatchadagi tovar, tanlangan til va tizimga kirganingiz saqlanib qoladi. Cookie dastur emas va virus emas, lekin u haqingizda ma’lumot yig‘ishda ishlatilishi mumkin.

## Cookie qanday ishlaydi

Siz saytni birinchi marta ochganingizda server javob bilan birga kichik yozuv yuboradi: nomi, qiymati, qaysi domenga tegishli ekani va amal qilish muddati. Brauzer uni saqlaydi va o‘sha saytga keyingi so‘rov yuborganda qaytarib beradi. Shu sababli sahifadan sahifaga o‘tganingizda qayta parol kiritmaysiz. Bu tartib internet standartida, ya’ni [RFC 6265](https://datatracker.ietf.org/doc/html/rfc6265) hujjatida tasvirlangan.

Yozuv odatda kichik va uni faqat o‘z domeni o‘qiy oladi. Bir sayt boshqa saytning cookie’sini ko‘ra olmaydi. Kompyuteringizdagi fayllarni cookie o‘qiy olmaydi.

## Cookie turlari

Turlari kim qo‘yishiga va qancha saqlanishiga qarab farqlanadi.

| Turi | Nima qiladi | Misol |
|---|---|---|
| Sessiya | brauzer yopilguncha saqlanadi | tizimga kirish |
| Doimiy | belgilangan sanagacha | tanlangan til |
| Birinchi tomon | siz ochgan sayt qo‘yadi | savatcha |
| Uchinchi tomon | boshqa domen qo‘yadi | reklama kuzatuvi |
| Zarur | sayt ishlashi uchun | xavfsizlik tekshiruvi |
| Analitik va marketing | tashrif va reklamani o‘lchaydi | statistika, retargeting |

## Uchinchi tomon cookie va reklama

Uchinchi tomon cookie’si sizni turli saytlarda tanishga xizmat qiladi va reklama uchun ishlatiladi. Brauzerlar unga har xil munosabatda. [Safari ularni standart holatda bloklaydi](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/), Google esa 2025-yilda [Chrome’da mavjud tanlovni saqlab qolishini](https://privacysandbox.com/news/privacy-sandbox-next-steps/) e’lon qilgan, ya’ni foydalanuvchi sozlamadan o‘zi o‘chiradi (2026-yil dekabr holatiga). Inkognito rejimida Chrome ularni bloklaydi.

Reklama beruvchi uchun xulosa: faqat brauzer cookie’siga suyangan o‘lchov to‘liq emas. Shuning uchun serverdan ma’lumot yuborish ham qo‘llanadi: [Meta Pixel va Conversions API](/blog/meta-pixel-conversions-api/).

## Cookie nima uchun kerak

Kundalik misollar: onlayn do‘kon savatchani eslab qoladi, bank kabineti sizni bir necha daqiqa tanib turadi, yangiliklar sayti tanlagan tilingizda ochiladi. Analitika tizimlari esa nechta odam qaytib kelganini va qaysi sahifadan chiqib ketganini hisoblaydi. Cookie bo‘lmasa, har bosishda o‘zingizni yangi mehmon sifatida ko‘rsatgan bo‘lar edingiz.

## Level Marketing tajribasi: o‘lchov va haqiqiy lid

Level Marketing — Toshkentdagi agentlik. Biz Meta kabinetlarida 600 000 dollardan ortiq reklama byudjetini boshqarganmiz. Kabinet ko‘rsatgan konversiya va sotuv bo‘limidagi arizalar soni bir xil bo‘lmasligi mumkin, chunki brauzer cheklovlari, ikki qurilma va qo‘ng‘iroq orqali kelgan mijozlar o‘lchovni buzadi.

Cheklovlar sababli ba’zi konversiyalar kabinetda ko‘rinmay qolishi mumkin, shu bois bitta raqamga qarab reklamani o‘chirmang. Lid formasi ishlatilsa, ariza cookie’ga bog‘liq bo‘lmagan holda Meta ichida yoziladi: bunday kampaniyani sayt kampaniyasi bilan taqqoslashda shu farqni hisobga oling. Oylik hisobotda ikkala manbani alohida qatorda ko‘rsating.

Maslahatimiz: qaror qabul qilishda faqat saytdagi statistikaga emas, CRM’dagi ariza va sotuvga tayaning. Har bir arizaga manba belgisini yozing va oyiga bir marta kabinet bilan CRM sonini solishtiring. Shu yerda katta farq ko‘rsangiz, sozlamani tekshirish kerak. O‘lchov zanjiringizni [bepul auditda ko‘rib chiqamiz](/ariza/).

## Cookie fayllarni qanday o‘chirish

Chrome’da: Sozlamalar, so‘ng Maxfiylik va xavfsizlik, keyin «Ko‘rish ma’lumotlarini o‘chirish» bo‘limida cookie belgisini tanlang. Safari’da sozlamalardagi maxfiylik bo‘limida sayt ma’lumotlarini boshqarasiz. O‘chirgandan keyin saytlarga qayta kirishingiz kerak bo‘ladi va tanlangan sozlamalar yo‘qoladi.

Bitta saytga tegishli cookie’ni manzil qatoridagi belgi orqali alohida tozalash ham mumkin. Umumiy kompyuterda ishlagandan so‘ng akkauntdan chiqing.

## Cookie xavfli emasmi

O‘z-o‘zidan xavfli emas. Xavf o‘g‘irlanganda paydo bo‘ladi: sessiya cookie’si qo‘lga tushsa, boshqa odam akkauntingizga parolsiz kirishi mumkin. Buning oldini olish uchun noma’lum kengaytma va dasturlarni o‘rnatmang, [fishing](/blog/fishing-nima/) havolalaridan ehtiyot bo‘ling va [ikki bosqichli himoyani](/blog/ikki-bosqichli-autentifikatsiya-nima/) yoqing.

## Sayt egasi uchun ro‘yxat

- Saytda qaysi cookie ishlatilayotganini yozib chiqing.
- Keraksiz skript va piksellarni olib tashlang.
- Maxfiylik sahifasida nima yig‘ilishi va nima uchunligini oddiy tilda yozing.
- Rozilik talab qilinadigan auditoriya (masalan, Yevropa) bilan ishlasangiz, tegishli qonunni yurist bilan tekshiring.
- Forma orqali olingan ma’lumotni himoyalang: [mijoz ma’lumotlari qoidalari](/blog/mijozlar-bazasi-shaxsiy-malumotlar/).

Cookie bannerida rad etish ham qabul qilish kabi oson bo‘lsin. Aldovchi tugmalar ishonchni buzadi.

## Cookie bilan bog‘liq atamalar

Kesh — sahifa fayllarining mahalliy nusxasi. LocalStorage — brauzerdagi boshqa xotira, sayt u yerga ko‘proq ma’lumot yozishi mumkin va u har so‘rovda serverga yuborilmaydi. Piksel — sahifadagi kichik kod, foydalanuvchi harakatini reklama tizimiga yuboradi. UTM belgisi esa havoladagi yorliq bo‘lib, tashrif qaysi reklamadan kelganini ko‘rsatadi. Bular ko‘pincha birga ishlaydi, lekin bir xil narsa emas.

Sayt egasi uchun amaliy farq: cookie’ni foydalanuvchi o‘chirishi mumkin, CRM’dagi ariza esa qoladi. Shuning uchun manba belgisini arizaning o‘zida saqlash ishonchliroq. Forma yuborilganda UTM qiymatlarini yashirin maydonlarga yozib yuborish shunga xizmat qiladi.

## Cookie ro‘yxati namunasi

Sayt egasi birinchi navbatda saytida aslida nima yozilayotganini bilishi kerak. Brauzerning dasturchi vositalarida (Application yoki Storage bo‘limi) cookie nomlari, domeni va muddati ko‘rinadi. Ularni shunday jadvalga ko‘chiring.

| Nomi | Kim qo‘yadi | Maqsadi | Muddati | Turi |
|---|---|---|---|---|
| session_id | o‘z saytimiz | tizimga kirishni ushlab turish | brauzer yopilguncha | zarur |
| lang | o‘z saytimiz | tanlangan til | 1 yil | qulaylik |
| _ga | Google Analytics | tashrifni o‘lchash | xizmat sozlamasiga ko‘ra | analitik |
| _fbp | Meta Pixel | reklama o‘lchovi | xizmat sozlamasiga ko‘ra | marketing |

Birinchi ikki qator shartli misol, _ga va _fbp esa keng tarqalgan nomlar. Ro‘yxatda egasini hech kim bilmaydigan yozuv chiqsa, u odatda eski skript yoki o‘chirilmagan plagindan qoladi. Uni olib tashlash sahifani yengillashtiradi va keraksiz ma’lumot yig‘ilishini to‘xtatadi. Yangi reklama pikseli yoki chat vidjeti qo‘shilganda jadvalni yangilang, maxfiylik sahifasidagi matn ham shunga mos bo‘lsin. Tekshiruvni toza brauzer profilida qiling: shaxsiy kengaytmalaringiz natijaga aralashmaydi.

## Savol-javob

### Cookie o‘chirilsa parollar ham yo‘qoladimi?

Saqlangan parollar alohida joyda turadi, lekin tizimdan chiqib ketasiz.

### Cookie va kesh farqi nima?

Kesh sahifa fayllarini tez ochish uchun saqlaydi, cookie esa sizni va sozlamalaringizni eslab qoladi.

### Cookie’ni bloklasam nima bo‘ladi?

Ba’zi saytlarda kirish va savatcha ishlamay qoladi.

### Reklama meni nega kuzatadi?

Ko‘pincha cookie, piksel va akkaunt ma’lumotlari asosida [retargeting](/blog/retargeting-qanday-ishlaydi/) ishlaydi.

## Xulosa

Cookie saytni qulay qiladigan oddiy yozuv. Foydalanuvchi uni sozlamadan boshqaradi, sayt egasi esa nima yig‘ayotganini aniq bilishi va halol aytishi kerak.

## Shu mavzuda yana

- [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/)
- [Retargeting: sotib olmaganlarni qanday qaytarish mumkin](/blog/retargeting-qanday-ishlaydi/)
- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
