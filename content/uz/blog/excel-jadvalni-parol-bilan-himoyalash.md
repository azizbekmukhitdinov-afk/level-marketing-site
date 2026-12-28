---
title: Excel jadvalni parol bilan himoyalash: varaq va fayl
description: Excel varag‘ini parol bilan qulflash, ayrim kataklarni ochiq qoldirish, faylni shifrlash va Google Sheets himoyasi: farqlari va cheklovlari.
date: 2026-12-27
slug: excel-jadvalni-parol-bilan-himoyalash
type: article
tags: excel, parol, varaqni himoyalash, ma’lumot xavfsizligi
key: excel-jadvalni-parol-bilan-himoyalash
rubric: biznes
cohort: biz3
---

Excel jadvalini parol bilan himoyalash uchun Review → Protect Sheet ni bosing va parol kiriting: kataklarni o‘zgartirib bo‘lmaydi. Faylni umuman ochib bo‘lmasligi kerak bo‘lsa, File → Info → Protect Workbook → Encrypt with Password ishlatiladi. Bu ikki himoya boshqa-boshqa vazifani bajaradi.

## Varaq himoyasi, kitob himoyasi va fayl shifri farqi

Varaq himoyasi tasodifiy o‘zgartirishning oldini oladi, xavfsizlik vositasi emas — buni Microsoftning o‘zi ta’kidlaydi.

| Usul | Nimani to‘sadi | Qachon kerak |
|---|---|---|
| Protect Sheet | qulflangan kataklarni tahrirlash | formulali shablon xodimga beriladi |
| Protect Workbook | varaq qo‘shish, o‘chirish, yashirinini ochish | hisobot tuzilishi saqlansin |
| Encrypt with Password | faylni ochish | maxfiy ma’lumot bor fayl |

## Ayrim kataklarni ochiq qoldirib varaqni qulflash

Standart holatda barcha kataklar “qulflangan” deb belgilangan, shuning uchun avval kiritish kataklarini ochish kerak.

1. Xodim to‘ldiradigan kataklarni belgilang, masalan B2:C200.
2. Ctrl+1 → Protection → Locked belgisini olib tashlang.
3. Review → Protect Sheet.
4. Nimalarga ruxsat berilishini belgilang (saralash, filtr va boshqalar).
5. Parol kiriting va tasdiqlang.

Shartli misol — narx kalkulyatori:

| Mahsulot (A) | Miqdor (B) | Chegirma (C) | Narx (D) | Summa (E) |
|---|---|---|---|---|
| Stul | 4 | 5% | 450 000 | `=B2*D2*(1-C2)` |

B va C ochiq, D va E qulflangan: menejer miqdor va chegirmani yozadi, narx va formulani buzolmaydi. Himoyani olish — Review → Unprotect Sheet. Batafsil [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/protect-a-worksheet).

## Faylni parol bilan shifrlash

File → Info → Protect Workbook → Encrypt with Password ni tanlang va parolni ikki marta kiriting. Parol katta-kichik harfni farqlaydi. Muhim ogohlantirish: unutilgan parolni Microsoft tiklay olmaydi, fayl ochilmay qoladi. Parolni parol menejerida saqlang va uni faylning o‘zi bilan bitta xabarda yubormang. Rasmiy ko‘rsatma: [Excel faylni himoyalash](https://support.microsoft.com/en-us/excel/get-started/protect-an-excel-file).

## Level Marketing tajribasi: mijoz bazasiga kim kiradi

Biz Toshkentdagi marketing agentlikmiz va Meta reklama kabinetlarida $700 000 dan ortiq byudjet bilan ishlaganmiz. Reklamadan kelgan arizalar — pul to‘lab olingan ma’lumot: ta’lim yo‘nalishida birgina lid-forma arizasi kabinetlarimiz bo‘yicha o‘rtacha $1.59 turadi. Bazaning har bir tasodifan o‘chgan qatori shu xarajatni yo‘qotadi.

Maslahatimiz: bitta umumiy parol o‘rniga huquqlarni ajrating — kiritish kataklari xodimga, formulalar va narxlar egaga. Ishdan ketgan xodimning kirishini o‘sha kunning o‘zida yoping va haftalik nusxa oling. Parol qo‘yilgan varaq ham ko‘chirib olinishi mumkin, shuning uchun maxfiy bazani keraksiz odamga umuman bermang.

Arizalar qanday saqlanayotganini [bepul auditda](/ariza/) ko‘rib beramiz.

Yana bir qoida: shablonning himoyalanmagan asl nusxasini egada saqlang. Xodimlarga faqat nusxa beriladi va formulani tuzatish kerak bo‘lsa, ish to‘xtab qolmaydi.

Himoya sozlamalarini chorakda bir qayta ko‘rib chiqing.

Himoyani kim yoqqanini va qachonligini yozib boring.

## Google Sheets’da himoya

Google Sheets’da Data → Protect sheets and ranges bo‘limida varaq yoki diapazon tanlanadi. Tahrirlashni faqat o‘zingizga yoki tanlangan odamlarga qoldirish mumkin, yoki shunchaki ogohlantirish qo‘yiladi. Parol qo‘yish imkoni yo‘q. [Google yordami](https://support.google.com/docs/answer/1218656?hl=en) buni xavfsizlik chorasi sifatida ishlatmaslikni aytadi: himoyalangan jadvalni ham ko‘chirish va eksport qilish mumkin.

## Ko‘p uchraydigan xatolar

Locked belgisini olmasdan varaqni himoyalash — xodim hech narsa yoza olmay qoladi. Parolsiz himoya qo‘yish — uni istalgan odam yechadi. Formulani ko‘rsatmaslik kerak bo‘lsa, katak formatida Hidden belgisini ham qo‘ying. Filtr ishlashi kerak bo‘lsa, himoyadan oldin filtrni yoqing va ruxsatlar ro‘yxatida belgilang.

## Bir varaqda turli xodimlarga turli diapazon

Har kim faqat o‘z ustunini tahrirlashi kerak bo‘lsa, Excel’da Review → Allow Edit Ranges oynasi bor: diapazon belgilanadi va unga alohida parol beriladi. Keyin varaq umumiy tartibda himoyalanadi. Google Sheets’da buning o‘rniga har bir diapazon uchun alohida himoya qo‘shib, tahrirlovchilarni tanlaysiz.

Shartli taqsimot namunasi:

| Diapazon | Kim tahrirlaydi | Nima yozadi |
|---|---|---|
| A2:C200 | operator | sana, ism, telefon |
| D2:D200 | sotuvchi | holat |
| E2:E200 | hisobchi | to‘lov |
| F2:F200 | hech kim | formula |

## Himoyadan oldin tekshiruv ro‘yxati

- Kiritish kataklari ochilganmi va ular boshqa rang bilan ajratilganmi?
- Filtr va saralash kerak bo‘lsa, ruxsatlar ro‘yxatida belgilandimi?
- Parol parol menejeriga yozildimi va zaxira egasi kimligi aniqmi?
- Faylning himoyasiz nusxasi alohida joyda saqlandimi?
- Sinov uchun boshqa xodim kabi ma’lumot kiritib ko‘rdingizmi?

Oxirgi band eng foydali: ko‘p xato faqat varaqni oddiy foydalanuvchi sifatida ishlatganda ko‘rinadi.

## Shaxsiy ma’lumot bor fayllar

Telefon, pasport yoki to‘lov ma’lumoti bor faylni parol bilan yopish yetarli emas. Unda nechta odamga haqiqatan kerakligini o‘ylang, keraksiz ustunlarni o‘chirib bering va nusxalar qayerda yotganini bilib turing. Pochtaga yuborilgan har bir nusxa sizning nazoratingizdan chiqadi.

## Parolni qanday tanlash va saqlash

Qisqa va oson parol himoyaning foydasini kamaytiradi. Uzun, boshqa joyda ishlatilmagan ibora tanlang va uni parol menejerida saqlang. Parolni faylning ichiga, fayl nomiga yoki shu faylni yuborayotgan xabarga yozmang. Uni boshqa kanal orqali bering, masalan fayl pochtada bo‘lsa, parolni og‘zaki ayting.

Jamoada quyidagilarni oldindan hal qiling:

| Savol | Kelishuv namunasi |
|---|---|
| Parolni kim biladi? | ega va bitta mas’ul xodim |
| Xodim ketsa nima bo‘ladi? | parol o‘sha kuni almashtiriladi |
| Nusxa qayerda? | egasining himoyalangan papkasida |
| Parol qachon yangilanadi? | jamoa o‘zgarganda |

Eng muhimi, parol unutilsa, ochish parolini tiklab bo‘lmasligini hamma bilsin. Shuning uchun shifrlashdan oldin parol menejeriga yozib, faylni yopib qayta ochib tekshiring.

## Himoya o‘rnini bosmaydigan narsa

Parol nusxa olishning o‘rnini bosmaydi: fayl o‘chib ketishi yoki buzilishi mumkin. Muhim jadvalning zaxira nusxasini boshqa joyda saqlang va vaqti-vaqti bilan undan tiklab ko‘ring. Ochilmaydigan nusxa nusxa emas.

## Savol-javob

### Parolni unutsam nima qilaman?

Faylni ochish paroli tiklanmaydi. Nusxa va parol menejeri yagona kafolat.

### Faqat bitta ustunni qulflasa bo‘ladimi?

Ha: qolgan kataklardan Locked belgisini olib, keyin varaqni himoyalang.

### Himoyalangan varaqda ro‘yxat ishlaydimi?

Katak ochiq bo‘lsa, [ochiladigan ro‘yxat](/blog/excel-da-ochiladigan-royxat-yasash/) ishlaydi.

### Excel va Google Sheets o‘rtasida himoya saqlanadimi?

To‘liq emas. Format almashtirgandan keyin sozlamalarni qayta tekshiring.

## Xulosa

Shablon uchun varaq himoyasi, maxfiy fayl uchun shifr, jamoaviy jadval uchun kirish huquqlari. Savdo ma’lumotlarini jadvaldan CRM’ga o‘tkazish vaqti kelganini bilmoqchi bo‘lsangiz, [bepul audit](/ariza/) so‘rang.

## Shu mavzuda yana

- [Excel da sarlavha qatorini muzlatish: qator va ustun](/blog/excel-da-sarlavha-qatorini-muzlatish/)
- [Excel da ochiladigan ro‘yxat yasash: bosqichma-bosqich](/blog/excel-da-ochiladigan-royxat-yasash/)
- [Excel yoki Google Sheets farqi: biznesga qaysi biri](/blog/excel-yoki-google-sheets-farqi/)
