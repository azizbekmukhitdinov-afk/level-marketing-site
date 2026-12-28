---
title: Let’s Encrypt nima va qanday ishlatiladi: bepul SSL
description: Let’s Encrypt — saytga bepul SSL sertifikat beradigan markaz: hosting yoki Certbot orqali ulash, muddatlar o‘zgarishi, xatolar va tekshirish ro‘yxati.
date: 2026-12-26
slug: lets-encrypt-nima-va-qanday-ishlatiladi
type: article
tags: Let’s Encrypt, SSL, HTTPS, hosting
key: lets-encrypt-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Let’s Encrypt — saytlarga bepul SSL/TLS sertifikat beradigan notijorat sertifikatlash markazi. Sertifikat brauzer va server orasidagi ma’lumotni shifrlaydi, manzil https:// bilan boshlanadi. Ko‘pincha uni hosting paneli avtomatik o‘rnatadi, o‘z serveringizda esa Certbot kabi dastur yordamida olasiz va avtomatik yangilaysiz.

## Let’s Encrypt nima beradi va nima bermaydi

[Rasmiy savol-javobga](https://letsencrypt.org/docs/faq/) ko‘ra markaz sertifikatlarni bepul beradi va domen egaligini tekshiradigan (DV) sertifikatlar bilan ishlaydi; tashkilot (OV) va kengaytirilgan (EV) sertifikatlarni bermaydi.

| Narsa | Let’s Encrypt |
|---|---|
| Narx | Bepul |
| Tekshiruv | Faqat domen |
| Kompaniya nomi sertifikatda | Yo‘q |
| Avtomatik yangilash | Ha, ACME orqali |
| Saytni hujumdan himoya | Bu vazifasi emas |

Qulf belgisi sayt halol ekanini anglatmaydi: u faqat ulanish shifrlanganini ko‘rsatadi.

## Muddat: 90 kundan 45 kunga

Muddatlar qisqarmoqda, avtomatik yangilash zarur. Markaz [2026-yil oktabr e’lonida](https://letsencrypt.org/2026/10/07/64-day-certs) shunday jadval bergan: 2027-yil 10-fevraldan standart muddat 64 kun, 2028-yilda esa 45 kun. Hozir standart 90 kun; 6 kunlik qisqa sertifikatlar ham bor.

Amaliy xulosa: qo‘lda, taqvimga yozib yangilash usulidan voz keching. Muddatning taxminan uchdan ikki qismi o‘tganda yangilaydigan avtomatika qo‘ying va qattiq yozilgan «60 kun» kabi raqamlarni skriptdan olib tashlang.

## SSL, TLS va HTTPS: farqi nima

Uchalasi bir zanjir. TLS — ulanishni shifrlaydigan protokol, SSL uning eskirgan avvalgi nomi, lekin odatda hozir ham «SSL sertifikat» deb aytiladi. HTTPS — TLS ustida ishlaydigan sayt manzili. Sertifikat esa serverning shu domenga egaligini tasdiqlaydigan fayl: unda domen nomi, amal qilish sanalari va uni bergan markaz yozilgan. Brauzer sertifikatni tekshiradi, keyin kalitlar almashiladi va ma’lumot shifrlanib yuboriladi. Shifrlash yo‘lda o‘qib olishdan himoya qiladi, serverdagi zaifliklardan emas.

## Level Marketing tajribasi: reklama sahifasi uchun HTTPS

Level Marketing — Toshkentdagi marketing agentligi, 25 dan ortiq mutaxassis bilan 200 dan ko‘p loyihada ishlagan. Reklama qilgan saytingizga kirgan odam brauzerda «xavfsiz emas» ogohlantirishini ko‘rsa, forma to‘ldirmaydi: reklama puli bekorga ketadi.

Maslahat: kampaniya ishga tushishidan oldin beshta narsani tekshiring — HTTPS ochiladimi, http manzil avtomatik yo‘naltiriladimi, sertifikat muddati, telefonda sahifa va forma yuborilishi. Lid kelgach 30 daqiqa ichida javob berishni ham nazorat qiling. Ta’lim sohasida reklama kabinetlarimizda o‘rtacha lid narxi taxminan $1,59 bo‘lgan: har bir yo‘qolgan forma pul. Saytingiz va reklamangizni birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

Sodda qoida: sinov so‘rovini bir kishi telefondan yuborsin, boshqasi uni qabul qilib tasdiqlasin — shunda butun zanjir tekshiriladi. Tekshiruv natijasini sanasi bilan yozib qo‘yish keyingi nosozlikni tez topishga yordam beradi.

## Hosting orqali ulash

Ko‘p foydalanuvchiga shu yo‘l yetadi. [Rasmiy boshlash qo‘llanmasi](https://letsencrypt.org/getting-started/) ham avval hosting provayderingiz sertifikatni o‘zi boshqaradimi, shuni aniqlashni tavsiya qiladi.

1. Hosting panelida SSL bo‘limini qidiring.
2. Domeningiz shu serverga yo‘naltirilganini tekshiring.
3. Let’s Encrypt sertifikatini yoqing.
4. http’dan https’ga yo‘naltirishni sozlang.
5. Sahifadagi eski http rasmlar va skriptlarni almashtiring.

[cPanel](/blog/cpanel-biznes-uchun/) yoki [Cloudflare](/blog/cloudflare-biznes-uchun/) ishlatsangiz, ularning SSL sozlamalarini ham ko‘ring.

## O‘z serverida Certbot bilan

Buyruq satriga kirish huquqi bo‘lsa, rasmiy tavsiya — Certbot. U veb-server turiga qarab ko‘rsatma beradi. Bitta misol Nginx uchun (domenlar shartli):

```
sudo certbot --nginx -d example.uz -d www.example.uz
```

Keyin yangilashni sinab ko‘ring:

```
sudo certbot renew --dry-run
```

Wildcard (barcha subdomen) sertifikati DNS orqali tasdiqlashni talab qiladi. Ishchi serverda tajriba qilishdan oldin staging muhitidan foydalaning, chunki urinishlar soni cheklangan.

## Ko‘p uchraydigan xatolar

| Belgi | Sabab | Nima qilinadi |
|---|---|---|
| Tasdiqlash o‘tmadi | DNS boshqa serverga qaragan | A yozuvini tekshiring |
| Aralash kontent | Sahifada http havolalar | Https’ga almashtiring |
| Muddat o‘tgan | Yangilash ishlamagan | Cron yoki timerni tekshiring |
| Brauzer nomuvofiqlik yozadi | Sertifikatda domen yo‘q | www va asosiy domenni qo‘shing |

Sertifikat yaroqlilik sanasini haftada bir ko‘rib turadigan monitoring qo‘ying.

## Qachon pulli sertifikat o‘ylash mumkin

Tashkilot nomi ko‘rsatilgan sertifikat talab qilinsa (masalan, tender yoki hamkor sharti), Let’s Encrypt mos kelmaydi. Do‘kon yoki lending uchun esa bepul DV sertifikat odatda kifoya. Domen tanlash bo‘yicha [qo‘llanmani](/blog/domen-tanlash/) ham ko‘ring.

## Kichik do‘kon sayti uchun oylik tekshiruv

Sertifikat o‘rnatilgani bilan ish tugamaydi. Quyidagi ro‘yxatni oyiga bir marta o‘tkazing:

- sayt telefondan ochilganda brauzer ogohlantirmaydimi;
- sertifikat tugash sanasi kamida 20 kun keyinmi;
- to‘lov va forma sahifalari https’da ishlaydimi;
- www va www’siz manzil bir xil sahifaga boradimi;
- zaxira nusxa olinganmi va uni tiklab ko‘rganmisiz.

Shartli misol: sertifikat muddati 90 kun bo‘lsa, taxminan 60-kuni yangilanishi kerak. 75-kunga kelib yangilanmagan bo‘lsa, avtomatika ishlamayapti — hosting yordamiga yozing.

## Hosting bilan gaplashishda so‘raydigan savollar

Provayderga aniq savol bering: Let’s Encrypt’ni o‘zingiz o‘rnatasizmi va yangilaysizmi; bir nechta domen uchun narx o‘zgaradimi; yangilanmasa, xabar berasizmi; DNS kimda boshqariladi. Javoblarni yozib qo‘ying. Sayt egasi domen va hosting hisoblariga o‘zi kira olishi shart: ular faqat frilanserda bo‘lsa, sertifikat muammosida siz hech narsa qila olmaysiz.

## HTTPS SEO va ishonchga qanday ta’sir qiladi

Qidiruv tizimlari xavfsiz ulanishni ijobiy signal sifatida ko‘radi, lekin o‘zi yuqori o‘rin bermaydi. Asosiy foyda — odam formaga ma’lumot kiritishdan cho‘chimaydi. Sertifikat o‘rnatgach, sitemap va reklama havolalarini ham https’ga yangilang, aks holda keraksiz yo‘naltirishlar paydo bo‘ladi.

## Sayt allaqachon xato ko‘rsatsa

Avval ogohlantirish matnini o‘qing: muddat tugaganmi, nom mos kelmaydimi yoki zanjir noma’lummi. Tashrif buyuruvchilarga «baribir davom eting» deb maslahat bermang. Sertifikatni tuzating, ta’mir vaqtida esa so‘rovlarni telefon yoki messenjer orqali qabul qiling.

## Savol-javob

### Let’s Encrypt haqiqatan bepulmi

Ha, markaz sertifikat uchun haq olmasligini yozgan. Hosting xizmati alohida to‘lanadi.

### Sertifikat qancha vaqtga beriladi

Hozir standart 90 kun, 2027-yilda 64, 2028-yilda 45 kunga qisqaradi.

### .uz domen uchun ishlaydimi

Domen egaligi tekshirilsa, ishlaydi.

### IP manzil uchun sertifikat bormi

2026-yil yanvaridan qisqa muddatli IP sertifikatlari mavjud.

## Xulosa

Let’s Encrypt kichik biznes sayti uchun HTTPS’ni bepul va avtomatik qiladi. Asosiy vazifa: sertifikatni ulash emas, uni to‘xtovsiz yangilanadigan qilish va muddatni nazorat qilish.

## Shu mavzuda yana

- [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/)
- [cPanel nima: hosting paneli, kirish va 8 ta kerakli bo‘lim](/blog/cpanel-biznes-uchun/)
- [Domen tanlash: .uz yoki .com, nom va egalik qoidalari](/blog/domen-tanlash/)
