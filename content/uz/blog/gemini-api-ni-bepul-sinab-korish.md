---
title: Gemini API ni bepul sinab ko‘rish: kalit va limitlar
description: Gemini API ni bepul sinab ko‘rish: Google AI Studio’da kalit olish, birinchi so‘rov, bepul daraja limitlari va ma’lumot bilan bog‘liq muhim ogohlantirish.
date: 2026-12-27
slug: gemini-api-ni-bepul-sinab-korish
type: article
tags: Gemini, API, sun’iy intellekt, bepul vositalar
key: gemini-api-ni-bepul-sinab-korish
rubric: biznes
cohort: biz3
---

Gemini API ni bepul sinab ko‘rish uchun Google AI Studio’ga Google akkauntingiz bilan kirib, API Keys sahifasida kalit yaratasiz va uni muhit o‘zgaruvchisiga saqlab, birinchi so‘rovni yuborasiz. Bepul daraja cheklangan so‘rov soni beradi va u yerga yuborilgan ma’lumot Google mahsulotlarini yaxshilashda ishlatilishi mumkin.

## Kimga ochiq

Google’ning [mavjud hududlar ro‘yxatida](https://aistudio.google.com/docs/available-regions) O‘zbekiston bor. [Xizmat shartlariga](https://aistudio.google.com/docs/terms) ko‘ra API’dan foydalanish uchun 18 yoshga to‘lgan bo‘lish kerak va 18 yoshga to‘lmaganlar foydalanadigan mahsulot yaratib bo‘lmaydi (2026-yil dekabr holatiga).

## Kalit olish qadamlari

Kod yozish shart emas, kalitning o‘zi bir necha daqiqada tayyor bo‘ladi.

1. aistudio.google.com ga kiring va shartlarni o‘qing.
2. API Keys sahifasida **Create API key** ni bosing. Yangi foydalanuvchiga standart Google Cloud loyihasi beriladi.
3. Yangi kalit faollashishi bir daqiqacha vaqt olishi mumkin: darhol 401 xatosi chiqsa, biroz kuting.
4. Kalitni parol menejeriga saqlang.
5. Kompyuteringizda `GEMINI_API_KEY` muhit o‘zgaruvchisini o‘rnating.

Google [kalit qo‘llanmasiga](https://aistudio.google.com/docs/api-key) ko‘ra, AI Studio’da yaratilgan yangi kalitlar sukut bo‘yicha faqat Gemini API bilan cheklangan. Eski, cheklanmagan kalitlar rad etilishi mumkin.

## Birinchi so‘rovni yuborish

Kodni bilmasangiz, avval AI Studio oynasida modelga savol berib ko‘ring. API orqali sinash uchun [rasmiy boshlash qo‘llanmasidagi](https://aistudio.google.com/docs/get-started) `curl` namunasini nusxalang: unda model nomi va manzil joriy holatda beriladi. Model nomlari tez o‘zgaradi, shuning uchun eski maqoladagi nomni ko‘chirmang.

So‘rov uch qismdan iborat: manzil, sarlavhadagi kalit va model hamda matn ko‘rsatilgan qism. Javob 401 bo‘lsa kalit, 429 bo‘lsa limit muammosi.

## Bepul daraja limitlari

Limitlar uch o‘lchovda hisoblanadi: daqiqadagi so‘rovlar, daqiqadagi kirish tokenlari va kunlik so‘rovlar. Birortasi oshsa, xato qaytadi. [Google hujjatiga](https://aistudio.google.com/docs/rate-limits) ko‘ra limitlar kalitga emas, loyihaga qo‘llanadi, kunlik hisob esa Tinch okeani vaqti bilan yarim tunda yangilanadi.

Aniq raqam modelga qarab farq qiladi va o‘zgarib turadi, shuning uchun uni AI Studio’dagi rate limit sahifasidan ko‘ring. Ba’zi modellar bepul darajada umuman yo‘q.

| Vazifa | Bepul daraja yetadimi |
|---|---|
| O‘rganish va sinov | ha, ko‘pincha |
| Ichki qoralama matn | ehtimol, ma’lumot nozik bo‘lmasa |
| Mijozlar bilan ishlaydigan bot | xavfli: limit va ma’lumot sharti |
| Katta hajmli qayta ishlash | yo‘q, pullik rejim kerak |

## Ma’lumot haqida muhim ogohlantirish

Bepul (to‘lovsiz) xizmatda yuborgan matn va javoblar Google mahsulotlari va modellarini yaxshilashda ishlatilishi, odam tekshiruvchilar tomonidan o‘qilishi mumkin. Shartlarda maxfiy va shaxsiy ma’lumotni bu xizmatlarga yubormaslik aytilgan. Demak, mijoz ismi, telefoni, shartnomasi va moliyaviy raqamlarni bepul kalit orqali yubormang.

To‘lov hisobi ulangan loyiha boshqa shartda ishlaydi, ularni joriy [shartlardan](https://aistudio.google.com/docs/terms) o‘qing. Shaxsiy ma’lumot haqida [mijozlar bazasi va shaxsga doir ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasi bor.

## Sinov rejasi: uch kunlik tajriba

Kalitni olgach, maqsadsiz o‘ynash o‘rniga qisqa reja tuzing. Birinchi kuni bitta vazifani tanlang va 10 ta haqiqiy, lekin shaxsiy ma’lumotsiz misol yig‘ing. Ikkinchi kuni bir xil ko‘rsatma bilan hammasini ishlating va javoblarni «yaroqli», «tahrir kerak», «yaroqsiz» deb belgilang. Uchinchi kuni ko‘rsatmani bir marta yaxshilang va shu misollarni qayta ishlating.

| Ko‘rsatkich | Nimani ko‘rsatadi |
|---|---|
| Yaroqli javoblar ulushi | model vazifaga mosmi |
| Tahrirga ketgan vaqt | haqiqiy tejash |
| Xato faktlar soni | tekshiruv qanchalik kerak |
| Limit xatolari | bepul daraja yetadimi |

Natijani bir sahifaga yozing: shu asosda pullik rejimga o‘tish yoki voz kechish haqida qaror qilinadi.

## Ko‘rsatmani qanday yozish

Vazifa, auditoriya, format va taqiqni alohida yozing. Masalan: «O‘quv markazi uchun 3 ta e’lon sarlavhasi yoz, ota-onalarga, 40 belgigacha, natija va’dasisiz». Aniq ko‘rsatma limitni ham tejaydi, chunki qayta so‘rov kamayadi.

## Level Marketing tajribasi: avval xavfsiz vazifada sinang

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 30 dan ortiq brend bilan, 200 dan ortiq loyiha qilganmiz.

Bepul kalitni mijoz ma’lumotisiz vazifadan boshlashni maslahat beramiz: e’lon matni variantlari, savol-javob qoralamasi, ichki yo‘riqnomani soddalashtirish. Biz o‘zimiz taxminan 3 000 ta reklama videomizni matnga o‘girib tahlil qilganmiz, bundan bir xulosa chiqadi: AI bilan ishlashda avval katta hajmli, takrorlanadigan vazifani tanlang va natijani o‘lchang.

Natijani sotuvga bog‘lash uchun har sinovni raqamga aylantiring: qancha vaqt tejaldi, javob sifati qanday. Reklama va jarayonlar bo‘yicha qaysi ishni avtomatlashtirish foydaliligini ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Masalan, o‘quv markazi uchun birinchi sinov sifatida kurs haqidagi o‘n ta ommaviy savolga javob qoralamasini tayyorlatish mumkin: unda shaxsiy ma’lumot yo‘q, natijani administrator bir o‘tirishda tekshiradi.

## Bepuldan pullikka qachon o‘tish

Uch belgidan biri paydo bo‘lsa, o‘ylab ko‘ring: tez-tez 429 xatosi, mijoz bilan bog‘liq ma’lumot ishlatish zarurati yoki botning tijoriy ishga tushishi. O‘tishdan oldin byudjet ogohlantirishini sozlang va narxni rasmiy sahifadan hisoblang. Umumiy xarajat tuzilishi [AI xarajatlari](/blog/ai-xarajatlari/) maqolasida.

Kalit sizib chiqsa, yangisini yarating, dasturlarga qo‘ying, ishlaganini tekshirib eskisini o‘chiring va sarfni ko‘rib chiqing.

## Sinovni yakunlash

Tajriba tugagach, ishlatilmaydigan kalitni o‘chiring va kompyuterdagi o‘zgaruvchini olib tashlang. Qaysi ko‘rsatma yaxshi ishlaganini saqlab qo‘ying: keyin boshqa modelga o‘tsangiz, shu misollar bilan tez solishtirasiz.

## Savol-javob

### Bepul kalit uchun karta kerakmi?

Bepul daraja uchun to‘lov hisobi ulash shart emas; ayrim loyihalardan tasdiqlash so‘ralishi mumkin.

### Gemini ilovasi obunasi API beradimi?

Ilova va API alohida. Ilova haqida [Gemini bepul](/blog/gemini-bepul/) maqolasi.

### Kalitni jamoaga ulashsam bo‘ladimi?

Har kim uchun alohida kalit yoki umumiy server orqali foydalaning; kalitni chatda yubormang.

### n8n bilan ishlaydimi?

Ha, chat model sifatida ulash mumkin: [n8n orqali Telegram bot](/blog/n8n-yordamida-telegram-bot-qurish/).

## Xulosa

Bepul kalit o‘rganish uchun yaxshi, lekin maxfiy ma’lumot va ishchi bot uchun emas. Avval kichik vazifada sinang, limit va shartlarni o‘qing. Qaysi jarayondan boshlashni aniqlash uchun bepul auditdan foydalaning.

## Shu mavzuda yana

- [Gemini bepul: nimalar tekin, limitlari va talabalar uchun](/blog/gemini-bepul/)
- [API kalit nima: qayerdan olinadi va qanday himoyalanadi](/blog/api-kalit-nima/)
- [AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi](/blog/ai-xarajatlari/)
