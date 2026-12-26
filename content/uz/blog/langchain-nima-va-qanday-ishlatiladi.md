---
title: LangChain nima va qanday ishlatiladi: kod va narx
description: LangChain nima: AI-agent quradigan ochiq kodli kutubxona, LangGraph va LangSmith farqi, o‘rnatish, kod namunasi va narxlar.
date: 2026-12-26
slug: langchain-nima-va-qanday-ishlatiladi
type: article
tags: langchain, ai agent, python, llm
key: langchain-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

LangChain — til modellari asosida AI-agent va ilovalar quradigan ochiq kodli kutubxona. U model, prompt, vositalar va oraliq qoidalarni (middleware) bitta tizimga yig‘adi. Dasturlashni, asosan Python yoki JavaScript’ni biladiganlar uchun mo‘ljallangan; tayyor tugma bosiladigan dastur emas.

## LangChain nima uchun kerak

LangChain modelni o‘z ma’lumot va vositalaringizga ulash uchun kerak. Model o‘zi faqat matn yozadi; agent esa jadvaldan narxni o‘qishi, kalendarni tekshirishi yoki hujjat qidirishi uchun unga vosita beriladi. [Rasmiy hujjat](https://docs.langchain.com/oss/python/langchain/overview) buni «agent = model + harness» formulasi bilan tushuntiradi: harness — model atrofidagi prompt, vosita va qoidalar. OpenAI, Anthropic, Google va boshqa provayderlar qo‘llab-quvvatlanadi. Model tushunchasi uchun [LLM haqida maqola](/blog/llm-katta-til-modeli-nima/) foydali.

## LangChain, LangGraph va LangSmith farqi

Uchtasi bir oilaga tegishli, ammo vazifasi boshqa.

| Nomi | Nima | Qachon kerak |
|---|---|---|
| LangChain | agent qurish uchun kutubxona | tez va moslashuvchan boshlash |
| LangGraph | past darajadagi orkestratsiya | qat’iy bosqichlar va agent birga |
| Deep Agents | ko‘proq tayyor imkoniyatli agent | uzun va murakkab topshiriqlar |
| LangSmith | kuzatish va baholash platformasi | xatoni topish, sifatni o‘lchash |

LangChain va LangGraph kodi ochiq; LangChain [MIT litsenziyasida](https://github.com/langchain-ai/langchain/blob/master/LICENSE) tarqatiladi. LangSmith esa alohida bulutli xizmat.

## Narxi

Kutubxonaning o‘zi bepul, pul model so‘rovlari va ixtiyoriy xizmatlarga ketadi. [LangChain narx sahifasi](https://www.langchain.com/pricing), 2026-yil dekabr holatiga, LangSmith uchun quyidagini ko‘rsatadi: Developer rejasi o‘rin uchun $0, 1 ta o‘rin va oyiga 5 000 tagacha asosiy trace; Plus o‘rin uchun oyiga $39 va 10 000 trace; bundan tashqari foydalanishga qarab to‘lanadi. Model provayderining token narxi bunga kirmaydi.

## Qanday boshlanadi: o‘rnatish va kod

Birinchi agent bir necha qatorda yoziladi. Python o‘rnatilgan kompyuterda:

1. Terminalda paketni o‘rnating: `pip install -U langchain "langchain[openai]"`.
2. Model provayderidan API kalit oling va uni muhit o‘zgaruvchisiga yozing.
3. Vosita — oddiy funksiya yozing.
4. Agent yarating va savol bering.

Rasmiy hujjat uslubidagi shartli namuna (model nomini o‘zingizdagi mavjud modelga almashtiring):

```python
from langchain.agents import create_agent

def narx_top(xizmat: str) -> str:
    """Xizmat narxini qaytaradi."""
    narxlar = {"soch olish": "80 000 so‘m", "bo‘yash": "250 000 so‘m"}
    return narxlar.get(xizmat, "topilmadi")

agent = create_agent(
    model="openai:MODEL_NOMI",
    tools=[narx_top],
    system_prompt="Salon administratorisan. Narxni faqat vositadan ol.",
)
```

Narxni kodga yozib qo‘yish faqat sinov uchun; amalda u jadval yoki bazadan o‘qiladi.

## Level Marketing tajribasi: agentdan oldin qoidani yozing

Level Marketing — Toshkentdagi marketing agentligi, 25 dan ortiq mutaxassis ishlaydi. O‘z CRM tizimimizda AI-yordamchi bor: u sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadi. Qanday kutubxonada yozilganini bu yerda muhokama qilmaymiz, lekin vazifaning tanlanishi muhim: yordamchi aniq va tekshiriladigan ikki ishni qiladi.

LangChain bilan agent qurmoqchi bo‘lsangiz, maslahatimiz shu: «hamma savolga javob bersin» demang. Bitta o‘lchanadigan vazifa oling — narx aytish, navbatga yozish yoki arizani saralash. Keyin to‘g‘ri javoblar ro‘yxatini tuzib, agentni har o‘zgarishdan keyin shu ro‘yxatda sinang. Lid bilan ishlashda tezlik ham qiymat: bizda javob muddati 30 daqiqa. Agent sotuvchiga yordam bersin, mas’uliyat esa odamda qolsin. Qayerdan boshlashni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/). Sinov natijasini yozma saqlasangiz, keyingi o‘zgarish foyda berdimi yoki zarar — buni bahssiz ko‘rasiz.

## Kichik biznes uchun qachon arziydi

LangChain jamoada dasturchi bo‘lsa va vazifa tayyor vositalarga sig‘masa arziydi. Qaror uchun jadval:

| Vaziyat | Tavsiya |
|---|---|
| Bitta chatbot va oddiy savol-javob | tayyor chatbot xizmati |
| Ilovalar orasida ma’lumot ko‘chirish | [n8n](/blog/n8n-biznes-uchun/) yoki Make |
| O‘z bazangiz, maxsus mantiq, nazorat | LangChain yoki LangGraph |
| Dasturchi yo‘q, byudjet kichik | kodsiz yechimdan boshlash |

Toshkentdagi shartli stomatologiya klinikasini olaylik: agent bo‘sh soatlarni ko‘rsatadi va arizani CRM’ga yozadi. Bunda tibbiy maslahat bermasligi, noaniq savolni administratorga o‘tkazishi prompt va kodda yozilgan bo‘lishi shart.

## Xavf va tekshiruv

Agent ishonch bilan noto‘g‘ri javob berishi mumkin. API kalitni kodga yozmang, mijoz ma’lumotini kerakidan ortiq yubormang, to‘lov yoki o‘chirish kabi amallarni odam tasdig‘isiz bajartirmang. Kutubxona tez yangilanadi, shuning uchun eski darsliklardagi kod ishlamasligi mumkin: versiyani qotiring va rasmiy hujjatdan tekshiring. O‘z hujjatlaringizga tayangan javob kerak bo‘lsa, [RAG usulini](/blog/rag-nima/) o‘rganing.

## Xarajatni oldindan qanday hisoblash kerak

Agent bitta savolga modelni bir necha marta chaqirishi mumkin, shuning uchun xarajat «savollar soni»dan katta chiqadi. Avval vositasiz sinov qiling, keyin har suhbatdagi token sarfini provayder kabinetidan yozib oling. Shartli misol: kuniga 100 suhbat, har suhbatda 3 ta model chaqiruvi va har chaqiruvda 2 000 token bo‘lsa, kunlik sarf 100 × 3 × 2 000 = 600 000 token, oyiga esa 18 million token bo‘ladi. Bu sonni tanlangan modelning rasmiy 1 million token narxiga ko‘paytiring va kirish bilan chiqish narxini alohida hisoblang. Ustiga kuzatuv xizmati, server va dasturchi vaqtini qo‘shing. Sarfni kamaytirishning oddiy yo‘llari: promptni qisqartirish, suhbat tarixini cheksiz yubormaslik, oson savollarga arzonroq model ishlatish.

## Ishga tushirishdan oldingi tekshiruv ro‘yxati

Quyidagi ro‘yxatni dasturchiga topshiriq bilan birga bering:

- 30 ta real savol va ularning to‘g‘ri javoblari yozilgan;
- agent bilmasa, «aniqlab beraman» deydi va odamga uzatadi;
- har bir vosita faqat o‘ziga kerakli ma’lumotni o‘qiydi;
- suhbatlar jurnali saqlanadi, shaxsiy ma’lumot esa minimal;
- oylik xarajat limiti va ogohlantirish qo‘yilgan;
- agentni bir tugma bilan o‘chirib, menejerga o‘tish mumkin.

Ro‘yxatning biror bandi bo‘sh bo‘lsa, mijozlarga ochishga hali erta.

## Savol-javob

### LangChain bepulmi?

Kutubxona ochiq kodli va bepul. Model API so‘rovlari va LangSmith kabi xizmatlar uchun alohida to‘lanadi.

### Kod bilmasdan ishlatsa bo‘ladimi?

Yo‘q, u dasturchilar uchun. Kodsiz variant kerak bo‘lsa, avtomatlashtirish yoki chatbot platformalarini ko‘ring.

### LangChain va ChatGPT bitta narsami?

Yo‘q. ChatGPT — tayyor suhbat mahsuloti, LangChain esa modellarni o‘z ilovangizga ulash uchun kutubxona.

### O‘zbek tilidagi savolga javob beradimi?

Til sifati tanlangan modelga bog‘liq. O‘zbekcha 30–50 ta real savoldan sinov to‘plami tuzib tekshiring.

## Xulosa

LangChain dasturchi bor jamoaga o‘z agentini nazorat bilan qurish imkonini beradi. Kichik vazifa, sinov to‘plami va xarajat hisobidan boshlang. Marketing va sotuvdagi qaysi ishni agentga berish mumkinligini bilmasangiz, [bepul auditdan](/ariza/) boshlang.

## Shu mavzuda yana

- [RAG nima: AI’ni o‘z hujjatlaringizga ulash usuli](/blog/rag-nima/)
- [LLM katta til modeli nima: ishlashi va biznesda misol](/blog/llm-katta-til-modeli-nima/)
- [AI agent yaratish: biznes uchun kodsiz birinchi agent](/blog/ai-agent-yaratish/)
