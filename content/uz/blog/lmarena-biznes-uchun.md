---
title: LMArena nima: AI modelni o‘z so‘rovingiz bilan tanlash, 30 daqiqa
description: LMArena (hozir arena.ai) — AI modellarni ko‘r-ko‘rona solishtiradigan bepul sayt. Reytingni qanday o‘qish, o‘zbek va rus tilidagi vazifalar uchun 30 daqiqalik test jadvali.
date: 2026-12-12
slug: lmarena-biznes-uchun
type: article
tags: lmarena, arena ai, ai modellar reytingi, chatbot arena, ai tanlash
key: lmarena-biznes-uchun
rubric: biznes
---

LMArena — ikki anonim AI modelning javobini yonma-yon ko‘rsatib, g‘olibni siz tanlaydigan bepul sayt; ovozlardan esa ommaviy reyting tuziladi. Sayt oldin lmarena.ai deb atalgan, hozir lmarena.ai manzili arena.ai ga yo‘naltiriladi. Tadbirkor uchun foydasi: modelni reklamaga emas, o‘z so‘rovingizdagi natijaga qarab tanlash.

## LMArena nima va qanday ishlaydi

LMArena — Berkli universiteti tadqiqotchilari boshlagan ochiq platforma, unda foydalanuvchilar yetakchi AI modellarni sinab ko‘radi va bir-biri bilan solishtiradi ([rasmiy e’lon](https://arena.ai/blog/hello-from-lmarena)). Eski nomi Chatbot Arena, LMSYS jamoasining loyihasi edi.

Asosiy rejim — Battle (jang). Siz so‘rov yozasiz, tasodifiy tanlangan ikki model javob beradi, ismlari ko‘rinmaydi. Siz yaxshisini, durangni yoki «ikkalasi ham yomon» ni tanlaysiz, shundan keyingina nomlar ochiladi. Boshqa rejimlar:

| Rejim | Nima qiladi | Reytingga ta’sir |
|---|---|---|
| Battle | Ikki anonim model, ovoz berasiz | Ha |
| Side by Side | O‘zingiz ikki modelni tanlaysiz | Yo‘q |
| Direct | Bitta model bilan suhbat | Yo‘q |

Reyting benchmark yoki avtomatik tekshiruvga emas, inson ovoziga asoslanadi. Faqat ommaga ochiq chiqarilgan modellar reytingga kiradi, yangi va yuqori ovozli modellar jangda tez-tez uchraydi.

## LMArena reytingi qanday o‘qiladi (leaderboard)

Reyting Bradley-Terry modeli bilan hisoblanadi; FAQ uni Elo tizimiga o‘xshatadi ([arena.ai/faq](https://arena.ai/faq)). Ball — bu «odamlar bu modelni boshqasidan ko‘proq tanlaydi» degani, «bu model aniqroq» degani emas. FAQ’da hozir shu reytinglar sanalgan: Overall, Agent, Text, WebDev, Image-to-WebDev, Text to Image, Image Edit, Text to Video, Image to Video, Video Edit, Vision, Document, Search (2026-yil dekabr holatiga, ro‘yxat o‘zgaradi).

O‘qish qoidalari:

1. Ball farqi kichik bo‘lsa (masalan 5–10 ball), modellar amalda teng. Reytingda statistik noaniqlik bor, shuning uchun 1-o‘rin va 3-o‘rin ham amalda bir xil bo‘lishi mumkin.
2. Ovoz soniga qarang: yangi modelda ovoz kam bo‘lsa, ball beqaror.
3. Style control (uslub nazorati) mavjud: u javob formati va uslubi ovozga ta’sirini tuzatadi. Shunda ham reyting to‘g‘rilikni emas, yoqtirishni o‘lchaydi.
4. Reyting «ko‘pchilik nimani yoqtiradi»ni ko‘rsatadi, sizning vazifangiz uchun qaysi biri yaxshiligini emas.

Tanqidchilar ham bor: 2025-yilda «The Leaderboard Illusion» ilmiy maqolasi reytinglarga haddan tashqari ishonish noto‘g‘ri xulosaga olib borishini ko‘rsatgan ([arXiv](https://arxiv.org/abs/2504.20879)). Shuning uchun reytingni nomzodlarni qisqartirish uchun ishlating, yakuniy tanlov uchun emas.

## Nega 1-o‘rin o‘zbek tili uchun eng yaxshi bo‘lmasligi mumkin

Reyting dunyo bo‘yicha ovozlar yig‘indisi, ko‘p qismi inglizcha so‘rovlar. O‘zbek lotin yozuvidagi matn, rus-o‘zbek aralash iboralar va mahalliy narx-navo kam uchraydi. Rasmiy sahifada o‘zbek tili uchun alohida reyting ko‘rsatilmagan, shuning uchun biz uni tasdiqlay olmaymiz. Yagona ishonchli yo‘l: o‘z so‘rovlaringizni yonma-yon sinash.

## Biznes uchun 30 daqiqalik test protokoli

Maqsad: 3–4 ta modeldan bitta vazifa uchun eng yaxshisini tanlash. Tayyorgarlik: 8 ta haqiqiy so‘rov. Ularni mijoz xabari, narx matni, Instagram post, kamchilikka javob kabi o‘z ishingizdan oling.

Jadvalni yarating (shartli misol, ballar 1 dan 5 gacha):

| So‘rov | Aniqlik | O‘zbek tili sifati | Ohang | Jami |
|---|---|---|---|---|
| 1. Mijoz shikoyatiga javob | 4 | 3 | 5 | 12 |
| 2. 3 abzatsli post | 5 | 4 | 4 | 13 |
| 3. Narx taklifi matni | 4 | 4 | 4 | 12 |
| 4. Instagram sarlavhalari | 3 | 4 | 5 | 12 |
| 5. Rus tilida kommersiya taklifi | 5 | 5 | 4 | 14 |
| 6. Sotuv skripti | 4 | 3 | 4 | 11 |
| 7. FAQ qisqartirish | 5 | 4 | 4 | 13 |
| 8. Tarjima (UZ→RU) | 4 | 4 | 4 | 12 |

Bu jadval — namuna: sizning raqamlaringiz boshqacha bo‘ladi. Har model uchun 8 so‘rov bo‘yicha jami ballni qo‘shing (maksimum 8 × 15 = 120) va modellarni solishtiring.

Vaqt rejasi:

| Daqiqa | Ish |
|---|---|
| 0–5 | 8 so‘rovni tayyorlash, maxfiy ma’lumotni olib tashlash |
| 5–20 | Har so‘rovni Side by Side rejimida 2 modelda yurgizish |
| 20–27 | Ballarni jadvalga yozish |
| 27–30 | G‘olibni va ikkinchi variantni belgilash |

So‘rovlarni Battle rejimida ham sinab ko‘ring: model nomi ko‘rinmasa, brend ta’siri yo‘qoladi. Bu ko‘r-ko‘rona baholashning asosiy afzalligi.

## Vazifaga qarab qaysi reytingni ochish kerak

Hamma vazifa uchun «Overall» reytingiga qarash noto‘g‘ri. Vazifangizga mos bo‘limni oching:

| Vazifa | Qaysi reyting | Nimaga e’tibor |
|---|---|---|
| Matn, javoblar, tarjima | Text | Nomzodlarni 3–4 taga qisqartiring |
| Sayt yoki kalkulyator kodi | WebDev | Natijani brauzerda ochib ko‘ring |
| Mahsulot rasmi yaratish | Text to Image | Yozuvli rasmlarni alohida sinang |
| Rasmni tahrirlash | Image Edit | Mahsulot shakli saqlanadimi |
| Qisqa video | Text to Video, Image to Video | Birinchi 3 soniya |
| Hujjat va jadval | Document, Vision | Skrinshotdagi raqamlar to‘g‘rimi |

Qaror qoidasi: reytingda yuqori 3–4 model nomzod bo‘ladi; ular orasidan sizning jadvalingizda eng yuqori ball olgani va narxi qulay bo‘lgani tanlanadi. Agar ikki model jadvalda bir xil bo‘lsa, narxi arzonini yoki o‘zbekcha matnda xato kamini oling. Modelni tanlagach, sinov sanasini yozib qo‘ying va uch oydan keyin takrorlang, chunki reytingdagi o‘rinlar tez almashadi.

## Level Marketing tajribasi: AI vositasini tanlash qoidalari

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis (targetolog, SMM, video, analitika), 30 dan ortiq brend, 200 dan ortiq loyiha, Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet.

Biz o‘z reklama videolarimizning 3 000 ga yaqinini transkripsiya qilib, hook rate, hold rate va lid narxini solishtirganmiz. Undan bitta saboq: reyting yoki chiroyli demo emas, o‘z ma’lumotingizdagi natija hal qiladi. Shuning uchun AI modelni ham o‘z so‘rovlaringizda sinashni tavsiya qilamiz.

Amaliy qoidalar:

- sinovni haqiqiy vazifalaringizdan tuzing, internetdagi namunalardan emas;
- har modelga bir xil so‘rov va bir xil kontekst bering;
- natijani bir kishi emas, ikki kishi baholasin: matn muallifi va mijoz bilan gaplashadigan menejer;
- g‘olib modelni faqat bir oyga qaror qiling: modellar tez yangilanadi, sinovni har chorakda takrorlang;
- shaxsiy ma’lumot, mijoz telefoni va narx shartnomalarini sinovga qo‘ymang.

Jarayonimiz 6 qadamdan iborat: brif va A nuqta, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqta. AI modelni tanlash 3-qadam, ya’ni kontent ishlab chiqarishga kiradi, shuning uchun test natijasini jamoa uchun bitta hujjatga yozib qo‘ying. Bizning CRM’imizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan AI yordamchi bor; bu ham «avval tekshirib, keyin ishlatish» tamoyilining davomi.

Mijozlar oqimini kontent bilan birga tartibga solish kerak bo‘lsa, [ariza qoldiring](/ariza/): bepul audit beramiz.

## Maxfiylik: LMArena’ga nimani yozmaslik kerak

LMArena’da promptlar va ovozlar tadqiqot uchun yig‘iladi va ommaga e’lon qilinishi mumkin: Side by Side va Direct rejimlarida ham barcha promptlar yig‘iladi (rasmiy e’londa shunday yozilgan). FAQ’ga ko‘ra, ommaga ochiladigan ma’lumotlar identifikatsiyadan chiqariladi: prompt matni, ovoz natijalari va model juftliklari; to‘liq suhbat jurnallari chiqarilmaydi.

Shuning uchun:

1. Mijozning ism-familiyasi, telefoni, shartnomasi va narx shartlarini yozmang.
2. Ichki hisobotlar va moliyaviy raqamlarni yozmang.
3. So‘rovlarni uydirma yoki umumlashtirilgan namunaga aylantiring.
4. Maxfiy ish uchun modelni to‘g‘ridan-to‘g‘ri rasmiy xizmatdagi biznes tarifida sinang.

## Reytingdan keyin: modelni qayerdan olish

G‘olib model aniqlangach, uni ishlatish yo‘llari: modelning o‘z ilovasi, agregator yoki API. Variantlar: [OpenRouter nima: yuzlab AI modelga bitta API, narx va komissiya](/blog/openrouter-biznes-uchun/) va [Poe AI nima: bitta obuna ichida ko‘p model, ball va narx](/blog/poe-ai-biznes-uchun/). Boshqa vazifalar uchun umumiy xarita: [AI vositalari taqqoslash: biznes uchun qaysi biri qaysi vazifaga](/blog/ai-vositalari-taqqoslash/).

Ikkita mashhur modelni oddiy tanlash: [ChatGPT yoki Gemini: biznes uchun qaysi AI](/blog/chatgpt-yoki-gemini/).

## Savol-javob

### LMArena ai nima uchun kerak?

U modelni o‘z so‘rovingizda ko‘r-ko‘rona sinash uchun. Reyting nomzodlarni qisqartiradi, yakuniy tanlovni esa o‘z jadvalingiz hal qiladi.

### LMArena bepulmi va kirish kerakmi?

Sinov bepul, deb ko‘rsatiladi, lekin kirish shartlari FAQ’da aniq yozilmagan. Saytni o‘zingiz ochib tekshiring.

### LMArena’da o‘zbek tilida yozsa bo‘ladimi?

So‘rov yozish mumkin, lekin o‘zbek tili uchun alohida reyting ko‘rsatilmagan. Natija sifatini ona tilida so‘zlovchi baholasin.

### LMArena reytingiga to‘liq ishonish mumkinmi?

Yo‘q. U inson ovozini ko‘rsatadi, to‘g‘rilikni emas. Uni nomzod tanlashda qo‘llang va o‘z testingiz bilan tasdiqlang.

## Xulosa

LMArena — modelni reklamaga ishonmasdan, ko‘r-ko‘rona va o‘z so‘rovlaringizda tanlash uchun yaxshi joy. Reytingni yo‘nalish sifatida oling, 30 daqiqalik jadval bilan tasdiqlang, maxfiy ma’lumotni yozmang. AI’ni marketingga joriy qilishda yordam kerak bo‘lsa, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [AI vositalari taqqoslash: biznes uchun qaysi biri qaysi vazifaga](/blog/ai-vositalari-taqqoslash/)
- [ChatGPT yoki Gemini: biznes uchun qaysi AI](/blog/chatgpt-yoki-gemini/)
- [OpenRouter nima: yuzlab AI modelga bitta API, narx va komissiya](/blog/openrouter-biznes-uchun/)
