---
title: Hujjatni AI ga yuklashdan oldin ma’lumotlarni yashirish
description: Hujjatni AI ga yuklashdan oldin ma’lumotlarni yashirish tartibi: nimani almashtirish, kodlar jadvali, fayldagi yashirin qatlamlar va yuklashdan oldingi tekshiruv.
date: 2026-12-27
slug: hujjatni-ai-ga-yuklashdan-oldin-malumotlarni-yashirish
type: article
tags: sun’iy intellekt, maxfiylik, shaxsga doir ma’lumotlar, xavfsizlik
key: hujjatni-ai-ga-yuklashdan-oldin-malumotlarni-yashirish
rubric: biznes
cohort: biz3
---

Hujjatni AI ga yuklashdan oldin ma’lumotlarni yashirish uchun nusxa oching, shaxsni aniqlaydigan har bir narsani kodga almashtiring (ism → MIJOZ-01), keraksiz ustunlarni butunlay o‘chiring, fayldagi izoh va yashirin varaqlarni tozalang, kodlar kalitini alohida saqlang. So‘ng faylni begona ko‘zi bilan o‘qing: kimligini taxmin qilish mumkin bo‘lsa, ish tugamagan.

## Qonun nima deydi

«Shaxsga doir ma’lumotlar to‘g‘risida»gi Qonunning 16-moddasi shaxssizlantirish (egasizlantirish)ni ma’lumot muayyan shaxsga tegishliligini aniqlab bo‘lmaydigan qiladigan harakatlar deb ta’riflaydi ([lex.uz](https://lex.uz/docs/4396419)). Demak, ismni o‘chirishning o‘zi yetmasligi mumkin: telefon, manzil, ish joyi yoki noyob tafsilot ham odamni ko‘rsatib qo‘yadi. AI yordamida shaxsga doir ma’lumotlarni qonunga xilof qayta ishlash uchun ma’muriy javobgarlik ham bor ([O‘RQ-1115](https://lex.uz/uz/docs/-8008401)). Aniq holatingiz bo‘yicha huquqshunos bilan maslahatlashing; umumiy rasm [AI va qonun](/blog/ai-va-qonun/) maqolasida.

## Nimani qanday almashtirish kerak

| Ma’lumot turi | Nima qilinadi | Misol |
|---|---|---|
| Ism, familiya | kodga almashtirish | MIJOZ-01, XODIM-03 |
| Telefon, email, Telegram | o‘chirish | ustun olib tashlanadi |
| Pasport, JSHSHIR, karta | o‘chirish, hech qachon yuklamaslik | — |
| Manzil | umumlashtirish | «Yunusobod tumani» |
| Tug‘ilgan sana | oraliqqa aylantirish | 25–34 yosh |
| Aniq summa | zarur bo‘lmasa oraliq | 5–10 mln so‘m |
| Kompaniya nomi | kodga almashtirish | HAMKOR-A |
| Noyob tafsilot | qayta yozish | «yagona dorixona egasi» → «tadbirkor» |

Bir xil odamga hujjatning hamma joyida bir xil kod bering, aks holda AI bog‘liqlikni yo‘qotadi.

## To‘rt qadamli tartib

1. **Nusxa oling.** Asl faylga tegmang.
2. **Keragini belgilang.** Vazifa sotuv bosqichlarini tahlil qilish bo‘lsa, ism ham, telefon ham kerak emas.
3. **Almashtiring.** Jadvalda «topib almashtirish» yordam beradi; kalit jadvalini («MIJOZ-01 = kim») faqat o‘z kompyuteringizda, alohida faylda saqlang va yuklamang.
4. **Qayta o‘qing.** Ism qisqartmalari, imzo, kolontitul va fayl nomini ko‘zdan kechiring.

## Fayl ichidagi yashirin joylar

Ko‘rinib turgan matn — hammasi emas. Yashirin varaqlar va ustunlar, izohlar, tahrir tarixi, muallif nomi, skrinshot burchagidagi bildirishnoma va fayl nomining o‘zi ham ma’lumot beradi. Matn ustiga qora to‘rtburchak qo‘yish ko‘p hollarda matnni o‘chirmaydi: ostidan nusxalab olish mumkin. Eng ishonchli yo‘l — kerakli qismni yangi toza faylga ko‘chirib, faqat shuni yuklash.

## Shartli misol: shikoyatlar tahlili

Asl qator: «Aliyeva N., +998 90 000 00 00, Chilonzor 12-mavze, 3-mart kuni kurs to‘lovini qaytarishni so‘radi, sababi — kechki guruh yopilgan».

Yashirilgan qator: «MIJOZ-07, Toshkent, mart oyida to‘lovni qaytarishni so‘radi, sababi — kechki guruh yopilgan».

Tahlil uchun kerak bo‘lgan narsa — sabab va vaqt — saqlandi, shaxsni ko‘rsatadigan qismlar ketdi. Ism va raqam ham o‘ylab topilgan.

## Level Marketing tajribasi: tahlilga agregat yetadi

Level Marketing Toshkentdagi marketing agentligi; 3 yilda 200 dan ortiq loyiha qildik va Meta reklama kabinetlari orqali 700 000 dollardan ortiq byudjet boshqardik. Reklama tahlilida shaxsiy ma’lumot deyarli kerak bo‘lmaydi: savolga javob beradigan narsa — sarf, lidlar soni, lid narxi va bosqichlar.

Masalan, kabinetlarimiz bo‘yicha B2B va ishlab chiqarishda forma lidining o‘rtacha narxi $1,89, viloyatlarda $1,33, Toshkentda $2,18. Bunday xulosa uchun bitta ham ism yoki telefon kerak emas. Maslahatimiz: AI’ga CRM eksportini emas, hudud va manba bo‘yicha yig‘ilgan jadvalni bering. Lidlar hisobotini qanday tuzishni ko‘rib chiqmoqchi bo‘lsangiz, [bepul audit so‘rang](/ariza/).

Bunday jadvalni bir marta to‘g‘ri tuzib olsangiz, keyingi oylarda faqat raqamlar yangilanadi va shaxsiy ma’lumot chatga umuman yaqinlashmaydi. Jadval ustunlari: davr, hudud, manba, sarf, lid soni, lid narxi.

## AI yordamida yashirish mumkinmi

Aylanma mantiqqa e’tibor bering: faylni «yashirib ber» deb tashqi chatga yuklasangiz, ma’lumot allaqachon yuborilgan bo‘ladi. Almashtirishni o‘z kompyuteringizdagi jadval yoki matn muharririda bajaring. Kompaniya tasdiqlagan va shartnomada ma’lumotni qayta ishlash tartibi yozilgan vosita bo‘lsa, bu boshqa holat — ichki qoidaga qarang. O‘qitish sozlamasini o‘chirish anonimlashtirish o‘rnini bosmaydi: ChatGPT suhbatlari qanday saqlanishi [alohida maqolada](/blog/chatgpt-suhbatlarni-saqlaydimi-va-kim-koradi/).

## Yuklashdan oldingi chek-list

- Fayl nusxami va faqat kerakli ustunlar qoldimi?
- Telefon, karta, pasport raqami qidiruvda topilmayaptimi (masalan, «998»)?
- Izoh, yashirin varaq va kolontitul tozalanganmi?
- Fayl nomida mijoz ismi yo‘qmi?
- Kalit fayli yuklanmayotganiga ishonchingiz komilmi?
- Noyob tafsilotdan odamni tanib bo‘lmaydimi?

## Vazifaga qarab qancha ma’lumot kerak

Yashirish darajasi vazifadan kelib chiqadi. Avval AI’dan nima kutayotganingizni yozing, keyin shunga kerakli ustunlarni qoldiring.

| Vazifa | Qoldiriladi | Olib tashlanadi |
|---|---|---|
| Shikoyat sabablarini guruhlash | sana, mavzu, matn | ism, telefon, manzil |
| Sotuv bosqichlarini tahlil qilish | bosqich, manba, sana | mijozning barcha ma’lumoti |
| Xodimlar jadvalini tuzish | lavozim, smena | familiya, pasport, ish haqi |
| Xat matnini tahrirlash | matn mazmuni | qabul qiluvchi nomi va rekvizit |

## Matn ichidagi erkin izohlar

Eng xavfli joy — «izoh» ustuni. Menejerlar u yerga telefon, qarindosh ismi yoki sog‘liq haqida yozib qo‘yishi mumkin. Bu ustunni yo butunlay olib tashlang, yo qatorma-qator o‘qib chiqing. Yuzlab qator bo‘lsa, avval raqamlar ketma-ketligini va «@» belgisini qidiring: telefon va email shu yo‘l bilan tez topiladi.

Ovozli xabar va qo‘ng‘iroq yozuvlarining matni ham shu toifaga kiradi: unda ism, manzil va karta raqami aytilgan bo‘lishi mumkin. Natijani olgandan keyin kodlarni asl ismlarga qaytarish zarur bo‘lsa, buni kalit fayli orqali o‘z kompyuteringizda bajaring va javobni mijozga yuborishdan oldin kod qolib ketmaganini tekshiring.

## Ortiqcha narsa yuklab qo‘ygan bo‘lsangiz

Suhbat va faylni o‘chiring, kutubxonada nusxa qolmaganini tekshiring va kompaniyadagi mas’ulga xabar bering. Voqeani yashirmang: qancha erta bilinsa, keyingi qadamni belgilash shuncha oson.

Qator odamni tanitib qo‘yishidan shubhalansangiz, uni olib tashlang yoki boshqalari bilan umumiy songa qo‘shing.

## Savol-javob

### Familiyani bosh harfga qisqartirish yetadimi?

Ko‘pincha yo‘q. Bosh harflar boshqa tafsilotlar bilan birga odamni aniq ko‘rsatishi mumkin; kod ishlating.

### Shartnomani qanday yuklayman?

Tomonlar nomi, rekvizit, imzo va summalarni belgiga almashtiring, faqat tekshirilishi kerak bo‘lgan bandlarni ko‘chiring. Maxfiylik majburiyati bo‘lsa, avval [NDA shartlarini](/blog/nda-maxfiylik-shartnomasi-nima/) o‘qing.

### Rasm va skanlarda nima qilaman?

Kerakmas qismini kesib tashlang va natijani kattalashtirib ko‘ring. Matn yetarli bo‘lsa, rasm o‘rniga tozalangan matnni yuboring.

## Xulosa

Eng yaxshi himoya — keraksiz ma’lumotni umuman yubormaslik. Kod, umumlashtirish va oxirgi tekshiruv bir necha daqiqa oladi, xato esa qaytarilmaydi.

## Shu mavzuda yana

- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
- [AI va qonun: O‘zbekistonda tadbirkor uchun qoida va jarimalar](/blog/ai-va-qonun/)
