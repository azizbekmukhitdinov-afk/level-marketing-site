---
title: Excel klaviatura tezkor tugmalari: kundalik ish uchun
description: Excel’da eng kerakli tezkor tugmalar: harakatlanish, belgilash, kiritish, formula va jadval bilan ishlash, Mac farqlari va mashq rejasi.
date: 2026-12-27
slug: excel-klaviatura-tezkor-tugmalari
type: article
tags: excel, tezkor tugmalar, klaviatura, samaradorlik
key: excel-klaviatura-tezkor-tugmalari
rubric: biznes
cohort: biz3
---

Kundalik ishda eng foydali Excel tugmalari: Ctrl+C/V nusxalash, Ctrl+Z bekor qilish, Ctrl+strelka ma’lumot chetiga o‘tish, Ctrl+Shift+L filtr, Ctrl+T jadval, Alt+= avtomatik yig‘indi, F2 katakni tahrirlash va F4 manzilni mahkamlash. Quyida ular vazifa bo‘yicha guruhlangan jadvallarda berilgan.

## Harakatlanish va belgilash

| Tugma (Windows) | Natija |
|---|---|
| Ctrl+strelka | ma’lumot blokining chetiga o‘tadi |
| Ctrl+Shift+strelka | o‘sha chetgacha belgilaydi |
| Ctrl+Home | A1 ga qaytadi |
| Ctrl+Space | ustunni belgilaydi |
| Shift+Space | qatorni belgilaydi |
| Ctrl+PageDown / PageUp | keyingi yoki oldingi varaq |

500 qatorli ro‘yxatda oxirgi mijozga tushish uchun sichqoncha emas, bitta Ctrl+pastga strelka yetadi.

## Kiritish va tahrirlash

| Tugma | Natija |
|---|---|
| F2 | katakni ichidan tahrirlash |
| Alt+Enter | katak ichida yangi qator |
| Ctrl+; | bugungi sanani qiymat sifatida yozish |
| Ctrl+D | yuqoridagi katakni pastga nusxalash |
| Ctrl+R | chapdagini o‘ngga nusxalash |
| Ctrl+H | topib almashtirish |
| Ctrl+Alt+V | maxsus qo‘yish (faqat qiymat va boshqalar) |

Ctrl+; bilan yozilgan sana o‘zgarmaydi, `=TODAY()` esa har kuni yangilanadi — ariza sanasi uchun birinchisi to‘g‘ri.

## Formula va jadval tugmalari

`Alt+=` — ustun ostiga SUM formulasini qo‘yadi. `F4` — `A2` ni `$A$2`, `A$2`, `$A2` ko‘rinishida almashtiradi. `Ctrl+T` — diapazonni jadvalga aylantiradi, `Ctrl+Shift+L` — filtrni yoqib-o‘chiradi, `Ctrl+1` — katak formati oynasi. Masalan, B2:B6 da summalar tursa, B7 da Alt+= bosib Enter qilsangiz, `=SUM(B2:B6)` paydo bo‘ladi. To‘liq ro‘yxat [Microsoft yordam sahifasida](https://support.microsoft.com/en-us/office/keyboard-shortcuts-in-excel-1798d9d5-842a-42b8-9c99-9b7213f0040f).

## Mac’da farqlar

Mac’da ko‘p amallar Cmd bilan bajariladi: nusxalash Cmd+C, jadval yaratish Cmd+T, filtr Cmd+Shift+F, format oynasi Cmd+1. Noutbuk klaviaturasida F tugmalari uchun Fn kerak bo‘lishi mumkin. Ba’zi kombinatsiyalar tizim sozlamalari bilan to‘qnashadi.

## Mashq rejasi: bir haftada o‘rganish

Hammasini birdan yodlash shart emas. Har kuni ikkitadan oling.

| Kun | Tugmalar | Mashq |
|---|---|---|
| Dushanba | Ctrl+strelka, Ctrl+Shift+strelka | uzun ro‘yxatda yurish |
| Seshanba | Ctrl+Shift+L, Ctrl+T | ariza jadvalini filtrlash |
| Chorshanba | Alt+=, F4 | hisobot yig‘indisi |
| Payshanba | Ctrl+;, Alt+Enter | izohli yozuv kiritish |
| Juma | hammasi | sichqonchasiz hisobot |

## Level Marketing tajribasi: tejalgan daqiqa mijozga ketsin

Biz Toshkentdagi marketing agentlikmiz, jamoada target, SMM, video va analitika bo‘yicha 25 dan ortiq mutaxassis bor. Analitik va targetolog har kuni jadval ochadi, shuning uchun bir xil amalni sichqoncha bilan takrorlash vaqtni yeydi.

Savdo bo‘limida bu yanada sezilarli: biz arizaga 30 daqiqa ichida javob berishni qoida qilganmiz va menejer mijozni ro‘yxatdan sekundlarda topa olishi kerak. Ta’lim yo‘nalishida kabinetlarimiz bo‘yicha lid-forma arizasi o‘rtacha $1.59 — har bir javobsiz qolgan ariza shu pulni yo‘qotadi. Maslahatimiz: yangi xodimga avval filtr, qidiruv (Ctrl+F) va sana tugmalarini o‘rgating, qolgani keyin.

Sotuv jarayonini [bepul auditda](/ariza/) ko‘rib chiqamiz.

Yana bir usul: eng ko‘p ishlatiladigan uchta kombinatsiyani qog‘ozga yozib monitor yoniga yopishtiring va ikki hafta sichqonchasiz bajarishga harakat qiling.

Yangi tugmani o‘rganganingizni hamkasbga ko‘rsating, shunda tez esda qoladi.

Mashqni haftaning oxirida takrorlang.

Jamoada bitta kichik eslatma varag‘i yuritish mumkin.

## Tugmalar bilan real vazifa: arizalar ro‘yxatini tahlil qilish

Faraz qiling, sizga 800 qatorli ariza fayli keldi va “bugun nechta yangi ariza bor, qaysi hududdan ko‘p” degan savol berildi. Sichqonchasiz tartib:

1. Ctrl+Home — boshiga qaytish.
2. Ctrl+T — ro‘yxatni jadvalga aylantirish.
3. Filtr menyusini ochish uchun sarlavha katagida Alt+pastga strelka.
4. Kerakli sanani tanlab Enter.
5. Ctrl+pastga strelka — filtrlangan ro‘yxat oxiriga o‘tish.
6. Ctrl+Shift+L — ishni tugatgach filtrni olib tashlash.

Hududlar bo‘yicha sanash uchun yonida `=COUNTIF(C:C;"Toshkent")` yoziladi.

## Qiymatni formulasiz ko‘chirish

Hisobot yuborishdan oldin formulalarni raqamga aylantirish kerak bo‘ladi: diapazonni belgilang, Ctrl+C, keyin Ctrl+Alt+V, ochilgan oynada Values ni tanlab Enter bosing. Qabul qiluvchida tashqi havolalar va xatolar paydo bo‘lmaydi. Asl faylni formulalari bilan saqlab qoling.

## Ko‘p chalkashtiriladigan juftliklar

| Juftlik | Farq |
|---|---|
| Ctrl+D va Ctrl+R | pastga va o‘ngga nusxalash |
| Ctrl+; va `=TODAY()` | o‘zgarmas va yangilanuvchi sana |
| Delete va Ctrl+minus | katak ichini tozalash va qatorni o‘chirish |
| F2 va F4 | tahrirlash va manzilni mahkamlash |

Ctrl+minus qatorlarni siljitadi, shuning uchun formulalar bog‘langan jadvalda ehtiyot bo‘ling: #REF! paydo bo‘lishi mumkin. Darhol Ctrl+Z bosing.

## Xatolarni kamaytiradigan uch tugma

Tezlikdan ham muhimrog‘i aniqlik. Uchta kombinatsiya qo‘lda ishlashdagi ko‘p xatoni kamaytiradi.

Birinchisi, Ctrl+Shift+pastga strelka: diapazonni sichqoncha bilan sudrab belgilaganda oxirgi qatorlar qolib ketadi, tugma esa ma’lumot oxirigacha belgilaydi. Orada bo‘sh katak bo‘lsa, belgilash to‘xtaydi — bu ham foydali signal.

Ikkinchisi, F4: formulani tortishdan oldin manzilni mahkamlash esdan chiqmaydi. Uchinchisi, Ctrl+` (Tab ustidagi belgi): barcha formulalarni natija o‘rniga ko‘rsatadi. Hisobotda qo‘lda yozilgan raqam formulalar orasida darrov ko‘zga tashlanadi. Shartli misol: jami satrida hamma katakda SUM, bittasida esa oddiy son turibdi — demak kimdir natijani qo‘lda yozgan va u endi yangilanmaydi. Tekshirgach, o‘sha tugmani yana bosib oddiy ko‘rinishga qayting.

## Shaxsiy ro‘yxat tuzing

Har kim har xil ishlaydi: hisobchi maxsus qo‘yishni, sotuvchi filtrni ko‘p ishlatadi. Bir hafta davomida sichqoncha bilan eng ko‘p takrorlagan amallaringizni yozib boring va faqat o‘shalarning tugmasini o‘rganing.

## Qisqa eslatma

Yangi xodimning birinchi kunida eng kerakli beshta kombinatsiyani bitta sahifada bering va haftaning oxirida birga takrorlang.

## Savol-javob

### Tugma ishlamayapti, sabab nima?

Katak tahrirlash rejimida bo‘lishi yoki klaviatura tili va boshqa dastur kombinatsiyani egallab olgan bo‘lishi mumkin. Esc bosib qayta urining.

### Google Sheets’da shu tugmalar ishlaydimi?

Asosiylari (nusxalash, bekor qilish, qidirish) bir xil, qolganini Ctrl+/ oynasida ko‘ring.

### O‘zim tugma belgilay olamanmi?

Tez kirish panelidagi buyruqlarga Alt bilan raqam biriktiriladi.

### Qaysi biridan boshlash kerak?

Ctrl+Z, Ctrl+strelka, Ctrl+Shift+L — eng ko‘p foyda beradi.

## Xulosa

Haftasiga bir necha tugma — bir oyda sezilarli tezlik. Tez javob va tartibli hisob tizimini qurmoqchi bo‘lsangiz, [bepul audit](/ariza/) so‘rang. Qatorlarni qotirish haqida [alohida qo‘llanma](/blog/excel-da-sarlavha-qatorini-muzlatish/) bor.

## Shu mavzuda yana

- [Excel da sarlavha qatorini muzlatish: qator va ustun](/blog/excel-da-sarlavha-qatorini-muzlatish/)
- [Excel da takroriy qiymatlarni topish va o‘chirish](/blog/excel-da-takroriy-qiymatlarni-topish-va-ochirish/)
- [Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi](/blog/excel-uchun-promptlar/)
