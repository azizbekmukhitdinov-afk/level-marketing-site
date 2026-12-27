---
title: AI modeli qanday o‘qitiladi: oddiy tushuntirish
description: AI modeli qanday o‘qitiladi: ma’lumot, token, xato va vaznlar, dastlabki o‘qitish, ko‘rsatmaga moslash va biznes o‘z modelini qanchalik o‘rgatadi.
date: 2026-12-27
slug: ai-modeli-qanday-oqitiladi-oddiy-tushuntirish
type: article
tags: AI modeli, o‘qitish, neyron tarmoq, sun’iy intellekt
key: ai-modeli-qanday-oqitiladi-oddiy-tushuntirish
rubric: biznes
cohort: biz3
---

AI modeli juda ko‘p misol ustida o‘qitiladi: u javobni taxmin qiladi, xato o‘lchanadi va modelning ichki sonlari (vaznlari) xatoni kamaytiradigan tomonga biroz o‘zgartiriladi. Bu sikl milliardlab marta takrorlanadi. Keyin model odam bergan namunalar va baholar yordamida foydali javob berishga moslanadi.

## Modelning ichida nima bor

Model — bu dastur kodi emas, balki katta sonlar to‘plami: [neyron tarmoq](/blog/neyron-tarmoq-nima/)ning vaznlari. O‘qitishdan oldin ular tasodifiy, shuning uchun model bema’ni javob beradi. O‘qitish davomida vaznlar asta-sekin shunday tanlanadiki, tarmoq matndagi qonuniyatlarni ushlaydi.

Matn tokenlarga — so‘z yoki so‘z bo‘laklariga bo‘linadi va model aslida keyingi tokenni taxmin qilishni mashq qiladi.

## Bosqichlar jadvali

Zamonaviy suhbat modellari odatda bir necha bosqichdan o‘tadi.

| Bosqich | Nima qilinadi | Oddiy o‘xshatish |
|---|---|---|
| Ma’lumot yig‘ish | matn, kod tozalanadi | darslik tanlash |
| Dastlabki o‘qitish | keyingi tokenni taxmin qilish | ko‘p o‘qish |
| Ko‘rsatmaga moslash | odam yozgan namuna javoblar | mashq daftari |
| Fikr-mulohaza bilan sozlash | javoblar baholanadi | ustoz tekshiruvi |
| Sinov | testlar va xavfsizlik tekshiruvi | imtihon |

Ketma-ketlik va usullar kompaniyadan kompaniyaga farq qiladi.

## Xatodan o‘rganish qanday ishlaydi

Bitta mashq misoli: «Toshkent — O‘zbekistonning …» Model «poytaxti» o‘rniga boshqa so‘zga yuqori ehtimol bersa, xato katta. Algoritm har bir vaznning xatoga qancha ta’sir qilganini hisoblaydi va uni kichik qadam bilan o‘zgartiradi (bu gradient usuli). Keyingi safar to‘g‘ri so‘z ehtimoli biroz oshadi.

Shartli sonlar bilan: to‘g‘ri so‘z ehtimoli birinchi urinishda 0,02, ming marta tuzatishdan keyin 0,40, yanada ko‘p misoldan keyin 0,95 bo‘lishi mumkin. Real jarayonda bu son har safar silliq o‘smaydi.

## Odam fikri bilan sozlash

[InstructGPT maqolasida](https://arxiv.org/abs/2203.02155) avval odamlar yozgan namunalar bilan model sozlangan, keyin javoblar reytingi asosida mustahkamlovchi o‘qitish (RLHF) qilingan. Natijada 1,3 milliard parametrli model javoblari ko‘p hollarda 175 milliardli GPT-3 javoblaridan afzal ko‘rilgan — ya’ni faqat kattalik yetmaydi, moslash ham muhim.

## Level Marketing tajribasi: ma’lumot sifati hal qiladi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz. Biz taxminan 3 000 ta o‘z reklama videomizni transkripsiya qilib, birinchi soniyalarda ushlab qolish, ko‘rish davomiyligi va lid narxini solishtirganmiz. Bu model o‘qitish emas, lekin saboq o‘xshash: tartibli va belgilangan ma’lumot bo‘lmasa, xulosa chiqmaydi.

Maslahatimiz: o‘z biznesingizda AI’ga kerak bo‘ladigan narsalarni — mijoz savollari, to‘g‘ri javoblar, narxlar — bir joyda, sanasi bilan saqlang va shaxsiy ma’lumotlarni olib tashlang. Reklama va CRM ma’lumotlaringizni tartiblashni birga ko‘rishni istasangiz, [bepul auditga yozing](/ariza/).

Qaysi javob to‘g‘ri ekanini belgilaydigan odamni ham tayinlang: narx va shartlarni biladigan menejer bu ishga eng mos. Model yoki xizmat almashsa ham, tartibli ma’lumot sizda qoladi.

## Biznes o‘z modelini o‘rgatishi kerakmi

Ko‘pchilikka noldan o‘qitish kerak emas: u juda katta ma’lumot va hisoblash quvvati talab qiladi. Uch yengilroq yo‘l bor.

| Yo‘l | Qachon | Murakkabligi |
|---|---|---|
| Yaxshi prompt | oddiy, tez ish | past |
| [RAG](/blog/rag-nima/) — hujjatlarni ulash | javob ichki hujjatga tayanishi kerak | o‘rtacha |
| [Fine-tuning](/blog/fine-tuning-nima/) | doimiy bir xil uslub yoki format | yuqoriroq |

Chilonzordagi do‘kon misoli (shartli): narx tez-tez o‘zgaradi, shuning uchun uni modelga o‘rgatish emas, narxlar jadvalini ulash to‘g‘ri.

## Model o‘rgangandan keyin o‘zi o‘rganadimi

Odatda yo‘q: suhbat davomida vaznlar o‘zgarmaydi, model suhbat tarixini kontekst sifatida o‘qiydi. Ba’zi xizmatlar xotira funksiyasi bilan ma’lumot saqlaydi, bu — alohida narsa. Yozganlaringiz keyin o‘qitishga ishlatilishi mumkinmi, xizmatning maxfiylik sozlamasidan tekshiring.

Shu sababli model so‘nggi voqealarni bilmasligi mumkin va eski ma’lumotni aytishi mumkin. Javobni manbadan tekshiring.

## Kichik misol: o‘qitishni qo‘lda ko‘rish

Tasavvur qiling, «model» bitta songa tayanadi: e’lon uzunligidan javob vaqtini taxmin qilmoqchi. Qoida: vaqt = vazn × uzunlik. Vazn avval tasodifiy, masalan 5. Uzunlik 10 bo‘lsa, taxmin 50, haqiqiy javob esa 20. Xato 30. Algoritm vaznni kamaytiradi, aytaylik 3 qiladi: taxmin 30, xato 10. Yana bir qadam — vazn 2: taxmin 20, xato 0.

Haqiqiy katta modelda bunday vaznlar milliardlab bo‘lishi mumkin, misollar ham juda ko‘p, lekin g‘oya shu: taxmin, xato, kichik tuzatish. Bu misol shartli va soddalashtirilgan.

## Nima uchun model xato qilishda davom etadi

O‘qitish tugagach ham uchta sabab qoladi. Birinchisi — ma’lumotda xato yoki eskirgan gap bo‘lgan. Ikkinchisi — model ehtimolga qarab matn tuzadi, shuning uchun silliq, ammo asossiz javob chiqishi mumkin. Uchinchisi — savol noaniq: «narxi qancha?» degan savolda mahsulot ko‘rsatilmagan.

Biznes uchun amaliy xulosa: muhim raqamlarni modelning xotirasiga emas, o‘zingiz bergan hujjatga tayantiring va javobda qaysi hujjatdan olinganini so‘rang. Yuqori xavfli javobni odam tasdiqlasin. Model hujjatsiz aytgan narx, sana yoki qonun bandini tekshirilmaguncha mijozga yubormang.

## Kundalik ish uchun xulosa

Xat qoralamasi, tarjima, qisqacha mazmun kabi ishlarda AI yaxshi yordam beradi. Bugungi ombor qoldig‘i yoki aksiya shartlari kabi yangi va ichki faktni esa u o‘rganmagan.

## Model tanlashda nimani so‘rash kerak

Xizmatdan uch narsani aniqlang: model qaysi sanagacha bo‘lgan ma’lumotni biladi, yozganlaringiz o‘qitishga ishlatiladimi va o‘z hujjatlaringizni ulash mumkinmi. Bu javoblar model nomidan ko‘ra ko‘proq narsani hal qiladi.

## Savol-javob

### AI odam kabi tushunib o‘rganadimi?

Yo‘q. U statistik qonuniyatni o‘rganadi; natija tushunishga o‘xshasa ham, xato qilishi mumkin.

### O‘qitish ma’lumotida xato bo‘lsa-chi?

Model uni takrorlashi mumkin, shuning uchun ma’lumotni tozalash muhim.

### O‘zbek tilida nega xato ko‘proq bo‘lishi mumkin?

O‘qitish matnida o‘zbekcha ulushi kamroq bo‘lsa, sifat past bo‘lishi mumkin. Aniq model uchun sinab ko‘ring.

### Kompyuterda o‘qitsa bo‘ladimi?

Kichik o‘quv modelini ha, katta til modelini esa yo‘q.

## Xulosa

O‘qitish — taxmin, xatoni o‘lchash va vaznlarni tuzatishning uzun sikli, keyin odam fikri bilan moslash. Biznes uchun ko‘pincha yaxshi prompt va tartibli hujjatlar yetadi. Qaysi yo‘l kerakligini vazifadan boshlab hal qiling.

## Shu mavzuda yana

- [Mashinaviy o‘qitish nima: turlari va biznesda misollar](/blog/mashinaviy-oqitish-nima/)
- [LLM katta til modeli nima: ishlashi va biznesda misol](/blog/llm-katta-til-modeli-nima/)
- [Fine-tuning nima: modelni qo‘shimcha o‘qitish va RAG farqi](/blog/fine-tuning-nima/)
