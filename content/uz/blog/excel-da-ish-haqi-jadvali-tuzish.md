---
title: Excel da ish haqi jadvali tuzish: formulalar va namuna
description: Excel da ish haqi jadvali tuzish: ustunlar, daromad solig‘i 12%, INPS 0,1% va ijtimoiy soliq formulalari, to‘liqsiz oy hisobi va 3 xodimlik namuna.
date: 2026-12-27
slug: excel-da-ish-haqi-jadvali-tuzish
type: article
tags: ish haqi, Excel, soliq, buxgalteriya
key: excel-da-ish-haqi-jadvali-tuzish
rubric: biznes
cohort: biz3
---

Excel da ish haqi jadvali tuzish uchun har xodimga qator ochib, oklad, ishlangan kun, bonus, hisoblangan summa, daromad solig‘i (12%), qo‘lga tegadigan summa va korxona to‘laydigan ijtimoiy soliq (12%) ustunlarini yarating. Stavkalarni alohida kataklarga qo‘ying, shunda o‘zgarganda formulalarni qayta yozmaysiz.

## Stavkalar

2026-yil dekabr holatiga, umumiy tartibdagi tijorat korxonasi uchun: Soliq kodeksining [381 va 405-moddalarida](https://lex.uz/docs/4674893) daromad solig‘i va ijtimoiy soliq 12% ko‘rsatilgan; byudjet tashkiloti, IT Park rezidenti va imtiyozli toifalarda boshqacha bo‘lishi mumkin. Shaxsiy jamg‘arib boriladigan pensiya badali [0,1%](https://www.gazeta.uz/oz/2026/12/24/savings-accounts/) bo‘lib, daromad solig‘i ichidan ajratiladi. Eng kam ish haqi 2026-yil 1-sentyabrdan [1 360 000 so‘m](https://lex.uz/docs/-8283656).

«Sozlamalar» varag‘ida B1 = 12% (daromad solig‘i), B2 = 0,1% (INPS), B3 = 12% (ijtimoiy soliq), B4 = oydagi ish kunlari.

## Ustunlar va formulalar

| Katak | Ko‘rsatkich | Formula |
|---|---|---|
| B2 | Oklad | qo‘lda |
| C2 | Ishlangan kun | qo‘lda |
| D2 | Bonus | qo‘lda |
| E2 | Hisoblangan | =ROUND(B2/Sozlamalar!$B$4*C2+D2;0) |
| F2 | Daromad solig‘i | =ROUND(E2*Sozlamalar!$B$1;0) |
| G2 | Shundan INPS | =ROUND(E2*Sozlamalar!$B$2;0) |
| H2 | Qo‘lga | =E2-F2 |
| I2 | Ijtimoiy soliq | =ROUND(E2*Sozlamalar!$B$3;0) |
| J2 | Korxona xarajati | =E2+I2 |

Rus tilidagi Excel da ROUND funksiyasining nomi tarjima qilingan bo‘ladi. Ajratgich kompyuter sozlamasiga qarab ; yoki , bo‘ladi. $ belgisi stavka katagini qotiradi, formula pastga ko‘chirilganda siljimaydi.

## To‘ldirilgan namuna (oyda 22 ish kuni)

| Xodim | Oklad | Kun | Bonus | Hisoblangan | Soliq | Qo‘lga | Ijtimoiy soliq |
|---|---|---|---|---|---|---|---|
| Sotuvchi | 4 400 000 | 22 | 600 000 | 5 000 000 | 600 000 | 4 400 000 | 600 000 |
| Menejer | 6 600 000 | 22 | 0 | 6 600 000 | 792 000 | 5 808 000 | 792 000 |
| Operator | 4 400 000 | 15 | 0 | 3 000 000 | 360 000 | 2 640 000 | 360 000 |
| Jami | | | | 14 600 000 | 1 752 000 | 12 848 000 | 1 752 000 |

Shartli misol. Korxonaning jami xarajati 14 600 000 + 1 752 000 = 16 352 000 so‘m.

## «Qo‘lga» kelishilgan summadan hisoblash

Xodim bilan qo‘lga 5 000 000 so‘m deb kelishilgan bo‘lsa, hisoblangan summa =ROUND(5000000/(1-12%);0) = 5 681 818 so‘m. Qaysi summa kelishilganini shartnomada yozma aniqlang: [Mehnat shartnomasi: majburiy shartlar, muddat va FHX farqi](/blog/mehnat-shartnomasi/).

## Level Marketing tajribasi: fond xarajatini natija yonida ko‘ring

Level Marketing — 25 dan ortiq mutaxassisli Toshkent marketing agentligi. Bizda mutaxassislar bonusi mijoz hamkorlikni davom ettirishiga bog‘langan, oylik hisobot esa mijozning ofisida shaxsan taqdim etiladi. Shundan amaliy maslahat: jadvalingizda bonus sharti alohida ustunda yozilgan bo‘lsin («reja bajarildi», «mijoz qoldi»), shunda oy oxirida summa nega to‘langani tushunarli bo‘ladi.

Yangi lavozim ochishdan oldin korxona xarajatiga jihoz va dastur obunalarini ham qo‘shing. Jamoaga kim kerakligini va agentlik xizmati bilan solishtirishni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Jadvalga «lavozim» va «bo‘lim» ustunlarini ham qo‘shsangiz, fondni yo‘nalishlar bo‘yicha jamlash oson bo‘ladi: savdo, ombor, marketing. Qaysi bo‘limda xarajat natijadan tez o‘sayotgani shunda ko‘rinadi va qaror taxminga emas, raqamga tayanadi.

## Tekshirish va muddatlar

[Mehnat kodeksiga](https://lex.uz/docs/-6257288) ko‘ra ish haqi kamida har yarim oyda bir marta to‘lanadi. Oy yopishdan oldin: tabel to‘liqmi, bonus asosi bormi, to‘liq stavkadagi xodimga eng kam ish haqidan past to‘lanmayaptimi, ijtimoiy soliq xodimdan ushlanmaganmi. Jadval kirish huquqini cheklang: bu shaxsiy ma’lumot. Har oy uchun alohida varaq oching va eski varaqni o‘zgartirmang.

Ta’til, kasallik varaqasi, ortiqcha ish vaqti va imtiyozlar alohida tartibda hisoblanadi — ularni oddiy formula bilan emas, buxgalter bilan hisoblang.

## Jadvalni tekshirish va himoyalash

Avval bitta xodimni kalkulyatorda hisoblang. Sotuvchida hisoblangan 5 000 000 so‘m: daromad solig‘i 600 000 (shundan INPS 5 000), qo‘lga 4 400 000, ijtimoiy soliq 600 000. Jadval shu raqamlarni bermasa, stavka katagida foiz formati buzilgan bo‘lishi mumkin: 12 emas, 12% turishi kerak.

Kiritish kataklarini (oklad, kun, bonus) rang bilan ajrating, formulali kataklarni esa «Review → Protect Sheet» orqali qulflang. Bunda avval kiritish kataklarida «Format Cells → Protection → Locked» belgisini olib tashlang.

Kunlar sonini tabeldan oling. Ish kunlari har oyda farq qiladi, shuning uchun B4 katagini har oy yangilang: bayram kunlari ko‘p oyda eski son qolib ketsa, to‘liq ishlagan xodimga kam yoki ko‘p hisoblanadi. Bonus asosi (buyurtma soni, reja bajarilishi) alohida izoh ustunida turishi nizoning oldini oladi.

Har oy oxirida jami hisoblangan fondni bank to‘lovlari bilan solishtiring: qo‘lga summalar yig‘indisi ro‘yxatdagi o‘tkazmalarga teng bo‘lishi kerak.

## Yillik ko‘rinish

Oylik varaqlar yig‘ilgach, «Yil» varag‘ini qo‘shing: har qatorda oy, ustunlarda hisoblangan fond, ijtimoiy soliq va jami korxona xarajati. Misoldagi uch xodim bilan o‘zgarishsiz 12 oy 196 224 000 so‘mni beradi (16 352 000 × 12). Bu raqam narx belgilash va byudjet tuzishda kerak: oylik tushum mavsumga qarab tushsa ham, ish haqi xarajati deyarli o‘zgarmaydi. Shu sabab yangi xodim olishdan oldin eng sust oydagi tushumni ham hisobga oling.

## Jadvalda ko‘p uchraydigan xatolar

- Stavka formulaning ichiga yozilgan: o‘zgarsa, barcha qatorlarni qidirishga to‘g‘ri keladi.
- Ijtimoiy soliq qo‘lga summadan ayirilgan, vaholanki uni korxona to‘laydi.
- Yakuniy qatordagi diapazon kengaytirilmagan va yangi xodim yig‘indiga kirmagan.
- Bonus jadvaldan tashqarida naqd berilgan: fond aslidagidan kichik ko‘rinadi.
- O‘tgan oy varag‘i nusxalanib, kun va bonuslar tozalanmagan.

Nazorat uchun bitta tekshiruv qatori qo‘ying: jami qo‘lga + jami daromad solig‘i = jami hisoblangan (misolda 12 848 000 + 1 752 000 = 14 600 000). Teng chiqmasa, yakuniy diapazonni tekshiring.

## Savol-javob

### INPS xodim qo‘liga tegadigan summani kamaytiradimi?

Yo‘q, u 12% daromad solig‘i ichidan ajratiladi.

### Avans va oylikni bitta jadvalda yuritsa bo‘ladimi?

Ha: «Avans» ustunini qo‘shing va qoldiqni =H2-K2 bilan hisoblang, bunda K2 — berilgan avans.

### Jadval rasmiy hisobot o‘rnini bosadimi?

Yo‘q. Bu ichki hisob; soliq hisobotlari belgilangan tartibda topshiriladi.

## Xulosa

Stavkalarni alohida varaqqa, hisobni to‘qqiz ustunga joylang va har oy bitta xodim bo‘yicha qo‘lda tekshiring. Formulalar bir qatorda to‘g‘ri ishlasa, qolgani ham to‘g‘ri bo‘ladi.

## Shu mavzuda yana

- [Ish haqini hisoblash: formula, soliq va so‘mda misol](/blog/ish-haqini-hisoblash/)
- [Ish haqi fondi nima: tarkibi, formulasi va so‘mda misol](/blog/ish-haqi-fondi-nima/)
- [Excel da kassa daftari yuritish: shablon va formulalar](/blog/excel-da-kassa-daftari-yuritish/)
