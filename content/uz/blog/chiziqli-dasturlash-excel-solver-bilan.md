---
title: Excel Solver bilan chiziqli dasturlash: amaliy misol
description: Excel Solver yordamida chiziqli dasturlash: qo‘shimchani yoqish, ishlab chiqarish rejasi misoli, formulalar, cheklovlar va natijani tekshirish.
date: 2026-12-27
slug: chiziqli-dasturlash-excel-solver-bilan
type: article
tags: Excel Solver, chiziqli dasturlash, optimallashtirish, ishlab chiqarish
key: chiziqli-dasturlash-excel-solver-bilan
rubric: biznes
cohort: biz3
---

Chiziqli dasturlash — cheklangan resurs sharoitida chiziqli formula bilan ifodalangan foydani eng katta yoki xarajatni eng kichik qiladigan miqdorlarni topish usuli. Excelda bu Solver qo‘shimchasi bilan qilinadi: maqsad katagi, o‘zgaruvchi kataklar va cheklovlar belgilanadi, keyin Simplex LP usuli tanlanadi.

## Solver qo‘shimchasini yoqish

Excel for Windows’da: File > Options > Add-Ins, pastda Manage ro‘yxatidan Excel Add-ins, Go, so‘ng Solver Add-in belgisini qo‘yib OK. Shundan keyin Data (Ma’lumotlar) yorlig‘ining Analysis guruhida Solver tugmasi paydo bo‘ladi. Mac’da Tools menyusidagi Excel Add-Ins orqali yoqiladi ([Microsoft yo‘riqnomasi](https://support.microsoft.com/en-us/excel/load-the-solver-add-in-in-excel)).

## Masala: ikki mahsulot, uch cheklov

Shartli sex stol (A) va stul (B) ishlab chiqaradi. Har bir A dan 40 000 so‘m, har bir B dan 30 000 so‘m foyda (chiziqli, o‘zgarmas deb olinadi).

Cheklovlar:

- kesish dastgohi: A ga 2 soat, B ga 1 soat, jami ko‘pi bilan 100 soat;
- yig‘ish: A ga 1 soat, B ga 1 soat, jami ko‘pi bilan 80 soat;
- A ga bozor talabi: ko‘pi bilan 40 dona.

## Excelda jadval tuzilmasi

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Ko‘rsatkich | Stol (A) | Stul (B) | Jami / limit |
| 2 | Ishlab chiqarish, dona | 0 | 0 | |
| 3 | Foyda, so‘m | 40000 | 30000 | |
| 4 | Kesish, soat | 2 | 1 | 100 |
| 5 | Yig‘ish, soat | 1 | 1 | 80 |

Hisob kataklari:

- umumiy foyda (F1): =SUMPRODUCT(B3:C3; B2:C2)
- ishlatilgan kesish (E4): =SUMPRODUCT(B4:C4; B2:C2)
- ishlatilgan yig‘ish (E5): =SUMPRODUCT(B5:C5; B2:C2)

B2:C2 — o‘zgaruvchi kataklar. Argument ajratuvchisi sozlamaga qarab ; yoki , bo‘ladi.

## Solver’ni ishga tushirish

Data > Solver oynasida:

1. Set Objective: F1, Max.
2. By Changing Variable Cells: $B$2:$C$2.
3. Cheklovlar (Add tugmasi): E4 <= D4; E5 <= D5; B2 <= 40; B2:C2 — butun son (int).
4. Manfiy bo‘lmasin deb Make Unconstrained Variables Non-Negative belgisini qoldiring.
5. Solving Method: Simplex LP.
6. Solve, so‘ng Keep Solver Solution.

Sozlamalar tavsifi [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/define-and-solve-a-problem-by-using-solver). Butun son talabi qo‘yilsa, Excel masalani butun sonli usul bilan hisoblaydi.

## Level Marketing tajribasi: cheklov qayerda turibdi

Level Marketing — Toshkentda 3 yildan beri ishlayotgan marketing agentligi, Meta reklama kabinetlarida 700 ming dollardan ortiq byudjet boshqarganmiz. Byudjetni yo‘nalishlar orasida taqsimlash ham optimallashtirish masalasi, lekin reklamada bog‘lanish chiziqli emas: sarf oshganda lid narxi o‘zgarishi mumkin.

Masalan, kabinetlarimizda B2B va ishlab chiqarishda viloyatlarda o‘rtacha lid narxi 1,33 dollar, Toshkentda 2,18 dollar. Bu o‘rtacha reklama raqami, sotuv emas va kafolat ham emas. Solver’ga bunday o‘rtachani o‘zgarmas koeffitsiyent qilib qo‘yishdan oldin har yo‘nalishni kichik sinovda tekshirishni, va sotuv jamoasining qo‘ng‘iroq sig‘imini ham cheklov sifatida yozishni maslahat beramiz.

Reklama taqsimotini birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

Amaliy tartib ham muhim: model qurishdan oldin sotuv rahbaridan bir haftada nechta arizaga sifatli qo‘ng‘iroq qilish mumkinligini so‘rang. Undan ortiq lid olib kelish optimal ko‘rinsa ham foyda bermaydi.

## Natijani tekshirish

Javob: A = 20, B = 60. Foyda: 20 × 40 000 + 60 × 30 000 = 2 600 000 so‘m. Kesish: 2×20 + 60 = 100 soat, yig‘ish: 20 + 60 = 80 soat. Ikkala resurs to‘liq ishlatildi, demak aynan shular «tor joy».

Qo‘lda solishtiring: faqat B ishlab chiqarilsa (80 dona), 2 400 000; A = 40, B = 20 bo‘lsa, 2 200 000. Optimal nuqta ikkalasidan yuqori.

## Cheklovni o‘zgartirsak

Yig‘ish soatlari 80 dan 90 ga chiqsa, kesish 100 da qoladi: 2A + B = 100, A + B = 90, bunda A = 10, B = 80, foyda 2 800 000 so‘m. Ya’ni qo‘shimcha 10 soat yig‘ish 200 000 so‘m foyda beradi. Bu resursning «soya narxi» g‘oyasi: qo‘shimcha smena shu summadan arzon bo‘lsa, o‘ylab ko‘rishga arziydi.

## Ko‘p uchraydigan xatolar

- maqsad katagiga formula o‘rniga son yozish;
- o‘zgaruvchi kataklarga formula qo‘yish;
- cheklov birliklarini aralashtirish (soat va daqiqa);
- chiziqli bo‘lmagan formulaga Simplex LP tanlash;
- talab va minimal buyurtmani unutish.

Solver yechim topa olmasa, cheklovlar bir-biriga zid yoki maqsad cheksiz o‘sishi mumkin: cheklovlarni birma-bir tekshiring.

## Chiziqli model qachon to‘g‘ri keladi

Uch taxmin bajarilishi kerak. Birinchisi, proporsionallik: ikki barobar mahsulot ikki barobar foyda va resurs degani. Ikkinchisi, qo‘shiluvchanlik: mahsulotlar bir-birining foydasiga ta’sir qilmaydi. Uchinchisi, bo‘linuvchanlik yoki int cheklovi bilan butun son.

Amalda ulgurji chegirma, qo‘shimcha smena haqi yoki talabning narxga bog‘liqligi bu taxminlarni buzadi. Bunday holatda modelni bir necha qismga ajrating yoki chiziqli bo‘lmagan usulga (GRG Nonlinear) o‘ting.

## Boshqa biznes masalalari

| Masala | O‘zgaruvchi | Maqsad | Cheklov |
|---|---|---|---|
| Yetkazib berish | qaysi ombordan qancha | xarajat minimal | zaxira va buyurtma |
| Smena jadvali | har smenadagi xodim | oylik fondi minimal | minimal navbatchilar |
| Ratsion yoki aralashma | har xomashyo miqdori | tannarx minimal | sifat talabi |
| Byudjet taqsimoti | har yo‘nalishga summa | natija maksimal | umumiy byudjet |

Har birida avval masalani so‘z bilan yozing: nimani tanlayapmiz, nimani yaxshilaymiz, nima cheklaydi. Shundan keyin jadval tuzish oson.

## Hisobot olish va saqlash

Solver natijalari oynasida yechimni saqlash yoki asl qiymatlarga qaytish mumkin. Turli ssenariylarni solishtirish uchun har yechimni alohida varaqqa yoki jadvalga qiymat sifatida ko‘chiring va qaysi cheklov bilan olinganini yozing. Aks holda ertaga 2 600 000 so‘mlik javob qaysi shartdan chiqqanini eslay olmaysiz.

## Savol-javob

### Solver va Goal Seek farqi nima?

[Goal Seek](/blog/excel-goal-seek-maqsadli-qiymat-topish/) bitta o‘zgaruvchini tanlaydi, Solver esa bir nechtasini cheklovlar bilan optimallashtiradi.

### Google Sheets’da ham Solver bormi?

Google Workspace Marketplace’da uchinchi tomon Solver qo‘shimchalari bor. O‘rnatishdan oldin ishlab chiquvchisini va so‘raladigan ruxsatlarni tekshiring.

### Natija kasr chiqsa nima qilish kerak?

Butun dona kerak bo‘lsa, int cheklovini qo‘shing.

## Xulosa

Maqsad, o‘zgaruvchi va cheklovni aniq yozing, Simplex LP bilan yeching, javobni qo‘lda tekshiring. Biznes qarorlarida reklama qismi uchun [bepul audit](/ariza/) bor.

## Shu mavzuda yana

- [Excel Goal Seek: maqsadli qiymatni topish bo‘yicha qo‘llanma](/blog/excel-goal-seek-maqsadli-qiymat-topish/)
- [O‘rtacha tortilgan qiymat hisoblash: formula va Excel](/blog/ortacha-tortilgan-qiymat-hisoblash/)
- [Tannarx nima va qanday hisoblanadi: formula, 3 misol](/blog/tannarx-hisoblash/)
