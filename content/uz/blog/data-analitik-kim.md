---
title: Data analitik kim: vazifalari, SQL misoli va o‘rganish
description: Data analitik kim va nima ish qiladi: ma’lumot tozalash, jadval va SQL misoli, data scientistdan farqi, hisobot shabloni, ko‘nikmalar va o‘rganish rejasi.
date: 2026-12-25
slug: data-analitik-kim
type: article
tags: data analitik, SQL, ma’lumotlar tahlili, kasblar
key: data-analitik-kim
rubric: biznes
cohort: biz
---

Data analitik — bu ma’lumotlarni yig‘ib, tozalab va tahlil qilib, biznes savollariga javob beradigan mutaxassis. U «nega savdo kamaydi», «qaysi mahsulot foydaliroq», «qaysi filial orqada» kabi savollarni raqam bilan tekshiradi va natijani jadval, grafik hamda qisqa xulosa ko‘rinishida beradi. Uning vazifasi ma’lumotni qarorga aylantirish.

## Data analitik nima ish qiladi

Analitik ko‘p vaqtini ma’lumotni tayyorlashga sarflaydi. Asosiy ishlar:

- savolni aniqlashtirish va ko‘rsatkich ta’rifini kelishish;
- ombor, savdo, ilova yoki CRM’dan ma’lumot olish;
- takror, bo‘sh va noto‘g‘ri qiymatlarni tozalash;
- guruhlash, solishtirish va grafik tuzish;
- xulosa va tavsiya yozish;
- takrorlanadigan hisobotlarni avtomatlashtirish.

## Data analitik, data scientist va marketing analitigi

| Mutaxassis | Asosiy savol | Asosiy vosita |
|---|---|---|
| Data analitik | nima bo‘ldi va nega | jadval, SQL, BI |
| Data scientist | nima bo‘lishi mumkin | statistika, model |
| Marketing analitigi | marketing puli qaytyaptimi | reklama va CRM |
| Dasturchi | tizim qanday ishlaydi | kod |

Rollar kompaniyadan kompaniyaga farq qiladi, shuning uchun vakansiyadagi vazifalarni o‘qing.

## SQL bilan sodda misol

SQL — ma’lumotlar bazasidan savol so‘rash tili. Quyidagi shartli so‘rov har filialning savdosini hisoblaydi:

`SELECT filial, SUM(summa) AS savdo FROM buyurtmalar WHERE holat = 'tolangan' GROUP BY filial ORDER BY savdo DESC;`

Natija namunasi:

| Filial | Savdo, so‘m |
|---|---|
| Chilonzor | 48 000 000 |
| Yunusobod | 35 000 000 |
| Sergeli | 12 000 000 |

Grafikdan keyin savol boshlanadi: Sergelida kam mahsulot qolganmi, mijoz kammi yoki chek kichikmi? Analitik javobni alohida kesimlar bilan izlaydi. Jadval bilan ishlash uchun [AI bilan Excel jadvallar](/blog/ai-bilan-excel-jadvallar/) maqolasi yordam beradi.

## Analitikning bir kuni: shartli misol

Ertalab egasi yozadi: «O‘tgan hafta savdo tushib ketdi». Analitik avval ta’rifni aniqlaydi: savdo deganda to‘langan buyurtmami yoki yaratilganmi? Keyin ma’lumotni yuklab, takrorlangan qatorlarni olib tashlaydi. So‘ng kunlar, filiallar va mahsulotlar bo‘yicha kesim qiladi.

| Tekshiruv | Natija (shartli) | Xulosa |
|---|---|---|
| Buyurtmalar soni | 320 dan 250 ga | xaridor kam kelgan |
| O‘rtacha chek | o‘zgarmagan | narx sabab emas |
| Filiallar | faqat bittasida tushish | mahalliy muammo |
| Ombor | mashhur mahsulot tugagan | sabab topildi |

Javob egasiga bitta gap bilan beriladi: tushish bir filialda, eng ko‘p sotiladigan mahsulot yo‘qligi sababli. Keyin taklif: zaxira chegarasini belgilash va haftalik ogohlantirish.

## Level Marketing tajribasi: arizadan mijozgacha raqamlarni solishtirish
Level Marketing Toshkentda 3 yildan beri ishlayotgan marketing agentligi; jamoada 25 dan ortiq mutaxassis bor, bizning Meta kabinetlarida 600 000 dollardan ortiq byudjet o‘tgan. Data analitikka amaliy maslahatimiz: o‘rtacha raqamni bo‘lib ko‘ring, chunki u ko‘p narsani yashiradi. O‘z kabinetlarimizda asbob do‘konida Toshkent auditoriyasi uchun lid 0,68 dollar, butun mamlakat bo‘yicha 0,45 dollar chiqqan, ta’limda esa Toshkent 1,27 dollar, viloyatlar 2,13 dollar; ya’ni hudud ta’siri sohaga qarab teskari bo‘lishi mumkin. Bu lid narxi, sotuv emas. Sizning ma’lumotingizda ham hudud, mahsulot va manba kesimlarini tekshiring. Marketing raqamlaringizni birga tahlil qilish uchun [bepul auditga yoziling](/ariza/).

Qo‘shimcha qoida: har bir xulosaga qaysi manbadan va qaysi davr uchun olinganini yozib qo‘ying, shunda bir xil savolga ikki xil javob chiqmaydi.

## Kerakli ko‘nikmalar va o‘rganish rejasi

| Davr | Nimani o‘rganish | Amaliy ish |
|---|---|---|
| 1-oy | jadval: filtr, pivot, formula | o‘z xarajatingiz tahlili |
| 2-oy | SQL asoslari | ochiq ma’lumot bilan 20 so‘rov |
| 3-oy | BI yoki grafik vositasi | bitta dashbord |
| 4-oy | statistika asoslari, taqdimot | keys yozish |

Muddat shartli: sur’at tayyorgarlik va haftalik vaqtga bog‘liq. Eng muhim ko‘nikma — savolni to‘g‘ri qo‘yish va natijani odam tilida aytish.

## Hisobot shabloni

Har xulosani to‘rt qatorda yozing: **Savol** — nimani tekshirdik. **Javob** — bitta gap. **Dalil** — raqam va davr. **Cheklov** — ma’lumotda nima yetishmaydi. Bu shablon egani grafiklarga ko‘mib yubormaydi va ishonchni oshiradi.

## Ish qidirish va daromad

Portfolioda uchta loyiha: bitta tozalash, bitta tahlil va bitta dashbord. Har birida savol, usul va xulosa bo‘lsin. Ma’lumot maxfiy bo‘lsa, shartli yoki ochiq ma’lumotdan foydalaning. Daromad tajriba, texnik daraja, soha va shaharga bog‘liq; joriy vakansiyalar bo‘yicha bir xil talablarni solishtiring.

## Biznesga analitik qachon kerak

Savol ko‘payib, javob uchun har safar qo‘lda jadval yig‘ilsa, hisobotlar bir-biriga mos kelmasa yoki qaror taxmin bilan qabul qilinsa, analitikni o‘ylash vaqti. Kichik biznes uchun esa avval bitta to‘g‘ri yuritiladigan jadval va haftalik ko‘rib chiqish yetarli bo‘lishi mumkin. Ma’lumot yig‘ilmasa, mutaxassis ham mo‘jiza qilmaydi: avval buyurtma, to‘lov va manba bir joyga yozilishini yo‘lga qo‘ying. Shaxsiy ma’lumotlarga kirishni cheklang va kerakli miqdorni bering.

## Vakansiyada nimaga qarash kerak

Ish beruvchi sifatida vazifalarni aniq yozing. Namuna: «Haftalik savdo hisobotini tayyorlash; CRM va ombor ma’lumotini birlashtirish; dashbord yuritish; savollarga 2 ish kunida javob berish. Talab: jadval, SQL asoslari, natijani sodda tilda tushuntirish». Suhbatda nomzodga kichik jadval bering va undan xato qiymatlarni topib, bitta xulosa aytishini so‘rang. Bu mashq diplomdan ko‘ra ko‘proq narsani ko‘rsatadi.

Nomzod sifatida esa suhbatda kompaniyadan ma’lumot qayerda saqlanishini, kim kiritishini va qaror kim tomonidan qabul qilinishini so‘rang. Javob noaniq bo‘lsa, ishning katta qismi tartib o‘rnatishga ketishini bilib oling.

## Savol-javob

### Data analitik bo‘lish uchun matematika kerakmi?

Asosiy statistika va mantiq yetarli boshlanish. Chuqur matematika data science yo‘nalishida ko‘proq kerak.

### Dasturlashni bilish shartmi?

SQL juda foydali, Python esa keyin qo‘shiladi.

### Sun’iy intellekt analitikni almashtiradimi?

Vositalar hisob va so‘rov yozishni tezlashtiradi, lekin savolni qo‘yish va natijani tekshirish odamda qoladi.

## Xulosa

Data analitik ma’lumotni javobga aylantiradi. Boshlashni kichik savoldan qiling: qaysi mahsulot eng ko‘p foyda beradi? Marketing ma’lumotingizni [bepul auditda](/ariza/) ko‘rib chiqamiz.

## Shu mavzuda yana

- [Marketing analitigi kim: vazifalari, hisobot va formulalar](/blog/marketing-analitigi-kim/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [KPI nima: KPI tizimi, turlari, formulasi va tayyor jadval](/blog/kpi-nima/)
