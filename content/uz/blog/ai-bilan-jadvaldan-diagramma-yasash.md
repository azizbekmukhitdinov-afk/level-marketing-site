---
title: AI bilan jadvaldan diagramma yasash: 5 qadam
description: AI bilan jadvaldan diagramma yasash: ma’lumotni tayyorlash, diagramma turini tanlash, Google Sheets va ChatGPT yo‘li, 5 ta prompt va tekshiruv.
date: 2026-12-26
slug: ai-bilan-jadvaldan-diagramma-yasash
type: article
tags: diagramma, AI, Google Sheets, hisobot, prompt
key: ai-bilan-jadvaldan-diagramma-yasash
rubric: biznes
cohort: biz2
---

AI bilan jadvaldan diagramma yasash uchun toza jadval tayyorlang, nimani ko‘rsatmoqchi ekaningizni yozing, AI’dan mos diagramma turini yoki chizmani so‘rang va raqamlarni asl jadval bilan solishtiring. Fayl qabul qiladigan chat diagrammani o‘zi chizadi, Google Sheets’da esa uni bir necha bosishda qo‘shasiz.

## Ma’lumotni tayyorlash

Diagrammaning yarmi jadval tartibida. Har bir qator bitta yozuv, birinchi qatorda aniq sarlavha, orada bo‘sh qator yoki birlashtirilgan katak yo‘q bo‘lsin. [ChatGPT yordam markazi](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt) ham shu tartibni tavsiya qiladi.

| Yomon | Yaxshi |
|---|---|
| «Jami» qatori o‘rtada | Jami alohida yoki hisoblanadi |
| Bir katakda «12 (mart)» | Sana va son alohida ustunlarda |
| So‘m va dollar aralash | Bitta birlik |
| Bo‘sh sarlavha | «Oy», «Arizalar», «Xarajat» |

## Qaysi diagrammani tanlash

Diagramma turi savolga bog‘liq: vaqt, taqqoslash yoki ulush.

| Savol | Diagramma |
|---|---|
| Vaqt bo‘yicha qanday o‘zgargan | Chiziqli |
| Kimda ko‘proq | Ustunli |
| Nomlar uzun | Gorizontal ustunli |
| Butunning qismlari (5 tadan kam) | Doira |
| Ikki raqam bog‘liqligi | Nuqtali (scatter) |
| Voronka bosqichlari | Gorizontal ustunlar tartib bilan |

Sxema va jarayon chizmalari boshqa vazifa: [Sxema va diagramma uchun neyroset](/blog/sxema-va-diagramma-uchun-neyroset/).

## Ikki yo‘l: Sheets yoki fayl qabul qiladigan chat

**Google Sheets’da:** katakchalarni belgilang, «Insert» menyusidan «Chart» ni tanlang, so‘ng o‘ng paneldagi sozlamada turni o‘zgartiring ([Google yordam markazi](https://support.google.com/docs/answer/63824)). Interfeys tiliga qarab menyu nomlari boshqacha ko‘rinadi.

**Chatda:** jadvalni (CSV yoki XLSX) yuklang va oddiy tilda yozing. OpenAI ma’lumotiga ko‘ra ustunli, chiziqli, doira va nuqtali diagrammalar interaktiv bo‘lishi mumkin, qolganlari rasm sifatida qaytadi; natijani PNG qilib yuklab olish mumkin. Tarif va limitlar o‘zgaradi, rasmiy sahifadan tekshiring.

## 5 qadamli tartib

1. Savolni yozing: «Qaysi oyda arizalar eng ko‘p bo‘ldi?»
2. Jadvalni tozalang va birliklarni belgilang.
3. AI’dan avval mos diagrammani va sababini so‘rang.
4. Chizdiring, sarlavha, o‘q nomlari va birlikni qo‘shdiring.
5. 2–3 qiymatni asl jadvaldan tekshiring.

## 5 ta tayyor prompt

> Bu jadvalda qaysi savollarga javob beradigan 3 ta diagramma foydali bo‘ladi? Har biriga tur va sabab yoz.

> Oylar bo‘yicha arizalarni chiziqli diagrammada ko‘rsat, o‘qlarga nom va birlik qo‘sh.

> Kanallar bo‘yicha lid narxini gorizontal ustunlarda, arzonidan qimmatiga saralab ko‘rsat.

> Faqat jadvaldagi raqamlardan foydalan. Yetishmayotgan qiymat bo‘lsa, taxmin qilma, menga ayt.

> Diagramma ostiga rahbar uchun 2 jumlalik xulosa yoz. Sababni faqat jadvalda ko‘ringan bo‘lsa yoz.

## Misol: kirish va natija (shartli)

| Oy | Arizalar | Xarajat, so‘m |
|---|---|---|
| Yanvar | 80 | 4 000 000 |
| Fevral | 110 | 4 400 000 |
| Mart | 90 | 4 500 000 |

So‘rov: «Arizalarni ustunli, ariza narxini alohida chiziqli diagrammada ko‘rsat». Natija: ustunlar 80, 110, 90; chiziq 50 000, 40 000, 50 000 so‘m (xarajat / ariza). Fevralda arizalar ko‘paygan va narx pasaygan; sababini diagramma aytmaydi.

## Level Marketing tajribasi: diagramma qaror uchun

Biz Toshkentdagi marketing agentlikmiz: 3 yil, 25 dan ortiq mutaxassis, 30 dan ortiq brend. Hisobotni mijozga ofisida yuzma-yuz taqdim etamiz, jarayonimiz esa A nuqtasidan B nuqtasiga qurilgan. Shuning uchun diagramma bitta savolga javob bersin: maqsadga yaqinlashdikmi.

Raqamlar yonma-yon turganda taqqoslash oson. Masalan, reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi elektronika do‘konlarida $0,39, ta’limda $1,59, mebelda $4,39. Bu reklama raqamlari, sotuv emas; bunday taqqoslash gorizontal ustunlarda juda tushunarli chiqadi. Reklama hisobotingizni tartibga solishda yordam kerak bo‘lsa, [bepul audit uchun ariza qoldiring](/ariza/).

Amaliy tavsiya: oylik hisobotda diagramma sonini ikki-uchtada ushlang. Birinchisi maqsadga yaqinlashishni, ikkinchisi xarajatni, uchinchisi kanallar taqqosini ko‘rsatsin. Har biriga bitta jumlalik izoh yozing: nima bo‘ldi va nima qilamiz. Izohsiz chizma savol tug‘diradi, qaror emas. Har bir raqam yoniga davrini yozib qo‘ying.

## Diagrammani tekshirish ro‘yxati

- O‘q noldan boshlanadimi? Ustunli diagrammada qirqilgan o‘q farqni bo‘rttiradi.
- Birlik va davr yozilganmi?
- Doirada bo‘laklar yig‘indisi 100% mi va 5 tadan oshmaydimi?
- Ranglar telefonda ajratiladimi?
- AI qo‘shimcha qiymat o‘ylab topmadimi?

Formula va tozalash uchun [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/) qo‘llanmasi foydali. Vosita tanlashda [Excel yoki Google Sheets](/blog/excel-yoki-google-sheets-farqi/) taqqosiga qarang.

## Maxfiy ma’lumot

Mijoz ismi, telefon, maosh va shartnoma raqamlarini yuklamang: ustunlarni o‘chiring yoki kod bilan almashtiring. Qoidalar [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasida. Hisobot matnini ham AI yozsa, [Hisobot uchun sun’iy intellekt](/blog/hisobot-uchun-suniy-intellekt/) shablonidan foydalaning.

## Ko‘p uchraydigan muammolar va yechimlari

| Muammo | Sabab | Yechim |
|---|---|---|
| Sanalar noto‘g‘ri tartibda | matn sifatida yozilgan | ustunni sana formatiga o‘tkazing |
| Ustunlar o‘rniga bitta chiziq | birliklar juda farq qiladi | ikkita diagramma yoki ikkinchi o‘q |
| Nomlar ustma-ust | juda uzun yozuvlar | gorizontal ustunlar |
| Jami qiymat ham chizilgan | «Jami» qatori belgilangan | uni diapazondan chiqaring |
| Raqam yaxlitlanib ketgan | format sozlamasi | o‘nlik xonani ko‘rsating |

Muammoni AI’ga yozganda skrinshot o‘rniga ustun nomlari va 3–4 qator namuna bering: shunda javob aniqroq bo‘ladi va maxfiy ma’lumot chiqib ketmaydi.

## Har oy takrorlash

Bir marta to‘g‘ri sozlangan diagrammani keyingi oyda qaytadan yasamang. Jadvalga yangi qator qo‘shing va diapazonni kengaytiring. Promptni ham saqlab qo‘ying: xuddi shu savol, xuddi shu shakl oylarni solishtirishni yengillashtiradi.

## Savol-javob

### AI rasmdagi jadvaldan diagramma chiza oladimi?

O‘qiy oladi, lekin rasmdagi raqamlarni noto‘g‘ri tanishi mumkin. Matnli fayl bergan ma’qul, har bir raqamni tekshiring.

### Doira diagramma qachon yomon?

Bo‘laklar ko‘p yoki farqlari kichik bo‘lsa, ko‘z ajrata olmaydi. Gorizontal ustunlar yaxshiroq.

### Diagrammani taqdimotga qanday qo‘yaman?

PNG qilib yuklab oling yoki jadvaldan nusxalab qo‘ying. O‘zgaruvchan ma’lumot uchun bog‘langan diagramma qulay.

### Bepul usul bormi?

Google Sheets’dagi diagramma bepul akkauntda ishlaydi. Chat xizmatlarining limiti tarifga bog‘liq.

## Xulosa

Toza jadval, aniq savol, to‘g‘ri tur va raqam tekshiruvi. Qolgani texnika. Marketing hisobotingizni tushunarli qilishda [bepul audit](/ariza/) yordam beradi.

## Shu mavzuda yana

- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Sxema va diagramma uchun neyroset: Mermaid kodi va namunalar](/blog/sxema-va-diagramma-uchun-neyroset/)
- [Hisobot uchun sun’iy intellekt: haftalik hisobot shabloni](/blog/hisobot-uchun-suniy-intellekt/)
