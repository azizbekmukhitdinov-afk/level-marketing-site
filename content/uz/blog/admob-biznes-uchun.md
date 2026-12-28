---
title: AdMob nima: ilovadan daromad, eCPM hisobi va to‘lov chegarasi
description: Google AdMob nima, reklama formatlari, eCPM va fill rate bo‘yicha 5 000 DAU uchun shartli hisob, to‘lov chegarasi va AdMob bilan Google Ads farqi.
date: 2026-12-13
slug: admob-biznes-uchun
type: article
tags: AdMob, ilova monetizatsiyasi, eCPM, mobil ilova, Google
key: admob-biznes-uchun
rubric: biznes
---

AdMob — Google’ning mobil ilovalar uchun reklama platformasi: ilova egasi o‘z ilovasida banner, interstitial yoki rewarded kabi reklamalarni ko‘rsatib daromad oladi. Bu AdSense’ning ilova uchun varianti, lekin Google Ads’dagi o‘rnatish kampaniyalari bilan adashtirmang: AdMob’da siz reklamadan pul olasiz, Google Ads’da esa o‘rnatish uchun pul to‘laysiz.

## AdMob nima va kim chiqargan

AdMob’ni Google ishlab chiqaradi. Ilovangizga SDK ulanadi, reklama beruvchilar auksionda raqobatlashadi va g‘olibning reklamasi ekranda chiqadi. Daromad ko‘rsatishlar soni, reklama formati va foydalanuvchilar joylashuviga bog‘liq. Google’ning rasmiy [AdMob sahifasi](https://admob.google.com/home/) va yordam markazi shartlarni, formatlarni va to‘lovlarni tushuntiradi.

Ilova yo‘q bo‘lsa, AdMob sizga kerak emas. Telegram bot yoki oddiy sayt uchun boshqa yo‘llar bor: [mobil ilova uchun neyroset](/blog/mobil-ilova-uchun-neyroset/) maqolasida ilova yasash variantlari tushuntirilgan.

## AdMob reklama formatlari: banner, interstitial, rewarded, native, app open

Google’ning [reklama formatlari sahifasiga](https://support.google.com/admob/answer/6128738) ko‘ra beshta asosiy format bor:

| Format | Qanday ko‘rinadi | Qayerga mos |
|---|---|---|
| Banner | ekranning tepasi yoki pastidagi tasma | oddiy utilitalar |
| Interstitial | tabiiy uzilishlarda (masalan, daraja tugaganda) to‘liq ekranli reklama | o‘yinlar |
| Rewarded | foydalanuvchi mukofot evaziga ixtiyoriy tomosha qiladi | o‘yin, premium funksiya |
| Native | ilova dizayniga moslangan, kontent ichidagi reklama | lentalar, ro‘yxatlar |
| App open | ilova ochilganda yoki qaytganda chiqadi | tez-tez ochiladigan ilova |

Bundan tashqari rewarded interstitial (beta) formati ham bor: u mukofotli, lekin foydalanuvchi ixtiyoriy rozilik bermaydi. Beta holati o‘zgarib turadi, shuning uchun yordam sahifasini tekshiring.

Qoida: reklamani foydalanuvchi harakatining oxiriga qo‘ying, o‘rtasiga emas. Buyurtma berayotgan paytda chiqqan to‘liq ekranli reklama sotuvni yo‘qotadi.

## eCPM va fill rate: 5 000 DAU uchun shartli hisob

eCPM — 1000 ko‘rsatish uchun daromad. Fill rate — reklama so‘rovlarining qancha qismiga reklama topilgani. DAU — kunlik faol foydalanuvchilar. Formulalar:

- ko‘rsatishlar = DAU × foydalanuvchiga ko‘rsatish soni × fill rate;
- daromad = ko‘rsatishlar / 1000 × eCPM.

Shartli misol (raqamlar o‘ylab topilgan, tadqiqot emas; 1 dollar = 12 000 so‘m):

| Ko‘rsatkich | Qiymat |
|---|---|
| DAU | 5 000 |
| Reklama so‘rovi: foydalanuvchiga kuniga | 3 |
| So‘rovlar kuniga | 15 000 |
| Fill rate | 85 % |
| Ko‘rsatishlar kuniga | 12 750 |
| eCPM (aralash, shartli) | $2 |
| Kunlik daromad | ≈ $25,5 |
| Oylik daromad | ≈ $765 ≈ 9,2 mln so‘m |

Bu ko‘rsatkichlar bitta ilova uchun ham juda farq qiladi: eCPM mamlakat, format va fasl bo‘yicha keskin o‘zgaradi. Hisob ikki narsani ko‘rsatadi: daromad foydalanuvchi soniga to‘g‘ri proporsional va u mukofot evaziga kam. Bitta foydalanuvchi kuniga bor-yo‘g‘i $0,005 keltiradi, ya’ni reklama foydalanuvchini yo‘qotish evaziga bo‘lmasligi kerak.

## Mediation: bir nechta reklama manbasi

Mediation — AdMob’ning bir nechta reklama tarmog‘ini bitta so‘rov ichida raqobatlashtirish imkoniyati. Rasmiy sahifalarda bidding va waterfall usullari tasvirlangan (ular ad sources jadvallarida ko‘rsatilgan). Foydasi: fill rate va eCPM oshishi mumkin. Xavfi: har bir qo‘shimcha SDK ilovani og‘irlashtiradi va maxfiylik siyosatini murakkablashtiradi. Boshlang‘ich bosqichda faqat AdMob’ning o‘zi bilan boshlang.

## AdMob siyosati: yaroqsiz trafik, o‘z reklamangizni bosish, bolalar ilovalari

Google siyosatiga ko‘ra yaroqsiz trafik — bu o‘z reklamangizni bosish, boshqalarni bosishga undash yoki bot trafik. Test paytida o‘z reklamangizni bosmang: Google test reklama bloklarini taqdim etadi. Ilova bolalarga mo‘ljallangan bo‘lsa, AdMob’ning bolalar va maxfiylik bo‘yicha siyosatini o‘qing: bunday ilovalarga qo‘shimcha cheklovlar qo‘yiladi. Ilovani tayyorlashda [Google Play Console](/blog/google-play-console-biznes-uchun/) talablarini ham hisobga oling.

## AdMob to‘lov chegarasi va O‘zbekistonda mavjudligi

[AdMob mavjudlik sahifasi](https://support.google.com/admob/answer/16451422) ro‘yxatida O‘zbekiston Yevropa, Yaqin Sharq va Afrika (EMEA) mintaqasida ko‘rsatilgan, ya’ni ro‘yxatdan o‘tish mumkin. [Cheklovlar sahifasiga](https://support.google.com/admob/answer/6163675) ko‘ra AdMob Qrim, Kuba, DXR va LXR deb ataluvchi hududlar, Eron va Shimoliy Koreyada mavjud emas.

[To‘lov chegarasi sahifasida](https://support.google.com/admob/answer/2772208) AQSh dollari uchun chegara $100 va evro uchun €70. So‘m (UZS) jadvalda ko‘rsatilmagan, shuning uchun hisob valyutasi va chegarani o‘z kabinetingizda tekshiring. Ro‘yxatdan o‘tishda yashash mamlakatini tanlaysiz va keyin uni o‘zgartirib bo‘lmaydi (rasmiy yo‘riqnomaga ko‘ra). To‘lov usullari bo‘yicha Google’ning [umumiy to‘lov jadvalida](https://support.google.com/admob/answer/1714397) O‘zbekiston uchun chek va bank o‘tkazmasi «Yes», EFT va Hyperwallet «No» ekani belgilangan; jadval AdSense va YouTube hisoblari uchun berilgan, AdMob uchun o‘z kabinetingizdagi variantlarni tekshiring. Soliq masalalari uchun buxgalter yoki soliq.uz’ga murojaat qiling. To‘lov tushishiga kafolat yo‘q.

## AdMob va Google Ads ilova kampaniyalari: farqi

| | AdMob | Google Ads ilova kampaniyasi |
|---|---|---|
| Sizning rolingiz | reklamani ilovangizda ko‘rsatasiz | reklama beruvchisiz |
| Pul | olasiz | to‘laysiz |
| Maqsad | ilovadan daromad | o‘rnatishlar va harakatlar |
| Ko‘rsatkich | eCPM, fill rate | CPI, ROAS |

O‘rnatish narxi haqida: [CPI nima](/blog/cpi-nima/). Qaysi platforma sizga mosligi: [Google Ads yoki Meta Ads](/blog/google-ads-yoki-meta-ads/).

## Level Marketing tajribasi: o‘rnatishdan oldin foydalanuvchining narxi

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 200 dan ortiq loyiha, $700 000 dan ko‘p reklama byudjeti. AdMob daromadi foydalanuvchi soniga bog‘liq bo‘lgani uchun, ilova egasi uchun asosiy savol — foydalanuvchini qancha turadigan qilib olib kelish. Biz o‘z reklama kabinetlarimizda kuzatganlarimiz asosida bir nechta qoidani aytamiz.

Birinchi qoida: lid yoki o‘rnatish narxini bitta raqamga ishonmay, o‘lchang. Biz o‘z reklama videolarimizdan taxminan 3 000 tasini matnga aylantirib, hook rate (dastlabki soniyalarda to‘xtab qolish), hold rate (oxirigacha ko‘rish) va lid narxini solishtirdik. Siz ham o‘rnatish videosini ana shu uch ko‘rsatkich bo‘yicha taqqoslang.

Ikkinchi qoida: Toshkent bilan butun mamlakat farq qiladi. Reklama kabinetlarimiz bo‘yicha ko‘pchilik nishada faqat Toshkent auditoriyasi qimmatroq (masalan, kurslar $1,58 va $0,55). Ilova uchun ham auditoriyani avvaliga kengroq oling, keyin toraytiring.

Uchinchi qoida: o‘rnatish — hali daromad emas. Reklama raqamlari (lid narxi — Meta kabinetlarimiz bo‘yicha o‘rtacha, masalan elektronika do‘konlarida $0,39, ta’limda $1,59) sotuv emas. Ilovada ham o‘rnatishdan keyingi harakatni kuzating; qanday kuzatish haqida [Firebase](/blog/firebase-biznes-uchun/) maqolasiga qarang.

Ish tartibimiz 6 qadam: brif, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. Ilovangizning reklama rejasini birga ko‘rib chiqamiz: [bepul audit uchun ariza qoldiring](/ariza/).

## 3 holat: yetkazib berish ilovasi, o‘yin, utilita

**1. Yetkazib berish ilovasi.** Asosiy daromad — buyurtma komissiyasi. Buyurtma jarayonida interstitial reklama chiqarish xavfli: foydalanuvchi savatdan chiqib ketadi. Agar baribir reklama kerak bo‘lsa, buyurtma tugagach, «rahmat» ekranidagi native yoki kichik banner variantini sinab ko‘ring va buyurtma sonining o‘zgarishini kuzating. Ko‘p hollarda daromad yo‘qotishdan kam bo‘ladi.

**2. O‘yin.** Eng mos format — rewarded: foydalanuvchi qo‘shimcha hayot yoki bonus uchun ixtiyoriy tomosha qiladi. Interstitial’ni daraja tugaganda ishlating, 2–3 daraja bir marta. Reklama ko‘pligi o‘chirib tashlashga olib keladi.

**3. Utilita (kalkulyator, konvertor, QR skaner).** Foydalanuvchi qisqa muddat ishlatadi, shuning uchun banner va app open ilova ochilganda mos. Bu yerda DAU katta bo‘lishi kerak, aks holda summa kam.

## AdMob’ni ulash: asosiy qadamlar

1. Google hisobi bilan AdMob’ga kiring va yashash mamlakatingizni tanlang (keyin o‘zgartirib bo‘lmaydi).
2. Ilovangizni qo‘shing: Android yoki iOS, paket nomi bilan.
3. Reklama bloki (ad unit) yarating: har bir format va joy uchun alohida.
4. Ilova kodiga SDK va blok identifikatorini qo‘shing; sinov paytida faqat Google’ning test bloklaridan foydalaning.
5. Ilovani do‘konga yuklashdan oldin maxfiylik siyosatini yangilang va foydalanuvchi rozilik oynasini sozlang.
6. Birinchi haftada ko‘rsatishlar, fill rate va eCPM’ni kuzating va ilovaning o‘chirilish ko‘rsatkichi bilan solishtiring.

## Eng ko‘p uchraydigan xatolar

| Xato | Oqibati | Nima qilish kerak |
|---|---|---|
| Reklamani tugma yonida joylash | tasodifiy bosishlar, akkaunt cheklanishi | tugmadan uzoqroq joylash |
| Test o‘rniga jonli reklamani bosish | yaroqsiz trafik | test bloklaridan foydalanish |
| Har ekranda interstitial | foydalanuvchi ilovani o‘chiradi | 2–3 harakatda bir marta |
| Kichik DAU bilan katta daromad kutish | umidsizlik | avval hisob qilish |
| Maxfiylik siyosati yo‘q | do‘kondan rad etilish | siyosatni yozish |

## Ilova yaratishdan oldin: monetizatsiya rejasi

Reklama — daromadning yagona usuli emas. Variantlar: obuna, bir martalik to‘lov, ilova ichidagi xaridlar yoki ilova asosiy biznesingizga mijoz olib kelishi. Kichik biznes uchun ko‘pincha oxirgisi foydaliroq: ilova buyurtmani osonlashtiradi va reklama yo‘q. Ilova narxi va muqobillari: [FlutterFlow nima](/blog/flutterflow-biznes-uchun/).

## Xulosa

AdMob — katta foydalanuvchi bazasi bor ilovalar uchun vosita; kichik auditoriyada daromad minimal bo‘ladi, ammo foydalanuvchi tajribasiga zarar katta. Ilovangiz uchun o‘rnatish va daromad rejasini baholamoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Savol-javob

### AdMob nima?

Google’ning mobil ilovalar uchun reklama platformasi: ilova egasi reklama ko‘rsatib daromad oladi.

### O‘zbekistonda AdMob ishlaydimi?

AdMob mavjudlik sahifasida O‘zbekiston ro‘yxatda ko‘rsatilgan. To‘lov va chegara shartlarini o‘z kabinetingizda tekshiring.

### eCPM nima?

1000 ko‘rsatish uchun daromad. Formula: daromad / ko‘rsatishlar × 1000.

### AdMob bilan Google Ads farqi nimada?

AdMob’da siz ilovangizda reklama ko‘rsatib pul olasiz, Google Ads’da o‘rnatish yoki mijoz olish uchun pul to‘laysiz.

## Shu mavzuda yana

- [Google Play Console nima: akkaunt, $25 to‘lov va test talabi](/blog/google-play-console-biznes-uchun/)
- [Firebase nima: Spark va Blaze narxi, push-xabar va analitika](/blog/firebase-biznes-uchun/)
- [CPI nima: ilova o‘rnatilishi narxi va undan keyingi metrikalar](/blog/cpi-nima/)
