---
title: SSL sertifikat nima: turlari, muddati va qanday o‘rnatiladi
description: SSL sertifikat nima: sayt va brauzer aloqasini shifrlaydi. DV, OV, EV farqi, bepul variant, 2026-yilgi muddat qoidalari va tekshirish ro‘yxati.
date: 2026-12-25
slug: ssl-sertifikat-nima
type: article
tags: SSL sertifikat, HTTPS, sayt xavfsizligi, hosting
key: ssl-sertifikat-nima
rubric: biznes
cohort: biz
---

SSL sertifikat — bu sayt manzili haqiqiyligini tasdiqlaydigan va brauzer bilan server o‘rtasidagi aloqani shifrlaydigan raqamli hujjat. U o‘rnatilgan saytning manzili https:// bilan boshlanadi. Hozir aslida TLS protokoli ishlatiladi, lekin «SSL» nomi odat bo‘lib qolgan.

## SSL nima uchun kerak

U forma orqali yuborilgan ism, telefon va parolni yo‘lda o‘qib bo‘lmaydigan qiladi va sayt almashtirilmaganini tekshirishga yordam beradi. Sertifikatsiz sahifani brauzer «Xavfsiz emas» deb belgilaydi, bu ishonchni kamaytiradi va arizalar yo‘qolishiga olib kelishi mumkin. Google ham HTTPS’ni reyting signallaridan biri sifatida e’lon qilgan.

## Sertifikat turlari

Farq tekshirish darajasida: shifrlash kuchi uchun to‘lamaysiz.

| Turi | Nima tekshiriladi | Kimga |
|---|---|---|
| DV | domen egaligi | blog, landing, kichik biznes |
| OV | tashkilot ham | kompaniya sayti |
| EV | kengaytirilgan tekshiruv | bank, yirik savdo |
| Wildcard | barcha subdomenlar | ko‘p subdomenli loyiha |

## Muddat qoidalari o‘zgardi

[CA/Browser Forum qarori](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/) bo‘yicha ommaviy sertifikatlarning maksimal muddati 2026-yil 15-martdan 200 kun, 2027-yildan 100 kun, 2029-yildan 47 kun. Shuning uchun qo‘lda yangilash o‘rniga avtomatik yangilashni yoqing (2026-yil dekabr holatiga).

## Bepul SSL qayerdan olinadi

[Let’s Encrypt](https://letsencrypt.org/docs/faq/) bepul DV sertifikat beradi, standart muddati 90 kun va uni avtomatik yangilash tavsiya etiladi. Ko‘p hosting panellari va [Cloudflare](/blog/cloudflare-biznes-uchun/) buni bir tugma bilan yoqadi.

## SSL qanday ishlaydi

Brauzer saytga ulanganda server sertifikatini ko‘rsatadi. Brauzer uni ishonchli markaz imzolaganmi, domen mos keladimi va muddati o‘tmaganmi tekshiradi. Keyin ikki tomon vaqtinchalik shifrlash kaliti bo‘yicha kelishadi va barcha ma’lumot shu kalit bilan yopiladi.

Sertifikatni beruvchi tashkilot sertifikatlash markazi (CA) deyiladi. Har kim o‘zi imzolagan sertifikat yaratishi mumkin, lekin brauzer unga ishonmaydi va ogohlantiradi. Ochiq sayt uchun doim tan olingan markaz sertifikatini ishlating.

## O‘rnatishdan keyin tekshirish

1. Sayt https:// bilan ochiladi.
2. http:// manzil https’ga yo‘naltiriladi.
3. Sahifada http orqali yuklanayotgan rasm yoki skript yo‘q.
4. www va www’siz variant ishlaydi.
5. Avtomatik yangilash yoqilgan.

Domen va hosting bo‘yicha asoslar [bu maqolada](/blog/domen-va-hosting-nima/). Sertifikat [serverga](/blog/server-nima/) o‘rnatiladi.

## Level Marketing tajribasi: reklama va ishonch

Level Marketing — Toshkentdagi agentlik. Biz Meta kabinetlarida 600 000 dollardan ortiq reklama byudjetini boshqarganmiz. Reklamadan sayt formasiga kelgan odam telefonini kiritishdan oldin manzil qatoriga ham qarashi mumkin, brauzer ogohlantirishi esa uni qaytaradi.

Lid formalari Meta ichida ochilsa ham, ko‘p odam keyin kompaniya saytini qidirib ko‘radi. Agar o‘sha paytda brauzer ogohlantirish chiqarsa, ariza qoldirgan odam qo‘ng‘iroqni ko‘tarmasligi mumkin. Shuning uchun faqat reklama sahifasini emas, asosiy saytni ham tekshirishni maslahat beramiz. Tekshiruvni reklama ishga tushadigan kuni ertalab takrorlang va natijani mas’ul odamga yuboring.

Maslahatimiz: kampaniyani yoqishdan oldin saytni telefondan oching, qulf belgisini va forma ishlashini tekshiring, sertifikat tugash sanasini kalendarga yozing. Sayt tayyorligini [bepul auditda ko‘rib chiqamiz](/ariza/).

Yana bir maslahat: domen, hosting va sertifikat kabinetlarining egasi kompaniya bo‘lsin. Pudratchi almashsa ham, yangilash huquqi sizda qoladi va sayt kutilmaganda ogohlantirish bilan ochilib qolmaydi.

## Ko‘p uchraydigan xatolar

| Xabar | Ehtimoliy sabab | Yechim |
|---|---|---|
| Muddati o‘tgan | avtomatik yangilash ishlamagan | qayta chiqarib, yangilashni yoqish |
| Nom mos emas | sertifikat boshqa domenga | www va subdomenni qo‘shish |
| Aralash kontent | rasm http orqali | havolalarni https’ga o‘tkazish |
| Ishonchsiz markaz | zanjir to‘liq emas | oraliq sertifikatni o‘rnatish |

## SSL va saytni himoya qilish

SSL faqat yo‘ldagi ma’lumotni yopadi. U zaif parolni, eski plaginni yoki o‘g‘irlangan admin akkauntni himoya qilmaydi. Shuning uchun yangilanish, zaxira va ikki bosqichli kirishni ham yo‘lga qo‘ying. Xodimlarga manzil qatoridagi domenni diqqat bilan o‘qishni o‘rgating: harfi bitta almashtirilgan soxta sayt ham qulf belgisi bilan ochiladi.

## Internet-do‘kon va to‘lov sahifasi

Onlayn to‘lov qabul qiladigan saytda HTTPS shart, lekin u karta ma’lumotini o‘zingiz saqlashingiz mumkin degani emas. To‘lovni to‘lov provayderining sahifasi yoki vidjeti orqali qabul qiling, karta raqamlarini saytingizga yig‘mang. Forma yonida ma’lumot nima uchun olinishini va kim bilan bog‘lanishni yozing. Sertifikat muddati tugashidan oldin eslatma oling: ba’zi monitoring xizmatlari buni avtomatik qiladi. Bitta mas’ul odam hosting xabarlarini o‘qib tursin, chunki yangilanish xatosi haqida ogohlantirish aynan o‘sha pochtaga keladi.

### Yillik tekshiruv jadvali

Har oyda bir marta asosiy sahifa va forma sahifasini ochib, ogohlantirish yo‘qligini ko‘ring. Har chorakda barcha subdomenlarni ro‘yxatdan o‘tkazing: sinov sayti yoki eski aksiya sahifasi ko‘pincha unutiladi va aynan unda sertifikat tugaydi. Yiliga bir marta domen, hosting va sertifikat to‘lovlarini, egalik huquqini va tiklash pochtasini tekshiring. Tiklash pochtasi sobiq xodimniki bo‘lib qolgan bo‘lsa, uni darhol almashtiring. Har tekshiruv natijasini sana bilan yozib qo‘ying: muammo chiqqanda oxirgi o‘zgarish qachon bo‘lganini tez topasiz.

Agar saytda bir nechta til yoki subdomen bo‘lsa, har birini alohida tekshiring: asosiy sahifa to‘g‘ri ishlasa ham, boshqa manzil eski sertifikatda qolgan bo‘lishi mumkin. Tekshiruvni boshqa tarmoqdan ham qiling.

## Sertifikatni brauzerda qanday tekshirish

O‘z saytingiz sertifikatini dasturchisiz ham ko‘rishingiz mumkin. Kompyuterdagi brauzerda manzil qatori yonidagi belgini bosing, ulanish xavfsizligi bo‘limiga kiring va sertifikat tafsilotlarini oching. Menyu nomlari brauzer versiyasiga qarab biroz farq qiladi.

| Maydon | Nimani ko‘rsatadi | Nima tekshiriladi |
|---|---|---|
| Kimga berilgan (Subject) | domen nomi | aynan sizning domeningizmi |
| Kim bergan (Issuer) | sertifikatlash markazi | tanish va kutilgan markazmi |
| Amal muddati | boshlanish va tugash sanasi | tugashiga qancha qoldi |
| Muqobil nomlar (SAN) | qamrab olingan domenlar | www va subdomenlar bormi |

Tugash sanasi yaqin, avtomatik yangilash esa yoqilgan bo‘lsa ham, bir necha kundan keyin sanani qayta ko‘ring: sana yangilanmagan bo‘lsa, zanjir ishlamayapti. Ko‘p uchraydigan sabablar — domen boshqa serverga ko‘chirilgan, DNS yozuvi o‘zgargan yoki hosting to‘lovi o‘tmay qolgan. Domenni ko‘chirishdan yoki CDN ulashdan keyin shu tekshiruvni albatta takrorlang. Natijani sana bilan yozib qo‘ying, keyingi safar nima o‘zgarganini solishtirasiz.

## Savol-javob

### SSL bor sayt xavfsizmi?

Aloqa shifrlangan degani, lekin sayt egasi halol degani emas. Firibgar sayt ham HTTPS ishlatishi mumkin.

### Pullik sertifikat shart emasmi?

Kichik saytga DV ko‘pincha yetadi. Tashkilot tasdig‘i kerak bo‘lsa, OV yoki EV.

### Sertifikat tugasa nima bo‘ladi?

Brauzer ogohlantirish ko‘rsatadi va foydalanuvchilar ketadi.

## Xulosa

SSL — har bir sayt uchun majburiy asos. Bepul variantdan foydalaning, yangilashni avtomatlashtiring va muddatni kuzating.

## Shu mavzuda yana

- [Server nima: turlari, vazifasi va biznesga qaysi biri](/blog/server-nima/)
- [Fishing nima: turlari, belgilari va himoyalanish yo‘llari](/blog/fishing-nima/)
- [Domen nima, hosting nima: farqi, .uz olish va yillik xarajat](/blog/domen-va-hosting-nima/)
