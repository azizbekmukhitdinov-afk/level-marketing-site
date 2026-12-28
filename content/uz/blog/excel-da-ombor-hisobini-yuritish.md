---
title: Excel da ombor hisobini yuritish: kirim, chiqim, qoldiq
description: Excel da ombor hisobini yuritish: uchta varaq tuzilmasi, qoldiqni hisoblaydigan SUMIF formulalari, so‘mda misol, xatolar va inventarizatsiya tartibi.
date: 2026-12-27
slug: excel-da-ombor-hisobini-yuritish
type: article
tags: ombor hisobi, excel, qoldiq, savdo
key: excel-da-ombor-hisobini-yuritish
rubric: biznes
cohort: biz3
---

Excel da ombor hisobini yuritish uchun uchta varaq yetarli: tovarlar ro‘yxati, harakatlar jurnali va qoldiq hisoboti. Har bir kirim yoki chiqim jurnalga alohida qator bo‘lib yoziladi, qoldiq esa SUMIFS formulasi bilan avtomatik chiqadi. Qoldiqni qo‘lda o‘zgartirmaslik — asosiy qoida, aks holda xato qayerdan paydo bo‘lganini topib bo‘lmaydi.

## Jadval tuzilmasi: uchta varaq

Har bir ma’lumot faqat bir joyda saqlanadi, qolgani formula bilan olinadi.

| Varaq | Ustunlar | Kim to‘ldiradi |
|---|---|---|
| Tovarlar | artikul, nomi, o‘lchov birligi, kirim narxi, minimal qoldiq | bir marta, yangi tovarda |
| Harakatlar | sana, artikul, turi (Kirim/Chiqim), miqdor, hujjat raqami, mas’ul | har operatsiyada |
| Qoldiq | artikul, boshlang‘ich qoldiq, kirim, chiqim, qoldiq, holat | formula |

Artikul har bir tovarning yagona kaliti. “Sement M400” va “Sement m-400” deb ikki xil yozilsa, dastur ularni ikki tovar deb hisoblaydi. Shu sababli harakatlar varag‘ida artikulni ochiladigan ro‘yxatdan tanlang: Ma’lumotlar → Ma’lumotlarni tekshirish → Ro‘yxat.

## Qoldiqni hisoblaydigan formulalar

Qoldiq = boshlang‘ich qoldiq + kirim − chiqim. Harakatlar varag‘ida B ustuni artikul, C ustuni turi, D ustuni miqdor bo‘lsin. Qoldiq varag‘ida A2 katakda artikul turadi:

- Kirim: `=SUMIFS(Harakatlar!D:D;Harakatlar!B:B;A2;Harakatlar!C:C;"Kirim")`
- Chiqim: `=SUMIFS(Harakatlar!D:D;Harakatlar!B:B;A2;Harakatlar!C:C;"Chiqim")`
- Qoldiq: `=B2+C2-D2`
- Holat: `=IF(E2<=VLOOKUP(A2;Tovarlar!A:E;5;FALSE);"Buyurtma bering";"Yetarli")`

Kompyuter sozlamasiga qarab ajratuvchi vergul bo‘lishi mumkin.

## So‘mda to‘ldirilgan misol

Qurilish mollari do‘koni uchun shartli misol: oy boshida 120 qop sement bor edi.

| Sana | Turi | Miqdor | Qoldiq |
|---|---|---|---|
| 01.12 | boshlang‘ich | — | 120 |
| 04.12 | Chiqim | 45 | 75 |
| 09.12 | Kirim | 200 | 275 |
| 15.12 | Chiqim | 160 | 115 |

Bir qopning kirim narxi shartli 55 000 so‘m bo‘lsa, oy o‘rtasidagi qoldiq qiymati 115 × 55 000 = 6 325 000 so‘m. Narx partiyadan partiyaga o‘zgarsa, o‘rtacha narx yoki FIFO usulini tanlab, buni jurnalda yozib qo‘ying. Buxgalteriya hisobidagi usul buxgalter bilan kelishilgan bo‘lishi kerak.

## Level Marketing tajribasi: reklama ombordagi tovarga qarab rejalansin

Level Marketing — Toshkentdagi 3 yillik agentlik; jamoada 25 dan ortiq mutaxassis, 200 dan ko‘p loyiha, boshqarilgan reklama byudjeti 700 000 dollardan oshadi. Do‘kon egalariga maslahatimiz: e’lon yoqishdan oldin ombor varag‘ini oching. Tugab qolgan tovarga reklama berish — lidga pul to‘lab, mijozga “yo‘q” deyish degani.

Talab hajmini oldindan taxmin qilish uchun reklama kabinetlarimizdagi o‘rtachalar yordam beradi: elektronika va asbob-uskuna do‘konlarida lid-forma lidi o‘rtacha 0,39 dollar, mebel va uy tovarlarida 4,39 dollar. Arzon lid tez oqim beradi, demak, zaxira ham tez kamayadi; qimmat lidli mebelda esa asosiy tekshiruv — ishlab chiqarish muddati. Bu raqamlar reklamaga oid, sotuv hajmi emas.

Elektroasboblar ulgurjisi bo‘yicha misolni [TEH keysi](/blog/keys-teh-elektr-asboblar/)da ko‘rish mumkin. O‘z do‘koningiz uchun [bepul audit so‘rang](/ariza/).

## Ko‘p uchraydigan xatolar

- Qoldiq katagiga qo‘lda raqam yozish.
- Qaytarilgan tovarni yozmaslik: u “Kirim” bo‘lib, izohida “qaytarish” deb qayd etilsin.
- Bir tovarni turli birlikda hisoblash (dona va quti).
- Bir faylni bir necha kishi nusxalab yuritishi.

Faylni bulutda bitta nusxada saqlang va varaqdagi formulali ustunlarni himoyalang.

## Inventarizatsiya qanday o‘tkaziladi

Inventarizatsiya — javondagi haqiqiy sonni jadvaldagi qoldiq bilan solishtirish. Sanash paytida harakat to‘xtatiladi, farq alohida “Tuzatish” operatsiyasi bilan yoziladi va sababi ko‘rsatiladi. Qimmat va tez sotiladigan tovarlarni tez-tez, masalan har hafta, qolganini oyda yoki chorakda sanash mantiqan to‘g‘ri.

## Excel qachon yetmay qoladi

Bir nechta filial, shtrix-kod skaneri, kassa bilan bog‘lanish yoki kuniga yuzlab operatsiya paydo bo‘lsa, maxsus hisob dasturiga o‘tish vaqti. Ungacha Excel arzon va tushunarli yechim; o‘tishda tovarlar ro‘yxati va boshlang‘ich qoldiq tayyor bo‘ladi.

## Jadvaldan qanday qaror chiqariladi

Qoldiqni bilish yarim ish: foyda qaysi tovarni qachon va qancha buyurtma qilishni aniqlashda. Buning uchun qoldiq varag‘iga ikki ustun qo‘shing: oxirgi 30 kunlik chiqim va “necha kunga yetadi”. Ikkinchisi qoldiqni kunlik o‘rtacha chiqimga bo‘lish bilan topiladi.

| Tovar (shartli) | Qoldiq | 30 kunda chiqim | Necha kunga yetadi | Qaror |
|---|---|---|---|---|
| Sement M400 | 115 qop | 240 | 14 | yetkazish muddatiga qarab buyurtma |
| Gips | 300 qop | 60 | 150 | yangi xarid to‘xtatilsin, aksiya |
| Kafel yelimi | 12 qop | 90 | 4 | zudlik bilan buyurtma |

Kunlik chiqim = 30 kunlik chiqim ÷ 30. Uzoq yotgan tovar pulni muzlatadi, tez tugaydigani esa sotuvni yo‘qotadi. Shu jadvalni haftada bir saralab, eng yuqori va eng past uch qatorni ko‘rib chiqish kifoya. Mavsumiy tovarda faqat oxirgi oyga qaramang: o‘tgan yilning shu davrini ham solishtiring. Buyurtma nuqtasi va ehtiyot zaxirani batafsil hisoblash [tovar zaxirasini rejalashtirish](/blog/tovar-zaxirasini-rejalashtirish/) maqolasida ko‘rsatilgan.

Faylni ishga tushirishdan oldin boshlang‘ich qoldiqni bir kunda to‘liq sanab chiqing. Taxminiy raqamdan boshlangan hisob birinchi inventarizatsiyadayoq farq beradi va jamoa jadvalga ishonmay qo‘yadi. Yozuv kiritish uchun bitta mas’ulni, u yo‘q kunlar uchun o‘rinbosarni belgilang.

## Haftalik nazorat ro‘yxati

Jadval ishonchli qolishi uchun haftada 20 daqiqalik tekshiruv yetadi. Manfiy qoldiq bormi — u yozilmagan kirim yoki noto‘g‘ri artikul belgisi. Hujjat raqami bo‘sh qatorlar bormi. “Buyurtma bering” holatidagi tovarlar xaridchiga yuborildimi. Faylning zaxira nusxasi olindimi. Har bir savolga “ha” yoki “yo‘q” deb javob yozib boring: takrorlanayotgan “yo‘q” jarayonning qaysi joyi oqsayotganini ko‘rsatadi.

Oy yakunida qoldiq qiymatini alohida varaqqa saqlab qo‘ying: oylarni solishtirish osonlashadi.

## Savol-javob

### Excel o‘rniga Google Sheets bo‘ladimi?

Ha, SUMIFS va VLOOKUP u yerda ham ishlaydi. Bir vaqtda bir necha kishi telefondan yozsa, Google Sheets qulayroq.

### Minimal qoldiqni qanday belgilash kerak?

Kunlik o‘rtacha sotuvni yetkazib berish kunlariga ko‘paytiring va ehtiyot zaxira qo‘shing. Masalan, kuniga 8 qop sotilsa, yetkazish 5 kun bo‘lsa, chegara kamida 40 qop.

### Makros kerakmi?

Yo‘q. Oddiy do‘kon uchun formula va ochiladigan ro‘yxat yetadi; makros xato topishni qiyinlashtiradi.

## Xulosa

Yaxshi ombor jadvali sodda: tovarlar, harakatlar, qoldiq. Har operatsiya yoziladi, qoldiq hisoblanadi, farq inventarizatsiya bilan tekshiriladi. Bugun eng ko‘p sotiladigan 20 ta tovar bilan boshlang, keyin ro‘yxatni kengaytiring.

## Shu mavzuda yana

- [Ombor hisobi nima: usullari, formula va jadval shabloni](/blog/ombor-hisobi-nima/)
- [Ombor hisobi jadvali namuna: kirim, chiqim, qoldiq](/blog/ombor-hisobi-jadvali-namuna/)
- [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/)
