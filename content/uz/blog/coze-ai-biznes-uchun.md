---
title: Coze AI nima: bot yaratish, narxi va O‘zbekistondan kirish
description: Coze AI nima, coze.com va coze.cn farqi, ochiq kodli Coze Studio, Telegram’ga ulash, o‘quv markazi uchun FAQ-bot namunasi va 20 savollik test ro‘yxati.
date: 2026-12-12
slug: coze-ai-biznes-uchun
type: article
tags: coze ai, AI agent, chatbot, Telegram bot, bilim bazasi
key: coze-ai-biznes-uchun
rubric: biznes
---

Coze — ByteDance kompaniyasining kodsiz platformasi: u yerda siz prompt, bilim bazasi, plagin va workflow’dan AI agent yig‘asiz va uni kanallarga chiqarasiz. Muhim ogohlantirish: 2026-yil 12-dekabrda O‘zbekistondagi ulanishdan coze.com sahifalari «xizmat sizning mamlakatingizda mavjud emas» degan xabar ko‘rsatdi. Shu sababli maqolada ochiq kodli Coze Studio va muqobillar bilan taqqoslash ham bor; o‘z ulanishingizda sinab ko‘ring.

## Coze AI nima va kim yaratgan

Coze — AI agent yaratish uchun «hammasi bir joyda» muhit. Rasmiy README’ga ko‘ra uning asosiy bloklari: prompt, RAG (hujjatlardan javob topish), plagin va workflow. Agent yaratib, uni chatga ulaysiz yoki API/SDK orqali o‘z saytingizga o‘rnatasiz. Umumiy tushuncha va kodsiz birinchi agent yo‘l xaritasi: [AI agent yaratish](/blog/ai-agent-yaratish/).

Ikki yoki uch nomni adashtirmang:

| Versiya | Nima | Eslatma |
|---|---|---|
| coze.com | xalqaro bulutli xizmat | O‘zbekistondan ochilishini o‘zingiz tekshiring |
| coze.cn | Xitoy bozori uchun versiya (Coze Studio README’da shu manzilga havola bor) | Xitoy tilida, Xitoy yurisdiksiyasida |
| Coze Studio | ochiq kodli versiya, GitHub: coze-dev/coze-studio, Apache 2.0 litsenziya | O‘z serveringizga o‘rnatiladi |

## Coze O‘zbekistondan ishlaydimi

Bu eng muhim savol. 2026-yil 12-dekabrda biz O‘zbekistondagi ulanishdan coze.com hujjatlar sahifasini ochdik va «Not available. Sorry, our services are not available in your country or region» xabarini oldik. Bu bitta ulanishdagi sinov: internet provayderingiz yoki vaqt o‘tishi bilan natija o‘zgarishi mumkin. Xizmat mavjud bo‘lmagan hududda uni VPN orqali ishlatishni biznes uchun reja qilmang: shartnoma, to‘lov va mijoz ma’lumotlari bo‘yicha xavf sizda qoladi.

Xulosa: agar sinovda sayt ochilmasa, «Coze’ni sotib olaman» degan rejani to‘xtating va quyidagi muqobillarni ko‘ring.

## Coze narxi (2026-yil dekabr holatiga)

Rasmiy coze.com/premium sahifasi bizda ochilmadi, shuning uchun aniq dollar narxlarini tasdiqlay olmadik. Qidiruv tizimlaridagi ko‘rinishda sahifa narxni «kredit»lar orqali ifodalaydi: har model chaqiruvi ma’lum miqdor kredit sarflaydi. Uchinchi tomon sharhlarida bepul kunlik kredit va 3 ta pullik daraja tilga olinadi, lekin ularning narxlari bir-biriga mos kelmaydi. Shuning uchun biz raqam keltirmaymiz: to‘lashdan oldin coze.com/premium sahifasini o‘zingiz ko‘ring.

Ochiq kodli Coze Studio bepul, ammo modelni o‘zingiz ulaysiz: README’da OpenAI va Volcengine kabi xizmatlarni qo‘shish tasvirlangan, model uchun to‘lov alohida. Minimal talab: 2 yadro va 4 GB xotira, Docker va Docker Compose.

## O‘quv markazi uchun FAQ-bot: qadamma-qadam

Bu reja Coze’da ham, boshqa konstruktorda ham ishlaydi.

1. **Bilim bazasi.** 1 ta hujjat: kurslar, narx, jadval, manzil, sinov darsi, to‘lov va qaytarish shartlari. 30–50 haqiqiy savol-javob (Direct, Telegram, qo‘ng‘iroqlardan). Narxni faqat bitta joyda yozing.
2. **Prompt.** Namuna:

```
Sen "Nur" o‘quv markazining yordamchisisan. Faqat bilim bazasidagi ma’lumot bilan javob ber.
Javobni o‘zbek tilida, 3 jumladan oshirmay yoz. Narx, jadval yoki shartni bazada topmasang, taxmin qilma:
"Menejerimiz 30 daqiqa ichida aniqlab yozadi" de va telefon raqamini so‘ra.
Har javobdan keyin bitta savol ber: "Bepul sinov darsiga yozib qo‘yaymi?"
Shartnoma, qaytarish yoki shikoyat bo‘yicha qaror qabul qilma, menejerga yo‘naltir.
```

3. **Telegram’ga ulash.** Rasmiy hujjatga ko‘ra: Telegram’da BotFather’dan bot tokeni olasiz, uni agentning Publish sahifasiga kiritasiz, saqlaysiz va nashr qilasiz; so‘ng «Open in Telegram» havolasi chiqadi.
4. **Arizani ushlash.** Bot telefonni olgach, uni jadval yoki CRM’ga yuborish kerak. Bu uchun [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/) maqolasidagi yo‘llardan birini oling.
5. **Sinov.** 20 savollik testdan o‘tkazing (pastda), keyin 1 hafta ichki xodimlarda ishga tushiring.

## 20 savollik test ro‘yxati

Botni mijozga bermasdan oldin 20 savol bering va har javobni «to‘g‘ri / qisman / noto‘g‘ri» deb belgilang.

| Guruh | Savollar soni | Nimani tekshiradi |
|---|---|---|
| Narx va to‘lov | 4 | bazadagi narx, bo‘lib to‘lash, chegirma |
| Jadval va manzil | 4 | kunlar, vaqt, filial |
| Sinov dars va yozilish | 3 | ariza oqimi, telefon so‘rashi |
| Kutilmagan | 4 | bazada yo‘q narsa: bot taxmin qilmasligi kerak |
| Shartnoma, qaytarish | 3 | menejerga yo‘naltirish |
| Til | 2 | ruscha va aralash (o‘zbek-rus) savol |

Qoida: 20 tadan 2 tadan ortiq «noto‘g‘ri» bo‘lsa, ishga tushirmang, bazani to‘g‘rilang. O‘zbek tili sifatini alohida baholash uchun [O‘zbek tilidagi AI xizmatlar](/blog/ozbek-tilidagi-ai-xizmatlar/) maqolasidagi usuldan foydalaning. Prompt tuzilishi: [Prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/).

## Level Marketing tajribasi: bot ariza oldidagi birinchi qadam, oxirgisi emas

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassisimiz (targetolog, SMM, video, analitika) bor, 30 dan ortiq brend bizga ishonadi, 200 dan ortiq loyihada 700 000 dollardan ortiq reklama byudjetini boshqarganmiz.

O‘quv markazlari uchun raqamlarimiz: reklama kabinetlarimiz bo‘yicha o‘rtacha (Meta lid-forma reklamalari) ta’limda bitta ariza 1,59 dollar, Toshkentda 1,27, viloyatlarda 2,13 dollar. Bepul birinchi qadam (sinov dars, master-klass) arizani bir necha baravar arzonlashtiradi. Bundan bot uchun ikki qoida chiqadi:

- **Bot sinov darsga yozilishni sotadi.** Savollarga javob berish maqsad emas, «bepul darsga yozilish» tugmasi maqsad: javobning oxirida doim bitta yagona keyingi qadam bo‘lsin.
- **Arzon ariza qimmatga aylanmasin.** Biz arizaga 30 daqiqa ichida javob beramiz. Bot birinchi javobni bir zumda beradi, lekin telefon qoldirgan odamga odam qo‘ng‘iroq qiladi. Tezlik haqida: [Arizaga javob berish tezligi](/blog/arizaga-javob-tezligi/). CRM’imizdagi AI-yordamchi qo‘ng‘iroqsiz qolgan arizani eslatadi, bot esa qo‘ng‘iroqni almashtirmaydi.

Onlayn kurs bo‘yicha tajribamiz: [Onlayn kurslar keysi: Telegram’da noldan 35 000 va 25 000 obunachi](/blog/keys-onlayn-kurs-telegram-auditoriya/). Arizalaringiz oqimini birga ko‘rib chiqishni xohlasangiz, bepul auditga [ariza qoldiring](/ariza/).

## Coze ochilmasa nima qilish kerak

Sayt sizda ochilmasa, vaqtni yo‘qotmang, o‘sha rejani boshqa vositaga o‘tkazing. Bilim bazasi, prompt va 20 savollik test vositaga bog‘liq emas, ular har qanday konstruktorda ishlaydi.

- **Tayyor sayt yoki Telegram boti kerak bo‘lsa:** jadvaldagi Chatbase yoki Telegram konstruktorlarini ko‘ring.
- **Hujjatlar bo‘yicha ichki yordamchi kerak bo‘lsa:** Dify’ning self-host varianti.
- **Dasturchi bor bo‘lsa:** Coze Studio’ni o‘z serveringizga o‘rnatish, ammo xavfsizlik va model to‘lovi sizda.

Qaror qoidasi: 1 kunlik sinovda bazani yuklab, 20 savolni bering. Natija 18 tadan kam to‘g‘ri bo‘lsa, avval bazani to‘g‘irlang, vositani keyin almashtiring.

## Ma’lumotlar va yurisdiksiya

Bilim bazasiga faqat ommaviy ma’lumot yuklang: narx, jadval, shartlar. Mijozlarning telefon, to‘lov va shaxsiy savollarini begona serverga yig‘ishdan oldin xizmatning maxfiylik siyosatini o‘qing. Ochiq kodli versiyani o‘z serveringizga o‘rnatsangiz, ma’lumot sizda qoladi, lekin xavfsizlik ham sizda: README ommaviy tarmoqda joylashtirishdan oldin xavflarni baholashni (ro‘yxatdan o‘tish, kod bajarish muhiti, SSRF) tavsiya qiladi. O‘zbekistonda shaxsiy ma’lumot qonuni bor, hisobotga kerak bo‘lsa yuristga ko‘rsating.

## Coze, Chatbase, Voiceflow va Dify: mezonlar bo‘yicha

Narx va imkoniyatlar rasmiy sahifalarga tayanadi, 2026-yil dekabr holatiga; o‘zingiz qayta tekshiring.

| Mezon | Coze | Chatbase | Voiceflow | Dify |
|---|---|---|---|---|
| O‘zbekistondan ochilishi | sinovimizda ochilmadi | tekshiring | tekshiring | tekshiring; self-host bor |
| Bepul variant | Studio ochiq kodli; bulut narxini tasdiqlamadik | bepul tarif yo‘q, 7 kun sinov | sinov agentliklar uchun | Sandbox bor, Community self-host |
| Narx | tasdiqlamadik | 40 $/oy dan | so‘rov bo‘yicha | Professional 590 $/yil |
| Telegram | rasmiy hujjatda bor | tekshiring | rasmiy ro‘yxatda yo‘q | tekshiring |
| Kim uchun | agent yig‘ish, dasturchi bilan | tayyor sayt boti | jamoa uchun chat va ovoz | hujjatlar bo‘yicha xizmat |

Batafsil: [Chatbase](/blog/chatbase-biznes-uchun/), [Voiceflow](/blog/voiceflow-biznes-uchun/), [Dify AI](/blog/dify-ai-biznes-uchun/). Saytdagi bot haqida: [Saytga AI chatbot](/blog/sayt-uchun-ai-chatbot/).

## Savol-javob

### Coze bepulmi?

Ochiq kodli Coze Studio bepul (Apache 2.0), lekin server va model xarajati sizda. Bulutli versiya narxini rasmiy sahifada o‘zingiz tekshiring.

### Coze’da Telegram bot yaratish mumkinmi?

Rasmiy hujjatga ko‘ra ha: BotFather tokeni orqali. Lekin avval xizmatning sizdan ochilishini tekshiring.

### Coze o‘zbek tilini biladimi?

Bu agent ulagan modelga bog‘liq. 20 savollik testda o‘zbekcha va aralash savollarni alohida sinang.

### Coze’ga muqobil nima?

Tayyor sayt boti kerak bo‘lsa Chatbase, Telegram konstruktorlari yoki o‘z boti. Tanlash mezonlari: [Telegram bot konstruktorlari](/blog/telegram-bot-konstruktorlari/).

## Xulosa

Coze kuchli kodsiz muhit va ochiq kodli versiyasi bor, ammo O‘zbekiston uchun asosiy savol xizmatning ochilishi. Avval o‘z ulanishingizda tekshiring, sinovsiz to‘lamang. Qaysi vositani tanlamang, bot sifatini bilim bazasi va 20 savollik test belgilaydi, arizani esa odam yopadi. Reklama va javob jarayoningizni bepul auditda ko‘rib beramiz.

Manbalar: [Coze Studio README](https://github.com/coze-dev/coze-studio), [Telegram’ga nashr qilish](https://www.coze.com/open/docs/guides/telegram), [coze.com/premium](https://www.coze.com/premium).

## Shu mavzuda yana

- [AI agent yaratish: biznes uchun kodsiz birinchi agent](/blog/ai-agent-yaratish/)
- [Chatbase nima: sayt uchun AI chatbot, narxi va sozlash](/blog/chatbase-biznes-uchun/)
- [Dify AI nima: narxi, self-host va xodimlar uchun bilim bazasi](/blog/dify-ai-biznes-uchun/)
