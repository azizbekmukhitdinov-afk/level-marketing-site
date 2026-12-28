---
title: Sun’iy intellekt bilan Google Apps Script yozish usuli
description: Sun’iy intellekt bilan Google Apps Script yozish: topshiriq matni, tayyor promptlar, jadval uchun kod namunasi, triggerlar, limitlar va tekshirish tartibi.
date: 2026-12-27
slug: suniy-intellekt-bilan-google-apps-script-yozish
type: article
tags: Apps Script, Google Sheets, sun’iy intellekt, avtomatlashtirish
key: suniy-intellekt-bilan-google-apps-script-yozish
rubric: biznes
cohort: biz3
---

Sun’iy intellekt bilan Google Apps Script yozish uchun ChatGPT yoki boshqa yordamchiga jadvaldagi varaq va ustun nomlari, skript qachon ishga tushishi va natija qanday bo‘lishi kerakligini yozasiz. Olingan kodni Kengaytmalar → Apps Script oynasiga qo‘yib, jadval nusxasida sinaysiz va ruxsatlarni o‘qib tasdiqlaysiz.

## Apps Script nimaga kerak va qachon AI yordam beradi

Apps Script Google jadval, hujjat, forma va pochtani JavaScript kodi bilan bog‘laydi. AI kodning birinchi qoralamasini yozadi, xatoni tushuntiradi va o‘zgartirish kiritadi. Xizmatning o‘zi haqida [Google Apps Script nima](/blog/google-apps-script-nima-va-qanday-ishlatiladi/) maqolasida yozilgan.

| Vazifa | Skript turi |
|---|---|
| Menyudan tugma bilan hisobot yig‘ish | Oddiy funksiya |
| Har kuni ertalab eslatma yuborish | Vaqt bo‘yicha trigger |
| Katak o‘zgarsa sana qo‘yish | `onEdit` oddiy triggeri |
| Forma javobi kelsa xabar yuborish | O‘rnatiladigan trigger |

## Topshiriqni qanday yozish kerak

To‘liq tavsif bo‘lsa, AI kamroq taxmin qiladi.

1. `Google Sheets, "Arizalar" varag‘i: A — sana, B — ism, C — holat. C ustuni "Yangi" bo‘lib 1 kundan ortiq turgan qatorlarni topib, menga bitta jamlanma xat yuboradigan Apps Script yoz. Har bosqichga izoh qo‘sh.`
2. `Skript avval yuboriladigan matnni jurnalda ko‘rsatsin, xat yubormasin. Sinov rejimi alohida o‘zgaruvchi bo‘lsin.`
3. `Bu kod qaysi ruxsatlarni so‘raydi va nima uchun? Keraksizlarini olib tashla.`
4. `Jurnalda shu xato chiqdi: [matn]. Sababi va tuzatilgan kodni ber.`
5. `Kodni har safar bitta so‘rovda ko‘p katak o‘qiydigan qilib tezlashtir.`

## Kod namunasi: o‘zgargan qatorga sana qo‘yish

Ushbu kichik triggerda “Arizalar” varag‘ida C ustuni o‘zgarsa, D ustuniga vaqt yoziladi.

```
function onEdit(e) {
  const sh = e.range.getSheet();
  if (sh.getName() !== 'Arizalar') return;
  if (e.range.getColumn() !== 3 || e.range.getRow() === 1) return;
  sh.getRange(e.range.getRow(), 4).setValue(new Date());
}
```

Shartli misol: menejer 5-qatordagi holatni “Qo‘ng‘iroq qilindi” ga o‘zgartirsa, D5 katagida shu daqiqa paydo bo‘ladi va birinchi aloqa vaqtini hisoblash mumkin bo‘ladi. Bir nechta katak birdan qo‘yilsa, bu sodda kod faqat birinchi qatorni belgilaydi — AI dan shu holatni ham qamrab olishni so‘rang.

## Level Marketing tajribasi: eslatma ham jarayonning bir qismi

Level Marketing — Toshkentdagi 3 yillik agentlik: 25 dan ortiq mutaxassis, Meta kabinetlarida 700 000 dollardan ortiq reklama byudjeti boshqarilgan. Biz lidga 30 daqiqa ichida javob berish tamoyiliga amal qilamiz, o‘z CRM imizda esa qo‘ng‘iroqsiz qolgan lidlarni eslatadigan va sotuv qo‘ng‘iroqlari sifatini tekshiradigan AI yordamchi bor.

Kichik biznes uchun xulosa: CRM hali bo‘lmasa, yuqoridagi vaqt belgisi va kunlik eslatma skripti birinchi qadam bo‘la oladi. Lekin eslatma kimga borishi va u nima qilishi kerakligi yozma kelishilmagan bo‘lsa, xat shunchaki pochtada yig‘iladi. Bitta mas’ul, bitta muddat va bitta harakatni belgilang. Arizalar oqimi va reklama natijasini birga ko‘rib chiqish uchun [bepul auditga yozilishingiz mumkin](/ariza/). Shu uchtasi jadvalning alohida varag‘ida yozib qo‘yilsa, yangi xodim ham tartibni tez tushunadi.

## Kodni ishga tushirish tartibi

1. Jadval nusxasini yarating.
2. Kengaytmalar → Apps Script ni oching.
3. Kodni joylab, saqlang va funksiya nomini tanlab “Run” bosing.
4. Ruxsat oynasida skript nimaga kirish so‘rayotganini o‘qing.
5. Jurnalda (Execution log) natija va xatolarni ko‘ring.

Triggerlar ikki xil: [oddiy triggerlar](https://developers.google.com/apps-script/guides/triggers) ruxsat talab qiladigan xizmatlarni, masalan pochta yuborishni, ishlata olmaydi. Xat yuborish uchun [o‘rnatiladigan trigger](https://developers.google.com/apps-script/guides/triggers/installable) kerak va u uni yaratgan odam nomidan ishlaydi.

## Limitlar va ko‘p uchraydigan xatolar

Google [kvotalari](https://developers.google.com/apps-script/guides/services/quotas) 2026-yil dekabr holatiga quyidagicha; ular o‘zgarishi mumkin.

| Cheklov | gmail.com | Google Workspace |
|---|---|---|
| Bitta ishga tushish vaqti | 6 daqiqa | 6 daqiqa |
| Jadval funksiyasi vaqti | 30 soniya | 30 soniya |
| Kunlik xat oluvchilar | 100 | 1 500 |
| Triggerlarning kunlik umumiy vaqti | 90 daqiqa | 6 soat |

AI ko‘pincha kataklarni bittalab o‘qiydigan sikl yozadi. Jadval katta bo‘lsa, butun diapazonni `getValues()` bilan bir marta o‘qishni talab qiling. Yana bir xato — inglizcha varaq nomini taxmin qilish: nomni o‘zingiz bering.

## Xavfsizlik

Kodda parol va API kalit turmasin. Internetdan ko‘chirilgan skriptni tushunmasdan tasdiqlamang: u pochta va fayllaringizga kirish olishi mumkin. AI ga mijozlar ro‘yxatini emas, ustun nomlari va o‘ylab topilgan namunani bering.

## Kundalik eslatma skripti: to‘liq topshiriq va sinov rejasi

Eng ko‘p kerak bo‘ladigan skriptlardan biri — ertalabki jamlanma. Quyidagi shartli topshiriqni o‘zingizga moslang.

`“Arizalar” varag‘ida A — tushgan sana, B — ism, C — holat, D — mas’ul xodim. Har kuni soat 9:00 da holati “Yangi” qatorlarni sanab, mas’ullar kesimida bitta xat yuborsin. Xatda mijoz telefoni bo‘lmasin, faqat qator raqami bo‘lsin. Sinov rejimida xat yubormay, jurnalga yozsin. Trigger yaratadigan alohida funksiya ham ber.`

Sinovni to‘rt holatda o‘tkazing:

- jadvalda birorta yangi ariza yo‘q — skript bo‘sh xat yubormasligi kerak;
- mas’ul ustuni bo‘sh — bunday qatorlar alohida ko‘rsatilsin;
- sana matn ko‘rinishida yozilgan — xato o‘rniga ogohlantirish chiqsin;
- funksiya ikki marta ishga tushirildi — ikkita bir xil trigger paydo bo‘lmasin.

To‘rtinchi band ko‘p unutiladi: trigger yaratuvchi funksiya har chaqirilganda yangi trigger qo‘shsa, xatlar ko‘payib ketadi. Triggerlar ro‘yxatini Apps Script loyihasining “Triggers” bo‘limidan tekshiring va keraksizini o‘chiring. Hammasi to‘g‘ri ishlagandan keyingina sinov rejimini o‘chiring.

## Savol-javob

### Apps Script pullikmi?

Skript yozish va ishga tushirish Google hisobi bilan mumkin, cheklov kvotalar orqali belgilanadi. Tashqi pullik API chaqirsangiz, uning to‘lovi alohida.

### Kodni tushunmasam nima qilaman?

AI dan har qatorni oddiy tilda tushuntirishni so‘rang. Pul yoki mijoz xatlariga tegadigan skriptni dasturchiga ko‘rsating.

### Nega skript avtomatik ishlamayapti?

Trigger o‘rnatilmagan, ruxsat berilmagan yoki kvota tugagan bo‘lishi mumkin. Ishga tushishlar tarixini ko‘ring.

### Excel uchun ham shu kod ishlaydimi?

Yo‘q. Excelda VBA yoki Office Scripts ishlatiladi: [AI bilan VBA makros](/blog/ai-yordamida-vba-makros-yozdirish/).

## Xulosa

Kichik va aniq vazifadan boshlang: bitta varaq, bitta trigger, bitta natija. Sinov rejimida tekshiring, ruxsatlarni o‘qing va skript nima qilishini jadvalning o‘zida qisqa izoh bilan yozib qo‘ying.

## Shu mavzuda yana

- [Google Apps Script nima va qanday ishlatiladi: misollar](/blog/google-apps-script-nima-va-qanday-ishlatiladi/)
- [Google Sheets ga ChatGPT ni ulash yo‘llari: 3 usul](/blog/google-sheets-ga-chatgpt-ni-ulash-yollari/)
- [AI yordamida VBA makros yozdirish: usul va promptlar](/blog/ai-yordamida-vba-makros-yozdirish/)
