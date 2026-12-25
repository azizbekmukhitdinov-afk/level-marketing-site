---
title: Pareto tamoyili nima: 80/20 qoidasi va so‘mda misol
description: Pareto tamoyili nima, 80/20 qoidasi mijoz, mahsulot va reklamada qanday tekshiriladi: so‘mda to‘ldirilgan jadval, formula va qarorlar ro‘yxati.
date: 2026-12-25
slug: pareto-tamoyili-nima
type: article
tags: Pareto tamoyili, 80/20 qoidasi, tahlil, sotuv
key: pareto-tamoyili-nima
rubric: biznes
cohort: biz
---

Pareto tamoyili — bu natijaning katta qismi sabablarning kichik qismidan kelib chiqishi haqidagi kuzatuv, odatda «80/20 qoidasi» deb ataladi. Masalan, daromadning ko‘p qismini oz sonli mahsulot yoki mijoz berishi mumkin. Bu aniq qonun emas, balki o‘z ma’lumotlaringizda tekshirishga arziydigan farazdir.

## Pareto tamoyili qayerdan kelgan

Italyan iqtisodchisi Vilfredo Pareto XIX asr oxirida Italiyada yerning katta qismi aholining kichik ulushiga tegishli ekanini kuzatgan. Keyinchalik sifat boshqaruvi mutaxassisi Jozef Juran bu g‘oyani «hayotiy muhim oz va arzimas ko‘p» degan yondashuv sifatida ishlab chiqarishga tatbiq etgan. Raqamlar doim 80 va 20 bo‘lishi shart emas: nisbat 70/30 yoki 90/10 bo‘lishi ham mumkin.

## Pareto tahlili qanday hisoblanadi

Tahlil beshta qadamdan iborat va oddiy Google Sheets’da bajariladi. Ulush formulasi: element ulushi = element tushumi ÷ jami tushum × 100%, keyin ulushlar yig‘ib boriladi.

1. Mahsulot yoki mijozlar ro‘yxatini oling.
2. Har biri bo‘yicha tushum yoki foydani yozing.
3. Kattadan kichikka saralang.
4. Yig‘ma ulushni hisoblang.
5. Yig‘ma ulush 80% ga yetguncha bo‘lgan qatorlarni belgilang.

## Misol: qandolat do‘konining bir oylik tushumi

Quyidagi raqamlar shartli misol, Farg‘onadagi qandolat do‘koni uchun.

| Mahsulot guruhi | Tushum, so‘m | Ulushi | Yig‘ma ulush |
|---|---|---|---|
| Buyurtma tortlar | 48 000 000 | 48% | 48% |
| To‘y va tadbir shirinliklari | 30 000 000 | 30% | 78% |
| Kundalik pishiriqlar | 10 000 000 | 10% | 88% |
| Sovg‘a to‘plamlari | 7 000 000 | 7% | 95% |
| Boshqalar (8 xil) | 5 000 000 | 5% | 100% |

Ikkita guruh tushumning 78 foizini bermoqda. Ammo qaror qabul qilishdan oldin foydani ham tekshiring: tushumi katta mahsulot marjasi past bo‘lishi mumkin. Buni [rentabellik hisobi](/blog/rentabellik-nima/) ko‘rsatadi.

## Level Marketing tajribasi: reklama byudjetida notekislik

Level Marketing Toshkentdagi agentlik bo‘lib, Meta reklama kabinetlarida 600 000 dollardan ortiq byudjetni boshqargan. Kabinetlarimiz bo‘yicha o‘rtacha lid narxi sohaga qarab keskin farq qiladi: tibbiyotda taxminan $0,49, ta’limda $1,59, mebel va interyerda $4,39. Bu lid-forma reklamasi raqamlari, sotuv emas.

Shundan amaliy qoida chiqadi: «o‘rtacha» raqamga ishonmang, natijani auditoriya, hudud va e’lon bo‘yicha alohida ko‘ring. Masalan, ta’limda Toshkent bo‘yicha o‘rtacha $1,27, hududlar bo‘yicha $2,13. O‘zimizning taxminan 3 000 ta reklama videomizni hook rate, hold rate va lid narxi bo‘yicha solishtirganmiz, shuning uchun kreativlarni ham alohida o‘lchashni maslahat beramiz.

Kampaniyangizda qaysi qism natija berayotganini [bepul auditda](/ariza/) birga tekshiramiz.

## Tahlildan keyingi qarorlar jadvali

Ro‘yxatning o‘zi foyda bermaydi, har guruh uchun harakat kerak.

| Guruh | Belgisi | Qaror |
|---|---|---|
| Katta tushum, yaxshi foyda | Asosiy drayver | Reklama va zaxirani kuchaytiring |
| Katta tushum, past foyda | Band qiladi | Narx yoki xarajatni ko‘rib chiqing |
| Kichik tushum, yaxshi foyda | Yashirin imkon | Alohida taklif sinang |
| Kichik tushum, past foyda | Yuk | Qisqartirishni o‘ylang |

Mijozlarni chuqurroq ajratish uchun [RFM tahlil](/blog/rfm-tahlil/), mahsulot guruhlari uchun esa [ABC tahlil](/blog/abc-tahlil/) ishlatiladi. ABC tahlil Pareto g‘oyasining uch toifali ko‘rinishidir.

## Ehtiyot bo‘ladigan holatlar

Pareto o‘tmish ma’lumotini ko‘rsatadi va kelajakni kafolatlamaydi. Kichik tushumli mahsulot mijozni do‘konga olib kelayotgan bo‘lishi mumkin; yangi mahsulot hali o‘sish bosqichida bo‘lishi mumkin; mavsumiy tovar bir oylik ma’lumotda noto‘g‘ri baholanadi. Shuning uchun kamida bir necha oyni solishtiring. Vaqtni ham shu yo‘l bilan tahlil qilib, natijani [Eyzenxauer matritsasi](/blog/eyzenxauer-matritsasi-nima/) bilan birlashtiring.

## Google Sheets’da formulalar

Jadvalda A ustunga nom, B ustunga tushum yozilsa, tahlil uch formula bilan bajariladi. Ma’lumotni B ustun bo‘yicha kattadan kichikka saralang, keyin:

| Ustun | Formula (2-qator) | Nima hisoblaydi |
|---|---|---|
| C: ulush | =B2/SUM($B$2:$B$100) | Har bir qatorning jami tushumdagi hissasi |
| D: yig‘ma ulush | =SUM($C$2:C2) | Yuqoridan shu qatorgacha yig‘indi |
| E: belgi | =IF(D2<=0,8;"asosiy";"qolgan") | 80% chegarasigacha bo‘lgan qatorlar |

Hisob foiz ko‘rinishida chiqishi uchun C va D ustunlariga foiz formatini bering. Til sozlamangizga qarab ajratuvchi vergul yoki nuqtali vergul bo‘lishi mumkin.

## Qayerlarda qo‘llash mumkin

Pareto tahlili faqat sotuv uchun emas. Shikoyatlarni sabab bo‘yicha sanab, qaysi 2–3 sabab eng ko‘p takrorlanayotganini topish mumkin. Qaytarilgan tovarlar, yetkazib berishdagi kechikishlar, reklama e’lonlaridan kelgan arizalar ham shunday tahlil qilinadi. Masalan, shartli do‘konda oyiga 60 ta shikoyatning 41 tasi «kech yetkazildi» bo‘lsa, avval kuryer jadvalini tuzatish kerakligi ko‘rinadi.

## Qarorni sinab ko‘rish

Tahlil natijasiga qarab darhol mahsulotni olib tashlamang. Avval bir oylik sinov qiling: kuchli guruhga ko‘proq joy va reklama bering, zaif guruhni esa vaqtincha qisqartiring. Oldin va keyingi tushumni, foydani hamda yangi mijozlar sonini solishtiring. Bir o‘zgarishni bir vaqtda sinasangiz, natijani nimaga bog‘lashni bilasiz.

## Tahlilni qachon takrorlash kerak

Bir marta qilingan hisob tez eskiradi. Chorakda bir marta yangilang va guruhlar o‘rni almashganini solishtiring. Bayram mavsumi (Navro‘z, 8-mart, Yangi yil) oylarini oddiy oylardan alohida hisoblang, aks holda vaqtinchalik talab doimiy drayver bo‘lib ko‘rinadi. Natijani jamoaga bitta sahifada ko‘rsating: qaysi guruh kuchaytiriladi va kim javobgar.

## Savol-javob

### 80/20 nisbati har doim to‘g‘rimi?
Yo‘q. Bu taxminiy kuzatuv. O‘z ma’lumotlaringiz qanday nisbat ko‘rsatsa, shunga tayaning.

### Ma’lumot kam bo‘lsa nima qilish kerak?
Sotuvlarni mahsulot va manba bo‘yicha yozishni boshlang. Bir necha oydan keyin taqqoslash mumkin bo‘ladi.

### Tushum bo‘yichami yoki foyda bo‘yicha?
Ikkalasini ham hisoblang. Foyda bo‘yicha tartib ko‘pincha tushumdagidan farq qiladi.

### Pareto va ABC tahlilning farqi nima?
Pareto umumiy kuzatuv, ABC esa ro‘yxatni ulushlarga ko‘ra A, B, C toifalariga bo‘ladigan aniq usul.

## Xulosa

Pareto tamoyili e’tiborni eng ko‘p natija beradigan qismga yo‘naltiradi. Bitta oylik sotuvdan boshlang, keyin foyda va mavsumni hisobga oling. Reklama sarfingiz notekis bo‘lsa, bepul auditga yoziling.

## Shu mavzuda yana

- [ABC tahlil: 10 tovarli misol va Google Sheets formulalari](/blog/abc-tahlil/)
- [Eyzenxauer matritsasi nima: 4 kvadrat va tayyor misol](/blog/eyzenxauer-matritsasi-nima/)
- [Taym-menejment nima: usullar, misol va haftalik shablon](/blog/taym-menejment-nima/)
