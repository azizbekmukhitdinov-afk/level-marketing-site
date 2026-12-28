---
title: ChatGPT javobini kerakli formatda jadval qilib olish
description: ChatGPT javobini kerakli formatda jadval qilib olish: ustunlarni aniq berish, tayyor promptlar, Excel va Sheets uchun CSV, xatolarni tuzatish va tekshiruv.
date: 2026-12-27
slug: chatgpt-javobini-kerakli-formatda-jadval-qilib-olish
type: article
tags: ChatGPT, jadval, prompt, Excel
key: chatgpt-javobini-kerakli-formatda-jadval-qilib-olish
rubric: biznes
cohort: biz3
---

ChatGPT javobini kerakli formatda jadval qilib olish uchun promptda ustun nomlarini, tartibini, har katakka nima yozilishini va bo‘sh ma’lumotda nima qilinishini aniq ayting. Excel yoki Google Sheets’ga ko‘chirish kerak bo‘lsa, javobni CSV shaklida so‘rang va raqamlarni alohida tekshiring.

## Nega oddiy «jadval qil» yetmaydi

«Jadval qilib ber» desangiz, model ustunlarni o‘zi tanlaydi: bir safar 3 ta, boshqa safar 7 ta. Kataklarga uzun gaplar yozadi, narxni matn bilan aralashtiradi. Aniq ko‘rsatma natijani har safar bir xil qiladi va keyingi ishlashni osonlashtiradi.

## Format turlari

| Format | Qachon qulay | So‘rov namunasi |
|---|---|---|
| Matnli jadval | Ekranda o‘qish, hujjatga qo‘yish | «Jadval ko‘rinishida ber» |
| CSV | Excel, Sheets, CRM importi | «Faqat CSV, vergul o‘rniga nuqtali vergul» |
| TSV | Katakka to‘g‘ridan-to‘g‘ri qo‘yish | «Ustunlar orasini tab bilan ajrat» |
| JSON | Dasturga uzatish | «Berilgan kalitlar bilan JSON ber» |

Raqamlarda kasr uchun vergul ishlatilsa, ajratuvchi sifatida nuqtali vergul yoki tab qulayroq.

## Asosiy prompt shabloni

```
Quyidagi ma’lumotni jadvalga aylantir.
Ustunlar shu tartibda: [1], [2], [3], [4].
Har katakda qisqa javob (6 so‘zdan oshmasin).
Narx ustunida faqat raqam, so‘mda, bo‘shliqsiz.
Ma’lumot yo‘q bo‘lsa «yo‘q» yoz, o‘ylab topma.
Jadvaldan tashqari izoh yozma.
Ma’lumot: [matn]
```

## Misol (shartli)

Kirish: «Aziza 2 ta stul oldi, 400 ming. Bekzod divan so‘radi, narxi 3 million 200 ming, hali to‘lamadi. Sardor stol oldi».

Prompt: «Ustunlar: mijoz, tovar, soni, summa (so‘m), holat».

Natija:

| Mijoz | Tovar | Soni | Summa | Holat |
|---|---|---|---|---|
| Aziza | Stul | 2 | 400000 | oldi |
| Bekzod | Divan | yo‘q | 3200000 | to‘lamadi |
| Sardor | Stol | yo‘q | yo‘q | oldi |

E’tibor bering: «soni» aytilmagan joyda taxmin qilinmadi. Aynan shuning uchun «o‘ylab topma» qoidasi muhim.

## Excel va Sheets’ga ko‘chirish

CSV’ni so‘rang, matnni nusxalab jadvalga qo‘ying va ustunlarga ajratish funksiyasidan foydalaning. O‘zbekcha harflar buzilsa, faylni UTF-8 kodirovkada saqlang. Telefon raqami va kodlar oldida nol bo‘lsa, ustunni matn formatida belgilang. Sheets’da formulalar va tozalash bo‘yicha [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/) maqolasi yordam beradi.

## Uzun ro‘yxatlar bilan ishlash

Yuzlab qatorni bir so‘rovda bermang: model oxirini qisqartirib yuborishi yoki «va hokazo» deb tashlab ketishi mumkin. 30–50 qatorli bo‘laklarga ajrating va har bo‘lakda bir xil ustunlarni ishlating. Oxirida qatorlar sonini manbaga solishtiring: «Nechta qator qaytarding?» deb so‘rang va o‘zingiz ham sanang.

## Qo‘shimcha promptlar

- «Jadvalni summa bo‘yicha kamayish tartibida saralab ber».
- «Takrorlangan mijozlarni alohida belgila, o‘chirma».
- «Har bir qator manbadagi qaysi jumladan olinganini ustunga yoz».
- «Ustunlarni o‘zgartirma, faqat xato katakni tuzat».

## Ofisda tez-tez kerak bo‘ladigan jadvallar

Har biri uchun ustunlarni bir marta belgilab, prompt ichida saqlab qo‘ying. Quyidagi to‘plamdan boshlash mumkin.

| Vazifa | Ustunlar | Qo‘shimcha qoida |
|---|---|---|
| Kelgan arizalar | sana, ism, mahsulot, manba, bosqich | Telefonni o‘zgartirmasdan yoz |
| Uchrashuv natijasi | qaror, mas’ul, muddat | Aytilmagan muddat «yo‘q» |
| Yetkazib beruvchilar | nom, narx, birlik, yetkazish muddati | Narx birligini aralashtirma |
| Kontent reja | sana, mavzu, format, mas’ul | Bir kunda bitta qator |
| Mijoz e’tirozlari | e’tiroz, necha marta, javob varianti | Sonini faqat matndan sana |

Har bir qolipga nom bering va jamoa bilan bo‘lishing: yangi xodim promptni o‘zi o‘ylab topmaydi, tayyorini ishlatadi. Ustun qo‘shmoqchi bo‘lsangiz, avval shu ustun asosida qanday qaror qabul qilishingizni ayting; javob bo‘lmasa, ustun kerak emas.

## Javob yarmida uzilsa

Uzun jadval to‘xtab qolsa, «oxirgi qatordan davom et, sarlavhani takrorlama, ustunlar o‘sha» deb yozing. Davomini qo‘shgandan keyin qator raqamlari ketma-ketligini tekshiring: ayrim qatorlar ikki marta yoki umuman tushmay qolishi mumkin. Shuning uchun birinchi ustunga tartib raqami yoki manbadagi kodni qo‘shish foydali.

## Level Marketing tajribasi: bir xil ustunlar solishtirishni mumkin qiladi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 200 dan ortiq loyiha, jamoada 25 dan ortiq mutaxassis, jumladan analitika yo‘nalishi. Biz strategiyada rejani natija bilan solishtiramiz va har oy hisobot beramiz; solishtirish faqat ustunlar har safar bir xil bo‘lganda ma’noli. Masalan, reklama kabinetlarimiz bo‘yicha arizaning o‘rtacha narxi ta’limda 1,59 dollar, ko‘chmas mulkda 2,02 dollar atrofida — bunday raqamlar bir xil formula va davr bo‘yicha yig‘ilgani uchungina yonma-yon turadi.

Maslahatimiz: hisobot shablonini bir marta kelishib oling va AI’ga har safar aynan shu ustunlarni bering. Raqamlaringiz qayerda yo‘qolayotganini bepul auditda ko‘ramiz: [ariza qoldiring](/ariza/).

Har oy oxirida shablonni ko‘rib chiqing: hech kim ochmagan ustunni olib tashlang, har safar qo‘lda qo‘shiladiganini promptga kiriting. Shunda jadval hisobot uchun emas, qaror qabul qilish uchun xizmat qiladi.

## Natijani tekshirish

Kamida uchta narsani tekshiring: qatorlar soni, summalarning jami va tasodifiy 5 qatorni asl matn bilan solishtirish. Hisob-kitobni Excel yoki Sheets formulasi bilan qiling: matn modeli katta sonlarda adashishi mumkin. Uydirma ma’lumot haqida [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/) maqolasida.

## Ma’lumot xavfsizligi

Pasport, karta, to‘liq telefon bazasini yuklamang. Ismlarni «Mijoz 1» ko‘rinishida almashtirsangiz, jadval baribir tuziladi. Kompaniya ruxsat bergan hisob va sozlamalardan foydalaning.

## Dasturga uzatish uchun

Agar jadval botga yoki CRM’ga avtomatik tushsa, matnli jadval ishonchli emas. API orqali ishlaganda OpenAI [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) imkoniyatini tavsiflaydi: javob siz bergan JSON sxemasiga mos keladi, lekin rad javobi va to‘liq bo‘lmagan javobni dastur o‘zi tekshirishi kerak.

## Ko‘p uchraydigan xatolar

Ustunlarni aytmaslik; bir so‘rovda ham tahlil, ham jadval so‘rash; kataklarga izoh yozdirish; raqamlarni yaxlitlatib yuborish; manbani saqlamaslik.

## Savol-javob

### Jadval tekis chiqmasa-chi?
«Har qatorda ustunlar soni bir xil bo‘lsin, ortiqcha matn yozma» deb so‘rang yoki CSV formatiga o‘ting.

### Faylni yuklab, jadvalga aylantirsa bo‘ladimi?
Fayl yuklash imkoniyati tarifga bog‘liq; hisobingizda bor-yo‘qligini tekshiring va natijani manbaga solishtiring.

### Boshqa AI’da ham ishlaydimi?
Ha, ustunlar va qoidalarni aniq yozish usuli boshqa yordamchilarda ham qo‘l keladi.

## Xulosa

Ustun, tartib, bo‘sh katak qoidasi va format — to‘rt narsani aytsangiz, natija barqaror chiqadi. Hisobot va arizalarni tartibga solishda yordam kerak bo‘lsa, [bepul auditga yoziling](/ariza/).

## Shu mavzuda yana

- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [ChatGPT uchun promptlar: formula va 40 ta tayyor prompt](/blog/chatgpt-uchun-promptlar/)
- [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/)
