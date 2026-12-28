---
title: XYZ tahlil nima: formulasi va Excel’da hisoblash
description: XYZ tahlil nima, variatsiya koeffitsiyenti formulasi, X, Y, Z guruhlari, Excel’da hisoblash misoli va ABC bilan birga qaror jadvali.
date: 2026-12-26
slug: xyz-tahlil-nima
type: article
tags: XYZ tahlil, assortiment, talab, ombor zaxirasi
key: xyz-tahlil-nima
rubric: biznes
cohort: biz2
---
XYZ tahlil — tovarlarni talabning barqarorligiga qarab uch guruhga ajratish usuli. X — sotuvi tekis va bashorat qilish oson, Y — sezilarli tebranadi, Z — tartibsiz. Buning uchun har tovarning davrlar bo‘yicha sotuvi olinib, variatsiya koeffitsiyenti hisoblanadi.

## Nima uchun kerak

Hamma tovarni bir xil buyurtma qilib bo‘lmaydi. Doim sotiladigan mahsulotni kam zaxira bilan tez-tez olish mumkin, tasodifiy sotiladiganini esa katta partiyada olish pulni javonda muzlatib qo‘yadi. XYZ aynan qaysi tovarga qanday tartib kerakligini ko‘rsatadi.

## Formulasi

Variatsiya koeffitsiyenti:

**V = σ ÷ x̄ × 100%**

Bu yerda x̄ — davrlar bo‘yicha o‘rtacha sotuv, σ — standart chetlanish. V qancha kichik bo‘lsa, talab shuncha barqaror. Amalda keng qo‘llanadigan chegaralar:

| Guruh | V | Ma’nosi |
|---|---|---|
| X | 10% gacha | Barqaror talab |
| Y | 10–25% | O‘rtacha tebranish, mavsum yoki aksiya |
| Z | 25% dan yuqori | Tartibsiz, bashorat qiyin |

Chegaralar qat’iy qonun emas: o‘z sohangizga qarab o‘zgartiring, ammo keyingi oylarda bir xil qoldiring.

## Hisoblash misoli

Shartli misol, oylik sotuv (dona):

| Tovar | 1-oy | 2-oy | 3-oy | 4-oy | 5-oy | 6-oy | O‘rtacha | V | Guruh |
|---|---|---|---|---|---|---|---|---|---|
| Non | 300 | 310 | 290 | 305 | 295 | 300 | 300 | ≈ 2% | X |
| Sharbat | 80 | 100 | 120 | 110 | 90 | 100 | 100 | ≈ 13% | Y |
| Tort bezagi | 5 | 40 | 0 | 25 | 2 | 30 | 17 | ≈ 90% | Z |

Jadvaldagi sonlar tushuntirish uchun tanlangan. V’ni to‘plam bo‘yicha standart chetlanish bilan hisobladik.

## Excel’da hisoblash

1. Har tovar uchun bir qatorga kamida 6, yaxshisi 12 davr sotuvini yozing.
2. O‘rtacha: `=AVERAGE(B2:G2)`.
3. Standart chetlanish: `=STDEV.P(B2:G2)`.
4. V: `=STDEV.P(B2:G2)/AVERAGE(B2:G2)`, foiz formatida.
5. Guruh: `=IF(I2<=0.1,"X",IF(I2<=0.25,"Y","Z"))`.

Tovar omborda bo‘lmagan oylarni nol deb hisoblamang: bu talab yo‘qligi emas, qoldiq yo‘qligi.

## ABC va XYZ birgalikda

ABC tovarni daromaddagi ulushiga, XYZ esa talab barqarorligiga qarab ajratadi. Birga qo‘yilsa 9 guruh chiqadi. ABC haqida [ABC tahlil: 10 tovarli misol va Google Sheets formulalari](/blog/abc-tahlil/) maqolasida.

| Guruh | Qaror |
|---|---|
| AX | Doimiy zaxira, avtomatik qayta buyurtma |
| AY | Ko‘proq xavfsizlik zaxirasi, mavsumni kuzatish |
| AZ | Buyurtma asosida yoki ehtiyotkor zaxira |
| BX, BY | Davriy buyurtma |
| CX | Oddiy qoida, kam e’tibor |
| CZ | Assortimentdan chiqarishni ko‘rib chiqish |

Zaxira hajmini hisoblash uchun [Xavfsizlik zaxirasi nima: formulasi va hisoblash](/blog/xavfsizlik-zaxirasi-nima/) maqolasiga qarang.

## Level Marketing tajribasi: talabni reklama ham o‘zgartiradi

Biz Toshkentdagi marketing agentlikmiz, jamoada 25 dan ortiq mutaxassis va 200 dan ortiq loyiha bor. XYZ tahlilida ko‘p unutiladigan narsa: reklama va aksiya sotuvni sakratadi, shunda aslida X bo‘lgan tovar Y yoki Z ko‘rinadi.

Shuning uchun maslahatimiz: aksiya oylarini jadvalda belgilang va hisobni ular bilan ham, ularsiz ham ko‘ring. Meta reklama kabinetlarimiz bo‘yicha mebel va interyerda o‘rtacha lid narxi $4,39, elektronika do‘konlarida $0,39 — bu ariza narxi, sotuv emas; reklama byudjetini rejalaganda talabning tabiiy tebranishini ham hisobga oling. Byudjet va assortiment bog‘liqligini [bepul auditda](/ariza/) muhokama qilamiz.

Aksiya sanalarini marketing va ombor mas’uli bitta taqvimda yuritsa, hisob ancha aniq chiqadi va ortiqcha buyurtma kamayadi.

Buni shu oydan boshlash mumkin.

## Qarorlar uchun chek-list

- [ ] Ma’lumot kamida 6 davrni qamraydi.
- [ ] Tovar yo‘q bo‘lgan davrlar belgilangan.
- [ ] Yangi tovarlar alohida ajratilgan.
- [ ] Aksiya va bayram oylari izohlangan.
- [ ] Har guruhga buyurtma qoidasi yozilgan.
- [ ] Keyingi qayta hisoblash sanasi qo‘yilgan.

## Cheklovlari

XYZ talabning foydasini ko‘rsatmaydi, shuning uchun uni ABC yoki marja bilan birga o‘qing. Kuchli mavsumli tovar Z ko‘rinishi mumkin, holbuki uning talabi oldindan ma’lum: bunday holatda o‘tgan yilning shu davri bilan solishtirish foydaliroq. Yangi tovarda tarix yo‘q, shuning uchun unga guruh bermang.

## Ma’lumotni tayyorlash

Hisobdan oldin sotuvlar jadvalini tozalang. Bitta tovar ikki xil nom bilan yozilgan bo‘lsa, birlashtiring. Qaytarilgan donalarni sotuvdan ayiring. Ulgurji bir martalik yirik buyurtmani alohida belgilang: u oddiy talabni buzib ko‘rsatadi. Davr uzunligini tovar tezligiga qarab tanlang: har kuni sotiladigan mahsulotda hafta, kam sotiladiganda oy qulayroq. Kunlik ma’lumot olsangiz, V odatda baland chiqadi, shuning uchun guruhlarni turli davrlar bo‘yicha solishtirmang.

## Natijadan keyin nima qilinadi

Jadval o‘zi foyda bermaydi, qaror kerak. Uchta amalni yozing:

1. X guruhi uchun qayta buyurtma chegarasini belgilang va mas’ulni tayinlang.
2. Y guruhida tebranish sababini toping: mavsum, bayram, aksiya yoki yetkazishdagi uzilish.
3. Z guruhida har tovar uchun alohida qaror qiling: buyurtmaga ishlash, kichik qoldiq yoki chiqarish.

Bir oydan keyin tekshiring: tovar tugab qolishi va javonda uzoq turgan qoldiq kamaydimi? Shu ikki ko‘rsatkich tahlil foyda berayotganini ko‘rsatadi.

## Do‘kon uchun qisqa misol

Shartli holat: oziq-ovqat do‘koni egasi 40 ta tovarni tahlil qildi. Non va sutni har kuni kichik partiyada buyurtma qilishga, mavsumiy ichimliklarni issiq oylardan oldin ko‘paytirishga, kam va tasodifiy sotiladigan bayram bezaklarini esa faqat oldindan buyurtma bilan olishga qaror qildi. Muhimi — har qaror yonida sana va mas’ul yozilgani.

## Guruhlarni buzadigan xatolar

Juda qisqa tarix bitta g‘ayrioddiy oyni qonuniyatga aylantiradi. Yangi tovarning ochilish sotuvi yoki qoldiqni arzon sotish oddiy tovarni tartibsiz ko‘rsatadi. Chegaralarni har gal o‘zgartirsangiz, choraklarni solishtirib bo‘lmaydi. Jadval yoniga qaysi davr nega chiqarib tashlanganini yozing.

## Jamoaga tushuntirish

Sotuvchi va omborchiga guruhlar ma’nosini oddiy so‘z bilan ayting: X — doim bo‘lsin, Y — mavsumni kuzating, Z — so‘rab keyin buyurtma qiling. Javon yorlig‘iga harfni yozib qo‘yish ham yordam beradi.

## Keyingi hisob

Sanani taqvimga qo‘ying va oldingi jadvalni o‘chirmang: ikki davrni yonma-yon ko‘rish qaysi tovar beqarorlashayotganini ko‘rsatadi.

## Savol-javob

### XYZ tahlilni qanchalik tez-tez qilish kerak?
Chorakda yoki mavsum boshida qayta hisoblash qulay.

### Qancha davr ma’lumot kerak?
Kamida 6 ta, yaxshisi 12 ta davr.

### Chegaralar boshqacha bo‘lishi mumkinmi?
Ha. Sohaga qarab tanlang va doimiy saqlang.

### Kichik do‘konga foydasi bormi?
Ha, ayniqsa puli cheklangan va tovari ko‘p do‘konga.

## Xulosa

XYZ talab qanchalik ishonchli ekanini raqamga aylantiradi. Sotuvlarni yig‘ing, V’ni hisoblang va har guruhga buyurtma qoidasi yozing.

## Shu mavzuda yana
- [ABC tahlil: 10 tovarli misol va Google Sheets formulalari](/blog/abc-tahlil/)
- [Xavfsizlik zaxirasi nima: formulasi va hisoblash](/blog/xavfsizlik-zaxirasi-nima/)
- [SKU va assortiment boshqaruvi: ABC/XYZ tahlil va o‘lik zaxira](/blog/sku-assortiment-boshqaruvi/)
