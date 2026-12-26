---
title: Excel COUNTIF: takrorlanishni sanash va topish
description: COUNTIF bilan takrorlanuvchi telefon, mijoz va buyurtmalarni sanash: sintaksis, misol jadvali, COUNTIFS va noyob qiymatlar hisobi.
date: 2026-12-27
slug: excel-countif-bilan-takrorlanishni-sanash
type: article
tags: excel, countif, takroriy qiymatlar, mijozlar bazasi
key: excel-countif-bilan-takrorlanishni-sanash
rubric: biznes
cohort: biz3
---

Takrorlanishni sanash uchun `=COUNTIF(diapazon; qiymat)` formulasi ishlatiladi: u berilgan diapazonda shu qiymat necha marta uchraganini qaytaradi. Natija 1 dan katta bo‘lsa, yozuv takrorlangan. Masalan, `=COUNTIF($B$2:$B$500;B2)` mijozlar bazasidagi bir xil telefon raqamlarini ko‘rsatadi. Ruscha interfeysda funksiya nomi tarjima qilingan.

## COUNTIF sintaksisi

Funksiya ikki argument oladi: qayerdan sanash va nimani sanash. Shart son, matn, taqqoslash yoki katak manzili bo‘lishi mumkin: `">32"`, `"olma"`, `B4`. COUNTIF bitta shartni qabul qiladi, bir nechtasi uchun COUNTIFS bor. Harflar katta-kichikligi farqlanmaydi. Ta’rif [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/get-started/use-the-countif-function-in-microsoft-excel).

## Misol: takroriy telefon raqamlari

Shartli ariza ro‘yxati:

| Ism (A) | Telefon (B) | Necha marta (C) | Holat (D) |
|---|---|---|---|
| Aziz | 901112233 | 2 | Takror |
| Malika | 935556677 | 1 | Yangi |
| Aziz A. | 901112233 | 2 | Takror |
| Rustam | 977778899 | 1 | Yangi |

C2: `=COUNTIF($B$2:$B$5;B2)`. D2: `=IF(C2>1;"Takror";"Yangi")`. Diapazon dollar bilan mahkamlanadi, qiymat esa har qatorda o‘zgaradi. Ajratgich ruscha sozlamada `;`, inglizchada `,`.

## Ikkinchi va keyingi takrorni ajratish

Birinchi yozuvni asl deb qoldirib, faqat keyingilarini belgilash uchun diapazonni “o‘sadigan” qiling:

`=COUNTIF($B$2:B2;B2)`

Birinchi uchrashda 1, ikkinchisida 2 chiqadi. 2 va undan katta qatorlarni filtrlab, tekshirib chiqing. Menejerlar bir mijozga ikki marta qo‘ng‘iroq qilmasligi uchun aynan shu ko‘rinish qulay.

## Telefonlarni bir ko‘rinishga keltirish

`+998 90 111-22-33` va `901112233` COUNTIF uchun ikki xil matn. Sanashdan oldin yordamchi ustunda belgilarni olib tashlang: `=RIGHT(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(B2;" ";"");"-";"");"+";"");9)`. Oxirgi to‘qqiz raqam O‘zbekiston raqamlarini solishtirish uchun yetarli. COUNTIF ni shu yordamchi ustunga qo‘llang. Yordamchi ustunni o‘chirmang: yangi arizalar tushganda formulani pastga tortib, tekshiruvni davom ettirasiz. Asl ustun o‘zgarmay qolgani uchun mijoz raqamini yozgan ko‘rinishida ham ko‘rish mumkin.

## Level Marketing tajribasi: takroriy ariza hisobni buzadi

Biz Toshkentdagi marketing agentlikmiz va ko‘p sonli lid-forma arizalari bilan ishlaymiz: reklama kabinetlarimiz bo‘yicha birgina klinika va tibbiyot yo‘nalishida qariyb 132 000 ta ariza, o‘rtacha narxi $0.49. Hajm katta bo‘lganda bitta odamning ikki-uch marta qoldirgan so‘rovi alohida mijozdek ko‘rinadi.

Shuning uchun maslahatimiz: reklama kabinetidagi ariza sonini va bazadagi noyob telefonlar sonini alohida hisoblang. Birinchisi reklama narxini, ikkinchisi menejer haqiqatda nechta odam bilan ishlashini ko‘rsatadi. Takrorni o‘chirishdan oldin sanasiga qarang: bir oy oldin yozgan odamning qayta murojaati issiq signal bo‘lishi mumkin, unga tezroq javob bering.

Arizalar qayerda yo‘qolayotganini [bepul auditda](/ariza/) birga ko‘ramiz.

Yana bir tavsiya: tekshiruvni haftada bir kunga belgilang va natijani kim ko‘rib chiqishini aniq yozing. Shunda takrorlar oylab to‘planib qolmaydi.

Natijani rahbar bilan oyda bir marta ko‘rib chiqing.

Tekshiruv natijasini sanasi bilan saqlang.

## COUNTIFS va noyob qiymatlar soni

Bir nechta shart uchun: `=COUNTIFS($B$2:$B$500;B2;$E$2:$E$500;E2)` — bir telefon bir mahsulotga ikki marta yozilganini topadi. Noyob raqamlar sonini yangi versiyalarda `=COUNTA(UNIQUE(B2:B500))` beradi; bo‘sh kataklar bo‘lsa, diapazonni faqat to‘ldirilgan qatorlar bilan cheklang. Eski versiyada `=SUMPRODUCT(1/COUNTIF(B2:B5;B2:B5))` ishlaydi, faqat bo‘sh katak bo‘lmasligi kerak.

## Foydali shartlar

| Vazifa | Formula |
|---|---|
| “Sotildi” holatlari | `=COUNTIF(D:D;"Sotildi")` |
| “Stul” so‘zi bor yozuvlar | `=COUNTIF(C:C;"*Stul*")` |
| 1 mln dan katta cheklar | `=COUNTIF(E:E;">1000000")` |
| Bo‘sh bo‘lmaganlar | `=COUNTIF(A2:A500;"<>")` |

Ikki ro‘yxatni solishtirish ham oson: `=COUNTIF(Eski!$B:$B;B2)` natijasi 0 bo‘lsa, raqam eski bazada yo‘q. Takrorlarni rang bilan ajratish va o‘chirish [dublikatlar haqidagi maqolada](/blog/excel-da-takroriy-qiymatlarni-topish-va-ochirish/).

## Takror bo‘yicha hisobot: necha foiz yozuv ortiqcha

Bazaning holatini bitta raqam bilan ko‘rish mumkin. Jami to‘ldirilgan qatorlar `=COUNTA(B2:B500)`, takrorlangan qatorlar esa `=COUNTIF(C2:C500;">1")`, bu yerda C ustunida yuqoridagi COUNTIF natijasi turibdi. Ikkinchisini birinchisiga bo‘lsangiz, ulush chiqadi.

Shartli misol: 400 ta arizadan 52 tasi takror guruhlariga kirsa, bu 13%. E’tibor bering, bu raqam guruhdagi hamma qatorni, birinchisini ham sanaydi. Faqat ortiqcha nusxalar kerak bo‘lsa, “o‘sadigan” diapazonli ustundan 2 va undan katta qiymatlarni sanang.

## Sana bilan birga sanash

Bir xil raqam bugun ikki marta kelgani va olti oydan keyin qayta kelgani boshqa hodisa. Ariza sanasi E ustunida bo‘lsa:

`=COUNTIFS($B$2:$B$500;B2;$E$2:$E$500;">="&E2-30;$E$2:$E$500;"<="&E2)`

Formula shu raqamdan oxirgi 30 kunda nechta ariza bo‘lganini ko‘rsatadi. Natija 1 bo‘lsa, mijoz uzoq tanaffusdan keyin qaytgan yoki yangi; 2 va undan ko‘p bo‘lsa, yaqinda allaqachon yozgan, demak oldingi menejerga biriktirish to‘g‘ri.

## Takrorni kirishda ogohlantirish

Yangi raqam yozilayotganda darhol belgi chiqishi uchun Data Validation oynasida Custom turini tanlab, `=COUNTIF($B$2:$B$500;B2)=1` formulasini yozing. Error Alert uslubini “Warning” qilsangiz, menejer ogohlantirishni ko‘radi, lekin zarur bo‘lsa yozuvni saqlay oladi.

## Google Sheets va katta ro‘yxatda ishlash

Google Sheets’da formula xuddi shunday yoziladi va shartli formatlashda ham ishlaydi: Format → Conditional formatting → Custom formula is, keyin `=COUNTIF($B$2:$B;B2)>1`. Ochiq diapazon (`$B$2:$B`) yangi qatorlarni o‘zi qamrab oladi.

Katta fayllarda minglab COUNTIF hisobni sekinlashtirishi mumkin, chunki har bir qator butun diapazonni qayta ko‘radi. Bunday holda uch yo‘l bor. Birinchisi, diapazonni faqat to‘ldirilgan qatorlar bilan cheklash. Ikkinchisi, tekshiruv tugagach formulalarni qiymatga aylantirish. Uchinchisi, ro‘yxatni telefon bo‘yicha saralab, qo‘shni qatorlarni solishtirish: `=IF(B3=B2;"Takror";"")`. Oxirgi usul faqat saralangan ro‘yxatda to‘g‘ri ishlaydi, shuning uchun saralash tartibini o‘zgartirmang. Qaysi usulni tanlasangiz ham, natijani o‘ntacha qatorda qo‘lda tekshirib chiqing.

## Takrorni o‘chirishdan oldin so‘raladigan savollar

Bu rostdan bir odammi: oila a’zolari yoki bitta firma xodimlari umumiy raqam ishlatishi mumkin. Qaysi yozuvda ko‘proq ma’lumot bor? Keyingi savdo qaysi menejerga yozilgan? Javoblar aniq bo‘lmaguncha qatorni o‘chirmang, belgilab qo‘ying.

## Savol-javob

### COUNTIF Google Sheets’da ishlaydimi?

Ha, sintaksisi bir xil.

### Uzun raqamlarda nega noto‘g‘ri sanaydi?

15 raqamdan uzun qiymatlar (masalan, karta raqami) son sifatida aniq solishtirilmaydi. Ularni bunday bazada saqlamagan ma’qul.

### Katta-kichik harfni farqlash kerakmi?

`=SUMPRODUCT(--EXACT(B2:B500;B2))` ishlating.

### Takrorlarni darrov o‘chirsam bo‘ladimi?

Avval faylning nusxasini oling va belgilangan qatorlarni ko‘rib chiqing.

## Xulosa

Avval ma’lumotni tozalang, keyin sanang, oxirida o‘chirish haqida qaror qiling. Mijozlar bazasi va reklama arizalari bir-biriga mos kelmasa, [bepul audit](/ariza/) so‘rang.

## Shu mavzuda yana

- [Excel da takroriy qiymatlarni topish va o‘chirish](/blog/excel-da-takroriy-qiymatlarni-topish-va-ochirish/)
- [Excel SUMIFS: shart bo‘yicha summa hisoblash](/blog/excel-sumifs-bilan-shart-boyicha-summa-hisoblash/)
- [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/)
