---
title: DeepSeek ni kompyuterda internetsiz ishga tushirish
description: DeepSeek ni kompyuterda internetsiz ishga tushirish: Ollama va LM Studio, model hajmlari, kompyuter talablari, buyruqlar va tekshirish ro‘yxati.
date: 2026-12-27
slug: deepseek-ni-kompyuterda-internetsiz-ishga-tushirish
type: article
tags: DeepSeek, Ollama, mahalliy AI, LM Studio
key: deepseek-ni-kompyuterda-internetsiz-ishga-tushirish
rubric: biznes
cohort: biz3
---

DeepSeek ni kompyuterda internetsiz ishga tushirish uchun Ollama yoki LM Studio dasturini o‘rnatib, DeepSeek-R1 modelining kompyuteringizga mos hajmini bir marta yuklab olasiz. Shundan keyin model internetsiz javob beradi va yozganingiz kompyuterdan chiqmaydi. Yuklash va o‘rnatish uchun esa internet kerak.

## Kompyuter yetadimi

Model qancha katta bo‘lsa, shuncha ko‘p xotira kerak. [LM Studio talablari](https://lmstudio.ai/docs/app/system-requirements) Windows’da kamida 16 GB operativ xotira va 4 GB video xotira, Mac’da Apple Silicon protsessori, macOS 14.0 yoki yangiroq hamda 16 GB+ tavsiya qiladi. Model fayllarining hajmi [Ollama kutubxonasida](https://ollama.com/library/deepseek-r1/tags) quyidagicha:

| Model | Yuklab olish hajmi | Kimga (bizning taxminiy maslahat) |
|---|---|---|
| deepseek-r1:1.5b | 1,1 GB | Eski noutbukda tanishish |
| deepseek-r1:8b | 5,2 GB | 16 GB xotirali kompyuter |
| deepseek-r1:14b | 9 GB | Yaxshi video kartali kompyuter |
| deepseek-r1:32b | 20 GB | Kuchli ish stansiyasi |
| deepseek-r1:70b | 43 GB | Server darajasidagi jihoz |

Oxirgi ustun kafolat emas: tezlik protsessor, video karta va ochiq dasturlarga bog‘liq. Kichik model bilan boshlang va o‘zingiz o‘lchang.

## Ollama orqali

[Ollama](https://ollama.com/download) Windows, macOS va Linux uchun bor.

1. Dasturni rasmiy saytdan yuklab, o‘rnating.
2. Terminal yoki PowerShell oching.
3. Buyruqni yozing: `ollama run deepseek-r1:8b`
4. Model yuklangach, savolni to‘g‘ridan-to‘g‘ri yozing.
5. Chiqish uchun `/bye`.

Ollama’ning [savol-javob sahifasiga](https://docs.ollama.com/faq) ko‘ra, mahalliy ishlaganda so‘rov va ma’lumotingizni ko‘rmaydi. Bulutli modellar esa serverda qayta ishlanadi, shuning uchun nomida cloud bo‘lgan variantni tanlamang. Bulut funksiyalarini butunlay o‘chirish uchun `~/.ollama/server.json` faylida `"disable_ollama_cloud": true` yoki `OLLAMA_NO_CLOUD=1` o‘zgaruvchisi ishlatiladi.

## LM Studio orqali

Terminal yoqmasa, oynali dastur qulay. LM Studio’da Discover bo‘limidan DeepSeek modelini qidirasiz, o‘zingizga mosini yuklaysiz va chat oynasida ochasiz. [Hujjatiga](https://lmstudio.ai/docs/app/offline) ko‘ra, model kompyuterga tushgandan keyin chat, hujjat bilan suhbat va mahalliy server internetsiz ishlaydi, kiritgan matningiz qurilmadan chiqmaydi. Model qidirish va yuklashga esa internet kerak.

## Qaysi vazifaga qaysi hajm

Kichik model tasniflash, qisqartirish va oddiy qoralama kabi aniq ko‘rsatmali ishlarga yaraydi. Uzun hujjat, ko‘p bosqichli hisob yoki kod yozishda kattaroq model kerak bo‘ladi, u esa kuchli jihoz talab qiladi. DeepSeek-R1 javobdan oldin fikrlash matnini ham chiqaradi, shu sababli javob uzunroq va sekinroq ko‘rinishi mumkin.

| Vazifa | Boshlash uchun | Tekshiruv |
|---|---|---|
| Sharhlarni toifalash | 1.5b yoki 8b | Har 10 tadan 2 tasini o‘qing |
| Xat qoralamasi | 8b | Sana va summani solishtiring |
| Ichki hujjat xulosasi | 8b yoki 14b | Asl bandlar bilan solishtiring |
| Kod yordami | 14b va yuqori | Kodni sinov nusxasida ishga tushiring |

Bu jadval boshlang‘ich taxmin; o‘z kompyuteringizda tezlik va sifatni o‘lchab, kerakli modelni tanlang.

## Level Marketing tajribasi: mahalliy model hamma ishga emas

Level Marketing — Toshkentdagi marketing agentligi. 3 000 ga yaqin o‘z reklama videolarimizni transkripsiya qilib, hook, hold va lid narxini solishtirganmiz. Bunday ishda asosiy qiymat model emas, balki tartibli ma’lumot: video, ko‘rsatkich, xulosa bir joyda turishi. Maslahatimiz: mahalliy modelni o‘rnatishdan oldin u bilan nima qilishingizni yozing — matn tasnifi, qoralama yoki ichki hujjat xulosasi.

Mijoz ma’lumoti bor fayllarda mahalliy ishlash ma’qulroq, chunki matn tashqariga chiqmaydi. Ammo kompyuterning o‘zini ham himoyalang: parol, shifrlash va zaxira nusxa. Model javobidagi raqamlarni har safar manbaga solishtiring.

Natijani baholash uchun 10 ta o‘z savolingizdan iborat kichik ro‘yxat tuzing va har bir yangi modelni shu ro‘yxat bilan sinang.

Reklama va CRM ma’lumotlarini qanday tartiblashni muhokama qilish uchun [bepul auditga yoziling](/ariza/).

## Internetsiz ekanini tekshirish

1. Modelni bir marta ishga tushiring.
2. Wi-Fi va kabelni uzing.
3. Yangi savol bering: javob kelsa, hisoblash mahalliy.
4. Bulutli model tanlanmaganini nomidan tekshiring.

Mahalliy kichik model katta bulutli xizmatdan zaifroq: uzun hisob-kitob va o‘zbekcha matnda xato ko‘proq bo‘lishi mumkin. O‘zbek tilidagi sifatni o‘z savollaringiz bilan sinab, keyin qaror qiling.

## Sinov promptlari

1. «Quyidagi mijoz sharhlarini ijobiy, salbiy va savol toifalariga ajrat.»
2. «Ushbu ichki yo‘riqnomani 5 bandda qisqartir.»
3. «Mana bu xatga rasmiy javob qoralamasi yoz, sana va summa qo‘shma.»

Shartli misol: 10 ta sharhdan iborat ro‘yxat berilsa, model uchta guruhga ajratadi; siz har birini o‘zingiz tekshirasiz.

## Kompyuter qotib qolsa

Javob juda sekin yoki tizim osilsa, kichikroq modelga o‘ting, boshqa og‘ir dasturlarni yoping va kontekstni qisqartiring. Ollama xotira yetmasa operativ xotiradan foydalanadi, bu javobni sekinlashtiradi. Modelni `ollama rm deepseek-r1:8b` bilan o‘chirib, diskni bo‘shatasiz.

## Ofisda bir nechta odam ishlatsa

Ollama standart holatda faqat shu kompyuterdan ulanishni qabul qiladi (127.0.0.1, 11434-port). Uni tarmoqqa ochish mumkin, lekin bu holda kimdir so‘rov yubora olishi va serveringizni band qilishi mumkin. Bunday sozlamani faqat tarmoq xavfsizligini tushunadigan mutaxassisga topshiring, internetga ochiq qoldirmang. Kichik jamoa uchun odatda har bir kompyuterga alohida o‘rnatish soddaroq. Yangilanishlarni rasmiy manbadan oling va begona saytlardan yuklangan model fayllarini ishlatmang.

## Diskda joy va yangilanish

Har bir yuklangan model diskda saqlanadi, shuning uchun bir nechtasini sinasangiz, joy tez kamayadi. Ollama’da o‘rnatilganlar ro‘yxatini `ollama list` bilan ko‘ring va keraksizlarini o‘chiring. Kompyuterda loyiha fayllari uchun ham joy qolsin.

## Boshlash uchun qisqa reja

Birinchi kuni dasturni o‘rnating va eng kichik modelni sinang. Ikkinchi kuni 8b hajmiga o‘tib, o‘z savollaringizni bering. Uchinchi kuni qaysi vazifada foydasi borligini yozib qo‘ying.

## Savol-javob

### Butunlay bepulmi?

Ollama’da mahalliy ishga tushirishga token puli to‘lamaysiz; xarajat — kompyuter, elektr va vaqt. DeepSeek-R1 vaznlari MIT litsenziyasida tarqatilgan, distillangan variantlarda qo‘shimcha shartlar bor.

### 8 GB xotirada ishlaydimi?

Eng kichik modelni sinab ko‘rish mumkin, lekin qulaylik va sifat cheklangan.

### Telefonga o‘rnatsa bo‘ladimi?

Ushbu qo‘llanma kompyuter uchun. Telefondagi begona ilovalardan ehtiyot bo‘ling.

### O‘zbekcha javob beradimi?

Sinab ko‘ring; kichik modellarda grammatika xatolari bo‘lishi mumkin.

## Xulosa

Mahalliy DeepSeek maxfiy matnlar bilan ishlash uchun yaxshi tajriba. Kichik modeldan boshlang, internetsiz tekshiruv o‘tkazing va katta vazifalar uchun natija sifati yetadimi, o‘zingiz baholang. Ochiq modellar haqida: [ochiq kodli AI](/blog/ochiq-kodli-ai-nima/).

## Shu mavzuda yana

- [Ochiq kodli AI nima: turlari, litsenziya va tanlash](/blog/ochiq-kodli-ai-nima/)
- [DeepSeek dan foydalanish xavfsizmi: biznes uchun javob](/blog/deepseek-dan-foydalanish-xavfsizmi/)
- [DeepSeek qanday ishlatiladi: tugmalar, fayl va tayyor misol](/blog/deepseek-qanday-ishlatiladi/)
