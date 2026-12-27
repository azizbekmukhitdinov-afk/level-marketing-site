---
title: Reklama natijasini Excelda kunlik yuritish: jadval, formula
description: Reklama natijasini Excelda har kuni yozish tartibi: kerakli ustunlar, CPL va CTR formulalari, so‘mda to‘ldirilgan namuna hamda haftalik xulosa chiqarish usuli.
date: 2026-12-27
slug: reklama-natijasini-excelda-kunlik-yuritish
type: article
tags: reklama hisobi, Excel, CPL, analitika, sotuv
key: reklama-natijasini-excelda-kunlik-yuritish
rubric: sotuv
cohort: biz3
---

Reklama natijasini Excelda kunlik yuritish — bu har bir kun va kampaniya uchun bitta qatorga sarf, ko‘rish, bosish, ariza, sifatli ariza va sotuvni yozib, CPL hamda sotuv narxini formula bilan hisoblash. Kuniga o‘n daqiqa ketadi va qaysi reklama pul keltirayotgani raqamda ko‘rinadi.

## Jadvalda qaysi ustunlar bo‘lishi kerak

Jadvalda uch guruh ustun yetadi: reklama kabinetidan keladigan raqamlar, sotuv bo‘limidan keladigan raqamlar va formulalar. Ustun ko‘paysa, jadvalni to‘ldirish tashlab yuboriladi.

| Ustun | Nima yoziladi | Qayerdan olinadi |
|---|---|---|
| A. Sana | 2026-12-21 ko‘rinishida | qo‘lda |
| B. Kampaniya | reklama kabinetidagi nom bilan bir xil | kabinet |
| C. Sarf, so‘m | shu kungi xarajat | kabinet |
| D. Ko‘rishlar | impressions | kabinet |
| E. Bosishlar | havola bosishlari | kabinet |
| F. Arizalar | forma, qo‘ng‘iroq, Direct | kabinet va CRM |
| G. Sifatli arizalar | javob bergan va mos kelgan | menejer |
| H. Sotuvlar | to‘lov qilganlar | CRM yoki kassa |
| I. Tushum, so‘m | shu arizalardan tushgan pul | CRM yoki kassa |

Meta Ads Manager raqamlarini fayl qilib eksport qilish mumkin — tartibi [Meta yordam markazida](https://www.facebook.com/business/help/205067636197240) (2026-yil dekabr holatiga), mavjud fayl formatlarini eksport oynasida ko‘rasiz. Qo‘lda ko‘chirishda adashish ko‘p bo‘lsa, eksportdan foydalaning.

## Formulalar: CTR, CPL va sotuv narxi

Formulalar oddiy bo‘lish amallari, faqat nolga bo‘lish xatosidan himoya kerak. Ikkinchi qator uchun:

| Ko‘rsatkich | Formula | Ma’nosi |
|---|---|---|
| CTR | =IFERROR(E2/D2; 0) | ko‘rganlarning qancha qismi bosdi |
| CPC | =IFERROR(C2/E2; "") | bitta bosish narxi |
| CPL | =IFERROR(C2/F2; "") | bitta ariza narxi |
| Sifatli CPL | =IFERROR(C2/G2; "") | haqiqiy qiziqqan odam narxi |
| Sotuv narxi | =IFERROR(C2/H2; "") | bitta xaridorga ketgan reklama puli |

Narx ustunlarida bo‘sh qiymat qaytarilgani ma’qul: sotuv bo‘lmagan kun nol narx bilan eng arzon bo‘lib ko‘rinmaydi. CTR ustuniga foiz formatini bering. Ajratgich (nuqtali vergul yoki vergul) kompyuter sozlamasiga bog‘liq. Funksiya xato o‘rniga siz bergan qiymatni qaytaradi: [IFERROR tavsifi](https://support.microsoft.com/en-us/office/iferror-function-c526fd07-caeb-47b8-8bb6-63f3e417f611). Bir nechta kampaniya bo‘lsa, haftalik jamini [SUMIFS](https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b) bilan kampaniya va sana bo‘yicha yig‘ing.

## To‘ldirilgan namuna: bir haftalik jadval

Quyidagi raqamlar shartli misol: Toshkentdagi o‘quv markazi besh kun reklama berdi.

| Kun | Sarf, so‘m | Ko‘rish | Bosish | Ariza | Sifatli | Sotuv | CPL, so‘m |
|---|---|---|---|---|---|---|---|
| Du | 250 000 | 12 000 | 180 | 12 | 7 | 1 | 20 833 |
| Se | 260 000 | 12 500 | 175 | 10 | 5 | 1 | 26 000 |
| Ch | 240 000 | 11 000 | 170 | 15 | 9 | 2 | 16 000 |
| Pa | 255 000 | 12 200 | 165 | 8 | 3 | 0 | 31 875 |
| Ju | 270 000 | 13 000 | 195 | 14 | 8 | 2 | 19 286 |
| Jami | 1 275 000 | 60 700 | 885 | 59 | 32 | 6 | 21 610 |

Jami bo‘yicha CTR 1,46%, sifatli ariza narxi 39 844 so‘m, bitta sotuv narxi 212 500 so‘m. Jami qatorda kunlik CPL’larning o‘rtachasini olmang: umumiy sarfni umumiy arizalar soniga bo‘ling.

## Level Marketing tajribasi: raqam reja bilan birga o‘qiladi

Level Marketing — Toshkentdagi marketing agentligi; 25 dan ortiq mutaxassisimiz bor va Meta kabinetlarida 600 000 dollardan ortiq reklama byudjeti boshqarilgan. Ish jarayonimiz olti bosqichdan iborat, unda strategiya «reja va fakt» ko‘rinishida tuziladi, hisobot esa har oy mijoz ofisida shaxsan taqdim etiladi.

Shundan kelib chiqqan maslahat: kunlik jadvalga reja ustunini ham qo‘shing. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi sohaga qarab juda farq qiladi:

| Soha | O‘rtacha CPL |
|---|---|
| Ta’lim | $1,59 |
| Klinikalar | $0,49 |
| Mebel va interyer | $4,39 |

Bular lid-forma reklamasi raqamlari, sotuv natijasi emas. O‘z rejangizni o‘tgan oyingizdagi haqiqiy CPL asosida qo‘ying, bu jadvaldan esa faqat taxminiy mo‘ljal sifatida foydalaning. Hisobingizni tekshirib berishimizni istasangiz, [bepul auditga yoziling](/ariza/).

Rejadan chetga chiqilgan kunni izohsiz qoldirmang: sababi yozilsa, keyingi oy rejasi aniqroq bo‘ladi.

## Kunlik va haftalik tartib

Kunlik yozuv ma’lumot yig‘adi, qarorni esa haftalik ko‘rikda qabul qiling.

1. Har kuni ertalab kechagi kunni yozing: bugungi raqam hali to‘liq emas.
2. Menejerdan sifatli arizalar sonini oling va «sifatli» nima degani oldindan yozib qo‘yilsin.
3. Sotuv kechroq bo‘lsa, uni ariza kelgan sanaga qaytib yozing.
4. Haftada bir marta kampaniyalarni sifatli ariza narxi bo‘yicha saralang.
5. O‘zgartirishni «Izoh» ustuniga yozing: kreativ, byudjet yoki auditoriya qachon almashgani ko‘rinsin.

## Ko‘p uchraydigan xatolar

Eng qimmat xato — faqat arzon arizaga qarab kampaniyani tanlash. Misoldagi payshanba kuni CPL 31 875 so‘m va sotuv yo‘q, chorshanba esa 16 000 so‘m va ikki sotuv; lekin bitta kun xulosa uchun kam. Yana uch xato: dollar va so‘mni bir ustunga aralashtirish, kampaniya nomini har xil yozish va formulali katakni qo‘lda raqam bilan almashtirish. Dollarda to‘lasangiz, kurs uchun alohida ustun oching va [Markaziy bank kursini](https://cbu.uz/) yozing.

Oylik hisobot tarkibi [reklama hisobotidagi raqamlar](/blog/reklama-hisoboti/) maqolasida, CPL’ni tushirish yo‘llari esa [lid narxini kamaytirish](/blog/lid-narxi-cpl-qanday-kamaytirish/) qo‘llanmasida.

## Haftalik ko‘rikdan oldin jadvalni tekshirish

Xulosa chiqarishdan avval besh daqiqalik tekshiruv o‘tkazing: xato raqam ustiga qurilgan qaror pulni noto‘g‘ri kampaniyaga yuboradi.

| Tekshiruv | Qanday | Xato chiqsa |
|---|---|---|
| Sarf jamlanmasi | jadval jamini kabinetdagi hafta sarfi bilan solishtiring | tushib qolgan kunni toping |
| Arizalar soni | kabinet va CRM raqamini yonma-yon qo‘ying | takror va yo‘qolgan arizalarni qidiring |
| Bo‘sh kataklar | filtrda bo‘sh qiymatlarni belgilang | manbadan qayta oling, taxmin yozmang |
| Kampaniya nomlari | filtr ro‘yxatida bir nom ikki marta ko‘rinmasin | nomlarni birlashtiring |

Kabinet va CRM raqami aynan teng chiqmasligi mumkin: odam formani to‘ldirmay qo‘ng‘iroq qiladi yoki bir necha marta yozadi. Farqni yashirmang, «Izoh» ustunida sababini yozing. Faylni oyiga bitta varaqda saqlang va formulali ustunlarni tahrirdan himoyalang — shunda o‘tgan oy bilan solishtirish oson bo‘ladi.

## Savol-javob

### Excel o‘rniga Google Sheets bo‘ladimi?

Ha. Formulalar o‘xshash ishlaydi, jadvalni menejer bilan birga to‘ldirish esa qulayroq. Tartib [marketolog uchun Google Sheets](/blog/google-sheets-marketolog-uchun/) maqolasida.

### Har bir e’lonni alohida yozish kerakmi?

Kunlik jadvalda kampaniya darajasi yetadi. E’lon va kreativlarni haftada bir marta alohida varaqda solishtiring.

### Sotuv raqamini kim kiritadi?

Sotuv bo‘limi. Marketolog uni o‘zi taxmin qilmasligi kerak; CRM bo‘lsa, ariza manbasi avtomatik saqlansin.

### Qancha kunda xulosa qilish mumkin?

Bu sarf va sotuv sikliga bog‘liq. Sotuvlar sanoqli bo‘lsa, kampaniyani bir-ikki sotuv bo‘yicha baholamang, sifatli arizalar narxiga ham qarang.

## Xulosa

Jadvalni bugun oching: to‘qqizta ustun, beshta formula va bitta mas’ul odam. Bir haftadan keyin qaysi kampaniya sifatli ariza keltirayotgani ko‘rinadi. Hisob-kitobda yordam kerak bo‘lsa, [bepul audit so‘rang](/ariza/).

## Shu mavzuda yana

- [Reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/)
- [AI bilan reklama hisoboti tahlili: anomaliyalar, CPL va qarorlar](/blog/ai-bilan-reklama-hisoboti-tahlili/)
- [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/)
