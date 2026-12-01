---
title: AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi
description: AI kichik biznesga qanchaga tushadi: har bir xodim uchun obuna, API tokenlari, yashirin xarajatlar (tekshiruv, o‘qitish), kompaniya hajmi bo‘yicha byudjet va ROI hisobi.
date: 2026-12-01
slug: ai-xarajatlari
type: article
tags: AI xarajatlari, sun’iy intellekt, byudjet, ROI, API
key: ai-xarajatlari
rubric: biznes
---

«ChatGPT oyiga 20 dollar» — tadbirkorlar AI narxi haqida odatda shuni biladi. Lekin haqiqiy xarajat obunadan ancha ko‘p: tekshiruv vaqti, o‘qitish, integratsiya va ishlatilmayotgan o‘rinlar. Boshqa tomondan, to‘g‘ri tanlangan model bilan avtomatik vazifalar kutilganidan arzonga tushadi. Bu maqolada AI xarajatlarining to‘liq tarkibini, kompaniya hajmi bo‘yicha byudjetni va ROI hisobini ko‘rib chiqamiz.

## AI uchun to‘lovning uch turi

| To‘lov turi | Qanday hisoblanadi | Kimga mos |
|---|---|---|
| Obuna (o‘rin) | Har bir foydalanuvchi uchun oyiga belgilangan narx | Xodimlar chat orqali ishlaydi |
| API | Ishlatilgan token miqdori bo‘yicha | Bot, CRM integratsiyasi, avtomatik vazifalar |
| Tayyor xizmat ichida | Boshqa dasturga qo‘shilgan AI funksiyasi | CRM, dizayn, ofis dasturlari |

Ko‘pchilik kompaniyalar birinchi va uchinchi turdan boshlaydi, ikkinchisiga esa jarayon avtomatlashtirilganda o‘tadi.

## Obuna narxlari: nimaga qarash kerak

Rasmiy narxlarni misol sifatida olamiz. Claude narxlar sahifasida ([claude.com/pricing](https://claude.com/pricing)) 1-dekabr holatiga Pro tarifi oylik to‘lovda 20 dollar (yillik to‘lovda oyiga 17 dollar), Team tarifining standart o‘rni oylik to‘lovda 25 dollar (yillik to‘lovda 20 dollar), minimal 2 o‘rin. ChatGPT va boshqa xizmatlarning narxi va tariflarini ularning rasmiy sahifalarida tekshiring — narxlar va tarif nomlari tez-tez o‘zgaradi.

Uchta qoida:

- **Shaxsiy va biznes tarif bir xil emas.** Biznes tarifida markaziy to‘lov, admin boshqaruvi va ma’lumotlarni o‘qitishga ishlatmaslik bo‘yicha boshqa shartlar bo‘ladi. Farqi — [kompaniya AI siyosati](/blog/kompaniya-ai-siyosati/) maqolasida.
- **Yillik to‘lov arzonroq, lekin xavfliroq.** Avval 2–3 oy oylik to‘lovda sinab ko‘ring, keyin faol foydalanuvchilar uchun yillikka o‘ting.
- **Hammaga o‘rin kerak emas.** Odatda xodimlarning bir qismi AI’dan har kuni foydalanadi, qolganlari haftada bir-ikki marta. Kam foydalanuvchilar uchun umumiy hisob emas (bu siyosatni buzadi), balki arzonroq tarif yoki API orqali ichki vosita mantiqan to‘g‘ri.

## API: tokenlar qanday pulga aylanadi

API’da siz kiritilgan (input) va chiqarilgan (output) tokenlar uchun to‘laysiz. Token — so‘zning bir qismi; o‘zbek va rus tilidagi matn ingliz tilidagiga nisbatan ko‘proq token beradi. Narxlar million token uchun ko‘rsatiladi. Anthropic’ning rasmiy jadvalida ([platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing)), masalan, Claude Sonnet 5.5 — input uchun 2 dollar, output uchun 10 dollar, Claude Haiku 5.5 (100 ming tokengacha so‘rovlar) — 0,10 va 0,50 dollar. Shoshilinch bo‘lmagan vazifalar uchun Batch API 50% chegirma beradi, takrorlanuvchi kontekst esa keshdan ancha arzonroq o‘qiladi.

Amaliy xulosa: model tanlovi narxni o‘n barobarlab o‘zgartiradi. Oddiy vazifa (tasniflash, qisqa javob) uchun eng kuchli modelni ishlatish — eng keng tarqalgan ortiqcha xarajat.

### Hisob misoli: sayt chatboti

Shartli misol. Bot oyiga 3 000 suhbatga javob beradi, har suhbatda 8 ta xabar. Har bir javobda modelga 3 000 token kontekst (bilim bazasi + suhbat tarixi) yuboriladi va 300 token javob olinadi.

| Ko‘rsatkich | Hisob | Natija |
|---|---|---|
| Input tokenlar | 3 000 × 8 × 3 000 | 72 mln |
| Output tokenlar | 3 000 × 8 × 300 | 7,2 mln |
| Sonnet 5.5, keshsiz | 72 × 2 + 7,2 × 10 | 216 dollar |
| Sonnet 5.5, kontekstning katta qismi keshdan | taxminan | 100–110 dollar |
| Haiku 5.5, keshsiz | 72 × 0,10 + 7,2 × 0,50 | 10,8 dollar |

Bir xil bot oyiga 11 dollardan 216 dollargacha turishi mumkin. Avval arzon modelni sinab ko‘ring va sifat yetmagan joydagina kuchliroq modelga o‘ting. Botlar va agentlar qanday ishlashi — [AI-agent nima](/blog/ai-agent-nima/) maqolasida.

## Yashirin xarajatlar

Obuna va tokenlar — ko‘rinadigan qism. Ko‘rinmaydigan qism ko‘pincha kattaroq:

| Yashirin xarajat | Qanday paydo bo‘ladi | Qanday kamaytirish |
|---|---|---|
| Tekshiruv vaqti | AI matnidagi raqam va faktlarni solishtirish | Shablonlar, aniq so‘rovlar, tekshiruv ro‘yxati |
| O‘qitish | Xodim birinchi oyda sekinlashadi | 30 kunlik reja, tayyor promptlar |
| Integratsiya | Bot yoki CRM ulanishi uchun dasturchi | Avval kodsiz sinov, keyin buyurtma |
| Promptlarni yuritish | Jarayon o‘zgarsa, ko‘rsatmalar eskiradi | Bitta mas’ul, oyiga bir ko‘rib chiqish |
| Takroriy obunalar | Har bo‘lim o‘z vositasini sotib oladi | Yagona ro‘yxat, chorakda audit |
| Xatolar narxi | Mijozga noto‘g‘ri narx yoki va’da ketadi | Tashqi matnga ikki kishilik tekshiruv |

Eng katta yashirin xarajat — tekshiruv. Agar xodim AI bilan 2 soat tejasa-yu, 1,5 soatni tekshirishga sarflasa, foyda deyarli yo‘q. Shuning uchun tejalgan vaqtni emas, **sof** tejalgan vaqtni hisoblang.

## Kompaniya hajmi bo‘yicha byudjet

Shartli misol, oyiga, faqat AI vositalari (xodimlar vaqtisiz):

| Hajm | Tarkib | Oylik byudjet |
|---|---|---|
| 1–3 kishi | 1–2 ta shaxsiy pullik o‘rin | 20–40 dollar |
| 5–15 kishi | 3–8 ta biznes o‘rni + API sinovi | 100–250 dollar |
| 15–50 kishi | 10–25 ta biznes o‘rni + bot/CRM API | 300–900 dollar |

Bunga bir martalik xarajatlar qo‘shiladi: integratsiya ishlab chiqish, o‘qitish soatlari. Byudjetni reja va haqiqat ko‘rinishida yuriting: har oy qancha o‘rin haqiqatan ishlatilganini tekshiring.

## ROI hisobi: to‘liq misol

Shartli misol. Marketing va sotuv bo‘limida 5 kishi. O‘rtacha oylik 8 mln so‘m, oyiga ~176 ish soati — bir soat taxminan 45 000 so‘m. Shartli kurs: 1 dollar = 12 500 so‘m.

| Qator | Hisob (1 kishi, oyiga) | Summa |
|---|---|---|
| Tejalgan vaqt | 4 soat/hafta × 4,3 = 17,2 soat × 45 000 | 774 000 so‘m |
| Biznes o‘rni | 25 dollar × 12 500 | 312 500 so‘m |
| Tekshiruv vaqti | 1 soat/hafta × 4,3 = 4,3 soat × 45 000 | 193 500 so‘m |
| Sof foyda | 774 000 − 312 500 − 193 500 | 268 000 so‘m |
| ROI | 268 000 / 506 000 | ~53% |

Butun bo‘lim uchun: 5 × 268 000 = 1,34 mln so‘m oyiga. Birinchi oy o‘qitishga (6 soat × 45 000 × 5 = 1,35 mln so‘m) ketadi, ya’ni o‘zini ikkinchi oydan oqlaydi.

Endi sezgirlikni tekshiring: agar tejalgan vaqt 4 emas, 3 soat bo‘lsa, sof foyda kishi boshiga 74 500 so‘mga tushadi — deyarli nol. Xulosa: AI foydasi «obuna narxi»ga emas, balki xodim haqiqatan qancha vaqt tejayotganiga va tekshiruv qancha olayotganiga bog‘liq. Buni 2 hafta davomida oddiy jadvalda o‘lchang: vazifa, AI’siz vaqt, AI bilan vaqt, tekshiruv.

Vaqtdan tashqari pulda o‘lchanadigan foyda ham bor: masalan, lidlarga tezroq javob yoki [AI bilan qo‘ng‘iroq tahlili](/blog/ai-qongiroq-tahlili/) orqali konversiyani oshirish. Uni alohida, CRM raqamlari bilan hisoblang.

## Qaysi vazifadan boshlash: xarajat va foyda matritsasi

Byudjetni hamma vazifalarga bir tekis taqsimlamang. Har bir vazifani ikki o‘lchov bo‘yicha baholang: haftasiga necha marta takrorlanadi va xatoning narxi qancha.

| Vazifa turi | Takrorlanish | Xato narxi | Qaror |
|---|---|---|---|
| Post va reklama matni qoralamasi | Ko‘p | Past (tahrirdan o‘tadi) | Birinchi navbatda, obuna orqali |
| Uchrashuv qaydlari, hisobot matni | Ko‘p | O‘rta | Obuna + shablon |
| Lidlarga birinchi javob, sharhlarni tasniflash | Juda ko‘p | O‘rta | API + arzon model |
| Narx, shartnoma, soliq hisoblari | Kam | Yuqori | AI faqat qoralama, qaror — mutaxassisda |

Qoida oddiy: ko‘p takrorlanadigan va xatosi arzon vazifa — birinchi. Kam uchraydigan va xatosi qimmat vazifa uchun AI’ga pul sarflash odatda o‘zini oqlamaydi, chunki tekshiruv baribir to‘liq vaqt oladi.

## Pulni tejaydigan 6 qoida

- Faol foydalanuvchilarni aniqlamaguncha hammaga o‘rin sotib olmang.
- Bir vazifaga bitta vosita: ikkita o‘xshash obuna — ortiqcha xarajat.
- API’da vazifaga mos eng arzon modeldan boshlang.
- Takrorlanuvchi kontekst uchun keshlash, shoshilinch bo‘lmagan ishlar uchun batch rejimidan foydalaning.
- API hisobiga oylik limit qo‘ying.
- Chorakda bir marta: kim qaysi vositani ishlatmayapti — o‘rinni bekor qiling.

## Savol-javob

### Bepul tarifning o‘zi yetmaydimi?

Sinov uchun yetadi. Lekin bepul tariflarda limitlar qattiq, ma’lumotlar bo‘yicha shartlar biznes tariflaridan farq qilishi mumkin va admin boshqaruvi yo‘q. Mijoz ma’lumotlari bilan ishlash uchun biznes tarifi kerak.

### Obuna yoki API — qaysi biri arzon?

Xodim chatda ishlasa — obuna. Bir xil vazifa yuzlab marta takrorlansa (bot, tasniflash, hisobot) — API odatda arzonroq va boshqariladigan.

### Narxni so‘mda qanday rejalash?

Narxlar dollarda, to‘lov xalqaro karta orqali. Byudjetga kurs tebranishi uchun 10–15% zaxira qo‘shing va kurs o‘zgarganda qayta hisoblang.

### Qachon AI’ga ko‘proq pul sarflash kerak?

O‘lchangan sof tejash ijobiy bo‘lganda va jarayon barqaror bo‘lganda. «Hamma ishlatyapti» degan sabab bilan emas.

## Xulosa

AI’ning haqiqiy narxi — obuna, tokenlar va eng muhimi, xodimlarning tekshiruv va o‘qitishga sarflaydigan vaqti. Ikki hafta o‘lchang, sof tejashni hisoblang, keyin byudjetni kengaytiring. Agar marketing va reklama byudjetingiz qayerda samara berayotganini ko‘rmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — raqamlar bilan ko‘rsatamiz.

## Shu mavzuda yana

- [ChatGPT yoki Gemini: biznes uchun qaysi AI](/blog/chatgpt-yoki-gemini/)
- [Jamoani AI’ga o‘rgatish: kichik biznes uchun 30 kunlik reja](/blog/jamoani-ai-ga-orgatish/)
- [Marketing avtomatlashtirish: nimani robotga berish kerak](/blog/marketing-avtomatlashtirish/)
