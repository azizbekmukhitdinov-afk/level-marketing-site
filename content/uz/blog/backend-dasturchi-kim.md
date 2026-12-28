---
title: Backend dasturchi kim: vazifalari, API va ma’lumotlar bazasi
description: Backend dasturchi kim va nima ish qiladi: server mantig‘i, ma’lumotlar bazasi, API misoli, xavfsizlik ro‘yxati, frontenddan farqi va buyurtma tartibi.
date: 2026-12-25
slug: backend-dasturchi-kim
type: article
tags: backend, dasturchi, server, kasblar
key: backend-dasturchi-kim
rubric: biznes
cohort: biz
---

Backend dasturchi — bu sayt yoki ilovaning ko‘rinmaydigan qismini yaratadigan mutaxassis: server mantig‘i, ma’lumotlar bazasi, to‘lov, hisoblar va boshqa xizmatlar bilan ulanish. Foydalanuvchi tugmani bosganda nima saqlanishi, kimga ruxsat berilishi va qaysi javob qaytishi backendda hal bo‘ladi. U ishonchlilik va xavfsizlik uchun javob beradi.

## Backend dasturchi nima ish qiladi

Asosiy vazifalar:

- ma’lumotlar bazasi tuzilmasini loyihalash;
- API yozish — ilova va server o‘rtasidagi aloqa;
- ro‘yxatdan o‘tish, rol va ruxsatlar;
- to‘lov, SMS, CRM kabi xizmatlarni ulash;
- zaxira nusxa va xato jurnali;
- yuk ortganda tizim ishlashini ta’minlash.

## API misoli

API — dasturlar bir-biri bilan gaplashadigan tartib. Shartli misol: ilova yangi arizani serverga yuboradi.

| Qadam | Nima bo‘ladi |
|---|---|
| So‘rov | ilova ism va telefonni yuboradi |
| Tekshiruv | server maydon to‘liqligini ko‘radi |
| Saqlash | ariza bazaga yoziladi |
| Xabar | mas’ulga bildirishnoma ketadi |
| Javob | ilovaga «qabul qilindi» qaytadi |

Qaysidir qadam buzilsa, foydalanuvchi nima ko‘rishi ham oldindan yozilsin. Integratsiyalar haqida [AI API biznes uchun](/blog/ai-api-biznes-uchun/) maqolasida ham o‘qish mumkin.

## Ma’lumotlar bazasi: oddiy namuna

Shartli misol: arizalar tizimida uchta jadval bo‘lishi mumkin.

| Jadval | Maydonlar | Vazifa |
|---|---|---|
| Mijozlar | ism, telefon, manba | bir odam bir marta yoziladi |
| Arizalar | mijoz, sana, holat, mas’ul | har so‘rov tarixi |
| Qo‘ng‘iroqlar | ariza, vaqt, natija | nima gaplashilgani |

Telefon raqami bir xil formatda saqlansa, takroriy mijozlar aralashib ketmaydi. Holat qiymatlarini oldindan kelishing: yangi, bog‘lanildi, uchrashuv, to‘lov, rad. Erkin matn bilan yozilgan holatni keyin hisoblab bo‘lmaydi.

## Level Marketing tajribasi: arizani yo‘qotmaslik backend vazifasi
Toshkentdagi 3 yillik agentligimizda 25 dan ortiq mutaxassis ishlaydi, 200 dan ko‘p loyihada ishlaganmiz. O‘z CRM’imizda qo‘ng‘iroq sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlar haqida eslatadigan AI yordamchi bor. Buning ortida oddiy talab: ariza bazaga yozilishi, egasi belgilanishi va holati o‘zgarmasa eslatma chiqishi kerak. Backend dasturchiga shu uchta shartni topshiriqqa qo‘shishni maslahat beramiz. Bizda lidga javob 30 daqiqa ichida beriladi, bunday qoida dasturda eslatma sifatida ham aks etishi mumkin. Reklama arizalari tizimingizga to‘g‘ri kelayotganini birga tekshirish uchun [bepul auditga yoziling](/ariza/).

Yana bir tavsiya: manba maydonini ariza tushgan paytning o‘zida avtomatik to‘ldiring, keyin qo‘lda tiklash qiyin. Texnik tizim o‘zi sotmaydi, lekin arizaning yo‘qolmasligini ta’minlaydi.

## Xavfsizlik ro‘yxati

| Savol | Kutilgan javob |
|---|---|
| Parollar qanday saqlanadi | ochiq matnda emas, xeshlangan |
| Kim nimani ko‘radi | rol bo‘yicha cheklangan |
| Zaxira nusxa | muntazam va tiklash sinalgan |
| Xato xabari | foydalanuvchiga maxfiy ma’lumot chiqmaydi |
| Kirish kalitlari | kodda ochiq turmaydi |

Buyurtmachi texnik bo‘lmasa ham, shu savollarni so‘rashi mumkin. Shaxsiy ma’lumot bilan ishlashda amaldagi talablarni mutaxassis bilan tekshiring.

## Frontend bilan farq

| Jihat | Backend | Frontend |
|---|---|---|
| Ko‘rinadimi | yo‘q | ha |
| Ishlaydi | serverda | brauzerda |
| Xavf | ma’lumot sizishi | noqulaylik |

[Frontend dasturchi kim](/blog/frontend-dasturchi-kim/) maqolasi interfeys tomonini ko‘rsatadi.

## Qanday o‘rganish

Bitta til (masalan, Python, JavaScript, Java, PHP yoki Go), SQL, HTTP asoslari va Git. Boshlash uchun arizalarni saqlaydigan kichik dastur yozing: qo‘shish, ro‘yxat, o‘chirish, keyin ro‘yxatdan o‘tish. Har xatoni jurnalga yozishni odat qiling.

## Buyurtma va daromad

Topshiriqda foydalanuvchi rollari, ma’lumot turlari, ulanadigan xizmatlar va kutiladigan yuk yozilsin. Kod, baza va server hisoblari egaligini kelishing. Daromad tajriba, texnologiya va loyiha murakkabligiga bog‘liq; joriy vakansiyalarni solishtiring. Nomzoddan oxirgi loyihasida nima buzilganini va qanday tuzatganini so‘rang: javob tajribani yaxshi ko‘rsatadi.

## Tizim ishga tushgandan keyin

Backend bir marta yozilib qolmaydi. Server yangilanishi, kutubxonalar xavfsizligi, baza hajmi va to‘lov xizmatlaridagi o‘zgarishlar kuzatib borilishi kerak. Shuning uchun shartnomada qo‘llab-quvvatlash muddati, javob vaqti va narxi alohida yozilsin. Xato yuz berganda kim va qanday xabar beradi — buni ham oldindan kelishing. Hujjat topshirilsin: tizim tuzilmasi, ulanishlar va zaxiradan tiklash yo‘riqnomasi. Hujjat yo‘q bo‘lsa, dasturchi almashganda hamma narsani qaytadan o‘rganishga to‘g‘ri keladi.

## Nosozlikka tayyorgarlik

Server bir kun ishlamay qolsa, biznes nima qiladi? Bu savolga javob topshiriqda bo‘lsin. Minimal reja: zaxira nusxa har kuni va boshqa joyda saqlanadi; tiklash vaqti-vaqti bilan sinab ko‘riladi; xato haqida dasturchiga avtomatik xabar boradi; to‘lov va SMS xizmati javob bermasa, ariza yo‘qolmaydi va keyin qayta yuboriladi.

Yuklama ham rejalanadi: aksiya kuni odatdagidan bir necha barobar ko‘p ariza kelishi mumkin. Dasturchidan aksiyadan oldin sinov o‘tkazishni so‘rang va natijani ko‘ring. Kirish kalitlari xodim ketganda almashtiriladi.

## Nomzodga beriladigan savollar

Texnik bo‘lmagan buyurtmachi ham quyidagilarni so‘ray oladi: shunga o‘xshash tizim qurganmisiz va u hozir ishlayaptimi; ma’lumot bazasi zaxirasini qanday va qayerda saqlaysiz; to‘lov xizmati javob bermasa nima bo‘ladi; bizning hisoblar kimning nomiga ochiladi; siz ketsangiz, boshqa dasturchi nimani o‘qib ishni davom ettiradi.

Javob aniq misol bilan bo‘lishi kerak. «Hammasi xavfsiz» degan umumiy gap yetmaydi. Javoblarni yozib oling va shartnomaga kiriting. Kichik sinov vazifasi sifatida ariza qabul qilib, ro‘yxat ko‘rsatadigan API so‘rang: kod tushunarli yozilgan va xato holatlari o‘ylanganligi shundan ko‘rinadi.

Vazifani topshirishda hujjatni ham talab qiling.

## Savol-javob

### Backend dasturchi sayt dizaynini qiladimi?

Odatda yo‘q, bu frontend va dizayner ishi.

### API nima uchun kerak?

U ilova, sayt va boshqa xizmatlar o‘rtasida ma’lumot almashish imkonini beradi.

### Kichik saytga backend kerakmi?

Ariza formasi uchun tayyor xizmat yetishi mumkin; hisob, to‘lov yoki murakkab mantiq bo‘lsa kerak.

## Xulosa

Backend dasturchi ma’lumot va mantiqning qo‘riqchisi. Topshiriqda rol, ulanish va xavfsizlik savollarini yozing. Ariza yo‘lini [bepul auditda](/ariza/) tekshiramiz.

## Shu mavzuda yana

- [Frontend dasturchi kim: vazifalari va tekshiruv](/blog/frontend-dasturchi-kim/)
- [Dasturchi kim: vazifalari, yo‘nalishlar va buyurtma berish](/blog/dasturchi-kim/)
- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
