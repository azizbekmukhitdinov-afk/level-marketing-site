---
title: Excel formulalar xatolarini tuzatish: #N/A va #REF!
description: Excel’dagi #N/A, #REF!, #VALUE!, #DIV/0! va #NAME? xatolari nima degani, sababini topish va IFERROR bilan to‘g‘ri ishlash.
date: 2026-12-27
slug: excel-da-formulalar-xatolarini-tuzatish
type: article
tags: excel, formula xatolari, n/a, ref
key: excel-da-formulalar-xatolarini-tuzatish
rubric: biznes
cohort: biz3
---

Excel formulasi xatosi sababni ko‘rsatadi: #N/A — qiymat topilmadi, #REF! — formula ishlatgan katak o‘chirilgan, #VALUE! — noto‘g‘ri turdagi ma’lumot, #DIV/0! — nolga bo‘lish, #NAME? — funksiya yoki matn noto‘g‘ri yozilgan. Avval sababni tuzating, keyin kerak bo‘lsa IFERROR bilan chiroyli yozuv chiqaring.

## Xatolar jadvali: nima degani va nima qilish

| Xato | Ko‘p uchraydigan sabab | Birinchi tekshiruv |
|---|---|---|
| #N/A | qidiruvda qiymat yo‘q | bo‘sh joy va ma’lumot turi |
| #REF! | katak yoki ustun o‘chirilgan | formuladagi manzil |
| #VALUE! | son o‘rnida matn | kataklar formati |
| #DIV/0! | bo‘luvchi nol yoki bo‘sh | maxraj katagi |
| #NAME? | funksiya nomi xato, qo‘shtirnoq yo‘q | yozilishi |
| ######## | ustun tor | kenglikni oshiring |

## #N/A xatosini tuzatish

Bu odatda [VLOOKUP](/blog/excel-vlookup-funksiyasi-qanday-ishlatiladi/), XLOOKUP yoki MATCH qidirganini topmaganda chiqadi. Tekshirish tartibi:

1. Qiymat manbada haqiqatan bormi: Ctrl+F bilan izlang.
2. Ortiqcha bo‘shliq: `=TRIM(E2)`.
3. Son va matn farqi: `=VALUE(E2)` yoki manbani bir formatga keltiring.
4. Aniq moslik: oxirgi argument FALSE yoki 0.

Qiymat bo‘lmasligi normal holat bo‘lsa: `=IFNA(VLOOKUP(E2;$A$2:$C$50;3;FALSE);"Ro'yxatda yo'q")`.

## #REF! xatosini tuzatish

#REF! formula murojaat qilgan joy yo‘qolganini bildiradi. Masalan, `=B2+C2+D2` turgan jadvaldan C ustuni o‘chirilsa, formula buziladi. `=SUM(B2:D2)` esa diapazonni o‘zi qisqartiradi. Darhol Ctrl+Z bosing; kech bo‘lsa, formuladagi `#REF!` o‘rniga to‘g‘ri manzilni yozing. VLOOKUP’da ustun raqami diapazon kengligidan katta bo‘lsa ham shu xato chiqadi: `=VLOOKUP(E2;A2:D50;5;FALSE)` to‘rt ustunli jadval uchun noto‘g‘ri.

## IFERROR va IFNA: qaysi biri

`=IFERROR(formula;"")` barcha xatolarni yashiradi, `=IFNA(formula;"")` faqat #N/A ni. Ikkinchisi xavfsizroq: buzilgan manzil ko‘rinib turadi. Argument ajratgichi ruscha sozlamada `;`, inglizchada `,`. Microsoft ko‘rsatmasi: [formuladagi xatolarni aniqlash](https://support.microsoft.com/en-us/excel/detect-formula-errors-in-excel).

## Nolga bo‘lish: ariza narxi misoli

| Kampaniya (A) | Xarajat, $ (B) | Ariza (C) | Ariza narxi (D) |
|---|---|---|---|
| Reels | 120 | 80 | 1,50 |
| Stories | 45 | 0 | ariza yo‘q |

D2: `=IF(C2=0;"ariza yo'q";B2/C2)`. Bu IFERROR dan yaxshiroq, chunki sababni aniq aytadi.

## Level Marketing tajribasi: yashirilgan xato qimmatga tushadi

Biz Toshkentdagi marketing agentlikmiz va $700 000 dan ortiq reklama byudjetlari bilan ishlaganmiz. Hisobotda ariza narxi formulasi buzilsa va bo‘sh katak bilan yashirilsa, ariza kelmagan kampaniya pul sarflashda davom etadi.

Kabinetlarimiz bo‘yicha elektronika va asbob do‘konlarida lid-forma arizasi o‘rtacha $0.39, klinika va tibbiyotda $0.49. Narx bunchalik past bo‘lgan joyda bitta noto‘g‘ri katak o‘rtachani sezilarli o‘zgartiradi. Maslahatimiz: hisobot yuqorisida xatoli kataklar sonini ko‘rsatuvchi nazorat qatori qo‘ying: `=SUMPRODUCT(--ISERROR(D2:D500))`. Natija noldan katta bo‘lsa, raqamlarni hech kimga yubormang.

Hisobotingizni birga tekshirish uchun [bepul audit](/ariza/) so‘rang.

Yana bir qoida: hisobot formulasini faqat bitta mas’ul o‘zgartirsin va o‘zgarish sanasini yozib borsin. Xato paydo bo‘lganda, qachon va nimadan keyin chiqqanini topish oson bo‘ladi.

Hisobot yuborishdan oldin besh daqiqa ajratib tekshiring.

Tekshiruv natijasini hisobot bilan birga qayd eting.

Sababini ham bir qatorda yozing.

## Xato manbasini topish

Formulas → Formula Auditing bo‘limidagi Evaluate Formula formulani bosqichma-bosqich hisoblaydi, Trace Precedents esa qaysi kataklar ishtirok etayotganini strelka bilan ko‘rsatadi. Uzun formulani qismlarga bo‘lib yordamchi ustunlarga yozish ham foydali. Qidiruv formulasining mustahkam variantini [INDEX MATCH](/blog/excel-da-index-match-formulasi/) maqolasida ko‘ring.

## #VALUE!, #NAME? va ##### ni tez hal qilish

#VALUE! ko‘pincha son o‘rnida matn turganida chiqadi. `=B2*C2` da C2 ichida “5 dona” yozilgan bo‘lsa, ko‘paytma ishlamaydi: birlikni sarlavhaga chiqaring (“Miqdor, dona”), katakda faqat raqam qolsin. Qaysi katak matn ekanini `=ISTEXT(C2)` ko‘rsatadi.

#NAME? uch holatda uchraydi: funksiya nomi xato yozilgan, matn qo‘shtirnoqsiz yoki sizning versiyangizda bunday funksiya yo‘q. Masalan, yangi funksiyali fayl eski Excel’da ochilsa, shu xato ko‘rinadi.

`########` xato emas: ustun tor. Sarlavha chegarasini ikki marta bosing. Kenglik yetarli bo‘lsa ham chiqsa, sana manfiy chiqayotganini tekshiring.

## Zanjirli xatoni manbasidan tuzatish

Bitta xato katak unga bog‘langan o‘nlab formulani buzadi. Shuning uchun yakuniy natijadan emas, eng boshidan boshlang: xatoli katakni tanlab, yashil uchburchak belgisini yoki Trace Error buyrug‘ini ishlating. Shartli misol: D2 da narx qidiruvi #N/A bersa, E2 dagi summa va E100 dagi jami ham #N/A bo‘ladi. D2 tuzatilsa, qolgan ikkitasi o‘zi tiklanadi.

## Xatoni oldini olish

- Kiritish kataklariga Data Validation bilan faqat son yoki ro‘yxatdagi qiymatga ruxsat bering.
- Formula diapazonlarini Excel jadvali (Ctrl+T) orqali bering.
- Ustun o‘chirishdan oldin Trace Dependents bilan unga kim bog‘liqligini ko‘ring.
- Katta o‘zgarishdan oldin faylning nusxasini saqlang.

## Yuborishdan oldingi tekshiruv ro‘yxati

Rahbar yoki mijozga ketadigan faylda bitta #REF! butun hisobotga ishonchni kamaytiradi. Yuborishdan oldin quyidagilarni ko‘rib chiqing:

| Tekshiruv | Qanday |
|---|---|
| Xatoli kataklar bormi | F5 → Special → Formulas → Errors |
| Jami summa manbaga tengmi | ikki yig‘indini solishtiring |
| Yashirin qator yo‘qmi | hamma filtrni olib tashlang |
| Tashqi havola bormi | Data bo‘limidagi havolalar ro‘yxati |
| Sana va valyuta belgisi | sarlavhada aniq yozilgan |

Ikkinchi band ko‘pincha unutiladi: formula xato bermasa ham, diapazon yangi qatorlarni qamramagan bo‘lishi mumkin. Bu eng xavfli holat, chunki raqam to‘g‘ridek ko‘rinadi. Diapazonlarni Excel jadvaliga bog‘lash yoki nazorat katagi qo‘yish bunday jim xatoni erta ushlaydi.

## Xatoni qachon qoldirgan ma’qul

Sinov bosqichida xatoni yashirmang: u ma’lumotdagi teshikni ko‘rsatadi. IFERROR ni faqat sababi tekshirilgan va natija ma’lum bo‘lgan joyda qo‘ying.

## Izoh qoldirish

Murakkab formulaning yonida u nimani hisoblashini bir jumlada yozib qo‘ying: xato chiqqanda keyingi odam tezroq tushunadi.

## Savol-javob

### Xato kataklarni qanday topaman?

F5 → Special → Formulas → faqat Errors belgisi.

### SUM xatoli katak bilan ishlamayapti, nima qilay?

`=AGGREGATE(9;6;D2:D500)` xatolarni hisobga olmay qo‘shadi.

### #SPILL! nima?

Ko‘p qiymatli formula natijasi tushadigan kataklar band.

### Google Sheets’da xatolar boshqachami?

Nomlari deyarli bir xil, izoh esa katak ustiga borganda chiqadi.

## Xulosa

Xatoni yashirishdan oldin sababini toping. Reklama va sotuv hisobidagi raqamlarga ishonch bo‘lmasa, [bepul auditga](/ariza/) yoziling.

## Shu mavzuda yana

- [Excel VLOOKUP funksiyasi qanday ishlatiladi: misol](/blog/excel-vlookup-funksiyasi-qanday-ishlatiladi/)
- [Excel da INDEX MATCH formulasi: misol va tushuntirish](/blog/excel-da-index-match-formulasi/)
- [Reklama byudjeti jadvali namunasi: ustun va formulalar](/blog/reklama-byudjeti-jadvali-namunasi/)
