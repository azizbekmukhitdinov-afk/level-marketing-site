---
title: Inkrementallik va lift test: sotuv reklamasiz ham bo‘larmidi?
description: Inkrementallik nima: reklama haqiqatan qancha qo‘shimcha sotuv berganini holdout, geo test va platformalardagi lift test bilan qanday o‘lchash, formulalar va misol.
date: 2026-11-30
slug: inkrementallik-lift-test
type: article
tags: inkrementallik, lift test, reklama samaradorligi, atributsiya, target reklama
key: inkrementallik-lift-test
rubric: target
---

Inkrementallik — bu reklama tufayli paydo bo‘lgan, reklamasiz bo‘lmaydigan qo‘shimcha natija: ariza, sotuv yoki tushum. Kabinet «150 ta xarid» deydi, lekin ularning bir qismi baribir bo‘lardi: odam do‘koningizni allaqachon bilardi, o‘zi qaytib kelardi. Lift test esa reklama ko‘rsatilgan va ko‘rsatilmagan guruhlarni solishtirib, aynan shu farqni o‘lchaydi. Quyida formulalar, test turlari, platformalardagi imkoniyatlar va kichik biznes uchun amaliy usullarni ko‘rib chiqamiz.

## Atributsiya va inkrementallik: farqi nimada

Atributsiya savoli: «Bu sotuv qaysi reklamaga yoziladi?» Inkrementallik savoli: «Agar reklama bo‘lmaganida, bu sotuv bo‘larmidi?» Birinchisi kreditni taqsimlaydi, ikkinchisi sabab-oqibatni o‘lchaydi.

Har qanday atributsiya modeli — oxirgi bosish ham, [data-driven atributsiya](/blog/data-driven-atributsiya/) ham — reklama bilan aloqada bo‘lgan va keyin xarid qilgan odamlarni sanaydi. Muammo shundaki, reklama ko‘pincha xarid qilishga allaqachon tayyor odamlarga ko‘rsatiladi. Retargeting, brend qidiruvi, mavjud mijozlarga reklama — bular kabinetda eng yaxshi ROAS’ni ko‘rsatadi, chunki ular «issiq» auditoriyani ushlaydi. Ammo ularning qo‘shimcha ta’siri kichik bo‘lishi mumkin.

Atributsiya oynasi qanday ishlashi va nega kabinet sotuvlarni ko‘paytirib ko‘rsatishi haqida [Meta’dagi atributsiya oynasi maqolasida](/blog/meta-atributsiya-oynasi/) yozganmiz.

## Asosiy formulalar

| Ko‘rsatkich | Formula | Nimani ko‘rsatadi |
|---|---|---|
| Nazorat guruhi konversiyasi | Nazorat sotuvlari ÷ nazorat guruhi hajmi | Reklamasiz «tabiiy» daraja |
| Kutilgan sotuv (reklamasiz) | Test guruhi hajmi × nazorat konversiyasi | Test guruhida reklamasiz ham bo‘ladigan sotuvlar |
| Inkremental sotuvlar | Test sotuvlari − kutilgan sotuv | Reklama qo‘shgan sotuvlar |
| Lift, % | Inkremental sotuvlar ÷ kutilgan sotuv × 100 | Reklama natijani necha foiz oshirdi |
| iROAS | Inkremental tushum ÷ reklama xarajati | Haqiqiy qaytim |
| Inkremental sotuv narxi | Xarajat ÷ inkremental sotuvlar | Bitta qo‘shimcha mijoz narxi |

Kabinetdagi ROAS va iROAS o‘rtasidagi farq qanchalik katta bo‘lsa, reklama shunchalik ko‘p «baribir bo‘ladigan» sotuvlarni o‘ziga yozib olgan.

## Shartli misol: kosmetika internet-do‘koni retargetingi

Shartli misol. Kosmetika internet-do‘koni Instagram’da saytga kirganlar va mijozlar bazasiga retargeting yuritadi. Bir oylik xarajat — 30 mln so‘m, o‘rtacha chek — 300 ming so‘m. Kabinet atributsiya oynasi bo‘yicha 700 ta xaridni ko‘rsatadi: tushum 210 mln so‘m, ROAS = 7.

Do‘kon 200 ming kishilik auditoriyani tasodifiy bo‘ladi: 90% (180 ming) reklamani ko‘radi, 10% (20 ming) — nazorat guruhi, ularga reklama ko‘rsatilmaydi. Natija:

| | Test guruhi | Nazorat guruhi |
|---|---|---|
| Hajm | 180 000 | 20 000 |
| Xaridlar (sayt va CRM bo‘yicha) | 1 080 | 100 |
| Konversiya | 0,60% | 0,50% |

Hisob:

- Test guruhida reklamasiz kutilgan xaridlar: 180 000 × 0,50% = 900.
- Inkremental xaridlar: 1 080 − 900 = 180.
- Lift: 180 ÷ 900 = 20%.
- Inkremental tushum: 180 × 300 000 = 54 mln so‘m.
- iROAS: 54 ÷ 30 = 1,8 (kabinetdagi 7 o‘rniga).
- Marja 40% bo‘lsa, inkremental yalpi foyda 21,6 mln so‘m — bu 30 mln so‘m xarajatdan kam.

Xulosa: retargeting zararga ishlayapti, garchi kabinet ROAS 7 ni ko‘rsatsa ham. Yechim — auditoriyani toraytirish (masalan, faqat oxirgi 7 kunda savatga qo‘shganlar), chastotani kamaytirish, bo‘shagan byudjetni yangi auditoriyaga o‘tkazish va keyin yana test qilish. Foyda hisobi qanday qilinishini [ROMI maqolasida](/blog/romi-hisoblash/) ko‘rsatganmiz.

Eslatma: nazorat guruhida 100 ta xarid — bu kichik son, tasodifiy tebranish katta. Haqiqiy testda natija ishonchli bo‘lishi uchun guruhlar va muddat yetarli bo‘lishi kerak; aks holda «20% lift» aslida 5% ham, 35% ham bo‘lishi mumkin.

## Inkrementallikni o‘lchash usullari

| Usul | Qanday ishlaydi | Kimga mos | Zaif tomoni |
|---|---|---|---|
| Platformadagi konversiya lift testi | Platforma auditoriyani tasodifiy test va nazoratga bo‘ladi | Katta byudjet va ko‘p konversiyali akkauntlar | Kirish cheklangan, minimal talablar bor |
| Geo test | Bir hududlarda reklama yoqiladi, o‘xshash hududlarda o‘chiriladi | Bir nechta shahar yoki tumanda sotadigan biznes | Hududlar bir xil emas, kerakli hajm katta |
| CRM holdout | Mijozlar bazasining bir qismiga SMS, Telegram yoki retargeting yuborilmaydi | O‘z bazasi bor do‘kon, klinika, o‘quv markazi | Faqat bazaga ishlaydigan kanallar uchun |
| Yoqish/o‘chirish (vaqt bo‘yicha) | Kanal 2–4 hafta o‘chiriladi va oldingi davr bilan solishtiriladi | Hech narsa qilmaslikdan yaxshiroq | Mavsum, narx, raqobat aralashadi |

### Meta’da konversiya lift testi

Meta auditoriyani tasodifiy test va nazorat guruhlariga ajratadigan konversiya lift tadqiqotlariga ega. Biroq Meta dasturchilar hujjatida bu vosita hozircha cheklangan va kirish uchun Meta vakiliga murojaat qilish kerakligi aytilgan ([Meta for Developers](https://developers.facebook.com/docs/marketing-api/guides/lift-studies)). Amalda: Ads Manager’dagi «Eksperimentlar» bo‘limini oching va sizning akkauntingizda lift test varianti bor-yo‘qligini tekshiring. Yo‘q bo‘lsa, quyidagi geo yoki CRM holdout usullari qoladi.

### Google Ads’da Conversion Lift

Google Ads’da foydalanuvchilar asosidagi Conversion Lift Kampaniyalar → Eksperimentlar bo‘limidagi Lift tadqiqotlari orqali ishlaydi. Yordam markaziga ko‘ra u hamma akkauntlar uchun mavjud emas, oyiga kamida 1 000 ta kuzatilgan konversiya va kamida 5 000 AQSh dollari kampaniya byudjeti talab qilinadi; nazorat guruhi (holdback) 1% dan 50% gacha tanlanadi, test 14 kundan uzoq bo‘lishi tavsiya etiladi ([Google Ads yordami](https://support.google.com/google-ads/answer/12005564)). O‘zbekistondagi ko‘pchilik kichik akkauntlar bu chegaraga yetmaydi.

### Geo test va GeoLift

Geo testda reklama ba’zi hududlarda ishlaydi, boshqalarida yo‘q, keyin sotuvlar solishtiriladi. Meta’ning ochiq kodli GeoLift paketi (R tili) sintetik nazorat usuli bilan qaysi hududlarni test va nazorat qilish kerakligini tanlashga va natijani baholashga yordam beradi ([GeoLift, GitHub](https://github.com/facebookincubator/GeoLift)). Paket hujjatlarida 20 dan ortiq geo birlik va kamida 25 ta test oldi davri tavsiya qilinadi. O‘zbekistonda yuqori darajadagi hududlar 14 ta, shuning uchun amalda shaharlar yoki tumanlar bo‘yicha ishlash va uzoqroq tarixiy ma’lumot yig‘ish kerak bo‘ladi.

## Kichik biznes uchun amaliy reja

- **1.** Eng katta shubha tug‘diradigan kanalni tanlang: odatda retargeting, brend qidiruvi yoki mavjud mijozlarga xabarlar.
- **2.** Gipotezani yozing: «Retargeting bo‘lmasa, sotuvlar 20% dan ko‘p kamaymaydi». Gipotezani qanday yozish va baholash — [marketing gipotezalari](/blog/marketing-gipotezalari/) maqolasida.
- **3.** Nazorat guruhini tasodifiy tanlang: CRM’da telefon raqamining oxirgi raqami bo‘yicha, hududlar bo‘yicha yoki platforma vositasi bilan. «Eng yomon mijozlarni» nazoratga qo‘ymang.
- **4.** Natijani kabinetdan emas, CRM va kassadan o‘lchang: ikkala guruhda ham sotuvlar bir xil usulda sanalishi kerak.
- **5.** Testni kamida bitta to‘liq xarid siklicha, odatda 2–4 hafta yuriting va o‘rtada to‘xtatmang.
- **6.** iROAS’ni marja bilan solishtiring va qaror qabul qiling.

## Qaror qoidalari

| Natija | Talqin | Harakat |
|---|---|---|
| iROAS × marja > 1 | Kanal foyda keltiradi | Byudjetni bosqichma-bosqich oshiring va yana tekshiring |
| iROAS × marja ≈ 1 | Zararsizlik chegarasi | Auditoriya, chastota va taklifni optimallashtiring |
| iROAS × marja < 1 | Kanal asosan «baribir bo‘ladigan» sotuvlarni yozib oladi | Qisqartiring, byudjetni yangi auditoriyaga o‘tkazing |
| Lift statistik jihatdan noaniq | Test hajmi yetmadi | Muddatni uzaytiring yoki nazorat ulushini oshiring |

Byudjetni oshirishdan oldin aynan shunday tekshiruv o‘tkazish foydali: aks holda «nolni ko‘paytirish» xavfi bor — batafsil [byudjetni oshirishdan oldingi tekshiruvlar](/blog/reklama-byudjetini-oshirishdan-oldin/) haqida.

## Keng tarqalgan xatolar

- **Kabinet ROAS’ini iROAS deb o‘ylash.** Kabinet atributsiya qiladi, inkrementallikni o‘lchamaydi.
- **Nazorat guruhini tasodifiy tanlamaslik.** Masalan, faqat Toshkentni test, viloyatlarni nazorat qilish — bu ikki xil bozor.
- **Test vaqtida boshqa narsalarni o‘zgartirish.** Narx, aksiya yoki yangi kreativ natijani buzadi.
- **Juda kichik test.** Nazorat guruhida 20–30 ta sotuv bilan xulosa qilish tasodifni «topilma» deb qabul qilishga olib keladi.
- **Faqat bir marta test qilish.** Auditoriya va mavsum o‘zgaradi; asosiy kanallarni yarim yilda bir marta qayta tekshirish ma’qul.

## Savol-javob

### Lift test uchun qancha byudjet kerak?

Platforma testlari uchun minimal talablar bor (masalan, Google Conversion Lift uchun 5 000 dollar kampaniya byudjeti). CRM holdout yoki oddiy geo test uchun alohida byudjet kerak emas — siz shunchaki reklamaning bir qismini nazorat guruhiga ko‘rsatmaysiz.

### Nazorat guruhiga reklama ko‘rsatmaslik — bu yo‘qotilgan sotuv emasmi?

Qisqa muddatda bir qism sotuv yo‘qolishi mumkin. Ammo shu yo‘qotish evaziga siz yiliga millionlab so‘m sarflanayotgan kanal haqiqatan ishlayaptimi — bilib olasiz. Nazorat ulushini 10–20% bilan cheklash mumkin.

### Lift test va A/B test bir xil narsami?

Yo‘q. A/B test ikki variantni solishtiradi (qaysi kreativ yaxshiroq), lift test esa «reklama bor» va «reklama yo‘q» holatini solishtiradi. Farqi haqida [A/B va multivariant test](/blog/ab-va-multivariant-test/) maqolasida.

### Qaysi kanaldan boshlash kerak?

Kabinetda eng yaxshi ko‘rinadigan va eng «issiq» auditoriyaga ishlaydigan kanaldan: retargeting, brend qidiruvi, mijozlar bazasiga xabarlar. Ularning hisobotdagi va haqiqiy natijasi orasidagi farq odatda eng katta bo‘ladi.

## Xulosa

Inkrementallik reklama haqidagi eng halol savolga javob beradi: bu pul qo‘shimcha sotuv olib keldimi yoki baribir bo‘ladigan sotuvni o‘ziga yozib oldimi? Platformalardagi lift testlar hammaga ochiq emas, lekin CRM holdout va geo test kichik biznes uchun ham mumkin. Asosiy kanallaringiz qanchalik inkremental ekanini tekshirishni qayerdan boshlashni bilmasangiz, Level Marketing’ning bepul auditiga yoziling — test rejasini birga tuzamiz.

## Shu mavzuda yana

- [Data-driven atributsiya: Google Ads va GA4’da qanday ishlaydi](/blog/data-driven-atributsiya/)
- [A/B va multivariant test: qaysi birini qachon tanlash kerak](/blog/ab-va-multivariant-test/)
- [ROMI: marketing foyda keltiryaptimi, qanday hisoblash](/blog/romi-hisoblash/)
