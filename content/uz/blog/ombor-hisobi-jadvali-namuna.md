---
title: Ombor hisobi jadvali namuna: kirim, chiqim, qoldiq
description: Ombor hisobi jadvali namunasi: tovarlar ro‘yxati, kirim-chiqim varaqlari, qoldiq formulasi, minimal zaxira signali va inventarizatsiya tartibi.
date: 2026-12-25
slug: ombor-hisobi-jadvali-namuna
type: article
tags: ombor hisobi, jadval, namuna, Excel, tovar qoldig‘i
key: ombor-hisobi-jadvali-namuna
rubric: biznes
cohort: biz
---

Ombor hisobi jadvali — tovarning qancha kelgani, qancha ketgani va hozir qancha qolganini ko‘rsatadigan jadval. Eng sodda tuzilma uch varaqdan iborat: tovarlar ro‘yxati, kirim-chiqim jurnali va qoldiq. Qoldiq formulasi: boshlang‘ich qoldiq + kirim − chiqim. Quyida tayyor ustunlar, misol va formulalar.

## Ombor hisobi jadvali namunasi

**1-varaq: tovarlar ro‘yxati**

| Kod | Nomi | Birlik | Kirim narxi, so‘m | Minimal qoldiq |
|---|---|---|---|---|
| A-01 | Parda matosi oq | metr | 45 000 | 50 |
| A-02 | Parda matosi jigarrang | metr | 48 000 | 40 |
| F-10 | Furnitura to‘plami | dona | 12 000 | 100 |

**2-varaq: harakatlar jurnali**

| Sana | Kod | Turi | Miqdor | Hujjat | Kim |
|---|---|---|---|---|---|
| 01.12 | A-01 | Kirim | 200 | yuk xati | omborchi |
| 03.12 | A-01 | Chiqim | 65 | buyurtma №14 | omborchi |
| 05.12 | A-01 | Chiqim | 90 | buyurtma №19 | omborchi |

Raqamlar shartli. Har bir harakat alohida qator: kirim yoki chiqimni tuzatish uchun eski qatorni o‘chirmang, tuzatish qatori qo‘shing.

## Qoldiq qanday hisoblanadi

Qoldiq = boshlang‘ich + kirim − chiqim. Misolda boshlang‘ich 0: 0 + 200 − 65 − 90 = 45 metr. Minimal qoldiq 50 bo‘lgani uchun A-01 buyurtma qilinishi kerak.

| Kod | Boshlang‘ich | Kirim | Chiqim | Qoldiq | Holat |
|---|---|---|---|---|---|
| A-01 | 0 | 200 | 155 | 45 | Buyurtma qiling |
| A-02 | 30 | 100 | 60 | 70 | Yetarli |
| F-10 | 500 | 0 | 420 | 80 | Buyurtma qiling |

Excel yoki Google Sheets’da kirim miqdori: `=SUMIFS(D:D;B:B;"A-01";C:C;"Kirim")`. Qoldiq varag‘idagi holat ustuni (minimal qoldiq «Tovarlar» nomli 1-varaqdan olinadi): `=IF(E2<VLOOKUP(A2;Tovarlar!A:E;5;FALSE);"Buyurtma qiling";"Yetarli")`. Ajratuvchi vergul yoki nuqtali vergul bo‘lishi sozlamaga bog‘liq.

## Minimal qoldiq qanday belgilanadi

Sodda usul: kunlik o‘rtacha sotuv × yetkazib berish kunlari + zaxira. Shartli misol: kuniga 4 metr, yetkazib berish 10 kun, zaxira 10 metr. Minimal qoldiq 4 × 10 + 10 = 50 metr. Mavsumda sotuv oshsa, raqamni qayta hisoblang. Batafsil: [tovar zaxirasini rejalashtirish](/blog/tovar-zaxirasini-rejalashtirish/) va [ABC tahlil](/blog/abc-tahlil/).

## Level Marketing tajribasi: reklama ombordagi tovarga qarab

Level Marketing — Toshkentdagi marketing agentligi: 3 yillik tajriba, 25 dan ortiq mutaxassis. Portfelimizda 20 dan ortiq mebel va interyer loyihasi, 5 dan ortiq elektronika va asbob do‘koni bor. Reklamani rejalashtirganda ombor holatini birinchi tekshirishni maslahat beramiz: tugayotgan tovarni targetga qo‘ysangiz, arizalar keladi, menejer esa «yo‘q» deydi. Bizning kabinetlarimizda elektronika va asbob do‘konlari bo‘yicha o‘rtacha ariza narxi 0,39 dollar atrofida, mebel va interyerda 4,39 dollar — bu reklama ko‘rsatkichlari, sotuv emas. Qimmat ariza tovarsiz qolsa, byudjet behuda ketadi. Reklama va zaxirani birga ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

Aksiya boshlashdan oldin kutilayotgan buyurtma sonini qoldiq bilan solishtiring: ariza ko‘p bo‘lib, tovar yetmasa, mijozda yomon taassurot qoladi.



## Inventarizatsiya tartibi

Jadval faqat omborni haqiqatda sanaganda ishonchli bo‘ladi.

1. Oyiga bir marta yoki muhim tovarlar uchun haftada bir marta sanang.
2. Sanash vaqtida kirim-chiqimni to‘xtating yoki alohida belgilang.
3. Jadval va haqiqiy qoldiqni solishtiring.
4. Farqning sababini yozing: hisobga olinmagan sotuv, buzilish, xato.
5. Tuzatishni alohida qator bilan kiriting.

## Ko‘p uchraydigan xatolar

- bitta tovar bir necha nom bilan yozilgan;
- chiqim kechikib kiritiladi;
- minimal qoldiq umuman belgilanmagan;
- jadvalga bir necha kishi turlicha yozadi.

Ombor va sotuv jarayoni kattalashganda dasturga o‘tish qulayroq, lekin jadvalda tartib bo‘lmasa, dastur ham yordam bermaydi.

## Ortiqcha va sekin sotiladigan tovar

Ombor faqat yetishmovchilik emas, muzlab qolgan pul ham. Jadvalga «oxirgi sotuv sanasi» ustunini qo‘shing va 60 kundan beri harakat bo‘lmagan tovarlarni alohida ko‘ring (muddat shartli).

| Kod | Qoldiq | Oxirgi sotuv | Chora |
|---|---|---|---|
| B-07 | 120 | 75 kun oldin | to‘plamga qo‘shish |
| C-03 | 40 | 10 kun oldin | oddiy rejada |
| D-11 | 200 | 130 kun oldin | chegirma yoki qaytarish |

Chegirmaga qo‘yishdan oldin tannarxni tekshiring: zarar bilan sotilayotganini bilib qaror qiling. Sekin tovarni reklamada alohida aksiya bilan taklif qilish ham mumkin.

## Omborchi ish tartibi

Kirim tovar kelgan kuni yoziladi, chiqim jo‘natish vaqtida. Kun oxirida kiritilmagan yuk xati qolmasin. Har qatorga hujjat raqami yozilsa, keyin farqni topish oson. Jadvalni faqat mas’ul tahrir qilsin, boshqalar ko‘rsin. Qaytarilgan tovar va brak alohida tur sifatida belgilansin, aks holda ular sotuvga aralashib ketadi.

## Hisobni haftalik ko‘rib chiqish

Har dushanba uch narsani tekshiring: minimal darajadan past tovarlar, kechikayotgan yetkazib berishlar va jadval bilan kutilayotgan yirik buyurtmalar. Shunga qarab yetkazib beruvchiga buyurtma yuboring va aksiya rejasini tuzating.

| Tekshiruv | Kim | Natija |
|---|---|---|
| Minimal qoldiq | omborchi | xarid ro‘yxati |
| Yo‘ldagi tovar | ta’minotchi bilan aloqa | kelish sanasi |
| Katta buyurtma | sotuv rahbari | zaxira band qilish |

Buyurtma qilingan, lekin kelmagan tovarni alohida «yo‘lda» ustunida ko‘rsating, aks holda xarid ikki marta berilishi mumkin. Har hafta shu tartib bilan yursangiz, favqulodda xaridlar va «bizda yo‘q» javoblari kamayadi.

## Birinchi marta joriy qilish

Jadvalni ochishdan oldin omborni to‘liq sanab, boshlang‘ich qoldiqni yozing. Har tovarga bitta kod bering va nomlarni kelishib oling. Birinchi haftada har kuni kechqurun jadval bilan haqiqiy holatni bir necha tovar bo‘yicha solishtiring. Xato ko‘p chiqsa, ustunlarni ko‘paytirmang, avval kiritish tartibini soddalashtiring. Omborchiga kirim va chiqimni kiritishni bir marta birga ko‘rsating va qisqa yo‘riqnomani jadvalning birinchi varag‘iga yozib qo‘ying.

## Savol-javob

### Qancha varaq kerak?

Uchta yetadi: tovarlar, harakatlar, qoldiq.

### Narxlar o‘zgarsa nima qilaman?

Kirim jurnaliga har bir partiya narxini yozing va tannarxni buxgalter tasdiqlagan usulda hisoblang.

### Shtrix-kod kerakmi?

Tovar turi ko‘p bo‘lsa foydali, kichik omborda kod ustuni kifoya.

### Telefondan kiritsa bo‘ladimi?

Ha, Google Forms orqali kiritish ham qulay, ma’lumot jadvalga tushadi.

## Xulosa

Kod, harakat jurnali, qoldiq formulasi va minimal signal — ombor hisobining asosi. Oyda bir marta sanashni odat qiling.

## Shu mavzuda yana

- [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/)
- [Xarajatlar jadvali namuna: ustunlar va formulalar](/blog/xarajatlar-jadvali-namuna/)
- [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/)
