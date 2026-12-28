---
title: AI bilan ma’lumotlar jadvalini tozalash: usul va promptlar
description: AI bilan ma’lumotlar jadvalini tozalash: takrorlar, bo‘sh kataklar va telefon formatlari, tayyor promptlar, formulalar va natijani tekshirish.
date: 2026-12-26
slug: ai-bilan-malumotlar-jadvalini-tozalash
type: article
tags: AI, ma’lumot tozalash, Excel, Google Sheets, mijozlar bazasi
key: ai-bilan-malumotlar-jadvalini-tozalash
rubric: biznes
cohort: biz2
---

AI bilan ma’lumotlar jadvalini tozalash — takroriy qatorlar, ortiqcha bo‘shliqlar, turlicha yozilgan telefon va sanalarni tartibga keltirish uchun sun’iy intellektdan formula, qoida yoki kod olish. Eng xavfsiz yo‘l: asl jadvaldan nusxa oling, AI’ga namunaviy (anonim) qatorlarni bering va har bir o‘zgarishni tekshiring.

## Jadvalda qaysi xatolar ko‘p uchraydi

Eng ko‘p uchraydiganlari — bir odam ikki marta yozilgani, turlicha telefon formati va matn ko‘rinishidagi raqamlar.

| Muammo | Misol | Yechim |
|---|---|---|
| Ortiqcha bo‘shliq | «Aziz  Karimov » | TRIM funksiyasi |
| Turli registr | «TOSHKENT», «toshkent» | PROPER yoki yagona ro‘yxat |
| Telefon formati | 90 123-45-67, +998901234567 | Bitta shablonga keltirish |
| Sana matn ko‘rinishida | «5 sent», «05.09.26» | Yagona sana formati |
| Takroriy qator | Bir xil mijoz ikki marta | Kalit ustun bo‘yicha topish |
| Aralash valyuta | «150 000», «$12» | Alohida valyuta ustuni |

## Tozalash tartibi: 6 qadam

Tartib muhim: avval format, keyin takror qidiruv. Aks holda bir xil yozuvlar har xil ko‘rinib, topilmay qoladi.

1. Asl faylning nusxasini oling va unga sana qo‘ying.
2. Bo‘shliq va registrni tekislang.
3. Telefon va sanalarni bitta shaklga keltiring.
4. Takrorlarni kalit (masalan, telefon) bo‘yicha belgilang, o‘chirishdan oldin ko‘ring.
5. Bo‘sh va shubhali kataklarni alohida rang bilan ajrating.
6. Necha qator o‘zgarganini sanab, tasodifiy 20 tasini qo‘lda tekshiring.

## AI uchun tayyor promptlar

AI’ga ustun nomlari, 5–10 ta anonim namuna va istalgan natijani yozing.

```
Google Sheets’da A ustunda telefon raqamlari turlicha yozilgan (namunalar: 90 123-45-67, 998901234567, +998 (90) 1234567). Hammasini +998XXXXXXXXX shakliga keltiruvchi formula yoz va mos kelmaydiganlarini «tekshir» deb belgila.
```

```
B ustunda ismlar ortiqcha bo‘shliq va turli registrda. Ularni tartibga keltiradigan formula va uni qo‘llash tartibini yoz.
```

```
Jadvalda bir mijoz telefoni bir necha qatorda. O‘chirmasdan, takrorlarni belgilaydigan formula ber.
```

```
Quyidagi qatorlarni tozalash qoidalarini ro‘yxat qil. Aniq bo‘lmagan joyda o‘zingdan to‘ldirma, savol ber.
```

Oxirgi qoida eng muhimi: AI bo‘sh katakni «mantiqan» to‘ldirishga urinadi. Telefon, summa yoki manzilni taxmin qilishiga yo‘l qo‘ymang.

## Misol: tozalashdan oldin va keyin

Quyidagi qatorlar shartli misol.

| Oldin | Keyin |
|---|---|
| «  nodira  usmonova » / 90-111-22-33 | Nodira Usmonova / +998901112233 |
| «NODIRA USMONOVA» / +998901112233 | Takror deb belgilangan |
| «Sardor» / 9 0 222 33 44 | Sardor / +998902223344 |
| «Kamola» / (bo‘sh) | «tekshir» belgisi |

Ikkinchi qatorni darhol o‘chirmang. Avval unda birinchisida yo‘q izoh yoki to‘lov bor-yo‘qligini ko‘ring.

## Google Sheets va Excel’dagi tayyor imkoniyatlar

Ba’zi ishlar uchun AI shart emas. Google Sheets’da «Data → Data cleanup» menyusida takrorlarni olib tashlash va bo‘shliqlarni kesish bor ([rasmiy yo‘riqnoma](https://support.google.com/docs/answer/6325535?hl=en), 2026-yil dekabr holatiga). Excel’da ham shunga o‘xshash buyruqlar va TRIM, PROPER funksiyalari mavjud. AI esa murakkab qoidalarda, masalan bir necha formatni bitta formulaga jamlashda foydali. Formula yozishni [jadvallarda AI](/blog/ai-bilan-excel-jadvallar/) maqolasi chuqurroq ko‘rsatadi.

## Level Marketing tajribasi: toza baza lidni saqlaydi

Biz — Toshkentdagi marketing agentlikmiz, jamoamizda 25 dan ortiq mutaxassis (target, SMM, video, analitika) bor va 200 dan ortiq loyiha qilganmiz. O‘z CRM’imizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Bunday eslatma ishlashi uchun baza tartibli bo‘lishi kerak: bitta odam ikki xil telefon bilan yozilsa, uning tarixi ikkiga bo‘linadi.

Maslahatimiz: telefon ustuni uchun yagona shaklni jamoaga yozma qoida qiling, lid kirishi bilan tekshiring. Reklama formasidan kelgan raqamlarni ham shu shaklga o‘tkazing, shunda hisobotdagi lid soni ikki marta sanalmaydi.

Hisobot uchun ham bu muhim: reklama kabineti bergan lid soni bilan CRM’dagi yozuvlar soni mos kelmasa, avval takrorlar va noto‘g‘ri raqamlarni tekshiring, keyin reklama haqida xulosa chiqaring.

Lidlar yo‘qolayotganini sezsangiz, [bepul auditga ariza qoldiring](/ariza/).

## Maxfiylik va xavfsizlik

Mijozlar bazasini ommaviy chatga to‘liq yuklamang. Namuna uchun ism va raqamlarni o‘ylab topilganiga almashtiring, AI bergan formulani esa o‘z faylingizda qo‘llang. Shu tarzda shaxsiy ma’lumot tashqariga chiqmaydi. Pullik biznes rejalarida ma’lumotdan foydalanish shartlari boshqacha bo‘lishi mumkin, ularni xizmat shartlaridan o‘qing.

## Natijani qanday tekshirish kerak

Har bir bosqichdan oldin va keyin qator sonini hamda summa yig‘indisini solishtiring. Summa o‘zgarsa, sababini toping. Takrorlarni o‘chirishdan oldin ro‘yxatini alohida varaqqa ko‘chiring — xato bo‘lsa qaytarish oson.

## Mijozlar bazasi uchun qoidalar varag‘i

Tozalash bir martalik ish bo‘lib qolmasligi uchun jamoaga qisqa qoidalar varag‘ini bering. Uni AI yordamida yozib, o‘zingiz tasdiqlang.

| Maydon | Qoida | Misol |
|---|---|---|
| Ism | Bosh harf, familiya keyin | Nodira Usmonova |
| Telefon | +998 va 9 raqam, bo‘shliqsiz | +998901112233 |
| Sana | kun.oy.yil | 07.09.2026 |
| Summa | faqat raqam, so‘mda | 1500000 |
| Manba | ro‘yxatdan tanlanadi | Instagram, Telegram, tavsiya |

Google Sheets’da manba ustuniga ochiladigan ro‘yxat (data validation) qo‘yilsa, «insta», «INSTA», «Instagram» kabi uch xil yozuv paydo bo‘lmaydi. Eski qatorlarni esa AI’dan olingan moslik jadvali orqali bir nomga o‘tkazing: chapda eski yozuv, o‘ngda to‘g‘risi. Jadvalni avval o‘zingiz ko‘rib chiqing.

## Qaysi holatda AI’ga ishonmaslik kerak

Ikki xil telefonli, lekin bir xil ismli ikki qator bitta odam ekanini AI bilolmaydi. Manzil yoki tug‘ilgan sana mos kelsa ham, birlashtirishni odam tasdiqlasin. Xuddi shunday, pul summalarini «taxminiy» tuzatish mumkin emas: farqni to‘lov hujjati bilan aniqlang. AI’dan «shubhali juftliklar ro‘yxati» so‘rang va qarorni o‘zingiz qabul qiling. Bu ro‘yxatni alohida varaqda saqlash ham foydali: keyin kim nimani birlashtirganini ko‘rasiz.

## Savol-javob

### AI jadvalni o‘zi tozalab bera oladimi?

Ba’zi yordamchilar faylni qabul qilib, o‘zgartirilgan variant qaytaradi. Lekin natijani baribir tekshirish kerak, chunki model kataklarni noto‘g‘ri birlashtirishi mumkin.

### Kod yozishni bilmasam-chi?

Formula yetarli. AI’dan «har bir qadamni menyu nomlari bilan tushuntir» deb so‘rang va kichik nusxada sinab ko‘ring.

### Takrorlarni qaysi ustun bo‘yicha aniqlash kerak?

Telefon yoki buyurtma raqami ismga qaraganda ishonchli. Ismlar o‘xshash bo‘lishi mumkin.

### Qanchalik tez-tez tozalash kerak?

Eng yaxshisi ma’lumot kirishida tekshiruv qo‘yish va oyiga bir marta umumiy nazorat.

## Xulosa

Tozalash formatdan boshlanadi, takror qidirish bilan davom etadi va tekshiruv bilan tugaydi. Nusxada ishlang, AI taxmin qilgan qiymatlarni qabul qilmang. Baza va lidlar oqimini tartibga solishda yordam kerak bo‘lsa, bepul auditda jarayonni ko‘rib chiqamiz.

## Shu mavzuda yana

- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Ma’lumotlar tahlili uchun sun’iy intellekt: jadval va tekshiruv](/blog/analitik-uchun-suniy-intellekt/)
- [AI bilan dashboard yaratish: jadvaldan tayyor panelgacha](/blog/ai-bilan-dashboard-yaratish/)
