---
title: MCP protokoli nima: tuzilishi, ishlash tartibi va misol
description: MCP protokoli nima: Model Context Protocol qanday ishlaydi, host, klient, server, tools va resources, API’dan farqi va biznes uchun tayyor ulash jadvali.
date: 2026-12-25
slug: mcp-protokoli-nima
type: article
tags: mcp protokoli, model context protocol, ai agent, integratsiya
key: mcp-protokoli-nima
rubric: biznes
cohort: biz
---

MCP protokoli (Model Context Protocol) — AI ilovalarini tashqi ma’lumot va vositalarga bir xil usulda ulaydigan ochiq standart. U ilova bilan server qanday xabar almashishini belgilaydi: server qaysi amallarni taklif qilishi, ilova ularni qanday chaqirishi va natijani qanday olishi oldindan kelishilgan. Shu tufayli bitta ulagich turli AI ilovalarida ishlayveradi.

## MCP protokoli qanday tuzilgan

Protokol klient-server arxitekturasida ishlaydi. [Rasmiy arxitektura hujjati](https://modelcontextprotocol.io/docs/learn/architecture) uch ishtirokchini ajratadi:

- **Host** — siz ishlatadigan AI ilovasi (masalan, Claude yoki kod muharriri);
- **Klient** — host ichidagi qism, har bir server bilan alohida aloqa ushlaydi;
- **Server** — ma’lumot va amallarni taqdim etadigan dastur.

Xabarlar JSON-RPC 2.0 formatida yuriladi. Transport ikki xil: kompyuterning o‘zida ishlaydigan server uchun **stdio**, internetdagi server uchun **Streamable HTTP**. Masofaviy serverlarda kirish huquqi uchun OAuth tavsiya etiladi.

## Server nima taklif qiladi: tools, resources, prompts

Server uch turdagi narsani e’lon qiladi va ilova ro‘yxatni so‘rab oladi:

| Element | Nima qiladi | Do‘kon misoli (shartli) | Kim tanlaydi |
|---|---|---|---|
| Tools | Amal bajaradi | Buyurtma yaratish, qoldiqni tekshirish | AI modeli |
| Resources | Ma’lumot beradi | Narxlar ro‘yxati, mahsulot kartasi | Ilova yoki foydalanuvchi |
| Prompts | Tayyor so‘rov qolipi | «Mijozga taklif yozish» | Foydalanuvchi |

Muhim tomoni: ro‘yxat dinamik. Serverga yangi amal qo‘shilsa, ilova uni o‘zi topadi, qayta dasturlash shart emas.

## MCP protokoli ishlash tartibi: bitta so‘rov misolida

So‘rov besh qadamda bajariladi. Shartli misol: o‘quv markazi rahbari AI chatda «kecha kelgan arizalardan nechtasiga qo‘ng‘iroq qilinmadi?» deb yozdi.

1. **Ulanish.** Host ichidagi klient CRM serveri qaysi imkoniyatlarni qo‘llashini so‘raydi.
2. **Ro‘yxat.** Server amallarni qaytaradi: masalan, «arizalarni olish» va «qo‘ng‘iroqlar tarixini olish», har birining tavsifi va qabul qiladigan maydonlari bilan.
3. **Tanlov.** Model savolga qarab kerakli amalni va sanani tanlaydi.
4. **Chaqiruv.** Klient serverga amalni bajarish so‘rovini yuboradi, server CRM’ning o‘z API’siga murojaat qiladi.
5. **Javob.** Natija modelga qaytadi va u rahbarga oddiy tilda hisobot yozadi.

Bu yerda eng zaif joy uchinchi qadam. Amal nomi va tavsifi noaniq bo‘lsa, model noto‘g‘ri vositani tanlaydi. Shuning uchun server yozayotgan dasturchidan har bir amalni bir gapda, sizning atamalaringiz bilan tasvirlashni so‘rang: «ariza», «sifatli lid», «bekor qilingan» degan so‘zlar kompaniyada nimani anglatishi yozib qo‘yilsin.

## MCP va API farqi

API har bir tizimning o‘z qoidalari bilan ishlaydi, MCP esa shu API ustiga AI tushunadigan umumiy qatlam qo‘yadi. Ya’ni CRM’ning API’si o‘zgarmaydi: MCP server uni chaqiradi va amallarni nom hamda tavsif bilan AI’ga ko‘rsatadi.

| Savol | Oddiy API integratsiya | MCP |
|---|---|---|
| Kim chaqiradi | Dasturchi yozgan kod | AI modeli vazifaga qarab |
| Qayta ishlatish | Har ilovaga alohida | Bitta server, ko‘p klient |
| Qachon ma’qul | Qat’iy takrorlanadigan jarayon | Erkin so‘rov, turli savollar |

Har kuni bir xil yuradigan jarayon (lid formadan CRM’ga tushishi) uchun oddiy integratsiya yoki avtomatlashtirish yetarli. MCP «o‘tgan haftadagi qaysi lidlarga qo‘ng‘iroq qilinmagan?» kabi o‘zgaruvchan savollarda foydali.

## Level Marketing tajribasi: protokoldan oldin jarayon

Biz — Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz, 50 dan ortiq loyiha bajarganmiz. AI vositalarini o‘z ishimizda ham qo‘llaymiz: CRM’imizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadi.

Shundan kelib chiqib maslahatimiz: ulagichni tanlashdan oldin AI’dan qaysi savolga javob olmoqchi ekaningizni yozib qo‘ying. Bizda lidga javob berish muddati 30 daqiqa ichida — bunday aniq qoida bo‘lsa, AI’ga «muddatdan o‘tgan lidlarni ko‘rsat» deb so‘rash mumkin. Qoida yo‘q bo‘lsa, protokol ham yordam bermaydi: tekshiradigan mezonning o‘zi yo‘q.

Reklama kabinetlarimiz bo‘yicha lid-forma narxi o‘rtacha ta’limda $1,59, tibbiyotda $0,49 atrofida. Bu reklama ko‘rsatkichi, sotuv emas, ammo lidlar oqimi katta bo‘lgan joyda ularni qo‘lda kuzatish qiyinlashadi. Jarayoningizni birga ko‘rib chiqamiz: [bepul auditga ariza qoldiring](/ariza/).

## Biznes uchun MCP: qachon kerak, qachon yo‘q

MCP xodim AI bilan suhbatda ichki ma’lumotdan tez-tez so‘rasa kerak bo‘ladi. Quyidagi jadval bilan tekshiring:

| Vaziyat | Tavsiya |
|---|---|
| Rahbar har kuni CRM’dan turli savol so‘raydi | MCP, faqat o‘qish huquqi bilan |
| Forma to‘ldirilsa, Telegram’ga xabar borsin | Oddiy avtomatlashtirish |
| AI buyurtma yoki to‘lovni o‘zgartirsin | Har amalga inson tasdig‘i |
| Ma’lumot bitta Excel faylda, oyda bir marta kerak | Faylni chatga yuklash kifoya |

Xavfsizlik bo‘yicha [protokol spetsifikatsiyasi](https://modelcontextprotocol.io/specification) foydalanuvchi roziligi va har bir vosita chaqirilishi nazoratini talab qiladi. Noma’lum manbadan server o‘rnatmang: u kompyuteringizda kod bajarishi mumkin. Ulash bosqichlari va CRM misollari [MCP server haqidagi maqolada](/blog/mcp-server-nima/) batafsil.

## Dasturchiga topshiriq namunasi

MCP server buyurtma qilayotganda quyidagi shablonni to‘ldiring. U ishning hajmi va xavfini oldindan ko‘rsatadi.

| Band | Namuna (shartli) |
|---|---|
| Qaysi tizim | CRM va Google Sheets |
| Kim ishlatadi | Rahbar va sotuv bo‘limi boshlig‘i |
| Ruxsat | Faqat o‘qish |
| Kerakli amallar | Arizalar ro‘yxati, qo‘ng‘iroqlar tarixi, oylik reja |
| Ko‘rinmasligi kerak | Pasport, to‘lov va boshqa shaxsiy maydonlar |
| Jurnal | Kim, qachon, qaysi amalni chaqirgani saqlansin |
| Qabul sinovi | 10 ta savol, javoblar CRM hisoboti bilan bir xil chiqsin |

Narxni so‘rashda uch qismni alohida ayttiring: serverni yozish, uni joylashtirish va oyma-oy qo‘llab-quvvatlash. CRM yangilanganda ulagich buzilishi mumkin, shuning uchun uni kim tuzatishi shartnomada yozilsin.

## MCP protokolini kim rivojlantiradi

Protokolni Anthropic 2024-yil noyabrida [ochiq standart sifatida e’lon qilgan](https://www.anthropic.com/news/model-context-protocol), 2025-yil dekabrida esa uni Linux Foundation huzuridagi Agentic AI Foundation’ga [topshirgan](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation). Spetsifikatsiya yangilanib turadi, shu sabab dasturchidan qaysi versiyani qo‘llashini so‘rang.

## Savol-javob

### MCP protokoli bepulmi?
Protokolning o‘zi ochiq va bepul. Pul AI ilovasi obunasiga, server joylashtirishga, ulanadigan xizmat tarifiga va dasturchi ishiga ketadi.

### MCP faqat Claude uchunmi?
Yo‘q. Rasmiy sayt qo‘llaydigan ilovalar orasida Claude, ChatGPT va Visual Studio Code’ni ko‘rsatadi. Har bir ilovada imkoniyatlar va tarif farq qilishi mumkin.

### MCP server yozish uchun nima kerak?
Dasturlash bilimi va rasmiy SDK. Tayyor serveri bor xizmatlar uchun esa sozlamada manzilni kiritib, ruxsat berish kifoya bo‘lishi mumkin.

### MCP va AI agent bir xilmi?
Yo‘q. Agent — vazifani qadamlab bajaradigan tizim, MCP — unga asboblarni ulaydigan qoida. Batafsil: [AI-agent nima](/blog/ai-agent-nima/).

## Xulosa

MCP — AI bilan biznes tizimlari o‘rtasidagi umumiy «til». Avval bitta aniq savolni tanlang, faqat o‘qish huquqi bilan sinang va natijani odam tekshirsin. Lid va sotuv jarayonida qayerdan boshlashni bilmasangiz, bepul auditga yozilib, birga ko‘rib chiqaylik.

## Shu mavzuda yana

- [MCP server nima: AI’ni CRM va Sheets’ga ulash, xavfsizlik](/blog/mcp-server-nima/)
- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
- [AI chatbot nima: qanday ishlaydi va biznesda qayerda kerak](/blog/chatbot-nima/)
