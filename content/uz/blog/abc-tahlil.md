---
title: ABC tahlil: 10 tovarli misol va Google Sheets formulalari
description: ABC tahlil nima va qanday qilinadi: 10 tovarli hisob, Google Sheets uchun tayyor formulalar, ABC XYZ matritsasi bo‘yicha harakatlar va omborda muzlagan pul misoli.
date: 2026-12-06
slug: abc-tahlil
type: article
tags: ABC tahlil, XYZ tahlil, assortiment, ombor, savdo
key: abc-tahlil
rubric: sotuv
---

ABC tahlil — bu tovar yoki mijozlarni natijaga qo‘shgan hissasi bo‘yicha uch guruhga ajratish usuli: A — foydaning taxminan 80 foizini beradiganlar, B — keyingi 15 foiz, C — oxirgi 5 foiz. U qaysi tovar hech qachon tugamasligi, qaysi biri esa pulingizni omborda muzlatib turganini ko‘rsatadi.

## ABC tahlili nima uchun kerak

ABC tahlili e’tibor va pulni teng emas, hissaga qarab taqsimlash uchun kerak. Uning asosida Pareto qoidasi yotadi: natijaning katta qismini sabablarning kichik qismi beradi. «80/20» — qonun emas, kuzatuv; sizda 70/30 yoki 85/15 chiqishi mumkin.

Tahlil uchta amaliy savolga javob beradi:

- **Xarid:** qaysi tovarni haftada, qaysini oyda bir buyurtma qilamiz?
- **Reklama:** kontent va target byudjeti qaysi tovarga ketadi?
- **Chiqarish:** qaysi tovar o‘rniga yangisini qo‘ysa bo‘ladi?

Savolga qarab o‘lchov ham o‘zgaradi:

| Savol | Nimani o‘lchaymiz |
|---|---|
| Qaysi tovar biznesni boqadi? | Yalpi foyda |
| Omborda joy qanday taqsimlanadi? | Sotilgan dona yoki hajm |
| Qaysi mijozga alohida menejer kerak? | Mijoz bergan yalpi foyda |
| Qaysi yetkazib beruvchi bilan narx gaplashamiz? | Xarid summasi |

Ko‘pchilik tushum bo‘yicha qiladi va yanglishadi. Pastdagi misolda buni ko‘rasiz.

## ABC tahlil misoli: 10 ta tovar

Uy-ro‘zg‘or do‘koni, uch oylik savdo. Tushum 500 mln so‘m, yalpi foyda 150 mln so‘m (shartli misol). Chegara: jamlangan ulush 80% gacha — A, 95% gacha — B, qolgani — C.

| Tovar | Tushum, mln | Tushum bo‘yicha | Yalpi foyda, mln | Foydadagi ulush | Jamlangan | Foyda bo‘yicha |
|---|---|---|---|---|---|---|
| Choynak to‘plami | 95 | A | 38 | 25,3% | 25,3% | **A** |
| Qozon | 130 | A | 26 | 17,3% | 42,7% | **A** |
| Konteynerlar | 60 | A | 24 | 16,0% | 58,7% | **A** |
| Tova | 75 | A | 21 | 14,0% | 72,7% | **A** |
| Termos | 35 | B | 14 | 9,3% | 82,0% | **B** |
| Pichoqlar | 40 | A | 12 | 8,0% | 90,0% | **B** |
| Idish quritgich | 18 | C | 6 | 4,0% | 94,0% | **B** |
| Sochiq | 25 | B | 4 | 2,7% | 96,7% | **C** |
| Kesish taxtasi | 12 | C | 3 | 2,0% | 98,7% | **C** |
| Dasturxon | 10 | C | 2 | 1,3% | 100% | **C** |

To‘rtta tovar (A) foydaning 72,7 foizini, uchtasi (B) 21,3 foizini, uchtasi (C) 6 foizini beradi. Eng qizig‘i — uchta tovar o‘lchov almashganda guruhini o‘zgartirdi:

- **Sochiq** tushumda B edi, foydada C: 25 mln savdodan bor-yo‘g‘i 4 mln qoladi.
- **Idish quritgich** tushumda C edi, foydada B: savdosi kam, lekin har 18 mln dan 6 mln foyda.
- **Pichoqlar** A dan B ga tushdi.

Tushumga qarab sochiqni ko‘paytirib, quritgichni olib tashlagan do‘kon foydasini kamaytirgan bo‘lardi. Shuning uchun avval [tannarxni](/blog/tannarx-hisoblash/) aniq hisoblang, [marja va ustama](/blog/marja-va-ustama/)ni adashtirmang.

## Google Sheets’da ABC tahlil: tayyor formulalar

Jadvalni kassa yoki CRM’dan yuklang: A ustunida tovar nomi, B’da tushum, C’da yalpi foyda. Birinchi qator — sarlavha, tovarlar 2–11-qatorlarda. Keyin uchta formulani yozib, pastga torting.

| Katak | Formula | Nima beradi |
|---|---|---|
| D2 | `=C2/SUM(C$2:C$11)` | Foydadagi ulush |
| E2 | `=SUMIF(C$2:C$11;">="&C2)/SUM(C$2:C$11)` | Jamlangan ulush |
| F2 | `=IF(ROUND(E2;4)<=80%;"A";IF(ROUND(E2;4)<=95%;"B";"C"))` | Guruh |

E2 dagi formula jadvalni saralashni talab qilmaydi: u har tovar uchun «menga teng yoki mendan katta» foydalarni qo‘shadi. Yangi oy ma’lumotini qo‘ysangiz, guruhlar o‘zi yangilanadi. Jadvalingiz inglizcha sozlamada bo‘lsa, nuqtali vergul o‘rniga vergul qo‘ying. Xuddi shu formulalar Excel’da ham ishlaydi.

Tovaringiz 500 ta bo‘lsa, 11 o‘rniga 501 yozing — boshqa hech narsa o‘zgarmaydi.

## ABC XYZ tahlil: barqarorlikni qo‘shamiz

ABC tovar qancha foyda berishini, XYZ esa uning talabini qanchalik oldindan aytish mumkinligini ko‘rsatadi. XYZ uchun olti oylik sotuvning o‘zgaruvchanlik koeffitsiyenti olinadi: standart og‘ish ÷ o‘rtacha. X — 10% gacha, Y — 10–25%, Z — 25% dan yuqori.

Oylik donalar G–L ustunlarida bo‘lsa:

- M2: `=STDEV.P(G2:L2)/AVERAGE(G2:L2)`
- N2: `=IF(M2<=10%;"X";IF(M2<=25%;"Y";"Z"))`
- O2: `=F2&N2`

| Tovar | 6 oylik sotuv, dona | Koeffitsiyent | Guruh |
|---|---|---|---|
| Choynak to‘plami | 40, 44, 38, 42, 41, 35 | 7,2% | **AX** |
| Qozon | 30, 36, 24, 33, 27, 30 | 12,9% | **AY** |
| Termos | 10, 12, 20, 40, 58, 40 | 57,9% | **BZ** |
| Sochiq | 20, 5, 31, 12, 4, 48 | 77,7% | **CZ** |
| Dasturxon | 10, 11, 9, 10, 11, 9 | 8,2% | **CX** |

Termosga e’tibor bering: u tartibsiz emas, mavsumiy — qish yaqinlashgani sari o‘sadi. Formula ikkalasini ham Z deydi. Shuning uchun Z chiqqan A va B tovarlarni o‘tgan yilning shu oylari bilan qo‘lda solishtiring.

### Matritsa: 9 katakda nima qilamiz

| | X — barqaror | Y — o‘zgaruvchan | Z — tartibsiz |
|---|---|---|---|
| **A** | Hech qachon tugamasin: avtomatik buyurtma, haftalik nazorat | Zaxirani 1–2 hafta ko‘proq tuting | Qo‘lda rejalang, yetkazib beruvchi bilan tez yetkazishni kelishing |
| **B** | Oyiga ikki marta standart buyurtma | Oylik buyurtma, kichik zaxira | Mavsumdan oldin bitta partiya |
| **C** | Kam-kam, eng oddiy buyurtma | To‘plamga qo‘shib soting | Buyurtma bo‘yicha olib keling yoki chiqaring |

### Bu pulda qancha

Choynak to‘plamining uch oylik sotuvi tannarxda 57 mln so‘m (95 − 38), omborda 9,5 mln so‘mlik bor: 9,5 ÷ 57 × 90 = 15 kunlik zaxira. Sochiqda sotuv tannarxi 21 mln, omborda 18 mln so‘mlik: 77 kunlik. Eng ko‘p foyda beradigan tovar ikki haftada tugaydi, marjasi eng pasti ikki yarim oy yotadi.

Ikkalasini 30 kunga keltiramiz: sochiq 18 dan 7 mln ga tushadi, 11 mln so‘m bo‘shaydi. Choynakka 9,5 mln qo‘shiladi. **Yangi pul kiritmasdan** asosiy tovarning zaxirasi ikki barobar bo‘ldi. Qayta buyurtma nuqtasini hisoblash [tovar zaxirasini rejalashtirish](/blog/tovar-zaxirasini-rejalashtirish/) maqolasida, tovarni chiqarish qoidalari [SKU va assortiment boshqaruvi](/blog/sku-assortiment-boshqaruvi/)da.

## Mijozlar bo‘yicha ABC tahlil

Mijozlarni ham xuddi shu formulalar bilan ajratish mumkin: tovar o‘rniga mijoz nomi yoziladi. Ulgurji kompaniya misoli, 50 mijoz, yillik yalpi foyda 200 mln so‘m (shartli misol):

| Guruh | Mijozlar | Yalpi foyda | Ulush | Nima qilamiz |
|---|---|---|---|---|
| A | 9 | 158 mln | 79% | Shaxsiy menejer, oyiga bir suhbat, yillik kelishuv |
| B | 15 | 31 mln | 15,5% | A ga o‘tkazish rejasi: qo‘shimcha tovar taklifi |
| C | 26 | 11 mln | 5,5% | Bot, katalog va onlayn buyurtma, qo‘lda ish kam |

Bitta mijoz foydaning uchdan biridan ko‘pini bersa, u faqat A emas, xavf ham: ketsa, biznes qulaydi. Kim qachon oxirgi marta olganini ko‘rish uchun [RFM tahlil](/blog/rfm-tahlil/) kerak, muloqot uslubi uchun esa [mijoz turlari](/blog/mijoz-turlari/).

## ABC tahlildagi 6 ta xato

- **Bir oy olinadi.** Aksiya yoki bayram natijani buzadi. Kamida 3, yaxshisi 6–12 oy oling.
- **Yangi tovar C’ga tushadi.** U hali sotilishga ulgurmagan. Uch oygacha yangilarni tahlildan chiqaring.
- **C’ni birdan olib tashlashadi.** Dasturxon choynak bilan birga olinayotgan bo‘lsa, u A tovarni sotyapti. Avval cheklarni tekshiring.
- **Tugab qolgan tovar C bo‘lib chiqadi.** Talab bor edi, tovar yo‘q edi. Omborda bo‘lmagan kunlarni belgilang.
- **Bitta tovar 80% dan ko‘p beradi.** Formula uni A demaydi, qo‘lda A qo‘ying — va bunday bog‘liqlikdan xavotirlaning.
- **Tahlil bor, qaror yo‘q.** Har tahlildan uch ish chiqsin: nimani ko‘paytiramiz, nimani kamaytiramiz, nimani chiqaramiz.

## Savol-javob

### ABC tahlil qancha tez-tez qilinadi?

Har chorakda, mavsumiy biznesda mavsum oldidan ham. Formulalar tayyor bo‘lsa, bu yarim soatlik ish: yangi sotuvni yuklab, guruhi o‘zgargan tovarlarni ko‘rasiz.

### 80/15/5 chegarasini o‘zgartirsa bo‘ladimi?

Ha. Assortiment juda keng bo‘lsa, A uchun 70% olish mumkin. Muhimi — chegarani bir marta tanlab, davrlarni shu chegara bilan solishtirish.

### ABC va XYZ tahlil farqi nimada?

ABC hissani, XYZ barqarorlikni o‘lchaydi. ABC «qaysi tovar muhim» deydi, XYZ «uni qanchalik aniq rejalash mumkin» deydi. Xarid uchun ikkalasi kerak, reklama uchun ko‘pincha ABC yetadi.

### Xizmat biznesida ABC tahlil ishlaydimi?

Ha: tovar o‘rniga xizmat turi yoziladi. Salon yoki klinikada yalpi foydani usta soatiga bo‘lib ko‘ring — qimmat xizmat ko‘p vaqt olib, C’ga tushishi mumkin.

## Xulosa

ABC tahlil foydani kim berayotganini ko‘rsatadi, XYZ esa uni qanchalik ishonch bilan rejalashni. Bugun uch oylik sotuvni yuklang, yalpi foyda bo‘yicha uchta formulani qo‘ying va omborni A foydasiga qayta taqsimlang. A guruhi aniq bo‘lgach, reklama byudjeti ham o‘sha tovarlarga ishlayaptimi — buni Level Marketing‘ning bepul auditida tekshiramiz.

## Shu mavzuda yana

- [SKU va assortiment boshqaruvi: ABC/XYZ tahlil va o‘lik zaxira](/blog/sku-assortiment-boshqaruvi/)
- [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/)
- [RFM tahlil: Google Sheets’da mijozlarni 1–5 ball bilan baholash](/blog/rfm-tahlil/)
