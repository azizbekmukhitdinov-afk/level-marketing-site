---
title: Google Apps Script nima va qanday ishlatiladi: misollar
description: Google Apps Script nima va qanday ishlatiladi: birinchi skript, triggerlar, rasmiy limitlar, tayyor kod namunasi va biznes uchun misol.
date: 2026-12-26
slug: google-apps-script-nima-va-qanday-ishlatiladi
type: article
tags: Google Apps Script, avtomatlashtirish, Google Sheets, biznes
key: google-apps-script-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Google Apps Script — bu Google Workspace xizmatlarini (Sheets, Docs, Forms, Gmail, Calendar, Drive) kod bilan avtomatlashtiradigan platforma. Til — zamonaviy JavaScript, muharrir brauzerda ochiladi, o‘rnatish shart emas, skript Google serverlarida ishlaydi va takroriy ishlarni o‘zi bajaradi.

## Google Apps Script nima uchun kerak

U tayyor funksiya yetmagan joyda yordam beradi: jadvalga tushgan arizaga xat yuborish, hujjatni shablondan yaratish, kunlik hisobot yig‘ish. [Rasmiy sharhga](https://developers.google.com/apps-script/overview) ko‘ra, u bilan Sheets, Docs va Forms uchun qo‘shimcha funksiyalar, veb-ilovalar va add-on’lar yaratiladi.

Sizga dasturchi shart emas, lekin mantiqni tushunish va kodni tekshirish kerak bo‘ladi.

## Apps Script turlari: qayerda ishlaydi

| Turi | Misol | Qachon mos |
|---|---|---|
| Hujjatga bog‘langan skript | jadval menyusidagi tugma | bitta fayl bilan ish |
| Mustaqil skript | Drive’dagi alohida loyiha | bir nechta fayl |
| Veb-ilova | ariza qabul qiluvchi manzil | tashqi xizmat bilan bog‘lash |
| Add-on | boshqalar ham o‘rnatadigan kengaytma | jamoa yoki mahsulot |

## Birinchi skript qanday yoziladi

1. Google Sheets faylini oching.
2. «Extensions» menyusidan Apps Script’ni tanlang.
3. Quyidagi kodni joylang va saqlang.
4. Funksiyani ishga tushiring, ruxsatlarni o‘qib tasdiqlang.
5. Natijani jadvalda tekshiring.

```javascript
function yangiArizalarniBelgila() {
  const sheet = SpreadsheetApp.getActiveSheet();
  const data = sheet.getDataRange().getValues();
  for (let i = 1; i < data.length; i++) {
    if (data[i][0] && !data[i][3]) {
      sheet.getRange(i + 1, 4).setValue('yangi');
    }
  }
}
```

Kod A ustunida ism bo‘lib, D ustuni bo‘sh qatorlarga «yangi» yozadi. Avval nusxa faylda sinang.

## Trigger nima va qanday limitlar bor

Trigger skriptni jadval bo‘yicha yoki voqea (masalan, forma yuborildi) paytida o‘zi ishga tushiradi. [Rasmiy kvota sahifasi](https://developers.google.com/apps-script/guides/services/quotas) bo‘yicha (2026-yil dekabr holatiga):

| Cheklov | Oddiy gmail akkaunt | Google Workspace |
|---|---|---|
| Xat oluvchilar (MailApp) | kuniga 100 | kuniga 1 500 |
| Trigger ishlash vaqti | kuniga 90 daqiqa | kuniga 6 soat |
| URL Fetch chaqiriqlari | kuniga 20 000 | kuniga 100 000 |
| Bitta ishga tushish | 6 daqiqa | 6 daqiqa |

Kvotalar o‘zgarishi mumkin. Limitdan oshsa, skript xato bilan to‘xtaydi.

## Level Marketing tajribasi: lidlar jadvali va eslatma

Level Marketing — Toshkentdagi marketing agentligi; jamoamizda 25 dan ortiq mutaxassis ishlaydi va 30 dan ortiq brend bizga ishonadi. Ish jarayonimizda reklama natijasi reja va fakt taqqoslanadigan hisobot bilan tekshiriladi, oylik hisobotni esa mijoz ofisida shaxsan taqdim etamiz. Bunday hisobot uchun toza jadval kerak.

Maslahatimiz: lid jadvalida sana, manba, mas’ul, holat va birinchi javob vaqti ustunlari bo‘lsin. Skript 30 daqiqadan beri javobsiz qatorni belgilab yuborsa, lidga 30 daqiqada javob berish qoidasi amalda ishlaydi. Kabinetlarimiz bo‘yicha B2B va ishlab chiqarishda o‘rtacha lid 1,89 dollar; bunday lidni yo‘qotish achinarli. Reklama va jadval zanjirini tekshirishni istasangiz, [bepul auditga yoziling](/ariza/). Jadvalni bir hafta yuritgach, manbalar bo‘yicha javob berilmagan lidlar sonini solishtiring: qaysi kanalda eslatma eng kerakligi shu yerda ko‘rinadi va sozlashni o‘sha joydan boshlash ma’qul.

## Misol: Telegram’ga xabar (shartli)

Toshkentdagi mebel saloni forma orqali o‘lcham so‘rovini yig‘adi. Skript yangi javob kelganda mas’ulga Telegram xabari yuboradi. Buning uchun bot tokeni va chat ID kerak; tokenni kod matnida emas, Script Properties’da saqlang. Bot nima ekanini [API nima](/blog/api-nima/) maqolasidan tushunib oling.

Vaqt hisobi (shartli): kuniga 12 ta so‘rov, har biriga qo‘lda 2 daqiqa — 24 daqiqa, 26 ish kunida taxminan 10 soat.

## Tayyor skriptni tekshirish ro‘yxati

- Skript qaysi fayl va ma’lumotga kirish so‘rayapti?
- Token va parollar kod ichida ochiq yozilmaganmi?
- Sinov nusxasida ishlatildimi?
- Xato bo‘lsa kimga xabar boradi?
- Skript egasi xodim ketsa nima bo‘ladi?

Internetdan topilgan kodni tushunmasdan ishga tushirmang, ayniqsa u xat yuborsa yoki faylni o‘chirsa.

## Qachon boshqa vosita yaxshiroq

Kod yozishni istamasangiz, [Zapier AI](/blog/zapier-ai-biznes-uchun/) kabi tayyor zanjir qulayroq. Microsoft muhitida ishlasangiz, [Power Automate](/blog/power-automate-nima-va-qanday-ishlatiladi/) mos. Juda ko‘p ma’lumot va bir nechta xodim bir vaqtda ishlasa, jadval o‘rniga CRM yoki ma’lumotlar bazasini o‘ylang.

## Yana uchta foydali g‘oya

| G‘oya | Trigger | Natija |
|---|---|---|
| Shartnoma yaratish | jadvalda qator qo‘shildi | shablondan Docs fayli |
| Kunlik hisobot | har kuni ertalab | kechagi sotuv xulosasi xatda |
| Uchrashuv | formadagi sana | Calendar’da voqea |

Har biri kichik skript, lekin kvotalarga e’tibor bering: oddiy akkauntda xat oluvchilar soni kuniga 100 ta bilan cheklangan. Mijozlarga ommaviy xabar yuborish uchun bu yo‘l mos emas, buning uchun rozilik olingan alohida kanal kerak.

## Kodni AI yordamida yozish

Sun’iy intellektdan skript so‘rashingiz mumkin. Mana tayyor so‘rov:

> Google Sheets uchun Apps Script yoz. A ustunida ism, B ustunida telefon, C ustunida kelgan sana, D ustunida holat. 24 soatdan beri holati bo‘sh qatorlarni sariqqa bo‘ya va menga bitta xulosa xat yubor. Har qadamni izohlab ber.

Javobni nusxa faylda sinang, keraksiz ruxsat so‘rayotganini tekshiring va haqiqiy mijoz ma’lumotini so‘rovga qo‘ymang. Kodni tushunmagan qismini alohida so‘rab, izoh oling: keyin o‘zgartirish kerak bo‘lganda qayerga tegishni bilasiz.

## Xato bo‘lsa nima qilish kerak

Muharrirdagi ishga tushishlar tarixida (executions) xato matni ko‘rinadi. Ko‘p uchraydigan sabablar: ustun o‘chirilgan, ruxsat bekor qilingan, kvota tugagan yoki 6 daqiqadan oshib ketgan. Katta ma’lumotni bir martada emas, qismlarga bo‘lib qayta ishlang.

Skript yozilgach, uning nima qilishini bir abzasda hujjatlashtiring: ertaga boshqa xodim uni tushunsin.

Muhim skript uchun zaxira reja ham tayyorlang: u ishlamay qolsa, kim va qaysi vaqtda ishni qo‘lda bajaradi. Bu ayniqsa mijozga javob bilan bog‘liq jarayonlarda muhim.

## Savol-javob

### Apps Script pullikmi?

Platforma Google akkaunti bilan ishlatiladi, cheklov kvotalarda ko‘rinadi. Workspace tarifi narxi alohida.

### Qaysi til kerak?

JavaScript. Asosiy sintaksisni bilish kifoya.

### Telefonda yozsa bo‘ladimi?

Muharrir brauzerda ishlaydi, lekin kompyuterda qulayroq.

### Skript ma’lumotlarimni kimga beradi?

U siz bergan ruxsatlar doirasida ishlaydi; tashqi manzilga yuboradigan qatorlarni o‘zingiz tekshiring.

## Xulosa

Google Apps Script jadvaldagi takroriy ishlarni arzon avtomatlashtiradi. Kichik vazifadan boshlang, kvotalarni hisobga oling va kodni nusxada sinang. Reklama arizalari yo‘qolib ketsa, [bepul audit](/ariza/) yordam beradi.

## Shu mavzuda yana

- [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/)
- [Power Automate nima va qanday ishlatiladi: flow yaratish](/blog/power-automate-nima-va-qanday-ishlatiladi/)
- [Google Workspace nima: tariflar, 8 xodim narxi va admin](/blog/google-workspace-biznes-uchun/)
