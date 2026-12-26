---
title: Excel da takroriy qiymatlarni topish va o‘chirish
description: Excel’da dublikatlarni belgilash, Remove Duplicates bilan o‘chirish, UNIQUE formulasi va Google Sheets usuli — ma’lumot yo‘qotmasdan.
date: 2026-12-27
slug: excel-da-takroriy-qiymatlarni-topish-va-ochirish
type: article
tags: excel, dublikatlar, ma’lumot tozalash, mijozlar bazasi
key: excel-da-takroriy-qiymatlarni-topish-va-ochirish
rubric: biznes
cohort: biz3
---

Takroriy qiymatlarni topish uchun ustunni belgilang va Home → Conditional Formatting → Highlight Cells Rules → Duplicate Values ni tanlang: bir xil yozuvlar rang bilan ajraladi. O‘chirish uchun Data → Remove Duplicates ishlatiladi. O‘chirish qaytarilmaydigan amal, shuning uchun avval varaq nusxasini oling.

## Dublikatlarni rang bilan topish

Bu usul hech narsani o‘chirmaydi, faqat ko‘rsatadi, shuning uchun undan boshlash kerak.

1. Tekshiriladigan ustunni belgilang, masalan B2:B500.
2. Home → Conditional Formatting → Highlight Cells Rules → Duplicate Values.
3. Rangni tanlang va OK bosing.
4. Ustunga filtr qo‘ying (Ctrl+Shift+L) va rang bo‘yicha saralang.

Takror necha marta uchraganini bilish uchun yonma-yon ustunga `=COUNTIF($B$2:$B$500;B2)` yozing. Batafsil: [COUNTIF bilan sanash](/blog/excel-countif-bilan-takrorlanishni-sanash/).

## Remove Duplicates bilan o‘chirish

Remove Duplicates birinchi uchragan qatorni qoldirib, qolganlarini o‘chiradi. Qaysi ustunlar bo‘yicha solishtirishni o‘zingiz belgilaysiz.

| Ism | Telefon | Mahsulot | Faqat Telefon bo‘yicha | Uchala ustun bo‘yicha |
|---|---|---|---|---|
| Aziz | 901112233 | Stul | qoladi | qoladi |
| Aziz | 901112233 | Stol | o‘chadi | qoladi |
| Aziz | 901112233 | Stul | o‘chadi | o‘chadi |

Jadval shartli misol, lekin asosiy xavfni ko‘rsatadi: faqat telefonni belgilasangiz, mijozning ikkinchi buyurtmasi ham yo‘qoladi. Tartib: jadval ichidagi katakni tanlang → Data → Remove Duplicates → ustunlarni belgilang → OK. Excel nechta qator o‘chganini aytadi; xato bo‘lsa, darhol Ctrl+Z bosing. Rasmiy tavsif [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/get-started/filter-for-unique-values-or-remove-duplicate-values).

## Eng yangi yozuvni saqlab qolish

Excel birinchi qatorni qoldirgani uchun, o‘chirishdan oldin jadvalni sana bo‘yicha yangisidan eskisiga saralang. Shunda bazada mijozning oxirgi holati qoladi. Sana ustuni matn bo‘lsa, saralash noto‘g‘ri chiqadi — buni oldin tekshiring.

## Formula bilan noyob ro‘yxat: UNIQUE

Asl ma’lumotga tegmasdan noyob ro‘yxat olish uchun yangi versiyalarda `=UNIQUE(B2:B500)` yoziladi. Natija alohida ustunga “to‘kiladi” va manba o‘zgarsa yangilanadi. Eski versiyalarda Data → Advanced (Sort & Filter guruhi) → Unique records only belgisi shu vazifani bajaradi.

## Level Marketing tajribasi: takroriy raqam reklama hisobini chalg‘itadi

Biz Toshkentdagi marketing agentlikmiz. Meta reklama kabinetlarimizda lid-formalar bo‘yicha katta hajm bor: ta’lim yo‘nalishida qariyb 92 000 ariza, o‘rtacha $1.59 dan. Ta’limda bepul birinchi qadam — sinov darsi yoki master-klass — arizani bir necha baravar arzonlashtiradi, ammo bunday takliflarga bir odam bir necha marta yozilishi ham mumkin.

Maslahatimiz: dublikatlarni darrov o‘chirmang, avval “birinchi manba” ustunini qo‘shing. Shunda odam qaysi reklamadan birinchi kelgani saqlanib qoladi va keyingi byudjet to‘g‘ri e’longa ketadi. Faqat telefon bo‘yicha ko‘r-ko‘rona tozalash bu ma’lumotni yo‘qotadi.

Ma’lumotlar oqimingizni tekshirib berishimiz uchun [bepul audit](/ariza/) so‘rang.

Yana bir amaliy qadam: tozalash qoidasini bir varaqqa yozib qo‘ying — qaysi ustun kalit, qaysi yozuv qoldiriladi va kim tasdiqlaydi. Shunda natija xodimga bog‘liq bo‘lib qolmaydi.

Tozalashdan keyin qatorlar sonini yozib qo‘ying.

Tozalangan nusxani sanasi bilan nomlang.

## O‘chirishdan oldin tozalash

Ortiqcha bo‘sh joy sababli bir xil yozuvlar farqli ko‘rinadi: `=TRIM(B2)` bilan tozalang. Telefon raqamlarini bitta formatga keltiring. Sana turli ko‘rinishda formatlangan bo‘lsa, Excel ularni har xil qiymat deb hisoblashi mumkin. Katta va chalkash bazada [AI bilan jadval tozalash](/blog/ai-bilan-malumotlar-jadvalini-tozalash/) usuli ham yordam beradi, lekin mijoz ma’lumotlarini ochiq xizmatlarga yuklamang.

## Google Sheets’da dublikatlarni o‘chirish

Diapazonni belgilang, Data → Data cleanup → Remove duplicates ni tanlang, sarlavha borligini va ustunlarni ko‘rsating. O‘sha menyudagi Trim whitespace ortiqcha bo‘sh joylarni olib tashlaydi. Google yordam hujjatiga ko‘ra, faqat harf kattaligi bilan farqlanadigan kataklar ham dublikat sanaladi.

## Ikki ro‘yxatni birlashtirib tozalash

Ko‘p hollarda takror bazalar qo‘shilganda paydo bo‘ladi: bittasi reklama arizalari, ikkinchisi do‘konga kelganlar. Tartib quyidagicha:

1. Ikkala ro‘yxatda ustunlar tartibi va sarlavhalarini bir xil qiling.
2. “Manba” ustuni qo‘shib, har bir qatorga qayerdan kelganini yozing.
3. Ro‘yxatlarni ostma-ost ko‘chiring.
4. Telefonni bir formatga keltiring.
5. Sana bo‘yicha saralang va keraklicha dublikatni o‘chiring.

Manba ustunisiz birlashtirilgan bazadan qaysi kanal ishlaganini keyin aniqlab bo‘lmaydi.

## Nechta qator o‘chishini oldindan bilish

O‘chirishdan oldin noyob telefonlar sonini hisoblang: `=COUNTA(UNIQUE(C2:C500))`, to‘ldirilgan qatorlar soni esa `=COUNTA(C2:C500)`. Farqi — o‘chiriladigan qatorlar taxmini. Shartli misol: 480 qator va 431 noyob raqam bo‘lsa, 49 qator ortiqcha. Excel o‘chirgandan keyin boshqa son aytsa, qaysi ustunlarni belgilaganingizni qayta tekshiring. Formuladagi diapazonda bo‘sh kataklar bo‘lsa, natija bittaga oshib chiqadi, shuning uchun diapazonni aniq oxirgi qatorgacha bering.

## Qisman o‘xshash yozuvlar

“Aziz Karimov” va “Karimov Aziz” Excel uchun ikki xil yozuv. Ism bo‘yicha emas, telefon yoki shartnoma raqami kabi aniq kalit bo‘yicha solishtiring. Kalit yo‘q bo‘lsa, shubhali qatorlarni qo‘lda ko‘rib chiqish to‘g‘riroq.

## Dublikat qayerdan paydo bo‘ladi va qanday kamaytiriladi

Har safar tozalash o‘rniga manbani tuzatish foydaliroq. Ko‘p uchraydigan sabablar va choralar:

| Sabab | Chora |
|---|---|
| Bir odam formani ikki marta to‘ldiradi | arizaga sana yozib, takrorini belgilash |
| Ikki menejer bir mijozni alohida kiritadi | kiritishdan oldin telefonni izlash |
| Fayllar qo‘lda ko‘chiriladi | bitta umumiy jadval yuritish |
| Telefon turli ko‘rinishda yoziladi | bitta format talab qilish |
| Eski fayl qayta yuklanadi | yuklangan sanani qayd etish |

Bitta umumiy jadvalga o‘tish ko‘pincha eng katta samara beradi: hamma bir manbani ko‘radi va “mening faylim” muammosi yo‘qoladi. Kirishda takrorni taqiqlash esa faqat bitta varaqda ishlaydi, nusxalab qo‘yilgan qiymatlarni to‘xtatmaydi. Shuning uchun haftalik qisqa tekshiruvni baribir qoldiring va kim bajarishini aniq belgilang.

## Tozalashdan keyingi tekshiruv

O‘chirgandan so‘ng uchta narsani solishtiring: qatorlar soni, savdo summasi va noyob telefonlar soni. Noyob telefonlar kamaygan bo‘lsa, ortiqcha narsa o‘chgan. Summa kamaygan bo‘lsa, ikkinchi buyurtmalar ketgan bo‘lishi mumkin.

## Savol-javob

### Remove Duplicates tugmasi nega faol emas?

Varaq himoyalangan yoki jadval guruhlangan (outline) bo‘lishi mumkin. Guruhlashni olib tashlab ko‘ring.

### Ikki varaqdagi dublikatlarni qanday topaman?

`=COUNTIF(Varaq2!$B:$B;B2)>0` rost bo‘lsa, raqam ikkinchi varaqda ham bor.

### O‘chirilganlarni keyin tiklasa bo‘ladimi?

Fayl yopilmagan bo‘lsa Ctrl+Z bilan; aks holda faqat nusxadan.

### Kirishda takrorni taqiqlash mumkinmi?

Data Validation → Custom: `=COUNTIF($B$2:$B$500;B2)=1`.

## Xulosa

Tartib oddiy: nusxa oling, rang bilan ko‘ring, tozalang, keyin o‘chiring. Baza va reklama arizalarini bog‘lashda yordam kerak bo‘lsa, [bepul auditga](/ariza/) yoziling.

## Shu mavzuda yana

- [Excel COUNTIF: takrorlanishni sanash va topish](/blog/excel-countif-bilan-takrorlanishni-sanash/)
- [Excel da ochiladigan ro‘yxat yasash: bosqichma-bosqich](/blog/excel-da-ochiladigan-royxat-yasash/)
- [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/)
