---
title: Excel da ochiladigan ro‘yxat yasash: bosqichma-bosqich
description: Excel va Google Sheets’da ochiladigan ro‘yxat yasash: Data Validation qadamlari, CRM holatlari namunasi, ro‘yxatni yangilash va xatolar.
date: 2026-12-27
slug: excel-da-ochiladigan-royxat-yasash
type: article
tags: excel, ochiladigan ro‘yxat, data validation, google sheets
key: excel-da-ochiladigan-royxat-yasash
rubric: biznes
cohort: biz3
---

Excel’da ochiladigan ro‘yxat yasash uchun katakni tanlang, Data bo‘limidan Data Validation ni oching, Allow maydonida List ni tanlang va Source ga ro‘yxat diapazonini ko‘rsating. Shundan keyin katakda strelka chiqadi: foydalanuvchi qo‘lda yozmaydi, tayyor variantni tanlaydi.

## Ochiladigan ro‘yxat yasash qadamlari

Avval variantlarni alohida varaqqa yozing, keyin ularni katakka bog‘lang.

1. “Listlar” varag‘ining A2:A6 kataklariga variantlarni yozing.
2. Ro‘yxatni jadvalga aylantiring: istalgan katakni tanlab Ctrl+T bosing.
3. Asosiy varaqda kerakli kataklarni belgilang, masalan D2:D500.
4. Data → Data Validation → Settings: Allow — List.
5. Source maydonida variantlar diapazonini tanlang va In-cell dropdown belgisini qoldiring.

Variantlar juda kam bo‘lsa, Source ga qo‘lda ham yozsa bo‘ladi: `Ha;Yo'q` (ajratgich kompyuter sozlamasiga qarab `;` yoki `,`). Qadamlar [Microsoft yordam sahifasida](https://support.microsoft.com/en-us/excel/get-started/create-a-drop-down-list) ham berilgan.

## Namuna: ariza holatlari ro‘yxati

Quyidagi holatlar kichik savdo bo‘limi uchun tayyor boshlang‘ich to‘plam. Uni ko‘chirib oling va o‘zingizga moslang.

| Holat | Qachon tanlanadi | Keyingi qadam |
|---|---|---|
| Yangi | ariza tushdi | qo‘ng‘iroq qilish |
| Javob bermadi | telefon ko‘tarilmadi | qayta qo‘ng‘iroq |
| Qiziqdi | narx va shartlar aytildi | taklif yuborish |
| Sotildi | to‘lov keldi | yetkazib berish |
| Rad etdi | xarid qilmaydi | sababni yozish |

Holat D ustunida tursa, sotilganlar sonini `=COUNTIF(D2:D500;"Sotildi")` hisoblaydi. Ro‘yxat bo‘lmaganda “sotildi”, “Sotdik” va “ok” aralashib, hisob buziladi.

## Ro‘yxatga yangi variant qo‘shish

Variantlar Excel jadvali (Ctrl+T) ichida tursa, oxiriga yangi qator qo‘shganingizda unga bog‘langan ro‘yxatlar avtomatik yangilanadi. Oddiy diapazon ishlatilgan bo‘lsa, Data Validation oynasini qayta ochib, Source diapazonini kengaytirish kerak. Bir xil ro‘yxat qo‘yilgan barcha kataklarni birdaniga yangilash uchun oynadagi mos belgini qo‘ying.

## Level Marketing tajribasi: bir xil holat nomlari nega muhim

Biz Toshkentdagi marketing agentlikmiz va ishimiz olti bosqichda boradi: A nuqtani aniqlash, strategiya, kontent, ishga tushirish, optimallashtirish va B nuqta bo‘yicha hisobot. Hisobotda reja bilan faktni solishtirish uchun arizaning taqdiri ham yozilgan bo‘lishi kerak.

Reklama kabineti arizagacha bo‘lgan narxni ko‘rsatadi: masalan, kabinetlarimiz bo‘yicha ko‘chmas mulk va qurilishda lid-forma arizasi o‘rtacha $2.02. Undan keyin nima bo‘lganini faqat bo‘lim yozgan holat aytadi. Maslahatimiz: rad etish sababi uchun ikkinchi ochiladigan ro‘yxat qo‘shing (narx, muddat, hudud, boshqa joydan oldi). Bir oydan so‘ng eng ko‘p takrorlangan sabab reklama matnida nimani o‘zgartirishni ko‘rsatadi.

Soha misoli: [Global Avenue keysi](/blog/keys-global-avenue/). Arizadan sotuvgacha yo‘lni ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

Yana bir maslahat: ro‘yxatga “Boshqa” variantini qo‘shsangiz, yoniga izoh ustunini ham oching. Bir oyda “Boshqa” ko‘payib ketsa, demak ro‘yxatda yetishmayotgan holat bor.

Holatlar ro‘yxatini oyda bir ko‘rib, ishlatilmayotganini olib tashlang.

Holat nomlarini o‘zgartirganda jamoani ogohlantiring.

## Google Sheets’da ochiladigan ro‘yxat

Google Sheets’da kataklarni tanlang va Insert → Dropdown yoki Data → Data validation → Add rule ni bosing. Mezon sifatida “Dropdown” (variantlarni qo‘lda yozish) yoki “Dropdown from a range” (diapazondan olish) tanlanadi. Variantlarga rang berish mumkin, bu holatlarni ko‘z bilan tez ajratishga yordam beradi. Ro‘yxatdan tashqari qiymat standart holatda rad etiladi; ogohlantirish bilan qabul qilish uchun Advanced options bo‘limida sozlanadi. Tafsilot [Google yordam markazida](https://support.google.com/docs/answer/186103?hl=en).

## Ko‘p uchraydigan muammolar

Data Validation tugmasi bosilmasa, varaq himoyalangan yoki umumiy rejimda bo‘lishi mumkin — avval [himoyani](/blog/excel-jadvalni-parol-bilan-himoyalash/) tekshiring. Boshqa joydan qiymat ko‘chirib qo‘yilsa, tekshiruv chetlab o‘tilishi mumkin, shuning uchun vaqti-vaqti bilan filtr qilib ko‘ring. Source diapazoniga sarlavha kirib qolmasin, aks holda “Holat” so‘zi ham variant bo‘lib chiqadi.

## Bir-biriga bog‘liq ikki ro‘yxat

Birinchi ro‘yxatda hudud, ikkinchisida shu hudud filiallari chiqishi kerak bo‘lsa, qaram (dependent) ro‘yxat yasaladi. Eng sodda usul nomlangan diapazonlar bilan:

| Nom berilgan diapazon | Ichidagi variantlar |
|---|---|
| Toshkent | Chilonzor, Yunusobod, Sergeli |
| Samarqand | Markaz, Sartepa |
| Buxoro | Markaz, Kogon |

Har bir filial ro‘yxatini belgilab, chap yuqoridagi nom maydoniga hudud nomini yozing. A2 da hudud ro‘yxati bo‘lsin, B2 uchun Data Validation oynasida Source ga `=INDIRECT(A2)` yozing. Nomda bo‘sh joy bo‘lishi mumkin emas, shuning uchun ikki so‘zli hududlarni pastki chiziq bilan yozing. Hudud o‘zgarganda B2 dagi eski qiymat o‘z-o‘zidan o‘chmaydi — buni ko‘z bilan tekshiring.

## Ro‘yxat asosida kunlik hisobot

Holatlar bir xil yozilgani uchun hisobot bir necha formuladan iborat bo‘ladi. F ustunga holat nomlarini yozing va yoniga `=COUNTIF($D$2:$D$500;F2)` qo‘ying. Shartli misol: Yangi — 14, Javob bermadi — 9, Qiziqdi — 11, Sotildi — 4, Rad etdi — 6. Javob bermaganlar soni katta bo‘lsa, qo‘ng‘iroq vaqtini o‘zgartirib ko‘rish kerakligi darhol ko‘rinadi.

## Ro‘yxatni varaqdan yashirish

“Listlar” varag‘ini yashirish yoki himoyalash xodimning variantlarni tasodifan o‘zgartirishiga yo‘l qo‘ymaydi. Varaq nomi ustida o‘ng tugma, keyin Hide. Kerak bo‘lganda Unhide bilan qaytariladi.

## Ro‘yxat uchun yaxshi variantlar qanday tuziladi

Variantlar bir-birini takrorlamasin va har biri bitta aniq ma’noga ega bo‘lsin. “Qiziqdi”, “O‘ylayapti” va “Keyinroq” uchtasi ham bir narsani anglatsa, har menejer o‘zicha tanlaydi va hisobot ma’nosini yo‘qotadi.

Uchta qoida yordam beradi. Birinchisi, har holat keyingi harakatni bildirsin. Ikkinchisi, yakuniy holatlar (Sotildi, Rad etdi) oraliq holatlardan aniq ajralsin. Uchinchisi, variantlar ish tartibida joylashsin, alifbo bo‘yicha emas: menejer ro‘yxatni tepadan pastga ko‘radi.

Yangi ro‘yxatni ikki kun sinab ko‘ring va xodimlardan qaysi vaziyatga mos variant topilmaganini so‘rang. Keyin ro‘yxatni to‘ldiring yoki qisqartiring. Eski yozuvlardagi qiymatlar o‘zi o‘zgarmaydi, shuning uchun nom almashtirilganda Ctrl+H bilan ularni ham yangilang.

## Ro‘yxat ishlayotganini qanday bilish mumkin

Ikki haftadan keyin bo‘sh qolgan holat kataklarini sanang: `=COUNTBLANK(D2:D500)`, bunda diapazonni faqat to‘ldirilgan qatorlarga mos oling. Bo‘sh kataklar ko‘p bo‘lsa, ro‘yxat noqulay yoki menejer uni to‘ldirishni unutyapti.

## Savol-javob

### Ro‘yxatni o‘chirish qanday?

Kataklarni tanlang, Data Validation oynasida Clear All ni bosing.

### Ogohlantirish matnini o‘zim yozsam bo‘ladimi?

Ha, Error Alert bo‘limida sarlavha va xabar yoziladi.

### Tanlangan holatga qarab rang o‘zgarsinmi?

Excel’da buning uchun [shartli formatlash](/blog/excel-da-shartli-formatlash-qanday-qilinadi/) ishlating.

### Telefonda ishlaydimi?

Tayyor ro‘yxatdan tanlash mobil ilovada ham mumkin; sozlashni kompyuterda qilgan qulay.

## Xulosa

Variantlarni alohida varaqda saqlang, ularni jadvalga aylantiring va holatlar sonini 5–7 tadan oshirmang. Savdo jadvalingiz CRM’ga aylanish vaqti kelganini bilmoqchi bo‘lsangiz, [bepul auditda](/ariza/) muhokama qilamiz.

## Shu mavzuda yana

- [Excel da shartli formatlash: muddatlarni rang bilan](/blog/excel-da-shartli-formatlash-qanday-qilinadi/)
- [Excel COUNTIF: takrorlanishni sanash va topish](/blog/excel-countif-bilan-takrorlanishni-sanash/)
- [Google Sheets’da CRM shablon: ustunlar, formulalar va tartib](/blog/google-sheetsda-crm-shablon/)
