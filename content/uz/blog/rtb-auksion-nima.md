---
title: RTB auksion nima: real vaqtda reklama savdosi qanday o‘tadi
description: RTB auksion nima: bitta ko‘rsatish uchun savdo qanday o‘tadi, birinchi va ikkinchi narx farqi, so‘mdagi misol va stavkani tanlash tartibi.
date: 2026-12-25
slug: rtb-auksion-nima
type: article
tags: RTB, reklama auksioni, programmatik reklama, stavka
key: rtb-auksion-nima
rubric: target
cohort: biz
---

RTB (real-time bidding) auksion — bu bitta reklama ko‘rsatishi foydalanuvchi sahifani ochayotgan paytda avtomatik savdoga qo‘yiladigan usul. Reklama beruvchilarning tizimlari shu o‘rin uchun stavka yuboradi, g‘olibning e’loni bir lahzada chiqadi. Butun jarayon odam sezmaydigan qisqa vaqtda tugaydi.

## RTB auksion bosqichlari

Har bir ko‘rsatish bir xil zanjirdan o‘tadi: so‘rov, baholash, stavka, g‘olib va ko‘rsatish. Sanoatdagi ochiq standart IAB Tech Lab’ning OpenRTB protokoli bo‘lib, unda savdo turi (`at`) va javob uchun maksimal vaqt (`tmax`, millisekundda) alohida maydonlar bilan beriladi ([OpenRTB 2.6](https://github.com/InteractiveAdvertisingBureau/openrtb2.x/blob/main/2.6.md)).

| Qadam | Nima bo‘ladi |
|---|---|
| 1. So‘rov | Sayt o‘rin o‘lchami va umumiy ma’lumotlarni yuboradi |
| 2. Baholash | Xarid tizimi bu odam sizga mosligini tekshiradi |
| 3. Stavka | Mos bo‘lsa, narx va e’lon qaytaradi |
| 4. G‘olib | Birja takliflarni solishtiradi |
| 5. Ko‘rsatish | E’lon sahifada chiqadi, natija hisoblanadi |

Javob kechiksa, taklif savdoga kirmaydi.

## Birinchi va ikkinchi narx auksioni farqi

Birinchi narx auksionida g‘olib o‘zi taklif qilgan summani to‘laydi, ikkinchi narx mantig‘ida esa ikkinchi eng yuqori taklifga yaqin summani. OpenRTB’da har ikkisi ko‘zda tutilgan, shuning uchun platformangiz qaysi turda ishlashini so‘rang.

| Stavkalar (1000 ko‘rsatish, shartli) | A: 30 000 | B: 24 000 | D: 18 000 so‘m |
|---|---|---|---|
| Birinchi narx | A to‘laydi: 30 000 | — | — |
| Ikkinchi narx | A to‘laydi: 24 000 dan sal yuqori | — | — |

Birinchi narxda ortiqcha baland stavka to‘g‘ridan-to‘g‘ri pulga aylanadi. Shuning uchun maksimal narxni natijadan kelib chiqib belgilang.

## G‘olib faqat narx bilan aniqlanadimi

Ko‘p reklama platformalarida yo‘q: narxdan tashqari e’lon sifati va foydalanuvchi qiziqishi ehtimoli ham hisobga olinadi. Klassik RTB birjasida narx asosiy mezon bo‘lsa, sayt egasi qo‘ygan minimal narx (floor) va toifa cheklovlari ham ishlaydi. Qidiruvdagi shunga o‘xshash mantiqni [CPC](/blog/cpc-nima/) maqolasida ko‘rish mumkin.

## Level Marketing tajribasi: stavkani emas, yakuniy lid narxini kuzating

Level Marketing — Toshkentda 3 yildan beri ishlayotgan agentlik, 30 dan ortiq brend ishonadi. Bizning kundalik ishimiz asosan Meta auksioni bilan bog‘liq, u RTB birjasi emas, lekin saboq bir xil: auksion narxi o‘zgarib turadi, biznes uchun esa bitta mijozgacha bo‘lgan xarajat muhim.

Kabinetlarimiz bo‘yicha Toshkent auditoriyasi ko‘p nishada butun mamlakatdan qimmatroq: masalan, asbob-uskuna do‘konida lid 0,68 dollarga qarshi 0,45 dollar, o‘quv kurslarida 1,58 ga qarshi 0,55 dollar. Tibbiyot bundan mustasno. Maslahat: geografiyani alohida guruhlarga ajrating va stavkani har biriga o‘z natijasiga qarab belgilang, bitta umumiy «o‘rtacha» narxga ishonmang. Elektronika do‘koni bilan ishimiz [ochiq keysda](/blog/keys-icomfort/).

Hisobingizni ko‘rib chiqishimiz uchun [bepul auditga yoziling](/ariza/).

## Maksimal stavkani qanday hisoblash mumkin

Stavkani taxmin bilan emas, orqaga hisoblash bilan toping. Formula: maksimal CPM = ariza uchun ruxsat etilgan narx × ko‘rsatishdan arizaga o‘tish ulushi × 1000. Shartli misol:

| Ma’lumot | Qiymat |
|---|---|
| Bir arizaga ruxsat etilgan narx | 40 000 so‘m |
| Bosish ulushi (CTR) | 0,5% |
| Saytda ariza ulushi | 4% |
| Ko‘rsatishdan ariza | 0,02% |
| Maksimal CPM | 40 000 × 0,0002 × 1000 = 8 000 so‘m |

Agar birjada kerakli hajm shu narxdan qimmat bo‘lsa, stavkani oshirishdan oldin e’lon, sahifa yoki taklifni yaxshilang.

## RTB va programmatik bir narsami

RTB — programmatik xaridning bir turi, hammasi emas. Kelishilgan narxdagi avtomatik bitimlar auksionsiz ham o‘tadi; umumiy manzarani [programmatik reklama](/blog/programmatik-reklama-nima/) maqolasida yozganmiz. Ko‘p platformali rejani esa [media-miks](/blog/media-miks-asoslari/) orqali tuzasiz.

## Hisobotda nimani tekshirish kerak

- yutilgan auksionlar ulushi va o‘rtacha to‘langan CPM;
- e’lon chiqqan saytlar va ilovalar;
- ko‘rinuvchanlik va takrorlanish;
- bosishdan keyingi harakat va ariza sifati.

## Stavkaga nima ta’sir qiladi

Bitta o‘rin uchun narx har doim bir xil emas. Raqobatchilar soni, mavsum, format, o‘rinning sahifadagi joylashuvi va auditoriyaning torligi uni o‘zgartiradi. Bayram va yirik chegirma kunlari oldidan ko‘proq reklama beruvchi savdoga kirsa, ko‘rsatish qimmatlashishi mumkin. Shuning uchun o‘tgan oy narxini kelgusi oyga ko‘r-ko‘rona ko‘chirmang: reja tuzishda zaxira qoldiring va birinchi haftadan keyin qayta hisoblang.

| Belgi | Ehtimoliy sabab | Birinchi qadam |
|---|---|---|
| Ko‘rsatish kam | Stavka past yoki auditoriya tor | Geografiya yoki formatni kengaytiring |
| Ko‘rsatish ko‘p, bosish yo‘q | E’lon qiziqtirmaydi | Yangi banner sinang |
| Bosish bor, ariza yo‘q | Sahifa sekin yoki taklif noaniq | Telefonda sahifani tekshiring |

## Byudjetni kunlarga taqsimlash

Auksion kun davomida va hafta ichida har xil o‘tadi, shuning uchun butun oylik pulni bir necha kunga sarflab qo‘ymang. Oylik byudjetni kunlar soniga bo‘lib kunlik chegara qo‘ying, masalan 9 000 000 so‘m 30 kunga bo‘linsa, kuniga 300 000 so‘m bo‘ladi (shartli misol). Keyin qaysi kun va soatda arizalar kelayotganini kuzating. Dalil yig‘ilmaguncha soatlarni kesmang: bir-ikki kunlik natija tasodif bo‘lishi mumkin. Ariza qabul qiluvchi xodim ishlamaydigan vaqtda kelgan murojaatlar esa ertalab birinchi navbatda qayta ishlansin. Har bir o‘zgarishni sanasi bilan yozib boring.

RTB bo‘yicha ijrochi bilan ishlasangiz, hisobotni o‘zingiz tushunadigan shaklda so‘rang: qancha sarflandi, nechta ko‘rsatish olindi, qayerda chiqdi va nechta ariza keldi. Tushunarsiz qisqartmalarga izoh talab qilish mutlaqo o‘rinli.

## Savol-javob

### RTB auksionda stavkani odam qo‘yadimi?

Yo‘q, har bir ko‘rsatish uchun tizim qo‘yadi. Siz maqsad, maksimal narx va cheklovlarni belgilaysiz.

### Nega byudjet sarflanmayapti?

Odatda stavka bozor uchun past, auditoriya juda tor yoki e’lon maydon talabiga mos emas. Bittadan o‘zgartiring.

### Eng yuqori stavka doim yutadimi?

Yo‘q. Minimal narx, toifa taqiqlari, chastota cheklovi va platforma qoidalari ham ta’sir qiladi.

### RTB kichik biznesga kerakmi?

Ko‘pincha bevosita emas: ijtimoiy tarmoq va qidiruv kabinetlari auksionni o‘zi yuritadi. Keng banner qamrovi kerak bo‘lsa, foydali bo‘ladi.

## Xulosa

RTB auksion har bir ko‘rsatishni alohida baholab sotadi. Sizning vazifangiz — qancha to‘lashga arzishini ariza narxidan hisoblash va qayerda ko‘rsatilayotganini nazorat qilish. Buni birga qilish uchun [bepul audit](/ariza/) so‘rang.

## Shu mavzuda yana

- [Programmatik reklama nima: qanday ishlaydi va kimga kerak](/blog/programmatik-reklama-nima/)
- [CPM nima: 1000 ta ko‘rsatish narxi va unga nima ta’sir qiladi](/blog/cpm-nima/)
- [Reklama chastotasi: bir odamga necha marta ko‘rsatish kerak](/blog/reklama-chastotasi/)
