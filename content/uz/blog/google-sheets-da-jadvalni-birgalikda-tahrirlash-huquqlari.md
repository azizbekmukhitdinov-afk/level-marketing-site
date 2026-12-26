---
title: Google Sheets’da birgalikda tahrirlash huquqlari
description: Google Sheets’da jadvalni birgalikda tahrirlash huquqlari: ko‘ruvchi, izohchi, muharrir, varaqni himoyalash va xodimlar uchun huquqlar jadvali.
date: 2026-12-27
slug: google-sheets-da-jadvalni-birgalikda-tahrirlash-huquqlari
type: article
tags: google sheets, ruxsat, xodimlar, himoya
key: google-sheets-da-jadvalni-birgalikda-tahrirlash-huquqlari
rubric: biznes
cohort: biz3
---

Google Sheets’da jadvalni birgalikda tahrirlash huquqlari uchta rolga bo‘linadi: Viewer faqat ko‘radi, Commenter izoh yozadi, Editor o‘zgartiradi. Huquq Share tugmasi orqali beriladi. Muharrirga ham hamma narsani o‘zgartirishga yo‘l qo‘ymaslik uchun alohida diapazon yoki varaq Data → Protect sheets and ranges bilan himoyalanadi.

## Rollar nimaga ruxsat beradi

| Rol | Ko‘rish | Izoh | Tahrirlash | Boshqalarni qo‘shish |
|---|---|---|---|---|
| Viewer | Ha | Yo‘q | Yo‘q | Yo‘q |
| Commenter | Ha | Ha | Yo‘q | Yo‘q |
| Editor | Ha | Ha | Ha | Sozlamada o‘chirilmasa, ha |

Rasmiy tavsif: [Google Drive’da ulashish](https://support.google.com/drive/answer/2494822?hl=en). Papkaga berilgan huquq ichidagi barcha fayllarga o‘tadi va alohida faylda uni pasaytirib bo‘lmaydi, shuning uchun maxfiy jadvalni umumiy papkaga qo‘ymang.

## Xodimga ruxsat berish: qadamlar

1. Jadvalni oching va Share tugmasini bosing.
2. Xodimning email manzilini yozing.
3. Rolni tanlang va Send bosing.
4. General access bandi Restricted turganini tekshiring.

«Anyone with the link» tanlansa, havolani olgan har kim hisobsiz ham ochishi mumkin. Mijozlar telefoni, maosh yoki tannarx bor faylda buni ishlatmang. Muharrirlar boshqalarga ulashmasin desangiz, Share oynasidagi sozlamalar (tishli belgi) ichidan tegishli belgini olib tashlang.

## Varaq va diapazonni himoyalash

Data → Protect sheets and ranges → Add a sheet or range. Diapazonni tanlang (masalan, formulalar turgan F2:H500), Set permissions → Restrict who can edit this range → Only you yoki Custom. Faqat ogohlantirish kifoya bo‘lsa, «Show a warning» variantini tanlang. Butun varaqni himoyalab, «Except certain cells» bilan xodim to‘ldiradigan kataklarni ochiq qoldirish ham mumkin ([Google: himoyalash](https://support.google.com/docs/answer/1218656?hl=en)).

Google shuni ta’kidlaydi: himoya xavfsizlik vositasi emas. Ko‘ra oladigan odam nusxa ko‘chira oladi. Yashirilgan varaq ham himoyalanmagan.

## Sotuv jamoasi uchun tayyor sxema

Shartli misol: «Buyurtmalar» fayli, uch varaq.

| Kim | Roli | Cheklov |
|---|---|---|
| Rahbar | Muharrir (egasi) | — |
| Menejer | Muharrir | Faqat A:F, formulalar va narxlar varag‘i himoyada |
| Omborchi | Muharrir | Faqat «Holat» ustuni |
| Buxgalter | Izohchi | O‘zgartirmaydi, izoh qoldiradi |
| Tashqi hamkor | — | Alohida fayl, IMPORTRANGE bilan |

Hamkorga butun faylni bermang: yangi faylda =IMPORTRANGE("havola";"Buyurtmalar!A1:D200") bilan faqat kerakli ustunlarni chiqaring ([IMPORTRANGE](https://support.google.com/docs/answer/3093340?hl=en)). Har kim o‘z filtrini boshqalarga xalal bermasdan ko‘rishi uchun Filter views ishlating.

## Level Marketing tajribasi: arizalar jadvaliga kim kiradi

Level Marketing — Toshkentdagi marketing agentligi; 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis bor. Reklama arizalari tushadigan jadval — bu mijozlarning shaxsiy ma’lumoti, shuning uchun unga havola orqali hammaga ochiq kirish bermaslikni maslahat beramiz.

Ariza uchun to‘langan pul ham aniq: reklama kabinetlarimiz bo‘yicha ta’lim sohasida lid formasidagi bitta lid o‘rtacha 1,59 dollar. Jadvaldan qator tasodifan o‘chsa, o‘sha pul ham behuda ketadi. Biz lidga 30 daqiqa ichida javob berishni me’yor qilamiz, shuning uchun menejerda tahrirlash huquqi bo‘lsin, lekin faqat o‘z ustunlarida.

Kim nimani ko‘rishi va arizalar qayerda to‘xtab qolishini birga tekshirish uchun [bepul auditga yoziling](/ariza/).

Ortiqcha huquq bermaslik xodimga ishonchsizlik emas, balki mijoz ma’lumotiga mas’uliyatdir.

Yangi menejerga huquq berishdan oldin qaysi ustun unga tegishli ekanini tushuntirib qo‘yish foydali.

## Kim nimani o‘zgartirganini kuzatish

Yuqori o‘ngdagi «Last edit» belgisidan versiyalar tarixini oching: kim, qachon tahrirlagani ko‘rinadi, eski holatni tiklash mumkin ([versiyalar tarixi](https://support.google.com/docs/answer/190843?hl=en)). Muhim bosqichdan oldin versiyaga nom bering, masalan «Dekabr yopilishi». Katak ustida o‘ng tugma → Show edit history bitta katak o‘zgarishini ko‘rsatadi.

## Xodim ishdan ketganda

Share oynasidan uning manzilini o‘sha kuniyoq olib tashlang, himoyalangan diapazonlar ro‘yxatini tekshiring. Muhim fayllarning egasi shaxsiy emas, kompaniya hisobi bo‘lsin. Jadval o‘rniga tizim kerak bo‘lib qolsa, [CRM shablonidan](/blog/google-sheetsda-crm-shablon/) boshlang.

## Ma’lumot kiritishni nazorat qilish

Huquq kimning yozishini belgilaydi, lekin nima yozilishini emas. Buning uchun Data → Data validation bilan qoidalar qo‘ying: «Holat» ustunida ro‘yxat, «Summa» ustunida faqat son, «Sana» ustunida sana. Qoida buzilsa, kiritishni rad etish yoki ogohlantirishni tanlash mumkin.

Ma’lumot kiritishda xodimlar butun jadvalni ko‘rmasin desangiz, Google Forms tuzib, javoblarni varaqqa tushiring: xodim faqat shaklni to‘ldiradi, jadvalga kirmaydi.

## Ruxsatlarni oylik tekshirish

1. Share oynasini ochib, ro‘yxatdagi har bir manzilni ko‘ring.
2. Endi ishlamaydigan xodim va hamkorlarni olib tashlang.
3. General access Restricted ekanini tasdiqlang.
4. Data → Protect sheets and ranges ro‘yxatida kimlarga ruxsat berilganini tekshiring.
5. IMPORTRANGE orqali ulangan tashqi fayllarni eslang: ular ham ma’lumot oladi.

Tekshiruvga mas’ul bitta odam bo‘lsin va sana jadvalning «Yo‘riqnoma» varag‘ida yozib borilsin.

## Xodimlar uchun qisqa yo‘riqnoma

Birinchi varaqqa 5 qator yozing: qaysi ustunni kim to‘ldiradi, holatlar nimani bildiradi, qatorni o‘chirmaslik (o‘rniga «Bekor» holati), saralash o‘rniga Filter view ishlatish va xato bo‘lsa kimga aytish. Bunday varaq yangi xodimni o‘qitishni tezlashtiradi.

## Havola tarqalib ketgan bo‘lsa

Jadval havolasi begona chatga tushib qolsa, darhol General access’ni Restricted qiling, ro‘yxatdagi manzillarni tekshiring va versiyalar tarixidan kim o‘zgartirganini ko‘ring. Nusxa olingan bo‘lishi mumkinligini hisobga oling: kirishni yopish avval ko‘chirilgan ma’lumotni qaytarmaydi. Shuning uchun maxfiy ustunlarni boshidan alohida saqlash afzal. Voqeani yozib qo‘ying va qoidani yangilang: kim havola yubora oladi, kim yo‘q.

Huquqlar sxemasini bir varaqqa yozib qo‘ysangiz, yangi mas’ul uni tez tushunadi.

Sxemani har yangi xodim kelganda ko‘rib chiqing va yangilang.

Buyurtmalar fayli uchun tayyor ustunlar [alohida qo‘llanmada](/blog/excel-da-buyurtmalar-jadvali-yuritish/) keltirilgan.

## Savol-javob

### Muharrir himoyani olib tashlay oladimi?

Fayl egasi himoyani har doim boshqaradi; boshqa muharrirlar egasining huquqini tortib ololmaydi. Kimlarga ruxsat berilganini ro‘yxatdan tekshiring.

### Google hisobi yo‘q xodim tahrirlay oladimi?

Shaxsiy huquq hisobga beriladi. Tahrirlash uchun hisob ochgan ma’qul.

### Faqat bitta ustunni yashirib, qolganini ko‘rsatsam bo‘ladimi?

Yashirish himoya emas: muharrir ochib ko‘radi. Maxfiy ustunni alohida faylga chiqaring.

### Excel faylida himoya ishlaydimi?

Office rejimida emas. Faylni Google Sheets formatiga aylantiring.

## Xulosa

Har xodimga eng kam yetarli rol bering, formulalarni himoyalang, maxfiy ma’lumotni alohida faylda saqlang va ketgan xodim huquqini darrov oling.

## Shu mavzuda yana

- [Google Sheets’da CRM shablon: ustunlar, formulalar va tartib](/blog/google-sheetsda-crm-shablon/)
- [Excel da buyurtmalar jadvali yuritish: tayyor ustunlar](/blog/excel-da-buyurtmalar-jadvali-yuritish/)
- [Excel yoki Google Sheets farqi: biznesga qaysi biri](/blog/excel-yoki-google-sheets-farqi/)
