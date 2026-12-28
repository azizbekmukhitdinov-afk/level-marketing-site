---
title: RAG nima: AI’ni o‘z hujjatlaringizga ulash usuli
description: RAG — model javob berishdan oldin sizning hujjatlaringizdan kerakli parchani topib oladigan usul. Ishlash bosqichlari, fine-tuning farqi va tayyor jadval.
date: 2026-12-25
slug: rag-nima
type: article
tags: RAG, sun’iy intellekt, chatbot, bilim bazasi, LLM
key: rag-nima
rubric: biznes
cohort: biz
---

RAG (Retrieval-Augmented Generation, qidiruv bilan boyitilgan generatsiya) — sun’iy intellekt javob yozishdan oldin kerakli ma’lumotni sizning hujjatlaringiz yoki bazangizdan qidirib topadigan usul. Model topilgan parchaga tayanib javob beradi. Natijada chatbot umumiy gap emas, aynan kompaniyangiz narxi, shartlari va qoidalarini aytadi.

## RAG nima uchun kerak

Oddiy [LLM](/blog/llm-katta-til-modeli-nima/) sizning prays-varaqingizni bilmaydi. Uni har safar suhbatga to‘liq qo‘yish qimmat va kontekst oynasiga sig‘masligi mumkin. RAG faqat savolga tegishli qismni uzatadi. Hujjat o‘zgarsa, modelni qayta o‘qitmaysiz — bazani yangilaysiz, xolos. Usul 2020-yilgi [ilmiy ishda](https://arxiv.org/abs/2005.11401) shu nom bilan tasvirlangan.

## RAG qanday ishlaydi: bosqichlar

1. Hujjatlar kichik bo‘laklarga bo‘linadi: masalan, har bir xizmat alohida.
2. Har bo‘lak ma’nosini ifodalovchi raqamlarga — [embeddingga](/blog/embedding-nima/) aylantiriladi va bazada saqlanadi.
3. Mijoz savoli ham shunday raqamlarga aylantiriladi.
4. Tizim ma’nosi eng yaqin bo‘laklarni topadi.
5. Model savol va topilgan bo‘laklar asosida javob yozadi.

Amalda bu shunday ko‘rinadi: mijoz «Sergeliga yetkazib berish qancha?» deb yozadi, tizim yetkazib berish bo‘limini topadi va model aynan o‘sha shartlar asosida javob beradi.

## RAG va fine-tuning farqi

| Belgi | RAG | [Fine-tuning](/blog/fine-tuning-nima/) |
|---|---|---|
| Nima o‘zgaradi | modelga beriladigan ma’lumot | modelning o‘zi |
| Qachon kerak | faktlar tez-tez yangilanadi | uslub va format barqaror bo‘lishi kerak |
| Yangilash | hujjatni almashtirish | qayta o‘qitish |
| Manbani ko‘rsatish | mumkin | qiyin |

Ko‘p kichik bizneslar uchun avval RAG yoki oddiy yuklangan fayl sinab ko‘riladi.

## Level Marketing tajribasi: bilim bazasi mijoz savolidan boshlanadi

Level Marketing Toshkentda ishlaydigan marketing agentligi: 30 dan ortiq brend bilan hamkorlik va 200 dan ortiq loyiha. Biz har bir mijoz uchun brif va boshlang‘ich nuqtani aniqlashdan boshlaymiz, keyin strategiyaga o‘tamiz. Bilim bazasi qurishda ham shu tartibni maslahat beramiz: avval texnologiya emas, mijozlar aslida nima so‘rayotganini yig‘ing.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi ta’limda $1,59, klinikalarda $0,49. Har bir lid narx, manzil, jadval haqida so‘raydi; javob eskirgan hujjatdan olinsa, pulga kelgan qiziqish so‘nadi. Shu sabab bazada har bir hujjatning egasi va yangilanish sanasi bo‘lsin, narx o‘zgarsa, u o‘sha kuni bazaga kirsin. Lidga javob tezligi ham muhim: biz 30 daqiqalik standartga tayanamiz.

Qaysi savollarni avtomatlashtirish mantiqiy ekanini [bepul auditda](/ariza/) ko‘rib chiqamiz.

## RAG uchun hujjatni qanday tayyorlash kerak: namuna

Yaxshi natija model tanlashdan ko‘ra hujjat tartibiga bog‘liq. Har bo‘lak mustaqil tushunarli bo‘lsin. Nusxa oladigan qolip:

> Sarlavha: Yetkazib berish (Toshkent shahri). Shartlar: … Narx: … so‘m. Muddat: … Istisnolar: … Amal qilish sanasi: …

Ko‘rsatmaga esa shuni qo‘shing: «Faqat berilgan parchalardan javob ber. Javob topilmasa, operatorga ulayman de». Narxni bitta joyda saqlang: ikki hujjatda ikki xil raqam bo‘lsa, model qaysinisini olishini oldindan aytib bo‘lmaydi.

## RAG cheklovlari va sinov

RAG xatoni yo‘qotmaydi, kamaytiradi. Noto‘g‘ri parcha topilsa, javob ham noto‘g‘ri bo‘ladi. Skan qilingan rasm va chalkash jadvallar yomon o‘qiladi. Ishga tushirishdan oldin 30 ta haqiqiy savol tuzing va har javobda ikki narsani tekshiring: to‘g‘ri parcha topildimi va javob shu parchaga mos keldimi. Shaxsga doir ma’lumotli hujjatlarni bazaga qo‘shishdan oldin [qonun talablarini](https://lex.uz/docs/4396419) tekshiring.

## Qachon RAG shart emas

Hujjatingiz bir-ikki sahifa bo‘lsa, uni to‘g‘ridan-to‘g‘ri ko‘rsatmaga qo‘yish osonroq va ishonchliroq. Qidiruv qatlami faqat xarajat va xato joyini qo‘shadi. Shuningdek, savol aniq raqam talab qilsa — ombordagi qoldiq, mijoz qarzi, buyurtma holati — matndan qidirish emas, bazaga to‘g‘ridan-to‘g‘ri so‘rov kerak.

| Holat | Tavsiya |
|---|---|
| 2 sahifalik narx ro‘yxati | ko‘rsatmaga to‘liq qo‘yish |
| 200 sahifalik yo‘riqnoma | RAG |
| Ombor qoldig‘i | baza yoki CRMdan so‘rov |
| Bir xil uslubda javob | ko‘rsatma, keyinroq fine-tuning |

## Xato javobni qanday tahlil qilish kerak

Chatbot noto‘g‘ri javob bersa, avval qaysi parcha topilganini ko‘ring. Kerakli parcha topilmagan bo‘lsa, muammo hujjatni bo‘lish yoki sarlavhalarda: masalan, «yetkazib berish» so‘zi faqat fayl nomida qolgan. Parcha to‘g‘ri, javob noto‘g‘ri bo‘lsa, ko‘rsatmani qattiqlashtiring. Har bir xatoni jadvalga yozing: savol, topilgan parcha, sabab, tuzatish. Shartli misol: 30 savoldan 6 tasi xato, shundan 5 tasi eskirgan hujjat tufayli — demak, model almashtirish emas, hujjatni yangilash kerak.

## Ishga tushirish tartibi: ikki haftalik reja

Birinchi haftada faqat hujjat bilan shug‘ullaning: eskirganini o‘chiring, takrorini birlashtiring, har bo‘limga mijoz tilidagi sarlavha qo‘ying. Ikkinchi haftada botni avval xodimlar sinasin: ular odatda mijoz beradigan noqulay savollarni yaxshi biladi. Shundan keyingina saytga yoki Telegramga chiqaring va birinchi kunlarda har bir suhbatni ko‘zdan kechiring.

Har oyda bazaga kim va qachon o‘zgartirish kiritganini yozib boring: xato paydo bo‘lsa, sababini topish ancha osonlashadi.

## Savol-javob

### RAG uchun dasturchi kerakmi?

Oddiy variantda yo‘q: ko‘p tayyor chatbot xizmatlari fayl yuklashni taklif qiladi. CRM yoki ombor bilan bog‘lash uchun dasturchi kerak bo‘ladi.

### RAG gallyutsinatsiyani butunlay yo‘q qiladimi?

Yo‘q. Ehtimolni kamaytiradi, ammo tekshiruv baribir zarur.

### Qaysi fayllar mos keladi?

Matnli hujjat, jadval va savol-javob ro‘yxati. Eng yaxshisi — qisqa, aniq sarlavhali bo‘limlar.

### RAG qimmatmi?

Narx xizmat, hujjat hajmi va so‘rovlar soniga bog‘liq. Kichik bazada tayyor xizmat obunasi yetishi mumkin.

## Xulosa

RAG — modelni qayta o‘qitmasdan o‘z bilimingizga ulashning amaliy yo‘li. Hujjatlarni tartiblang, 30 ta savolda sinang va javobsiz holatni operatorga bering. Murojaatlar oqimini [bepul auditda](/ariza/) tahlil qilamiz.

## Shu mavzuda yana

- [Saytga AI chatbot: qachon foyda beradi va qanday sozlash kerak](/blog/sayt-uchun-ai-chatbot/)
- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
- [Chatbase nima: sayt uchun AI chatbot, narxi va sozlash](/blog/chatbase-biznes-uchun/)
