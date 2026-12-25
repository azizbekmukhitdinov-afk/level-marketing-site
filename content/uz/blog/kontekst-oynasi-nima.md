---
title: Kontekst oynasi nima: limit, token va uzun hujjat
description: Kontekst oynasi — model bir vaqtda ko‘ra oladigan matn hajmi. Nimalar kiradi, to‘lib qolsa nima bo‘ladi, hisoblash misoli va tejash usullari.
date: 2026-12-25
slug: kontekst-oynasi-nima
type: article
tags: kontekst oynasi, token, LLM, sun’iy intellekt, chatbot
key: kontekst-oynasi-nima
rubric: biznes
cohort: biz
---

Kontekst oynasi — sun’iy intellekt modeli bitta javobni tayyorlashda bir vaqtda ko‘ra oladigan matnning eng katta hajmi. U tokenlarda o‘lchanadi va ichiga ko‘rsatma, suhbat tarixi, yuklangan hujjat hamda model yozayotgan javob kiradi. Oyna to‘lsa, eski qismlar tushib qoladi yoki so‘rov rad etiladi.

## Kontekst oynasiga nima kiradi

| Qism | Misol | Hajmga ta’siri |
|---|---|---|
| Tizim ko‘rsatmasi | chatbot qoidalari | har so‘rovda takrorlanadi |
| Suhbat tarixi | oldingi savol-javoblar | suhbat uzaygan sari o‘sadi |
| Hujjat | prays, shartnoma | eng katta ulush |
| Javob | model yozadigan matn | chiqish uchun ham joy kerak |

Token bo‘yicha to‘lov qanday hisoblanishi [AI API biznes uchun](/blog/ai-api-biznes-uchun/) maqolasida, yaxshi so‘rov tuzish esa [biznes uchun promptlar](/blog/biznes-uchun-promptlar/) to‘plamida ko‘rsatilgan.

## Kontekst oynasi va xotira farqi

Kontekst — hozirgi suhbatning «ish stoli». Xotira funksiyasi esa ayrim xizmatlarda ma’lumotni suhbatlar orasida saqlaydi. Model og‘irliklariga sizning suhbatingiz yozilmaydi: yangi chat ochsangiz, oldingi kontekst yo‘q.

Turli modellarda oyna hajmi juda farqli va tez o‘zgaradi: aniq raqamni 2026-yil dekabr holatiga tanlagan xizmat hujjatidan tekshiring. Tarif ham hajmni cheklashi mumkin.

## To‘lib qolsa nima bo‘ladi

Xizmatga qarab har xil: xato xabari chiqadi, eski xabarlar qisqartiriladi yoki tizim ularning xulosasini saqlaydi. Belgisi — model boshida aytilgan shartni «unutadi», ilgari rad etgan taklifni qayta beradi. Juda uzun matnda o‘rtadagi tafsilot ham e’tibordan chetda qolishi mumkin, shuning uchun katta oyna har doim hammasi aniq o‘qiladi degani emas.

## Uzun hujjat bilan ishlash usullari

- hujjatni bo‘limlarga ajratib, alohida so‘rash;
- muhim shartlarni suhbat boshida qisqa ro‘yxat qilib berish;
- yangi mavzuda yangi chat ochish;
- oraliq xulosa olib, yangi suhbatga ko‘chirish;
- faqat kerakli parchani topadigan RAG.

## Shartli hisob: prays sig‘adimi

Faraz: do‘kon praysi 40 sahifa, har sahifada 2 500 belgi, jami 100 000 belgi. Ingliz tilidagi taxminiy qoida (1 token ≈ 4 belgi) bo‘yicha bu 25 000 token; o‘zbek matnida ko‘proq chiqishi mumkin, deylik 40 000. Ko‘rsatma 1 000, suhbat tarixi 5 000 va javob uchun 2 000 token qo‘shsak, jami taxminan 48 000 bo‘ladi. Tanlagan modelingiz oynasi bundan sezilarli katta bo‘lsa, sig‘adi; lekin har savolda shu hajmni yuborish xarajatni oshiradi.

## Kontekst oynasi nega cheklangan

Model javob tayyorlayotganda kiritilgan bo‘laklarning bir-biri bilan bog‘lanishini hisoblaydi. Matn uzaygan sari bu hisob va xotira xarajati tez o‘sadi, shuning uchun ishlab chiquvchi chegara qo‘yadi. Foydalanuvchi uchun natija uchta narsada ko‘rinadi: uzun so‘rov qimmatroq, javob sekinroq keladi va ba’zi tariflarda limit tezroq tugaydi. Shu sabab «hamma faylni tashlayman, o‘zi topadi» yondashuvi eng qulay ko‘rinsa ham, eng tejamkori emas.

## Belgilar va yechimlar

| Belgi | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Model shartni unutdi | tarix juda uzun | shartni qayta yozing yoki yangi chat |
| Fayl yuklanmayapti | hajm limiti | bo‘limlarga ajrating |
| Javob yarmida uzildi | chiqish limiti | «davom et» deng yoki qisqaroq so‘rang |
| Noto‘g‘ri bo‘limdan javob | hujjat chalkash | sarlavha va sana qo‘shing |

## Jamoa uchun qoida

Bir mavzu — bir chat. Uzun loyihada qisqa «holat varag‘i» yuriting: maqsad, qabul qilingan qarorlar, ochiq savollar. Har yangi suhbat shu varaqdan boshlansa, model ham, xodim ham nimadan davom etishni biladi. Varaqqa mijozning shaxsiy ma’lumotini yozmang.

## Level Marketing tajribasi: hammasini emas, keraklisini bering

Level Marketing Toshkentda ishlaydigan marketing agentligi, 30 dan ortiq brend bizga ishonadi. Har bir loyihani brif va boshlang‘ich nuqtadan boshlaymiz: mijoz haqida hamma hujjatni emas, aynan shu vazifaga kerakli ma’lumotni ajratamiz. AI bilan ham shunday tavsiya qilamiz — qisqa, yangi va tekshirilgan brif uzun arxivdan foydaliroq.

Amaliy tomoni: kabinetlarimiz bo‘yicha o‘rtacha lid klinikalarda $0,49, B2B da $1,89. Chatbot eski praysni uzun kontekstdan olib, yanglish narx aytsa, shu lid bekorga ketadi. Shuning uchun amaldagi narx bitta joyda tursin va hujjatda sana bo‘lsin.

Kichik tavsiya: chatbotga ulanadigan har bir hujjatning boshiga amal qilish sanasini yozing va eskirgan nusxani arxivga ko‘chiring. Oyiga bir marta o‘nta tasodifiy suhbatni o‘qib, narx va shartlar to‘g‘ri aytilganini tekshiring.

Ma’lumot oqimingizni [bepul auditda](/ariza/) tartiblashga yordam beramiz. Boshlashdan oldin kutilgan natijani bir gap bilan yozib qo‘yish ham foydali.

## Kontekstni tejaydigan shablon

> Vazifa: … Muhim shartlar (5 tagacha): … Kerakli parcha: … Javob uzunligi: … Oldingi qarorlar: …

Uzun suhbat oxirida modeldan «qabul qilingan qarorlar va ochiq savollarni 10 qatorda yoz» deb so‘rang va shu matnni yangi chatga qo‘ying. Bu usul keraksiz tarixni tashlab, muhimini saqlaydi.

## Kirish limiti va chiqish limiti

Ko‘p xizmatlarda ikkita alohida chegara bor: umumiy kontekst oynasi va bitta javobning eng katta uzunligi. Ikkinchisi odatda ancha kichik. Shuning uchun 100 sahifalik hujjatni yuklash mumkin bo‘lsa ham, uni to‘liq tarjima qilib bitta javobda olish imkonsiz bo‘lishi mumkin. Bunday ishda topshiriqni bo‘limlarga bo‘ling va har bo‘limni alohida so‘rang. Oxirida atamalar bir xil ishlatilganini tekshiring: birinchi bo‘limda «lid», uchinchisida «murojaat» bo‘lib qolmasin. Buning uchun qisqa atamalar ro‘yxatini har so‘rovga qo‘shib yuborish kifoya.

## Vosita tanlashda nimaga qarash

Reklamadagi eng katta raqamga ishonib qolmang. O‘zingizning eng uzun hujjatingizni yuklab, boshidagi, o‘rtasidagi va oxiridagi uchta aniq faktni so‘rang. Uchovi ham to‘g‘ri chiqsa, hajm sizga yetadi. Keyin tarifdagi fayl va xabar limitini ham o‘qing: ilovadagi chegara API’dagidan farq qilishi mumkin.

## Savol-javob

### Katta kontekst oynasi yaxshiroqmi?

Uzun hujjat uchun qulay, lekin qimmatroq va sekinroq bo‘lishi mumkin. Vazifaga qarab tanlang.

### Model suhbatimni eslab qoladimi?

Bitta chat ichida oyna sig‘guncha. Chatlar orasida — xizmat xotirasi yoqilgan bo‘lsa.

### Rasm ham joy egallaydimi?

Ko‘p modellarda ha, rasm ham tokenga aylanadi.

### O‘zbek matni ko‘p joy oladimi?

Ko‘pincha inglizchadan ko‘proq. Aniq sonni tokenizatorda sanang.

## Xulosa

Kontekst oynasi — modelning bir vaqtdagi ko‘rish chegarasi. Keraksiz matnni yubormang, muhim shartlarni takrorlang va katta hujjat uchun qidiruv usulidan foydalaning. AI’ni sotuvga ulashdan oldin [bepul auditda](/ariza/) maslahatlashamiz.

## Shu mavzuda yana

- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [ChatGPT Projects va GPT’lar: jamoa uchun yordamchi qurish](/blog/chatgpt-loyihalar-va-gpts/)
- [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/)
