---
title: Langflow nima: AI agent quruvchi, o‘rnatish va haqiqiy xarajat
description: Langflow nima, flow degani nima, Langflow Desktop, GitHub, MCP va n8n, Dify bilan farqi. 3 ta biznes vazifa, tayyor ko‘rsatma va oylik xarajat hisobi (shartli).
date: 2026-12-12
slug: langflow-biznes-uchun
type: article
tags: Langflow, AI agent, RAG, chatbot, vizual konstruktor
key: langflow-biznes-uchun
rubric: biznes
---

Langflow — bu AI agent va chatbotlarni ekranda bloklarni chiziq bilan ulab quradigan ochiq kodli vizual konstruktor. Rasmiy GitHub sahifasiga ko‘ra u MIT litsenziyasida, Python asosida ishlaydi va tayyor oqimni API yoki MCP-server sifatida chiqarish mumkin. Dastur bepul, lekin haqiqiy xarajat modelga to‘lov, server va dasturchi vaqtidan iborat: quyida shartli hisob bor.

## Langflow nima va kim yaratgan

Langflow — «agentlar va ish oqimlarini qurish va joylash platformasi», deb yozadi uni rasmiy GitHub sahifasi. Repozitoriy langflow-ai tashkilotiga tegishli; qaysi kompaniya qo‘llab-quvvatlashini o‘qigan sahifalarimiz aniq aytmaydi, shuning uchun uni taxmin qilmaymiz. Siz uchun muhimi: kod ochiq, litsenziya MIT, ya’ni savdoda ishlatish mumkin.

Langflow muharriri Flowise’ga o‘xshaydi: chap tomonda komponentlar (model, hujjatlar, xotira, vosita), o‘rtada ularni ulaydigan maydon. Flowise 2026-yil dekabr holatiga arxivlangan, bu haqda [Flowise nima](/blog/flowise-biznes-uchun/) maqolamizda yozdik; shu sababli Langflow ko‘pchilikning tanlovi bo‘lmoqda.

## Flow nima: oddiy so‘zlar bilan

Flow (oqim) — vazifa qadamlarining chizmasi. Rasmiy hujjatda flow «ilova ish jarayonining funksional ko‘rinishi» deb ta’riflanadi. Oddiy so‘zlar bilan: «foydalanuvchi savol yozdi → tizim narx ro‘yxatidan mos joyni topdi → model shu joyga tayanib javob yozdi → javob foydalanuvchiga qaytdi». Har bir qadam — «komponent» (blok): kirish, chiqish, til modeli, hujjat bazasi, agent.

Egasi uchun xulosa: flow — bu kod emas, jarayon chizmasi. Uni siz tushuna olasiz va dasturchi bilan bitta chizma ustida gaplasha olasiz. Lekin ishga tushirish, himoya va kuzatuv hali ham texnik ish.

## Langflow desktop, github, download: qanday boshlanadi

Rasmiy GitHub’da uch yo‘l ko‘rsatilgan:

| Yo‘l | Nima kerak | Kimga mos |
|---|---|---|
| Langflow Desktop | Windows yoki macOS, o‘rnatuvchi dastur; Python’ni o‘zingiz o‘rnatmaysiz | Sinash, bitta kompyuterda prototip |
| Python va uv | Python 3.11–3.14, `uv pip install langflow -U`, so‘ng `uv run langflow run`; manzil 127.0.0.1:7860 | Dasturchi, server |
| Docker | `langflowai/langflow:latest` tasviri, 7860 port | Serverda doimiy ishlatish |

Yuklab olish uchun rasmiy sayt langflow.org ichida «Download» tugmasi desktop sahifasiga olib boradi; boshqa saytlardan «langflow download» bo‘yicha fayl yuklamang. Hujjatlar docs.langflow.org manzilida (langflow docs).

### Bulut varianti

Rasmiy saytda «bepul bulutli hisob» ochish taklif qilinadi (OSS va Cloud bir xil Langflow deb yozilgan), lekin sahifada narxlar jadvali yo‘q. Shuning uchun pullik rejalar haqida summa keltirmaymiz: kerak bo‘lsa, saytda o‘zingiz tekshiring. Mijoz ma’lumotlarini bulutga yuklashdan oldin quyidagi xavfsizlik bo‘limini o‘qing.

## Langflow MCP: nima uchun kerak

MCP — AI dasturlarini tashqi vositalarga ulaydigan standart. Langflow hujjati ikki tomonni aytadi: Langflow’ni MCP-server sifatida chiqarish (oqim boshqa dasturlar uchun «vosita» bo‘ladi) va tashqi MCP-serverlarga ulanish. Oddiy egasi uchun amaliy ma’no: bir marta qurilgan «narxni hisoblash» oqimini turli AI yordamchilar chaqira oladi. Birinchi loyihada bu shart emas.

## 3 ta biznes vazifa

### 1. Narx ro‘yxati va FAQ bo‘yicha bot

Qadamlar: narx ro‘yxati, yetkazib berish va to‘lov shartlarini bitta hujjatga yig‘ing; Langflow’da «hujjat → bo‘laklarga bo‘lish → vektor bazasi → model» oqimini quring (tayyor RAG shablonlari bor). Tizim ko‘rsatmasi namunasi: «Sen Toshkentdagi [do‘kon nomi] yordamchisisan. Faqat berilgan hujjat asosida javob ber. Hujjatda javob bo‘lmasa, ‘Menejer sizga qo‘ng‘iroq qiladi’ deb yoz va telefon raqamini so‘ra. Narxni hech qachon taxmin qilma.» Saytga qo‘yish: [saytga AI chatbot](/blog/sayt-uchun-ai-chatbot/).

### 2. Lidni saralovchi agent

Agent mijozning birinchi xabarini o‘qiydi va uchta savol beradi: nima kerak, qancha miqdor, qachongacha. Ko‘rsatma: «3 ta savolga javob olgach, JSON qaytar: {ism, telefon, ehtiyoj, byudjet, shoshilinchlik: yuqori/o‘rta/past}. Javobni o‘ylab topma.» Chiqqan JSON’ni [n8n](/blog/n8n-biznes-uchun/) orqali CRM’ga yozish mumkin.

### 3. Ichki bilim qidiruvi

Xodimlar uchun: qoidalar, skriptlar, yo‘riqnomalarni yuklang va bot «qaytarish qoidasi qanday?» kabi savollarga hujjat bandini ko‘rsatib javob bersin. Muhim qoida: bot har javobda manba bo‘lagini ko‘rsatsin, shunda xato tez topiladi. Muqobil: [Dify](/blog/dify-ai-biznes-uchun/) aynan shu vazifaga ko‘proq moslashgan.

## Level Marketing tajribasi: botni ham reklama kabi A nuqtadan B nuqtaga o‘lchang

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, jamoada 25+ mutaxassis, 200 dan ortiq loyiha. Agentlik ish tartibimiz 6 qadamdan iborat: brif va A nuqta → strategiya (reja va fakt) → kontent → ishga tushirish → optimallashtirish → hisobot va B nuqta. Bu tartib Langflow loyihasiga ham to‘g‘ri keladi.

Birinchi qadam: bot nimani o‘zgartirishi kerak? Masalan, A nuqta — «lidga javob 2 soatda», B nuqta — «30 daqiqada». Biz mijozga 30 daqiqada javob berishni qoida qilganmiz, shuning uchun bot uchun ham shu raqam o‘lchovga aylanadi. Maqsad bo‘lmasa, chiroyli oqim ham foydasiz.

Ikkinchi: ma’lumot bilan ishlang. Biz o‘z reklama videolarimizdan taxminan 3 000 tasini matnga aylantirib, hook rate, hold rate va lid narxini solishtirganmiz; xulosalar tuyg‘uga emas, jadvalga tayanadi. Botda ham xuddi shunday: 20–30 ta haqiqiy mijoz savolini yig‘ing, har bir savol uchun «to‘g‘ri javob» yozing va oqim o‘zgargandan keyin shu ro‘yxatda tekshiring.

Uchinchi: bot lidni «yo‘qotmasin». O‘z CRM’imizda AI yordamchi qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi; sizning botingiz ham javob topilmaganda odamga yo‘naltirsin, jim qolmasin. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi ta’limda $1.59, tibbiyotda $0.49 (Meta lead-forma, 2026-yil noyabrgacha), shuning uchun bir lidni yo‘qotish pulni yo‘qotishdir.

Bot va avtomatlashtirish bo‘yicha fikr kerak bo‘lsa, [bepul audit uchun ariza qoldiring](/ariza/).

## Birinchi loyiha uchun 2 haftalik reja

- **1–2-kun:** vazifani bitta jumlada yozing («narx va yetkazib berish bo‘yicha savollarga javob berish») va muvaffaqiyat o‘lchovini belgilang (masalan, 20 savoldan 17 tasiga to‘g‘ri javob).
- **3–4-kun:** hujjatni tayyorlang: eski narxlar, takrorlar, ziddiyatlarni olib tashlang. Bot hujjatdan ortiq aqlli bo‘lmaydi.
- **5–8-kun:** Desktop’da oqimni yig‘ing va 20–30 haqiqiy savol bilan sinang. Xato javoblarni jadvalga yozing.
- **9–11-kun:** ko‘rsatmani aniqlashtiring, «bilmasam menejerga yo‘naltir» qoidasini qo‘shing.
- **12–14-kun:** yopiq guruhda 3–5 xodimga bering va javoblarni qo‘lda tekshiring. Faqat shundan keyin mijozlarga oching.

Shu rejaning eng qimmat qismi — hujjatni tozalash, texnik sozlash emas.

## Langflow xarajati: haqiqatda nimaga pul ketadi

Langflow o‘zi bepul, lekin ishlaydigan bot uchun uch qism to‘lanadi. Quyidagi sonlar shartli misol, o‘z narxlaringizni almashtiring.

| Qism | Shartli hisob | Oyiga |
|---|---|---|
| Model API (FAQ bot) | 1 000 savol × 2 000 kirish token = 2 mln × $1/mln = $2; 1 000 × 200 chiqish token = 0,2 mln × $4/mln = $0,8 | ≈ $2,8 |
| Server (VPS) | arzon tarif | ≈ $10–20 |
| Dasturchi vaqti | boshlang‘ich sozlash 20–40 soat, keyin oyiga 2–4 soat | bir martalik + qo‘llab-quvvatlash |

Xulosa: model uchun to‘lov odatda kichik, asosiy xarajat — odam vaqti va xavfsizlik. Token va xarajat nazorati haqida: [AI API biznes uchun](/blog/ai-api-biznes-uchun/).

## Langflow vs n8n, Dify va Flowise

Neytral mezonlar bo‘yicha (2026-yil dekabr, har birining rasmiy sahifasini tekshiring):

| Mezon | Langflow | [n8n](/blog/n8n-biznes-uchun/) | [Dify](/blog/dify-ai-biznes-uchun/) | [Flowise](/blog/flowise-biznes-uchun/) |
|---|---|---|---|---|
| Asosiy vazifa | AI agent va RAG oqimlari | Jarayonlarni ulash va avtomatlashtirish | Bot va bilim bazasi | AI chatbot qurish |
| Holati | Faol | Faol | Faol | Arxivlangan |
| Litsenziya | MIT | maqolaga qarang | maqolaga qarang | Apache 2.0 |
| Kimga mos | Texnik jamoa | Ariza → CRM ulaydiganlar | Xodimlar uchun yordamchi | Faqat mavjud botni qo‘llash |

Oddiy qoida: «ariza kelsa CRM’ga yozilsin» — n8n; «xodimlar hujjatdan so‘rasin» — Dify; «agentni o‘zimiz moslashtiramiz» va Python bilimi bor — Langflow.

## Cheklovlar va xavfsizlik

Birinchi: Langflow dasturchi vositasi, to‘liq «ofis dasturi» emas. Serverda ishlatsangiz, himoya sizning zimmangizda. Rasmiy README’ga ko‘ra rasmiy Docker tasvirlari autentifikatsiyani talab qiladi va `LANGFLOW_SUPERUSER_PASSWORD` ni ishga tushirishdan oldin belgilash kerak; tarmoqqa ochishdan avval parolni o‘rnating, HTTPS va zaxira nusxani sozlang.

Ikkinchi: mijoz telefon raqami va yozishmalari modelga ketadi. Model provayderining ma’lumotdan foydalanish shartlarini o‘qing va hujjatga ortiqcha shaxsiy ma’lumot qo‘shmang. Uchinchi: o‘zbek tilida javob sifati modelga bog‘liq, oldin o‘z savollaringizda sinang. Ishonchsiz joyda bot «bilmayman, menejer bog‘lanadi» desin; AI xatolari haqida [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/).

## Savol-javob

### Langflow bepulmi?

Ochiq kod (MIT) bepul, Desktop ham bepul yuklanadi. Pul model API, server va ish vaqtiga ketadi. Bulut variantida narxlar jadvalini rasmiy saytda tekshiring.

### Langflow va n8n farqi nima?

Langflow AI agent va RAG oqimlarini qurishga, n8n esa dasturlar o‘rtasidagi jarayonlarni (ariza → CRM → xabar) ulashga mo‘ljallangan. Ko‘pincha ikkalasi birga ishlatiladi.

### Dasturchisiz Langflow’dan foydalansa bo‘ladimi?

Prototipni Desktop’da o‘zingiz yig‘ishingiz mumkin, lekin serverda doimiy ishlatish, himoya va xatolarni tuzatish uchun texnik odam kerak.

### O‘zbekistondan ishlaydimi?

Dasturni o‘zingiz o‘rnatasiz, shuning uchun u ishlaydi; lekin ulangan model provayderi (OpenAI va boshqalar) O‘zbekistondan mavjudligini va to‘lov usulini alohida tekshiring.

## Xulosa

Langflow — AI oqimini ko‘z bilan ko‘rib qurish uchun yaxshi vosita, ammo u egasiga emas, jamoaga mo‘ljallangan. Avval bitta aniq vazifa (FAQ bot) tanlang, haqiqiy savollarda sinang va natijani o‘lchang. Qaysi vosita sizning vazifangizga mosligini bilmasangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Flowise nima: loyiha arxivlandi, Langflow va boshqa tanlovlar](/blog/flowise-biznes-uchun/)
- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [Dify AI nima: narxi, self-host va xodimlar uchun bilim bazasi](/blog/dify-ai-biznes-uchun/)
