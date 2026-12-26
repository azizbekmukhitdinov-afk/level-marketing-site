---
title: Excel da hisob-faktura shakli tayyorlash: formulalar
description: Excel da hisob-faktura shakli tayyorlash: to‘lov uchun hisob maketi, narxni avtomatik tortish, QQS va jami formulalari, raqamlash va PDF.
date: 2026-12-27
slug: excel-da-hisob-faktura-shakli-tayyorlash
type: article
tags: excel, hisob-faktura, shablon, to‘lov
key: excel-da-hisob-faktura-shakli-tayyorlash
rubric: biznes
cohort: biz3
---

Excel da hisob-faktura shaklini tayyorlash uchun yuqorida rekvizitlar, o‘rtada tovarlar jadvali (soni × narx), pastda jami, QQS va to‘lov muddati joylashtiriladi. Narx alohida ro‘yxatdan formula bilan tortiladi. Muhim: bunday fayl to‘lov uchun hisob sifatida ishlatiladi, rasmiy elektron hisob-faktura esa operator tizimida tuziladi.

## Avval farqni aniqlang

O‘zbekistonda soliq maqsadidagi hisob-faktura elektron ko‘rinishda rasmiylashtiriladi ([elektron hisob-faktura qo‘llanmasi](/blog/elektron-hisob-faktura/)). Excel shabloni mijozga «qancha va qayerga to‘lash kerak»ligini ko‘rsatadigan hisobvaraq uchun mos. Sarlavhaga «To‘lov uchun hisobvaraq» deb yozing, chalkashlik bo‘lmaydi.

## Maket: qaysi katakda nima

| Kataklar | Mazmun |
|---|---|
| A1:F1 | «To‘lov uchun hisobvaraq № … sana …» |
| A3:F6 | Sotuvchi: nom, STIR, manzil, bank, h/r, MFO |
| A8:F9 | Xaridor: nom, STIR, shartnoma raqami |
| A11:F11 | №, Nomi, Birlik, Soni, Narx, Summa |
| A12:F21 | Tovar qatorlari |
| E22:F24 | Jami, QQS, to‘lovga |
| A26:F28 | Muddat, imzo, izoh |

## Formulalar

«Narxlar» varag‘ida A ustunida nom, B da narx, C da birlik bo‘lsin. Tovar nomini Data → Data Validation → List orqali tanlanadigan qiling ([ochiladigan ro‘yxat](https://support.microsoft.com/en-us/excel/get-started/create-a-drop-down-list)).

- Narx (E12): `=IF(B12="";"";XLOOKUP(B12;Narxlar!A:A;Narxlar!B:B))`
- Summa (F12): `=IF(B12="";"";D12*E12)`
- Jami (F22): `=SUM(F12:F21)`
- QQS (F23): `=ROUND(F22*$H$1;2)`, H1 da stavka
- To‘lovga (F24): `=F22+F23`

Eski Excelda XLOOKUP o‘rniga =VLOOKUP(B12;Narxlar!A:B;2;0). Ingliz sozlamasida ; o‘rniga vergul. QQS to‘lovchisi bo‘lmasangiz, F23 ni olib tashlab, «QQSsiz» deb yozing; stavkalar haqida [QQS formulalari](/blog/excel-da-qqs-ajratish-va-qoshish-formulasi/) maqolasida. Summani so‘z bilan yozish uchun [SonSoz funksiyasi](/blog/excel-da-raqamni-soz-bilan-yozish/) qo‘l keladi.

## Raqamlash va saqlash

Raqamlarni yoddan qo‘ymang, alohida «Reyestr» varag‘ida yuriting: A — raqam, B — mijoz, C — summa, D — to‘lov muddati, E — holat, F — sana. Keyingi raqam: =MAX(Reyestr!A:A)+1. Tayyor hujjatni File → Export → PDF qilib yuboring, Excel faylini esa shablon (.xltx) sifatida saqlang: har safar toza nusxa ochiladi. Chop etishdan oldin [bir sahifaga sig‘diring](/blog/excel-jadvalni-bir-sahifaga-sigdirib-chop-etish/).

## Level Marketing tajribasi: hisob qancha tez ketsa, shuncha yaxshi

Level Marketing — Toshkentdagi marketing agentligi; 3 yildan beri ishlaymiz, 30 dan ortiq brend bizga ishonadi. Reklama ariza olib keladi, sotuv esa to‘lov bilan tugaydi. Shu oraliqda mijoz «hisob yuboring» degan paytda kutib qolsa, qaror sovuydi. Bizning me’yorimiz — arizaga 30 daqiqa ichida javob; hisobvaraqni ham shu kuni yuborishni maslahat beramiz.

Reklama kabinetlarimiz bo‘yicha mebel va interyerda lid formasidagi bitta lid o‘rtacha 4,39 dollar, buyurtma asosidagi ishlarda esa mijoz hisobvaraq so‘rashi mumkin. Narxlar ro‘yxati bitta varaqda bo‘lsa, menejer eski narx bilan hujjat yuborib qo‘ymaydi.

Arizadan to‘lovgacha bo‘lgan yo‘lingizni birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

Shu kichik intizom to‘lovni tezlashtiradi.

Narx ro‘yxatini kim yangilashini ham belgilab qo‘ying.

Javobgar va muddat aniq bo‘lsin.

## To‘ldirilgan misol

Shartli misol, H1 = 12%:

| № | Nomi | Birlik | Soni | Narx | Summa |
|---|---|---|---|---|---|
| 1 | Yozuv stoli | dona | 4 | 950 000 | 3 800 000 |
| 2 | Ofis kursisi | dona | 4 | 620 000 | 2 480 000 |
| 3 | Yetkazib berish | xizmat | 1 | 220 000 | 220 000 |

Jami: 6 500 000. QQS 12%: 780 000. To‘lovga: 7 280 000 so‘m.

## Yuborishdan oldin tekshiring

- Rekvizitlar va STIR shartnomadagi bilan bir xil.
- Qatorlar yig‘indisi jamiga teng, bo‘sh qatorlar ko‘rinmayapti.
- Raqam takrorlanmagan, sana to‘g‘ri.
- To‘lov muddati va narx amal qilish muddati yozilgan.
- Formulalar turgan kataklar himoyalangan: Review → Protect Sheet, to‘ldiriladigan kataklar esa oldindan Format Cells → Protection → Locked belgisidan chiqarilgan.

## Shablonni himoyalash va foydalanish tartibi

Shakl bir necha xodimga tarqalganda formulalar tez buziladi. Avval hamma katakni tanlab, Format Cells → Protection → Locked turganini qoldiring, so‘ng faqat to‘ldiriladigan kataklardan (xaridor, nom, soni, sana) bu belgini oling va Review → Protect Sheet ni yoqing. Endi menejer narx va jami formulasiga tasodifan yozib qo‘ymaydi.

Ish tartibi oddiy:

1. Shablondan yangi nusxa ochiladi.
2. Reyestrdan keyingi raqam olinadi.
3. Xaridor va tovarlar kiritiladi.
4. Jami summa kelishuv bilan solishtiriladi.
5. PDF saqlanib, mijozga yuboriladi.
6. Reyestrda holat «yuborildi» deb belgilanadi, pul tushgach «to‘landi».

## To‘lanmagan hisoblarni kuzatish

Reyestrdagi «Muddat» ustuni bu yerda kerak bo‘ladi. Kechikkanlarni topish: =IF(AND(E2<>"to‘landi";D2<TODAY());"kechikdi";""), bu yerda D — muddat, E — holat. Umumiy kutilayotgan summa: =SUMIFS(C:C;E:E;"<>to‘landi"). Shu ikki formula haftalik qo‘ng‘iroqlar ro‘yxatini beradi.

## Bir nechta yetkazib beruvchi rekvizitlari

Korxonada ikki hisob raqami yoki ikki yuridik shaxs bo‘lsa, «Rekvizit» varag‘ida ikkalasini saqlang va shablonda ro‘yxatdan tanlang, qolgan qatorlar XLOOKUP bilan to‘ladi. Shunda mijozga eski hisob raqami ketib qolmaydi.

## Chegirma va oldindan to‘lov qatorlari

Chegirma bo‘lsa, uni narxga yashirmang va jamlash diapazoni ichiga ham qo‘ymang (aylana havola paydo bo‘ladi), jamidan keyingi alohida qatorda ko‘rsating. Masalan, G22 = F22 (jami), G23 = G22*5% (chegirma), G24 = G22-G23, G25 = ROUND(G24*$H$1;2) (QQS chegirmali summadan), G26 = G24+G25 (to‘lovga). Oldindan to‘lov shart bo‘lsa, «Hozir to‘lanadi» qatorini =ROUND(G26*50%;0) bilan chiqaring va qolganini alohida yozing. Mijoz qancha va qachon to‘lashini bir qarashda ko‘radi.

Shablonni ishga tushirishdan oldin sinov hisobini chop etib ko‘ring.

## Savol-javob

### Shablonni qayerdan olsa bo‘ladi?

Excel’da File → New orqali «invoice» qidirib tayyor maket topish mumkin, ammo rekvizit va QQS qatorlarini o‘zingizga moslang.

### Muhr va imzo shartmi?

Hisobvaraqda nima talab qilinishini mijoz buxgalteriyasi va shartnoma belgilaydi. Kelishib oling.

### Valyutada hisob chiqarsam bo‘ladimi?

To‘lov valyutasi shartlarini yurist bilan tekshiring. Ichki hisob uchun [kurs bo‘yicha qayta hisoblash](/blog/excel-da-valyuta-kursi-bilan-qayta-hisoblash/) formulalari bor.

### Ko‘p qatorli buyurtmada nima qilaman?

Jadvalni Table (Ctrl+T) qiling, jami formulasi yangi qatorlarni ham oladi.

## Xulosa

Rekvizitlarni bir marta yozing, narxni ro‘yxatdan torting, jami va QQSni formulaga bering, raqamni reyestrda yuriting va PDF yuboring.

## Shu mavzuda yana

- [Excel da raqamni so‘z bilan yozish: tayyor VBA funksiya](/blog/excel-da-raqamni-soz-bilan-yozish/)
- [Excel da QQS ajratish va qo‘shish formulasi](/blog/excel-da-qqs-ajratish-va-qoshish-formulasi/)
- [Hisobvaraq namuna: to‘lov uchun tayyor shablon](/blog/hisobvaraq-namuna/)
