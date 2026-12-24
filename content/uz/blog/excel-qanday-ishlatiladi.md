---
title: Excel qanday ishlatiladi: formulalar, jadval va namuna
description: Excel qanday ishlatiladi: birinchi jadval, SUM va SUMIF formulalari, filtr, PDF va CSV’ga saqlash. So‘mda to‘ldirilgan savdo jadvali namunasi bilan.
date: 2026-12-24
slug: excel-qanday-ishlatiladi
type: article
tags: Excel qanday ishlatiladi, Excel formulalari, jadval, savdo hisobi, Microsoft Excel
key: excel-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Excel — Microsoft’ning jadval dasturi: ma’lumot katakka yoziladi, formula esa uni o‘zi hisoblaydi. Ishlatish tartibi oddiy: yangi kitob oching, birinchi qatorga sarlavhalarni yozing, har bir sotuvni alohida qatorga kiriting, `=` bilan boshlanadigan formula qo‘ying va faylni saqlang. Quyida tayyor savdo jadvali namunasi bor.

## Excel qanday dastur

Excel fayli «kitob» (workbook), ichidagi har bir varaq «list» deyiladi. Varaq ustunlar (A, B, C) va qatorlar (1, 2, 3) kesishmasidagi kataklardan iborat, masalan B3. Katakda matn, son yoki formula bo‘ladi. Bitta varaqqa 1 048 576 qator va 16 384 ustun sig‘adi ([Microsoft ma’lumoti](https://support.microsoft.com/en-us/excel/get-started/import-or-export-text-txt-or-csv-files)), lekin biznes jadvali odatda bundan ancha kichik.

Excel Microsoft 365 obunasi va Office 2024 tarkibida keladi; brauzer versiyasi Microsoft akkaunt bilan ishlaydi. Google Sheets’da ham tamoyil bir xil: [Google Sheets marketolog uchun](/blog/google-sheets-marketolog-uchun/).

## Excel qanday ishga tushiriladi

| Qurilma | Qanday ochiladi |
|---|---|
| Windows | Start menyusida **Excel** deb yozing va oching |
| Mac | Applications papkasidan Excel |
| Brauzer | excel.cloud.microsoft manziliga kirib, Microsoft akkaunt bilan |
| Telefon | Google Play yoki App Store’dagi Microsoft Excel ilovasi |

Dastur yo‘q bo‘lsa, [Excel yuklab olish](/blog/excel-yuklab-olish/), kirishda muammo bo‘lsa [Excel kirish](/blog/excel-kirish/) maqolasi bor. Ochilgach, **File → New → Blank workbook** orqali bo‘sh kitob yarating ([Microsoft’ning asosiy vazifalar sahifasi](https://support.microsoft.com/en-us/excel/basic-tasks-in-excel)). Menyu tili ruscha bo‘lsa, shu bandlar ruscha nom bilan turadi, joylashuvi o‘zgarmaydi.

## Excel’da birinchi jadval: 6 qadam

1. **A1 dan boshlang** va bitta qatorga sarlavhalarni yozing: Sana, Mahsulot, Soni, Narx, Summa, Sotuvchi, Manba.
2. **Har bir sotuv — bitta qator.** Sarlavha va ma’lumot orasida bo‘sh qator qoldirmang.
3. Kiritib bo‘lgach **Enter** (pastga) yoki **Tab** (o‘ngga) bosing.
4. Summa ustuniga formula yozing va pastga torting.
5. **View → Freeze Panes → Freeze Top Row** bilan sarlavhani qotiring.
6. **Ctrl+S** (Mac’da Command+S) bilan saqlang. Fayl nomiga sana va mazmunni yozing: «savdo-2026-12».

Jadvalni belgilab **Ctrl+T** bossangiz, u «table» bo‘ladi: filtr tugmalari paydo bo‘ladi va yangi qator qo‘shilganda formula ko‘pincha o‘zi davom etadi.

## Tayyor namuna: savdo jadvali (shartli misol)

| Qator | Sana | Mahsulot | Soni | Narx | Summa | Sotuvchi | Manba |
|---|---|---|---|---|---|---|---|
| 2 | 01.12 | Choynak | 2 | 120 000 | 240 000 | Aziza | Instagram |
| 3 | 01.12 | Piyola to‘plami | 1 | 180 000 | 180 000 | Bekzod | Do‘kon |
| 4 | 02.12 | Choynak | 1 | 120 000 | 120 000 | Bekzod | Instagram |
| 5 | 03.12 | Lagan | 3 | 90 000 | 270 000 | Aziza | Telegram |
| 6 | 03.12 | Choynak | 2 | 120 000 | 240 000 | Aziza | Do‘kon |

Ustunlar: A sana, B mahsulot, C soni, D narx, E summa, F sotuvchi, G manba. E2 katakka `=C2*D2` yozing, so‘ng katakning o‘ng pastki burchagidagi kichik kvadratni E6 gacha torting. Excel formulani har qatorga moslab ko‘chiradi.

Endi hisoblaymiz (rus yoki Yevropa hudud sozlamasida vergul o‘rniga nuqtali vergul `;` yoziladi):

| Savol | Formula | Natija |
|---|---|---|
| Jami savdo qancha | `=SUM(E2:E6)` | 1 050 000 so‘m |
| Instagram’dan qancha | `=SUMIF(G2:G6,"Instagram",E2:E6)` | 360 000 so‘m |
| Aziza qancha sotdi | `=SUMIF(F2:F6,"Aziza",E2:E6)` | 750 000 so‘m |
| Choynak necha marta sotilgan | `=COUNTIF(B2:B6,"Choynak")` | 3 |
| O‘rtacha bitta sotuv | `=AVERAGE(E2:E6)` | 210 000 so‘m |
| 200 mingdan kattami | `=IF(E2>=200000,"Katta","Oddiy")` | Katta |

Agar Azizaga savdodan 5% mukofot bo‘lsa (shartli stavka): `=SUMIF(F2:F6,"Aziza",E2:E6)*5%` 37 500 so‘mni beradi. Stavkani alohida katakka, masalan J1 ga yozib `=...*$J$1` qilsangiz, uni bir joyda o‘zgartirasiz. `$` belgisi katakni qotiradi; Windows’da formulada **F4** tugmasi uni qo‘yadi.

## Narxlar ro‘yxatidan avtomatik olish

Narxni har safar qo‘lda yozmaslik uchun ikkinchi varaqqa «Narxlar» jadvali tuzing: A ustunda mahsulot, B ustunda narx. Keyin D2 ga:

`=XLOOKUP(B2,Narxlar!A:A,Narxlar!B:B)`

XLOOKUP [Excel 2016 va 2019’da yo‘q](https://support.microsoft.com/en-us/excel/functions/xlookup-function). Eski versiyada `=VLOOKUP(B2,Narxlar!A:B,2,FALSE)` ishlating. Ruscha interfeysda funksiyalar ruscha nom bilan yoziladi, shuning uchun formulani yozayotganda chiqadigan tavsiyalar ro‘yxatidan tanlang.

## Level Marketing tajribasi: hisobot jadvali nima uchun kerak

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25 dan ortiq mutaxassis, Meta reklama kabinetlarida 600 000 dollardan ortiq byudjet boshqarilgan. Jarayonimiz olti bosqichdan iborat: A nuqta (hozirgi holat), strategiyada reja va fakt, kontent, ishga tushirish, optimallashtirish va B nuqtadagi hisobot. Oylik hisobotni mijozning ofisida shaxsan taqdim etamiz.

Bundan amaliy qoida chiqadi: jadvalda faqat «jami savdo» bo‘lmasin, manba ustuni bo‘lsin. Yuqoridagi misoldagi **Manba** ustuni Instagram, do‘kon va Telegram’ni ajratadi. Reklama puli qayerda qaytayotganini shu ustun ko‘rsatadi. Reja ustunini ham qo‘shing: reja yonida fakt turmasa, raqam «yaxshi» yoki «yomon» ekanini bilmaysiz.

Reklama kabinetlarimiz bo‘yicha lid-forma reklamasining o‘rtacha lid narxi ta’limda 1,59 dollar, mebel va interyerda 4,39 dollar, elektronika do‘konlarida 0,39 dollar. Bu sotuv emas, reklama raqamlari. Jadvalga lid soni va sarfni ham yozing, lid narxi `=Sarf/Lidlar` bo‘ladi, keyin qaysi lid sotuvga aylanganini alohida belgilang. Ko‘rsatkichlar mantig‘ini [KPI nima](/blog/kpi-nima/) va [konversiya nima](/blog/konversiya-nima/) maqolalarida o‘qing.

Yana bir odat: sotuvchi bilan jadvalni haftada bir marta birga ko‘ring. «Qaysi manbadan ko‘p yozishdi, qaysi biri sotib oldi, kimga qayta qo‘ng‘iroq qilinmadi» degan uchta savol yetadi. Lidga 30 daqiqa ichida javob berish bizning qoidamiz, shuning uchun jadvalda ham «Javob vaqti» ustunini tavsiya qilamiz: yozgan va javob berilgan vaqt orasidagi farq sotuvga ta’sir qiladigan narsani ko‘rsatadi. Bonuslarni mijozning davom etishiga bog‘lagan jamoamizda hisobot shunchaki chiroyli bo‘lishi emas, qaror chiqarishi kerak.

Organik videoning natijasi qanday ko‘rinishini [iTOPS keysida](/blog/keys-itops/) ko‘rishingiz mumkin. Jadvalingizdagi raqamlar nimani aytayotganini birga ko‘rib chiqamiz: [bepul auditga ariza qoldiring](/ariza/).

## Nusxa oladigan shablon: lidlar jadvali

Savdo jadvali tayyor bo‘lgach, reklamadan keladigan mijozlar uchun ikkinchi varaq oching. Sarlavhalarni shu tartibda yozing:

| A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|
| Sana | Ism | Telefon | Manba | Holat | Keyingi qadam | Summa |

Holat ustuniga faqat bir xil so‘zlar yozilsin: Yangi, Qo‘ng‘iroq qilindi, Uchrashuv, Sotildi, Rad. Buning uchun ustunni belgilab **Data → Data Validation**, turini «List» qilib shu so‘zlarni kiriting: sotuvchi erkin matn yozolmaydi va filtr to‘g‘ri ishlaydi. Keyin quyidagilar tayyor:

- jami lid: `=COUNTA(B2:B500)`;
- sotilgan: `=COUNTIF(E2:E500,"Sotildi")`;
- sotuv konversiyasi: `=COUNTIF(E2:E500,"Sotildi")/COUNTA(B2:B500)` va katakni foiz formatiga o‘tkazing.

Shartli misol: oyda 200 lid, 24 ta sotuv bo‘lsa konversiya 12%. Reklamaga 2 400 000 so‘m ketgan bo‘lsa, bitta lid 12 000 so‘m, bitta mijoz 100 000 so‘mga tushadi. Shu uch raqam keyingi oy byudjet qarorini beradi. Telefon raqamlari bor faylga kirishni cheklang va begonaga ulashmang.

## Saralash, filtr va pivot

- **Saralash:** ustundagi bitta katakni tanlab, **Data → Sort** (A→Z yoki Z→A). Butun jadval belgilanganini tekshiring, aks holda qatorlar aralashib ketadi.
- **Filtr:** **Data → Filter**. Sarlavhadagi o‘qdan masalan faqat «Instagram» qatorlarini qoldiring.
- **Pivot jadval:** ma’lumotni belgilab **Insert → PivotTable**, so‘ng maydonlardan «Sotuvchi»ni Rows’ga, «Summa»ni Values’ga torting. Ma’lumot qo‘shilsa, **Refresh** bosing ([Microsoft qo‘llanmasi](https://support.microsoft.com/en-us/excel/get-started/create-a-pivottable-to-analyze-worksheet-data)).

## Excel’ni PDF, CSV va Word’ga o‘tkazish

| Kerak | Yo‘l |
|---|---|
| PDF | **File → Save As** (yoki Save a copy) → turi **PDF** |
| CSV | **File → Save As** → turi **CSV UTF-8**, faqat bitta varaq saqlanadi |
| Word | jadvalni belgilab **Ctrl+C**, Word’da **Ctrl+V** |
| XML | **Save As** ro‘yxatidan XML turini tanlash |

PDF uchun avval **File → Print** oynasida bitta betga sig‘ishini ko‘ring ([Microsoft: PDF saqlash](https://support.microsoft.com/en-us/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps)). PDF’ga o‘tkazganda varaqlar orasidagi ichki havolalar yo‘qoladi. CSV’da formula va bezak saqlanmaydi, shuning uchun asl .xlsx faylni ham qoldiring. Kirill va o‘zbek harflari buzilmasligi uchun aynan UTF-8 turini tanlang.

## Kataklarni birlashtirish va ruscha menyu

Birlashtirish: kataklarni belgilab **Home → Merge & Center**. Diqqat: faqat yuqori chap katakdagi matn qoladi, qolganlari o‘chadi ([rasmiy ogohlantirish](https://support.microsoft.com/en-us/excel/get-started/merge-and-unmerge-cells-in-excel)). Ma’lumot jadvalida birlashtirmang: saralash va filtr buziladi. Sarlavhani o‘rtaga qo‘yish uchun «Center Across Selection» sozlamasi xavfsizroq.

Menyu tilini o‘zgartirish: **File → Options → Language**, «Office display language» bo‘limida kerakli tilni qo‘shib, **Set as Preferred** qiling va dasturni qayta oching ([Microsoft](https://support.microsoft.com/en-us/office/languages/change-the-language-office-uses-in-its-menus-and-proofing-tools)). Mac va telefonda menyu odatda qurilma tiliga ergashadi.

## Qaysi vositani qachon tanlash

| Vazifa | Eng qulay yo‘l |
|---|---|
| Bitta odam hisoblaydi | Excel fayli |
| Bir necha sotuvchi bir vaqtda yozadi | brauzer versiyasi yoki Google Sheets |
| Mijozlar va qo‘ng‘iroqlar ko‘paydi | CRM, chunki jadval eslatmaydi |
| Formula yozib berish kerak | AI yordamchi, natijani tekshirib |

Promptlar: [Excel uchun promptlar](/blog/excel-uchun-promptlar/), AI bilan jadval tozalash: [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/). Sotuv hisobotining tayyor shakli [sotuv bo‘limi hisobotlarida](/blog/sotuv-hisobotlari/) bor.

## Ko‘p uchraydigan xatolar

| Alomat | Sabab | Yechim |
|---|---|---|
| Formula matn bo‘lib ko‘rinadi | katak matn formatida yoki `=` yo‘q | formatni General qilib qayta yozing |
| `#####` | ustun tor | ustunni kengaytiring |
| `#VALUE!` | son o‘rnida matn | katakdagi bo‘sh joy va harflarni tozalang |
| SUM kam chiqadi | sonlar matn sifatida saqlangan | ularni songa aylantiring |
| Summa o‘zgarmayapti | hisoblash qo‘lda rejimida | Formulas → Calculation Options → Automatic |

Protyagivaniye, nusxalash yoki formula ishlamasa, [Excel ishlamayapti](/blog/excel-ishlamayapti/) maqolasiga qarang.

## Tekshirib oling: 5 daqiqalik ro‘yxat

1. Har bir ustunda bitta turdagi ma’lumot bormi (sana, son, matn)?
2. Jami summa bitta qatorni qo‘lda hisoblash bilan mos keladimi?
3. Filtr yoqib qo‘yilganini unutmadingizmi?
4. Faylning nusxasi boshqa joyda (bulut yoki fleshka) bormi?
5. Mijoz telefonlari bor faylni kimga yuborayotganingizni tekshirdingizmi?

## Savol-javob

### Excel qanday ishlatiladi, noldan qayerdan boshlayman?

Sarlavhalar, 5 qator ma’lumot, `=C2*D2` va `=SUM()` bilan boshlang. Shu uchtasi aksar oddiy hisobga yetadi.

### Excel dasturi bepulmi?

Brauzer versiyasi Microsoft akkaunt bilan bepul; kompyuter dasturi odatda pullik obuna yoki litsenziya talab qiladi.

### Excel jadvalni PDF qilish mumkinmi?

Ha, File → Save As va turini PDF tanlang.

### Excel’da formula nega ishlamaydi?

Ko‘pincha katak matn formatida, `=` qolib ketgan yoki vergul o‘rniga `;` kerak bo‘ladi.

## Shu mavzuda yana

- [Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi](/blog/excel-uchun-promptlar/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Excel yuklab olish: rasmiy yo‘l, Windows, Mac va telefon](/blog/excel-yuklab-olish/)
