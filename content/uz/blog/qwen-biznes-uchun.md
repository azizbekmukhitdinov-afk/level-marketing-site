---
title: Qwen AI nima: bepul chat, o‘zbek tili va ochiq modellar
description: Qwen AI — Alibaba chatbot. 2026-yil dekabr holatiga narx, o‘zbekcha sifat, ochiq modellar, API xarajati hisobi va biznes uchun tayyor promptlar.
date: 2026-12-10
updated: 2026-12-23
slug: qwen-biznes-uchun
type: article
tags: Qwen, AI chat, Alibaba, sun’iy intellekt, biznes uchun AI
key: qwen-biznes-uchun
rubric: biznes
---

Qwen AI (kven) — Xitoyning Alibaba kompaniyasi yaratgan sun’iy intellekt chatbot va shu nomdagi til modellari oilasi. Chatga chat.qwen.ai saytidan ro‘yxatdan o‘tib kiriladi; ba’zi modellar ochiq vaznlar bilan tarqatiladi, ya’ni ularni o‘z serveringizda ishlatish mumkin. O‘zbekistondan ishlashi va o‘zbekcha sifatini o‘zingiz sinab ko‘rishingiz kerak.

## Qwen AI nima va kim yaratgan

Qwen — Alibaba jamoasining model brendi. Uning uchta yuzi bor: brauzer va ilova ko‘rinishidagi chat (chat.qwen.ai), Alibaba Cloud orqali pullik API va Hugging Face’da ochiq modellar. Bular bir xil narsa emas, chunki narx, maxfiylik va imkoniyatlar har birida boshqacha.

2026-yil dekabr holatiga chat sahifasida model tanlagich ko‘rinadi: Qwen3.7-Plus va avtomatik rejim. Saytga kirish uchun ro‘yxatdan o‘tish va foydalanish shartlariga rozilik talab qilinadi. Tarif jadvalini sahifaning o‘zida ko‘rmadik: Alibaba chatni iste’molchilar uchun bepul deb targ‘ib qilgan, lekin joriy shartlarni ilovada tekshiring.

Qwen3.7-Plus yopiq model: uning vaznlari ochiq emas, unga faqat Alibaba Cloud Model Studio API orqali murojaat qilinadi. Ochiq tomoni boshqa modellar: masalan, Hugging Face’dagi Qwen4-35B-A3B Apache 2.0 litsenziyasi bilan chiqqan va 2026-yil 7-dekabrda yangilangan.

## Qwen AI o‘zbek tilida ishlaydimi

Qwen o‘zbek tilida ishlaydi, deb va’da bera olmaymiz. Qwen4-35B-A3B model kartasida o‘zbek tili alohida tilga olinmagan. Chat esa har qanday tilda javob berishga urinadi, shuning uchun sifatni o‘z matningizda tekshirasiz.

Oddiy sinov: 5 ta real vazifa bering va natijani o‘zbek tilini biladigan odamga ko‘rsating.

- 3 qatorli Instagram post (mahsulotingiz bo‘yicha)
- mijozning e’tirozi “qimmat” ga 2 xil javob
- Telegram uchun 4 qatorli e’lon
- rus tilidagi mijoz xatini o‘zbekchaga tarjima
- narxlar jadvalini o‘qib qisqa xulosa

Har biri uchun 1 dan 5 gacha baho qo‘ying. O‘rtacha 4 dan past bo‘lsa, Qwen’ni o‘zbekcha matn uchun emas, rus va ingliz tilidagi ish, tahlil va kod uchun ishlating. Rus tilida natija odatda yaxshiroq chiqishi mumkin, lekin buni ham o‘zingiz sinab ko‘ring: model yangilanishi bilan sifat o‘zgaradi.

## Qwen AI bepulmi va qancha turadi

Qwen chatining bepul rejimi bor, rasmiy ilovada pullik darajalar ham sotiladi: Lite $4, Plus $19, Pro $99 ([App Store](https://apps.apple.com/uz/app/id6757738627), batafsil: [Qwen narxi](/blog/qwen-narxi/)). API esa token uchun pul olinadi. Alibaba Cloud yordam sahifasiga ko‘ra, Qwen3.7-Plus uchun Singapur (xalqaro) hududida 256 ming tokengacha kirishda 1 million token uchun 0,40 dollar kirish va 1,60 dollar chiqish narxi belgilangan. Kontekst oynasi — 1 million token.

| Yo‘l | Narx (2026-yil dekabr) | Kim uchun |
|---|---|---|
| chat.qwen.ai | ro‘yxatdan o‘tish; narxni ilovada tekshiring | yakka foydalanuvchi, sinov |
| Alibaba Cloud API (Qwen3.7-Plus) | $0,40 kirish / $1,60 chiqish, 1 mln token uchun | dasturchi, avtomatlashtirish |
| Ochiq modellar (Hugging Face) | litsenziya Apache 2.0, ammo server o‘zingizniki | maxfiy ma’lumot, texnik jamoa |

Manbalar: [Alibaba Cloud Model Studio](https://www.alibabacloud.com/help/en/model-studio/qwen3-7-plus), [Hugging Face Qwen](https://huggingface.co/Qwen).

### API xarajati: shartli misol

Do‘kon uchun 200 ta mahsulot tavsifi kerak. Har biriga taxminan 500 token kirish (mahsulot ma’lumoti va yo‘riqnoma) va 400 token chiqish ketadi, deb olaylik. Jami: 100 ming kirish va 80 ming chiqish token.

Hisob: 0,1 mln × $0,40 = $0,04; 0,08 mln × $1,60 = $0,128. Yig‘indi taxminan $0,17. Bu shartli misol, haqiqiy token soni matn uzunligiga bog‘liq. Asosiy xarajat modelda emas, sizning tekshiruv vaqtingizda bo‘ladi. [AI xarajatlari](/blog/ai-xarajatlari/) maqolasida to‘liq hisob-kitob bor.

## Biznes uchun 3 ta ishlaydigan vazifa

Qwen’ni “hamma narsaga” emas, aniq vazifaga qo‘ying. Quyida nusxa olib ishlatadigan promptlar.

### 1. Mahsulot tavsifi va kartochka

```
Sen onlayn do‘kon kontent-menejerisan. Quyidagi ma’lumot asosida
Telegram kanal uchun 4 qatorli e’lon yoz: nom, 2 afzallik, narx, 
oxirida “Buyurtma: [havola]”. Ma’lumot: [yopishtiring]. 
Yangi fakt qo‘shma. Agar ma’lumot yetmasa, savol ber.
```

### 2. Uzun hujjatdan xulosa

1 million tokenlik kontekst uzun shartnoma, katalog yoki hisobotni bitta suhbatga yuklashga imkon beradi. Prompt: “Quyidagi katalogdagi 10 ta eng arzon va 10 ta eng qimmat pozitsiyani jadval qilib ber, har birining manbasi — qator raqami”. Qator raqamini so‘rash tekshiruvni osonlashtiradi.

### 3. Rus va ingliz tilidagi manbalarni o‘qish

Chet el bozori, raqobatchilarning ochiq sahifalari yoki texnik hujjatni qisqartirish uchun foydali. Natijani [AI bilan raqobatchilar tahlili](/blog/ai-bilan-raqobatchilar-tahlili/) qoidalari bilan tekshiring: har bir fakt uchun havola so‘rang.

## Level Marketing tajribasi: AI’ni vazifaga qarab tanlash

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz. Meta reklama kabinetlarida 600 000 dollardan ortiq byudjetni boshqarganmiz, jamoada 25 dan ortiq mutaxassis bor.

AI bilan ishlashdan bizning qoidamiz oddiy: modelni yaxshi-yomonga emas, vazifaga qarab tanlaymiz. O‘zimizning taxminan 3 000 ta reklama videomizni transkripsiya qilib, hook rate, hold rate va lid narxini solishtirdik; shu tahlil video uzunligi va birinchi soniyalar bo‘yicha qoidalarimizga asos bo‘ldi. Bunday ishda model xato qilsa, xato raqamga o‘tib ketadi, shuning uchun har bir xulosani kabinetdagi asl raqam bilan tekshiramiz.

Bundan sizga nima kelib chiqadi:

- Yangi modelni (Qwen ham) avval o‘z matningizda 5 ta vazifa bilan sinang, keyin ishga qo‘ying.
- AI matn yozadi, lekin “lid narxi qancha bo‘lishi kerak” degan savolga reklama kabineti javob beradi. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi ta’limda taxminan $1,59, klinikalarda $0,49 (Meta lid-forma reklamalari, 2026-yil noyabrgacha). Bu reklama raqami, sotuv emas.
- Mijozlar bilan qo‘ng‘iroqlarni tekshirish uchun o‘zimizning CRM’imizda AI yordamchi bor: u qo‘ng‘iroq sifatini baholaydi va qo‘ng‘iroq qilinmagan lidlarni eslatadi. Ya’ni AI jamoani almashtirmaydi, nazoratni kuchaytiradi: har bir lid va har bir qo‘ng‘iroq ko‘rinadigan bo‘ladi, rahbar esa tasodifga emas, raqamga tayanadi.

Agar biznesingiz uchun AI va reklamani birga sozlamoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/). Reklama bo‘yicha asos uchun [lid nima](/blog/lid-nima/) maqolasini ham o‘qing.

### Qwen yordamida mijoz e’tirozlariga javob

Savdo jamoasi uchun foydali mashq: “Quyida 10 ta eng ko‘p uchraydigan e’tiroz. Har biriga 2 ta javob yoz: biri qisqa (2 gap), biri hikoyali. Hech qanday chegirma va’da qilma”. Natijani sotuvchilar bilan birga o‘qib, o‘zbekcha ohangni to‘g‘rilang. Modelning vazifasi qoralama berish, javobni tasdiqlash esa sizning ishingiz. Bu holda ham [E’tirozlar bilan ishlash](/blog/etirozlar-bilan-ishlash/) maqolasidagi tamoyillar asos bo‘lib qoladi.

## Maxfiylik: Qwen’ga nimani yozmaslik kerak

Qwen — Xitoy kompaniyasining xizmati, ma’lumotlaringiz kompaniyaning shartlari bo‘yicha qayta ishlanadi. Aniq qoida: mijozlar ro‘yxati, telefon raqamlari, shartnoma, narx-kelishuv va moliyaviy hisobotni chatga yopishtirmang. Maxfiy ishlar uchun [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasidagi chek-listdan foydalaning, qonuniy tomoni uchun esa [AI va qonun](/blog/ai-va-qonun/) maqolasiga qarang.

Ochiq modellar bunga javob bo‘lishi mumkin: model sizning serveringizda ishlaydi va ma’lumot tashqariga chiqmaydi. Lekin bu kuchli video-karta (GPU) va texnik mutaxassisni talab qiladi. Kichik biznes uchun odatda arzonrog‘i — maxfiy bo‘lmagan ishlarni chatda, maxfiy ishlarni esa shartnoma va xavfsizlik kafolatlari aniq xizmatda bajarish.

## Qwen AI kimga mos, kimga yo‘q

| Vaziyat | Qaror |
|---|---|
| Rus/ingliz tilidagi tahlil, jadval, kod | sinab ko‘ring, ehtimol mos |
| Mijozga ketadigan o‘zbekcha matn | faqat inson tahriri bilan |
| Mijoz bazasi, shartnoma, narx | chatga kiritmang |
| Ko‘p mahsulotga avtomatik tavsif | API orqali, tekshiruv bilan |
| O‘z serveringizda ishlash | ochiq model, texnik jamoa bilan |

Boshqa vositalar bilan solishtirish uchun [AI vositalari taqqoslash](/blog/ai-vositalari-taqqoslash/) maqolasi bor. API orqali ishlashni rejalashtirsangiz, [AI API biznes uchun](/blog/ai-api-biznes-uchun/) maqolasini o‘qing.

## Savol-javob

### Qwen AI bepulmi?

Chatning bepul rejimi bor, ilovada Lite ($4), Plus ($19) va Pro ($99) darajalari ham sotiladi. API pullik: Qwen3.7-Plus uchun 1 million token uchun $0,40 kirish va $1,60 chiqish (Singapur, xalqaro hudud, 2026-yil dekabr).

### Qwen O‘zbekistondan ishlaydimi?

Qwen sahifasi ayrim hollarda “tizim ilovani qo‘llamaydi” degan xabar ko‘rsatadi va qo‘llab-quvvatlanadigan hududlarni yozmaydi. O‘zbekiston uchun kafolat yo‘q: brauzerda chat.qwen.ai’ni ochib o‘zingiz sinang va ma’lumotlarni kiritishdan oldin shartlarni o‘qing.

### Qwen 4 nima?

Qwen4 — Hugging Face’da ko‘rinadigan yangi model oilasi; masalan, Qwen4-35B-A3B Apache 2.0 litsenziyasi va 1 million tokenlik kontekst bilan. Bu dasturchilar uchun ochiq model, oddiy chat foydalanuvchisi bilan to‘g‘ridan-to‘g‘ri bog‘liq emas.

### Qwen ChatGPT o‘rnini bosadimi?

Har doim emas. Vositalarni bitta vazifada solishtiring: [ChatGPT yoki Gemini](/blog/chatgpt-yoki-gemini/) maqolasidagi usul Qwen uchun ham ishlaydi, ya’ni bir xil prompt, bir xil baholash.

## Xulosa

Qwen — qiziq va arzon imkoniyat, ayniqsa rus va ingliz tilidagi tahlil, uzun hujjat va API orqali ko‘p matn uchun. O‘zbekcha sifat va O‘zbekistondan kirish kafolatlanmagan, maxfiy ma’lumotni esa chatga kiritmaslik kerak. Sizning biznesingizda AI va reklamani qanday birlashtirish mumkinligini ko‘rmoqchi bo‘lsangiz, Level Marketing’ning bepul auditi shu uchun.

## Shu mavzuda yana

- [AI vositalari taqqoslash: biznes uchun qaysi biri qaysi vazifaga](/blog/ai-vositalari-taqqoslash/)
- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
