---
title: Trae AI nima: ByteDance’ning AI muharriri, narxi va xavflari
description: Trae AI nima, bepul tarifda nima bor, Pro qancha turadi, ma’lumotlar xavfsizligi bo‘yicha nimani bilish kerak. Dasturchisiz nima qurish mumkin, tayyor prompt.
date: 2026-12-11
slug: trae-ai-biznes-uchun
type: article
tags: Trae AI, AI kod muharriri, vibe coding, ByteDance, dasturchisiz sayt
key: trae-ai-biznes-uchun
rubric: biznes
---

Trae AI — ByteDance kompaniyasining kod yozish uchun AI muharriri (IDE): unga vazifani oddiy tilda yozasiz, AI fayllarni o‘qib kod yozadi va tuzatadi. Bepul tarif bor, pullik rejalar oyiga $20 dan boshlanadi (2026-yil dekabr holatiga). Tadbirkor uchun bu dasturchini almashtirmaydi, lekin sodda sahifa, kalkulyator yoki Telegram bot prototipini tezlashtiradi. Ma’lumotlar xavfsizligiga alohida e’tibor bering.

## Trae AI nima va kim chiqargan

Trae — kod muharriri, ya’ni dasturchilar kod yozadigan dastur, unga AI yordamchi qo‘shilgan. Uni ByteDance (TikTok egasi) chiqargan; matbuotda uni Microsoft’ning ochiq Visual Studio Code muharririning forki sifatida tavsiflaganlar ([Windows Central](https://www.windowscentral.com/software-apps/tiktoks-owner-forked-microsofts-visual-studio-code-and-there-are-concerns)). Rasmiy sayt: [trae.ai](https://www.trae.ai/).

Ish tartibi oddiy: loyiha papkasini ochasiz, chatda “shu sahifaga ariza formasi qo‘sh” deb yozasiz, AI tegishli fayllarni o‘qiydi, o‘zgartirishlarni taklif qiladi, siz qabul qilasiz yoki rad etasiz. Shunga o‘xshash vositalar haqida [Cursor AI](/blog/cursor-ai-biznes-uchun/) va [Windsurf AI](/blog/windsurf-ai-biznes-uchun/) maqolalarida yozganmiz, umumiy g‘oya uchun [vibe coding](/blog/vibe-coding-biznes/) maqolasi bor.

## Trae AI narxi va bepul tarif (2026-yil dekabr holatiga)

Rasmiy narxlar sahifasida ([trae.ai/pricing](https://www.trae.ai/pricing)) quyidagi rejalar ko‘rsatilgan:

| Reja | Narx | Nimasi bor |
|---|---|---|
| Free | $0 | faqat Auto rejimi, cheklangan foydalanish, oyiga 5 000 ta avtoto‘ldirish, 2 ta parallel bulut vazifa |
| Pro | $20 oyiga | Auto va barcha modellar, $20 foydalanish, cheksiz avtoto‘ldirish, 10 ta parallel bulut vazifa |
| Pro+ | $60 oyiga | Pro’dan 3 baravar ko‘p foydalanish, 15 ta parallel vazifa |
| Ultra | $200 oyiga | Pro’dan 10 baravar ko‘p, modellarga erta kirish, 20 ta parallel vazifa |

Yillik to‘lovda 17 % tejash yoziladi. Sahifada “most payment methods supported” deb qayd etilgan, lekin O‘zbekiston kartasi bilan to‘lov o‘tishini tekshirmadik, shuning uchun va’da bermaymiz. Bundan tashqari, Free rejimda aynan qaysi model ishlashini “Auto” o‘zi tanlaydi, siz tanlay olmaysiz.

Bepul tarif yetarlimi? Sinab ko‘rish va kichik o‘zgarishlar uchun ha. Har kuni ishlaydigan loyiha uchun cheklov tez tugaydi, shunda Pro kerak bo‘ladi.

## O‘zbekistondan foydalanish mumkinmi

Rasmiy sahifalarda O‘zbekiston bo‘yicha alohida cheklov topmadik, lekin “ishlaydi” deb ham kafolat bermaymiz. Dasturni yuklab olish, ro‘yxatdan o‘tish va to‘lov O‘zbekistondan ishlashini o‘zingiz sinab ko‘ring: avval bepul rejada, kartani ulashdan oldin. Bu AI xizmatlarida doim shunday: mintaqa cheklovi istalgan oy o‘zgarishi mumkin.

## Trae AI xavfsizmi: ma’lumotlar va maxfiylik

Bu savol eng muhim. 2025-yil iyulida The Register xabar berdi: Trae telemetriya o‘chirilgan bo‘lsa ham ByteDance’ga ma’lumot yuborishda davom etgan ([The Register](https://www.theregister.com/2025/07/28/bytedance_trae_telemetry/)). ByteDance javobida bu tugma faqat VS Code ramkasi orqali telemetriyani boshqarishini, boshqa Trae vositalariga ta’sir qilmasligini aytgan. Bu hisobotlar 2025-yilga tegishli, hozirgi siyosatni rasmiy saytdagi maxfiylik siyosatidan o‘zingiz tekshiring.

Amaliy xulosa, har qanday AI muharrir uchun:

- AI fayllarni o‘qiydi, ya’ni kod va undagi matn tashqi serverga ketadi;
- parollar, API kalitlari, mijozlar bazasi va shartnomalarni loyiha papkasiga qo‘ymang;
- maxfiy loyiha uchun alohida papka yoki mashina, ma’lumotsiz “o‘yinchoq” loyiha bilan boshlang;
- kompaniya siyosati bor bo‘lsa, kod yuboradigan xizmatlar ro‘yxatini rahbar tasdiqlasin.

## Dasturchisiz nima qurish mumkin, nima mumkin emas

| Vazifa | Dasturchisiz | Izoh |
|---|---|---|
| Bir sahifali sayt (landing) | ha | matn, rasm, forma bilan |
| Narx kalkulyatori | ha | formulani o‘zingiz bilsangiz |
| Telegram bot prototipi | qisman | ishlatish uchun server kerak |
| To‘lov qabul qilish | yo‘q | xavfsizlik va qonun, dasturchi kerak |
| Mijozlar bazasi bilan ishlash | yo‘q | kirish huquqi va himoya masalasi |
| Mavjud saytni yangilash | qisman | dasturchi ko‘rib chiqsin |

Qoida: AI yozgan kodni tushunmasangiz, uni ishga tushirmang. Pul, shaxsiy ma’lumot va kirish huquqiga tegadigan hamma narsani dasturchi ko‘rib chiqsin.

## Tayyor prompt: ariza formasi bilan sahifa

Bo‘sh papka ochib, chatga quyidagini yozing:

```
Bitta sahifali sayt yarat (HTML va CSS, framework kerak emas) stomatologiya klinikasi uchun.
Bloklar: sarlavha va taklif, 3 ta xizmat kartasi, narxlar jadvali, forma (ism, telefon),
telefon raqami uchun maska +998. Forma ma’lumotlari hozircha konsolga chiqsin.
Rang: ko‘k va oq. Telefondagi ko‘rinish birinchi o‘rinda.
Kodni qisqa izohlar bilan yoz va qaysi faylni qayerda ochishni ayt.
```

Shundan keyin: “formani Google Sheets’ga ulash uchun nima kerak?” deb so‘rang va javobni dasturchiga ko‘rsating. Formadan lidni CRM’ga uzatish haqida [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/) maqolasida.

## Level Marketing tajribasi: sayt va bot vazifasini AI’ga berishdan oldin

Level Marketing — Toshkentdagi marketing agentligi: 3 yosh, 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta kabinetlarida $700 000 dan ko‘p byudjet boshqarilgan. Sayt yoki bot yaratmoqchi bo‘lgan tadbirkorga amaliy maslahat.

Birinchisi: kod yozishdan oldin brif. Bizning jarayon brif va A nuqtadan boshlanadi, keyin strategiya, kontent, ishga tushirish, optimallashtirish, hisobot va B nuqta keladi. Trae’ga ham xuddi shunday: “sayt yasab ber” emas, kim uchun, qanday taklif, qanday tugma, qaysi natija. Mutaxassislar ko‘p ish brif aniq bo‘lmagani uchun qayta qilinadi, deb bilishadi.

Ikkinchisi: sayt reklama uchun bo‘lsa, formaning o‘zi sotuvdan keyingi birinchi qadam, uni nazorat qiling. Lidga 30 daqiqa ichida javob berish qoidamiz bor; chiroyli sahifa lid sovib qolsa foyda bermaydi. Ariza kelganda kim qo‘ng‘iroq qilishini avval hal qiling.

Uchinchisi: o‘lchov. Reklama va sayt bo‘yicha qaror qabul qilish uchun taxminan 3 000 ta o‘z video reklamamizni solishtirgan tajribamizdan bilamizki, taxmin emas, raqam kerak. Landing’ga ham hisoblagich qo‘ying: tashrif, forma, lid.

To‘rtinchisi: AI yozgan natijani o‘zingiz qabul qilish mezoni bilan tekshiring. Biz hisobotni mijoz ofisida yuzma-yuz taqdim etamiz, shuning uchun raqamlar savol ostida turishini bilamiz. Sayt uchun mezon oddiy: forma ishlaydimi, telefonda ochiladimi, lid CRM’ga tushadimi. Bu uchtasini qo‘lda tekshirmay turib sahifani reklamaga ulamang: noto‘g‘ri ishlaydigan forma reklama byudjetini bekor sarflaydi. Mutaxassislarimizning bonusi mijoz bilan shartnomani yangilashiga bog‘liq, shu sababli sifat bizda birinchi o‘rinda; o‘z sahifangiz uchun ham shu mantiqni qo‘llang.

Reklama, sayt va sotuv jarayoningizni birga ko‘rib chiqishni xohlasangiz, [bepul audit](/ariza/) uchun ariza qoldiring. Lid haqida [lid nima](/blog/lid-nima/) maqolasida.

## Trae bilan birinchi kun: qadamlar

1. Rasmiy saytdan dasturni yuklang va bepul rejada kiring; kartani hozircha ulamang.
2. Bo‘sh papka yarating, ichiga hech qanday haqiqiy mijoz ma’lumoti, parol yoki kalit qo‘ymang.
3. Yuqoridagi promptni yuboring va natijani brauzerda oching.
4. Bitta o‘zgarishni so‘rang (masalan, tugma rangi), AI nimani o‘zgartirganini o‘qing.
5. Xato chiqsa, xato matnini chatga aynan nusxalab bering.
6. Tayyor fayllarni zaxiraga saqlang va dasturchiga ko‘rsating.

Shunday qilib, birinchi kunning maqsadi sayt chiqarish emas, vositaning sizga mosligini sinash: javob tezligi, o‘zbekcha matn sifati, chat sizni tushunishi. Bepul rejaning cheklovi ham shu bosqichda sezilib qoladi.

## Trae, Cursor, Windsurf va Claude Code: qanday tanlash

Raqobatchilarning narx va imkoniyatlari tez o‘zgaradi, biz ularni bu yerda qayta sanamaymiz. Har bir mahsulot bo‘yicha alohida maqolada joriy ma’lumot bor: [Cursor AI](/blog/cursor-ai-biznes-uchun/), [Windsurf AI](/blog/windsurf-ai-biznes-uchun/), [Claude Code](/blog/claude-code-biznes-uchun/), [Lovable AI](/blog/lovable-ai-biznes-uchun/). Tanlash savollari:

| Savol | Nimani anglatadi |
|---|---|
| Ma’lumot qayerga ketadi va qanday siyosat? | maxfiy loyiha uchun hal qiluvchi |
| Bepul reja yetadimi? | sinov uchun muhim |
| To‘lov O‘zbekistondan o‘tadimi? | sinab ko‘rmasdan bilib bo‘lmaydi |
| Kod muharriri kerakmi yoki tayyor sayt yasovchi? | kodsiz uchun Lovable kabi vositalar sodda |

## Shartli misol: landing’ni o‘zingiz qilish

Shartli misol: dasturchi landing uchun 6 soat ishlaydi, soatiga $10 desak, $60. Siz Trae bilan prototipni 3 soatda yig‘asiz, dasturchi esa 1,5 soat tekshiradi va forma bilan reklama pikselini ulaydi. Jami 1,5 × $10 = $15 va sizning 3 soatingiz. Farq $45, lekin sizning vaqtingiz ham narx. Raqamlar shartli, o‘z narxlaringizni qo‘ying.

## Savol-javob

### Trae AI nima?

Bu ByteDance’ning kod yozish uchun AI muharriri: vazifani chatda tavsiflaysiz, AI fayllarni o‘qib kod yozadi va o‘zgartiradi.

### Trae AI bepulmi?

Ha, Free rejasi bor: faqat Auto rejimi, cheklangan foydalanish va oyiga 5 000 ta avtoto‘ldirish. Pro $20 oyiga (2026-yil dekabr holatiga).

### Trae AI’ni qanday yuklab olish mumkin?

Dasturni rasmiy sayt trae.ai dan yuklang, boshqa saytlardagi “apk” va “crack” fayllardan qoching: ular xavfli. O‘zbekistondan ishlashini avval o‘zingiz sinab ko‘ring.

### Trae AI xavfsizmi?

AI fayllarni o‘qigani uchun kod tashqariga ketadi. 2025-yilda telemetriya haqida matbuotda hisobotlar chiqqan; hozirgi maxfiylik siyosatini rasmiy saytdan o‘qing va maxfiy ma’lumotni loyihaga qo‘ymang.

## Xulosa

Trae AI — sodda sahifa va prototiplarni tezlashtiruvchi arzon vosita, lekin maxfiylik va to‘lov masalalarini oldindan tekshirish kerak. Pul va shaxsiy ma’lumotga tegadigan hamma narsani dasturchi ko‘rib chiqsin. Sayt, reklama va sotuvingizni birga tartibga solish uchun Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Cursor AI nima: kod muharriri, narxi va xavflari](/blog/cursor-ai-biznes-uchun/)
- [Windsurf AI nima: Devin Desktop, narxi va xavflari (2026)](/blog/windsurf-ai-biznes-uchun/)
- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
