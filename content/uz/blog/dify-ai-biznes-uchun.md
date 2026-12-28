---
title: Dify AI nima: narxi, self-host va xodimlar uchun bilim bazasi
description: Dify AI nima, 2026-yil dekabr holatiga narxi, bulut va self-host farqi, hujjatlar asosidagi yordamchi uchun tayyor prompt va hisob-kitob namunasi.
date: 2026-12-11
slug: dify-ai-biznes-uchun
type: article
tags: Dify, AI agent, RAG, bilim bazasi, avtomatlashtirish
key: dify-ai-biznes-uchun
rubric: biznes
---

Dify AI — bu o‘z hujjatlaringiz asosida AI-ilovalar, chatbot va agentlar yig‘adigan ochiq kodli platforma. Ilovani kod yozmasdan vizual sxema orqali yig‘asiz, so‘ng uni veb-sahifa yoki API sifatida ulaysiz. Bulutda tayyor ishlatish ham, o‘z serveringizga o‘rnatish ham mumkin. Ammo sozlash uchun texnik odam kerak bo‘ladi.

## Dify AI platform nima va kim yaratgan

Dify — LangGenius kompaniyasi ishlab chiqqan ochiq kodli platforma. Rasmiy hujjatlarda u agentlar, agentli ish jarayonlari (workflow) va o‘z ma’lumotlaringizga tayanadigan chatbotlarni yig‘ish vositasi sifatida tasvirlanadi. Tayyor ilovani veb-sahifa yoki API orqali boshqa tizimga ulash mumkin ([docs.dify.ai](https://docs.dify.ai/en/introduction)).

Oddiy tilda: ChatGPT’ga hujjat yuklab savol berish bitta suhbat uchun yaxshi. Dify esa shu g‘oyani **doimiy ishlaydigan xizmatga** aylantiradi: hujjatlar bir marta yuklanadi, yordamchi esa xodimlar yoki mijozlar uchun har kuni javob beradi.

Dify’ning uchta asosiy g‘ishti bor:

- **Bilim bazasi (RAG).** Hujjatlaringiz bo‘laklarga bo‘linadi, savol kelganda eng mos bo‘laklar topiladi va model faqat shularga tayanib javob yozadi.
- **Workflow.** Qadamlar zanjiri: kiruvchi savol, tasniflash, qidiruv, model, natijani formatlash.
- **Agent.** Model vositalarni (qidiruv, kalkulyator, API) o‘zi tanlab chaqiradi. Umumiy tushuncha uchun [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/) maqolasiga qarang.

## Dify AI narxi: 2026-yil dekabr holatiga

Dify bulut versiyasi uchun [rasmiy narxlar sahifasida](https://dify.ai/pricing) quyidagi rejalar ko‘rsatilgan (2026-yil dekabr holatiga; to‘lashdan oldin sahifani qayta tekshiring):

| Reja | Narx | Oyiga xabar kreditlari | A’zolar | Ilovalar | Bilim hujjatlari |
|---|---|---|---|---|---|
| Sandbox | bepul | 200 (bir martalik) | 1 | 5 | 50 |
| Professional | $590 / yil (workspace uchun) | 5 000 | 3 | 50 | 500 |
| Team | $1 590 / yil | 10 000 | 50 | 200 | 1 000 |
| Community (self-host) | bepul | — | bitta workspace | — | — |
| Enterprise | kelishuv asosida | — | — | — | — |

Professional rejani oyga bo‘lsak, taxminan $49 chiqadi. Sahifada oylik to‘lov tugmasi bor, lekin oylik narx yozilmagan; yillik to‘lov 17 foiz tejaydi deyiladi. Muhim nuqta: reja narxi faqat Dify platformasi uchun. Siz ulaydigan model (OpenAI, Anthropic, Google va boshqalar) uchun alohida to‘laysiz yoki platforma kreditlaridan foydalanasiz.

## Dify AI open source: GitHub va litsenziya

Dify AI open source degani — kod GitHub’da ochiq va uni o‘z serveringizga o‘rnatish mumkin. Biroq litsenziya oddiy Apache 2.0 emas, **o‘zgartirilgan Apache 2.0** ([litsenziya matni](https://github.com/langgenius/dify/blob/main/LICENSE)). Biznes egasi uchun ikki shart muhim:

1. Boshqa kompaniyalarga ko‘p ijarachili (multi-tenant) xizmat sifatida sotish uchun Dify’dan yozma ruxsat kerak. Ijarachi — bitta workspace.
2. Dify veb-interfeysidan foydalansangiz, logotip va mualliflik belgisini olib tashlash yoki o‘zgartirish mumkin emas.

O‘z kompaniyangiz ichida foydalanish uchun bu odatda to‘siq emas. Agentlik bo‘lib mijozlarga “o‘zimizning AI-platforma” sifatida sotmoqchi bo‘lsangiz, avval litsenziyani yurist bilan ko‘rib chiqing.

## Dify AI login va download: qayerdan boshlash

Dify AI download degan so‘rov aslida ikki yo‘lga bo‘linadi:

- **Bulut (login).** dify.ai’da ro‘yxatdan o‘tasiz, Sandbox rejasi bilan sinaysiz. O‘rnatish kerak emas, hammasi brauzerda.
- **Self-host.** Kodni GitHub’dan olib, Docker orqali o‘z serveringizga o‘rnatasiz. Buning uchun Linux serveri, Docker va shu server xavfsizligini kuzatadigan odam kerak.

Egasi uchun qoida: avval bulut Sandbox’da bitta kichik ilovani yig‘ing. Foyda ko‘rsangiz, keyin self-host haqida o‘ylang. O‘zbekistondan platformaga kirish va xalqaro karta bilan to‘lash imkoniyatini hisobingizni ochishdan oldin o‘zingiz tekshiring; bu masalada ishonchli va’da bera olmaymiz.

## Dify AI agent bilan 3 ta amaliy vazifa

### 1. Xodimlar uchun bilim bazasi yordamchisi

Vazifa: yangi xodim reglament, narxlar jadvali va ichki qoidalarni o‘qib chiqmaydi, ustozlarning vaqtini oladi.

Qadamlar: PDF va Word hujjatlarni bilim bazasiga yuklang, ilova turi sifatida chatbot tanlang, tizim ko‘rsatmasiga quyidagini yozing:

```
Sen kompaniyamizning ichki yordamchisisan. Faqat ulangan hujjatlardagi
ma’lumotga tayanib javob ber. Javobda qaysi hujjat va bo‘limdan
olganingni ko‘rsat. Agar hujjatda javob bo‘lmasa, "Bu haqda hujjatda
yozilmagan, rahbarga murojaat qiling" de. Taxmin qilma.
```

Shartli misol: 15 xodim kuniga o‘rtacha 3 ta savol beradi, har bir savolga hamkasb 3 daqiqa sarflaydi. Bu kuniga 15 × 3 × 3 = 135 daqiqa, ya’ni taxminan 2,3 soat. Yordamchi savollarning yarmini yopsa, kuniga bir soatdan ko‘p vaqt bo‘shaydi. Bu hisob — taxmin; o‘zingizning haqiqiy savollar sonini bir hafta sanab ko‘ring.

### 2. Lidni saralovchi bot

Vazifa: reklamadan kelgan murojaatlardan jiddiylarini ajratish. Workflow: forma yoki chat matni kiradi, model uni “issiq / iliq / sovuq” deb tasniflaydi va qisqa sabab yozadi, keyin natija CRM yoki Telegram’ga ketadi. Tasniflash prompti:

```
Quyidagi murojaatni tasnifla. Chiqish — JSON:
{"daraja": "issiq|iliq|sovuq", "sabab": "...", "keyingi_qadam": "..."}
Issiq: narx yoki sana so‘ragan, byudjetni aytgan. Sovuq: faqat
"qiziq edi" deb yozgan. Murojaat: {{matn}}
```

Lid turlari haqida [issiq, iliq va sovuq lidlar](/blog/issiq-iliq-sovuq-lidlar/) maqolasida, saralash mezonlari haqida [sifatli lid: MQL va SQL](/blog/sifatli-lid/) maqolasida yozganmiz. Botni formadan CRM’ga ulash uchun [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/) ro‘yxatiga qarang.

### 3. Hisobot generatori

Vazifa: haftalik raqamlarni (reklama xarajati, lidlar, sotuvlar) odam o‘qiydigan qisqa xulosaga aylantirish. Workflow jadvalni oladi, model ikki qatorli xulosa va uchta tavsiya yozadi. Muhim qoida: modelga hisoblashni topshirmang. Hisoblashni kod yoki jadval bajarsin, model faqat matn yozsin.

## Level Marketing tajribasi: AI’ni jarayonga ulash

Level Marketing — Toshkentdagi 3 yillik marketing agentligi; 25 dan ortiq mutaxassis (targetolog, SMM, video, analitika) 200 dan ortiq loyihada ishlagan va Meta reklama kabinetlarida $700 000 dan ortiq byudjetni boshqargan. Shu tajribadan bitta aniq xulosa: AI vositasi o‘zi natija bermaydi, uni mavjud jarayonga qo‘yish natija beradi.

Biz o‘zimizning taxminan 3 000 ta reklama videosini matnga aylantirib, hook rate, hold rate va lid narxini solishtirganmiz. Bunday tahlilni qo‘lda qilish imkonsiz edi; uni hajm va tizim hal qildi. Dify’ga ham shu mantiq tegishli: avval qaysi savol yoki vazifa har kuni takrorlanishini aniqlang, keyin platforma tanlang.

Bizning CRM’imizda AI-yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi. Qoida shu yerda ham o‘sha: bot lidni “kuzatadi”, lekin 30 daqiqa ichida javob berish — odamning ishi. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lead-forma reklamalari) ta’lim sohasida $1,59, klinikalarda $0,49; bu reklama raqamlari, sotuv emas. Lid arzon bo‘lsa-yu, unga kech javob berilsa, platformaning hech bir imkoniyati qutqarmaydi.

| Vazifa | Dify’dan oldin | Biz tavsiya qiladigan tartib |
|---|---|---|
| Bilim bazasi | Savollarni bir hafta sanash | 10–20 ta eng ko‘p so‘raladigan savolga javob yozish |
| Lid saralash | Issiq lid mezonini yozish | Mezonni qo‘lda 50 ta lidda sinash |
| Hisobot | Qaysi raqam muhimligini tanlash | Hisoblashni jadvalda qoldirish |

Agar reklamangiz lidlarni olib kelsa, lekin ularni qayta ishlash tizimi bo‘lmasa, [bepul audit](/ariza/) uchun yozing: voronkani birga ko‘rib chiqamiz.

## Dify AI’ni kim sozlashi kerak

Dify “kodsiz” deyiladi, lekin bu yarim haqiqat. Sandbox’da oddiy chatbot yig‘ish bir kunlik ish. Self-host, hujjatlarni to‘g‘ri bo‘laklash, ruxsatlar, zaxira nusxa va yangilanishlar esa dasturchi yoki texnik mutaxassis ishi. Rollar bo‘yicha:

| Vazifa | Kim qiladi |
|---|---|
| Hujjatlarni tayyorlash va javoblarni tekshirish | Biznes egasi yoki bo‘lim boshlig‘i |
| Prompt va workflow yig‘ish | Avtomatlashtirish mutaxassisi |
| Server, Docker, zaxira, xavfsizlik | Dasturchi / DevOps |
| Natijani haftalik tekshirish | Mas’ul xodim |

Kodsiz vositalar bo‘yicha boshqa yo‘l kerak bo‘lsa, [n8n nima](/blog/n8n-biznes-uchun/), [Botpress nima](/blog/botpress-biznes-uchun/) va [AI agent yaratish](/blog/ai-agent-yaratish/) maqolalarini ko‘ring.

## Maxfiylik va cheklovlar

- **Bulutda** hujjatlaringiz Dify va siz tanlagan model provayderi orqali o‘tadi. Shartnomalar, mijozlar bazasi va narx siyosatini yuklashdan oldin ularning ma’lumot siyosatini o‘qing.
- **Self-host** hujjatlarni o‘z serveringizda saqlaydi, lekin model API’ga so‘rovlar baribir tashqariga ketadi, agar lokal modelni o‘zingiz ulamasangiz. Buning uchun [lokal AI modellar](/blog/lokal-ai-modellar/) maqolasiga qarang.
- **O‘zbek tili.** Javob sifati Dify’ga emas, tanlangan modelga bog‘liq. Rus va ingliz tilida odatda yaxshi, o‘zbekcha uchun o‘z hujjatlaringiz bilan sinab ko‘ring ([o‘zbek tilidagi AI xizmatlar](/blog/ozbek-tilidagi-ai-xizmatlar/)).
- **Xato javoblar.** RAG gallyutsinatsiyani yo‘q qilmaydi, faqat kamaytiradi. Narx, muddat, dori dozasi kabi javoblarni odam tasdiqlashi kerak.
- **Eskirgan hujjat.** Bilim bazasi o‘zi yangilanmaydi. Narx o‘zgarsa, hujjatni almashtirmaguncha bot eski narxni aytadi.

## Dify AI kimga kerak va kimga kerak emas

| Vaziyat | Xulosa |
|---|---|
| 10+ xodim, ichki hujjatlar ko‘p, savollar takrorlanadi | Mos, avval bulut Sandbox |
| Texnik mutaxassisingiz bor, ma’lumot tashqariga chiqmasligi kerak | Mos, self-host |
| Bitta oddiy FAQ-bot kerak | Kuchli vosita ortiqcha; Botpress yoki tayyor Telegram-bot yetadi |
| Texnik odam yo‘q va vaqt ham yo‘q | Hozircha kerak emas, avval jarayonni tartibga soling |

## Savol-javob

### Dify AI bepulmi?

Qisman. Bulutda Sandbox rejasi bepul, ammo 200 ta xabar krediti bir martalik. Self-host Community nusxasi uchun platforma haqi yo‘q, lekin server va model API xarajati sizniki (2026-yil dekabr holatiga).

### Dify AI bilan o‘zbek tilida bot qurish mumkinmi?

Platforma o‘zi tilni cheklamaydi, javob tilini tanlangan model belgilaydi. Bot o‘zbekcha tushunishini 20–30 ta haqiqiy savol bilan o‘zingiz sinab ko‘ring.

### Dify AI va n8n farqi nima?

n8n asosan tizimlarni bog‘lovchi avtomatlashtirish vositasi (masalan, lid formadan CRM’ga). Dify esa AI-ilova va bilim bazasi quradi. Ko‘pincha ikkalasi birga ishlatiladi: n8n lidni oladi, Dify matnni tahlil qiladi.

### Dify AI’ni dasturchisiz o‘rnatsa bo‘ladimi?

Bulut versiyasini ha. Self-host uchun Docker va server bilimi kerak, dasturchisiz xavfsizlik va zaxira nusxa xavf tug‘diradi.

## Xulosa

Dify AI hujjatlaringiz asosida ishlaydigan yordamchi yoki saralovchi bot yig‘ishning qulay yo‘li, lekin u sehrli tugma emas: hujjatlar tartibli, vazifa aniq va mas’ul odam belgilangan bo‘lishi kerak. Bitta takrorlanadigan vazifani tanlab, Sandbox’da sinab ko‘ring. Marketing va lidlar tomonini biz bilan tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yozing.

## Shu mavzuda yana

- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [Saytga AI chatbot: qachon foyda beradi va qanday sozlash kerak](/blog/sayt-uchun-ai-chatbot/)
