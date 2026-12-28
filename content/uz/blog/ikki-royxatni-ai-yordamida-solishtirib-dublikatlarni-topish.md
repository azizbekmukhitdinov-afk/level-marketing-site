---
title: Ikki ro‘yxatni AI yordamida solishtirib dublikatlarni topish
description: Ikki ro‘yxatni AI yordamida solishtirib dublikatlarni topish: telefonni bir formatga keltirish, Excel formulalari, promptlar va birlashtirish qoidalari.
date: 2026-12-27
slug: ikki-royxatni-ai-yordamida-solishtirib-dublikatlarni-topish
type: article
tags: dublikatlar, Excel, mijozlar bazasi, sun’iy intellekt
key: ikki-royxatni-ai-yordamida-solishtirib-dublikatlarni-topish
rubric: biznes
cohort: biz3
---

Ikki ro‘yxatni AI yordamida solishtirib dublikatlarni topish uchun avval telefon va ismlarni bir xil formatga keltiring, so‘ng aniq mos yozuvlarni Excel formulasi bilan, o‘xshash, lekin har xil yozilganlarini AI yordamida ajrating. O‘chirishdan oldin har juftlikni ko‘rib chiqing va asl ro‘yxat nusxasini saqlang.

## Dublikat nima uchun paydo bo‘ladi

Bitta mijoz bazaga bir necha yo‘l bilan tushadi: reklama arizasi, qo‘ng‘iroq, do‘kondagi yozuv, menejerning shaxsiy jadvali. Ism goh kirill, goh lotin yozuvida, telefon goh +998 bilan, goh busiz yoziladi. Natijada bir odamga ikki marta qo‘ng‘iroq qilinadi, hisobotda mijozlar soni shishadi.

## Avval formatni tenglashtiring

Solishtirishdan oldin tayyorgarlik eng ko‘p natija beradi.

- Telefondan bo‘shliq, qavs va chiziqchalarni olib tashlang.
- Barcha raqamlarni bir xil ko‘rinishga keltiring, masalan 998 bilan boshlanadigan 12 xona.
- Ismlardagi ortiqcha bo‘shliqni `=TRIM()` bilan tozalang.
- Har ro‘yxatga “manba” ustunini qo‘shing.

Telefon uchun formula (raqam A2 da): `=RIGHT(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(A2;" ";"");"-";"");"(";"");")";"");"+";"");9)`. U oxirgi 9 ta raqamni oladi. Kompyuteringiz sozlamasiga qarab ajratuvchi nuqtali vergul yoki vergul bo‘ladi.

## Aniq moslikni formula bilan topish

To‘liq bir xil kalit bo‘lsa, AI shart emas. Ikkinchi ro‘yxat kalitlari “Lidlar” varag‘ining C ustunida bo‘lsa: `=IF(COUNTIF(Lidlar!C:C;C2)>0;"bor";"yangi")`. Formula aniq ishlaydi va ma’lumot kompyuteringizdan chiqmaydi.

| Holat | Vosita | Ishonchlilik |
|---|---|---|
| Telefon bir xil | COUNTIF yoki XLOOKUP | Yuqori |
| Ism bir xil, telefon yo‘q | Filtr va qo‘lda ko‘rish | O‘rtacha |
| Ism har xil yozilgan | AI taklifi | Tekshirish shart |
| Kompaniya nomlari turlicha | AI va STIR ustuni | STIR bo‘lsa yuqori |

## AI uchun promptlar

1. `Quyida ikki ro‘yxat: ID, ism, shahar. Telefon berilmagan. Bir odam bo‘lishi mumkin bo‘lgan juftliklarni ayt, har biriga sabab va ishonch darajasi (yuqori, o‘rta, past) yoz. Hech narsani o‘chirma.`
2. `Bir ismning kirill va lotin yozuvidagi hamda “Dilshod / Dilshodbek” kabi variantlarini bitta guruhga jamlash qoidalarini taklif qil.`
3. `Excel Power Query da ikki jadvalni telefon bo‘yicha birlashtirib, faqat ikkinchisida bor yozuvlarni chiqarish qadamlarini yoz.`
4. `Har bir juftlik uchun qaysi yozuvni asosiy qoldirishni taklif qil: eng to‘liq va eng yangi ma’lumot ustun.`

Modelga haqiqiy telefon bermang: ID va ism yetarli. Bir familiyali ikki kishini AI adashtirishi mumkin.

## Misol: reklama lidlari va sotuv ro‘yxati (shartli misol)

| Ko‘rsatkich | Soni |
|---|---|
| Reklama arizalari | 320 |
| Menejer jadvalidagi mijozlar | 210 |
| Telefon bo‘yicha mos | 150 |
| Ism o‘xshash, qo‘lda tasdiqlangan | 12 |
| Birlashtirilgandan keyin noyob odamlar | 368 |

Hisob: 320 + 210 − 150 − 12 = 368. Shartli misolda 530 qatorli ikki ro‘yxat aslida 368 kishini anglatadi, 162 qator takror.

## Level Marketing tajribasi: takror lid ham pul

Level Marketing Toshkentda 3 yildan beri ishlaydi: 25 dan ortiq mutaxassis, Meta kabinetlarida 700 000 dollardan ortiq reklama byudjeti. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi sohaga qarab keskin farq qiladi: ta’limda 1,59 dollar, mebel va interyerda 4,39 dollar. Bu lidlar soni, noyob odamlar soni emas, shuning uchun bazada takrorni tozalamasangiz, haqiqiy xaridor narxi kutilganidan boshqacha chiqadi.

Maslahat: lid narxini hisoblashda ikki sonni yonma-yon ko‘ring — ariza soni va noyob telefon soni. Farq katta bo‘lsa, reklama auditoriyasi takrorlanayotgan yoki forma ikki marta yuborilayotgan bo‘lishi mumkin. Buni kampaniyalar kesimida ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/). Yana bir odat: yangi ariza kelganda menejer avval telefon bo‘yicha qidirib, eski yozuv bo‘lsa o‘shani davom ettirsin. Bu besh soniya ishlaydi va oy oxiridagi katta tozalashni ancha yengillashtiradi.

## Birlashtirish qoidalari

O‘chirishdan oldin kimni asosiy yozuv deb olishni yozib qo‘ying.

- Telefon bir xil bo‘lsa, eng so‘nggi aloqa sanasi bor yozuv qolsin.
- Manba va izohlar yo‘qolmasin: ularni bitta katakka qo‘shib yozing.
- Oilaviy telefon bo‘lishi mumkin: ism butunlay boshqa bo‘lsa, birlashtirmang.
- O‘chirilgan qatorlarni alohida varaqda saqlang.

Keyin yangi takrorni oldini olish uchun telefon ustunida tekshiruv qo‘ying. Baza tuzilishi [mijozlar bazasi jadvali namunasida](/blog/mijozlar-bazasi-jadvali-namuna/).

## Kompaniya mijozlarida takrorni topish

B2B bazada nomlar yanada ko‘p chalkashadi: “Nur Savdo MChJ”, “NUR SAVDO”, “Nur-savdo” bitta korxona bo‘lishi mumkin. Telefon bu yerda yomon kalit, chunki korxonada bir nechta aloqa raqami bor. Bazaga STIR ustunini qo‘shing va yozuvlarni shu ustun bo‘yicha birlashtiring, aloqa shaxslarini esa alohida qatorlarda, korxonaga bog‘lab saqlang. AI dan nomlardagi tashkiliy shaklni olib tashlab, yagona yozuvga keltirishni so‘rash mumkin, lekin natijani tekshiring: ikki boshqa korxonaning nomi bir xil bo‘lishi ham mumkin.

## Takror paydo bo‘lmasligi uchun nima qilish kerak

Tozalash bir martalik ish emas: sabab qolsa, bir oyda baza yana chalkashadi. Quyidagi to‘rt qoidani kelishib oling.

| Qoida | Kim bajaradi | Qanday nazorat qilinadi |
|---|---|---|
| Telefon bitta formatda kiritiladi | Barcha menejerlar | Ustunda ma’lumot tekshiruvi |
| Yangi yozuvdan oldin qidiriladi | Ariza qabul qilgan xodim | Haftalik tanlab ko‘rish |
| Ism-familiya bir yozuvda yuritiladi | Baza mas’uli | Oylik filtr |
| Manba ustuni bo‘sh qolmaydi | Marketing xodimi | Bo‘sh kataklar soni |

Excelda telefon ustuniga shartli formatlash qo‘yib, takror qiymatlarni rang bilan ajratsa, muammo kiritish paytidayoq ko‘rinadi. Google Sheets da ham shunday qoida tuzish mumkin. Qoidalarni bitta sahifalik yo‘riqnomaga yozing va yangi xodimga birinchi ish kunida ko‘rsating.

Birlashtirishdan keyin natijani kichik tanlovda sinang: 20 ta birlashtirilgan yozuvni olib, asl qatorlar bilan solishtiring. Bittasida ham boshqa odam qo‘shilib qolgan bo‘lsa, qoidani qattiqlashtiring va ishni asl nusxadan qayta boshlang.

## Savol-javob

### Excelning “Remove Duplicates” tugmasi yetarlimi?

Aniq bir xil qiymatlar uchun yetarli. Imlo farqi bo‘lsa, u juftlikni ko‘rmaydi.

### ChatGPT ga ikkala faylni yuklasam bo‘ladimi?

Shaxsiy ma’lumot bo‘lmagan yoki kodlangan fayllar uchun ha. Mijoz telefoni bo‘lsa, kompaniya ruxsatisiz yuklamang: [shaxsiy ma’lumotlar qoidalari](/blog/mijozlar-bazasi-shaxsiy-malumotlar/).

### Qancha vaqtda bir tekshirish kerak?

Yangi ariza oqimi tez bo‘lsa, har hafta; kichik bazada oyiga bir marta yetadi.

### AI aytgan juftlikka ishonsa bo‘ladimi?

Yo‘q, u taxmin. Yakuniy qarorni telefon yoki boshqa aniq belgi bilan tasdiqlang.

## Xulosa

Avval format, keyin formula, faqat qoldiq uchun AI — shu tartib vaqtni ham, mijoz ma’lumotini ham asraydi. Natijani birlashtirish qoidalari bilan yozib qo‘ying va keyingi oy shu qoidani qo‘llang.

## Shu mavzuda yana

- [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/)
- [AI bilan ma’lumotlar jadvalini tozalash: usul va promptlar](/blog/ai-bilan-malumotlar-jadvalini-tozalash/)
- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
