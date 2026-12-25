---
title: API kalit nima: qayerdan olinadi va qanday himoyalanadi
description: API kalit nima: dasturlarni bog‘laydigan maxfiy kod. Kalit olish bosqichlari, .env namunasi, o‘g‘irlansa nima qilish va xarajatni cheklash usullari.
date: 2026-12-25
slug: api-kalit-nima
type: article
tags: API kalit, integratsiya, xavfsizlik, avtomatlashtirish
key: api-kalit-nima
rubric: biznes
cohort: biz
---

API kalit — bu xizmatga kim murojaat qilayotganini bildiradigan maxfiy belgilar qatori. Sizning dasturingiz, bot yoki avtomatlashtirish boshqa servisga so‘rov yuborganda shu kalitni qo‘shadi, servis esa sizni taniydi, huquqingizni tekshiradi va sarfni hisoblaydi. U parolga o‘xshaydi, lekin odam uchun emas, dastur uchun.

## API va API kalit farqi

API — ikki dastur gaplashadigan qoidalar to‘plami, kalit esa shu eshikning kaliti. Masalan, sayt CRM’ga yangi arizani API orqali yuboradi va kalit bilan o‘z huquqini tasdiqlaydi.

## API kalit qayerdan olinadi

Har servisda o‘z bo‘limi bor, lekin tartib o‘xshash.

1. Xizmatda akkaunt oching va shaxsiy kabinetga kiring.
2. «API», «Developers» yoki «Integratsiyalar» bo‘limini toping.
3. Yangi kalit yarating va unga nom bering, masalan «sayt-crm».
4. Faqat kerakli huquqlarni belgilang.
5. Kalit ko‘pincha bir marta ko‘rsatiladi: darhol xavfsiz joyga saqlang.

AI servislarida kalit ko‘p ishlatiladi: [AI API biznes uchun](/blog/ai-api-biznes-uchun/) maqolasida token va xarajat haqida yozilgan.

## Kalitni qanday saqlash

Kalitni kod ichiga, chatga yoki ommaviy repozitoriyga yozmang. Alohida sozlama faylida yoki parol menejerida saqlang.

| To‘g‘ri | Noto‘g‘ri |
|---|---|
| server muhit o‘zgaruvchisi (.env) | sayt JavaScript kodi |
| parol menejeri | Telegram guruh |
| har xizmatga alohida kalit | hamma joyda bitta kalit |

Namuna: `.env` faylida `CRM_API_KEY=shu_yerga_kalit` qatori turadi, fayl esa `.gitignore` ro‘yxatiga kiritiladi.

## So‘rov qanday ko‘rinadi

API so‘rovi odatda manzil (endpoint), usul (GET yoki POST), sarlavhalar va ma’lumotdan iborat. Kalit ko‘pincha sarlavhada yuboriladi:

```
POST /v1/leads
Authorization: Bearer $CRM_API_KEY
Content-Type: application/json

{"ism": "Aziza", "telefon": "+998900000000", "manba": "sayt"}
```

Bu shartli namuna, aniq manzil va maydonlar xizmat hujjatida yoziladi. Javobda 200 yoki 201 muvaffaqiyatni, 401 kalit noto‘g‘riligini, 403 ruxsat yo‘qligini, 429 esa limit oshganini bildiradi. Ulanish ishlamasa, birinchi qilib shu kodga qarang.

## Kalit o‘g‘irlansa nima qilish

Darhol eski kalitni bekor qiling va yangisini yarating, so‘ng yangisini barcha joylarga qo‘ying. Sarf va so‘rov jurnalini ko‘ring, xizmat qo‘llab-quvvatlashiga yozing. Kodda yozilgan kalitni faylni o‘chirish bilan tozalab bo‘lmaydi, chunki tarixda qoladi.

## Level Marketing tajribasi: ulanish uzilsa lid yo‘qoladi

Level Marketing — Toshkentda 3 yildan beri ishlayotgan marketing agentligi. Reklama arizalari CRM’ga tushishi kerak, aks holda sotuvchi ularni ko‘rmaydi. Shuning uchun har qanday integratsiyani ishga tushirgandan keyin sinov arizasi bilan tekshirishni, keyin ham vaqti-vaqti bilan reklama kabinetidagi arizalar sonini CRM bilan solishtirishni maslahat beramiz.

Meta lid formalari CRM’ga ulanganda ayniqsa ehtiyot bo‘ling: forma ishlayveradi, odamlar ariza qoldiradi, ulanish esa uzilgan bo‘lishi mumkin. Shuning uchun har kuni ertalab kabinetdagi va CRM’dagi yangi arizalar sonini solishtirishni maslahat beramiz. Farq chiqsa, avval kalit va ruxsatlarni, keyin maydon nomlarini tekshiring.

Kalit bekor qilinsa yoki muddati tugasa, ulanish jim to‘xtashi mumkin, hech kim xabar bermaydi. Kalitlar ro‘yxatini yuriting: qaysi kalit, qayerda, kim javobgar. Ariza yo‘lingizdagi uzilishlarni [bepul auditda qidiramiz](/ariza/).

Yangi pudratchi bilan ishlaganda ham har bir ruxsatni ro‘yxatga qo‘shing, ish tugagach esa yoping.

## Xarajat va limit

Pullik API’larda oylik limit va ogohlantirish qo‘ying. IP yoki domen bo‘yicha cheklash imkoni bo‘lsa, yoqing. Xodim ketganda u bilgan kalitlarni almashtiring. Kodsiz ulanishlarni [n8n](/blog/n8n-biznes-uchun/) kabi vositalar ham qiladi, ularda ham kalit kiritiladi.

## Kalitlar reyestri namunasi

| Xizmat | Kalit nomi | Huquq | Mas’ul | Yaratilgan |
|---|---|---|---|---|
| CRM | sayt-crm | faqat yozish | sotuv rahbari | 2026-12 |
| AI xizmati | bot-ai | so‘rov yuborish | dasturchi | 2026-12 |

Jadvalga kalitning o‘zini yozmang, faqat nomi va joyini yozing.

## Xavfsizlikning 5 qoidasi

1. Har ulanishga alohida kalit.
2. Eng kam huquq: o‘qish yetsa, yozish bermang.
3. Kalitni yilda kamida bir-ikki marta almashtiring.
4. Jurnaldagi g‘ayrioddiy so‘rovlarni kuzating.
5. Kalit so‘ralgan har qanday xabarga shubha bilan qarang, chunki bu [fishing](/blog/fishing-nima/) bo‘lishi mumkin.

## Biznesda qayerda uchraydi

Telegram-bot tokeni, to‘lov tizimi kaliti, SMS xizmati, telefoniya, xarita va AI modellari — bularning hammasi shu tamoyilda ishlaydi. Reklamada ham sayt voqealarini serverdan yuboradigan [Conversions API](/blog/meta-pixel-conversions-api/) uchun maxsus token kerak. Har birining huquqi har xil: ba’zisi faqat xabar yuboradi, ba’zisi pul o‘tkazishga ham yo‘l ochadi. Shuning uchun moliyaviy kalitlarga eng qat’iy qoidani qo‘llang: ularni faqat bitta mas’ul boshqarsin, limit qo‘yilsin va har oy hisobot tekshirilsin. Dasturchiga ishlash uchun alohida sinov kaliti bering, haqiqiy kalitni emas.

### Ulanishni topshirib olishda

Integratsiyani pudratchi qilsa, ish yakunida quyidagilarni oling: ulanishlar sxemasi, kalitlar kompaniya akkauntida yaratilgani tasdig‘i, xato chiqsa kimga xabar borishi va qisqa yo‘riqnoma. Sinov sifatida bir nechta ariza yuborib, har biri manziliga yetib borganini ko‘ring. Takroriy ariza va noto‘g‘ri telefon formati bilan ham sinang: real hayotda aynan shular muammo chiqaradi.

Oxirida amaliy eslatma: integratsiya tashqi xizmatga tayanadi, shuning uchun uning xabarlarini o‘qib boring. Versiya yangilanishi yoki eski usulning yopilishi oldindan e’lon qilinadi. Bunday xatni o‘qiydigan mas’ul bo‘lmasa, ulanish bir kuni to‘satdan ishlamay qoladi.

## Xato javoblari: nima qilish kerak

Ulanish ishlamay qolsa, sababni taxmin qilmang, javob kodidan boshlang. Quyidagi jadvalni dasturchi bilan gaplashishdan oldin ham ishlatsa bo‘ladi.

| Kod | Ma’nosi | Birinchi harakat |
|---|---|---|
| 400 | so‘rov noto‘g‘ri tuzilgan | maydon nomi va formatini tekshirish |
| 401 | kalit qabul qilinmadi | kalit to‘liq ko‘chirilganini va bekor qilinmaganini ko‘rish |
| 403 | ruxsat yetmaydi | kalit huquqlari va tarifni tekshirish |
| 404 | manzil topilmadi | endpoint va API versiyasini solishtirish |
| 429 | so‘rov juda ko‘p | biroz kutib, chastotani kamaytirish |
| 500 va undan katta | xizmat tomonida xato | keyinroq qayta urinish, holat sahifasini ko‘rish |

Kodlarning umumiy ma’nosi shu, lekin har bir xizmat javob matnida aniqroq sabab yozadi — o‘sha matnni ham saqlang. Muhim qoida: ariza yuborilmasa, u yo‘qolmasligi kerak. Avtomatlashtirishda muvaffaqiyatsiz so‘rov navbatga qo‘yilsin yoki mas’ulga xabar ketsin. Jurnalda vaqt va kod yozilsin, lekin kalitning o‘zi hech qachon jurnalga tushmasin.

## Savol-javob

### API kalit bepulmi?

Kalitning o‘zi odatda bepul, pul foydalanish hajmiga qarab olinadi.

### Kalitni boshqa odamga berish mumkinmi?

Yaxshisi unga alohida kalit yarating va keyin bekor qiling.

### API kalit va token farqi nima?

Kalit ko‘pincha uzoq yashaydi, token esa vaqtinchalik va muayyan ruxsat bilan beriladi.

## Xulosa

API kalit — puli va ma’lumotingizga kirish huquqi. Uni parol kabi saqlang, huquqni cheklang va kim ishlatayotganini yozib boring.

## Shu mavzuda yana

- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [Ikki bosqichli autentifikatsiya nima va qanday yoqiladi](/blog/ikki-bosqichli-autentifikatsiya-nima/)
