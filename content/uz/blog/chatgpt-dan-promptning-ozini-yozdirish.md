---
title: ChatGPT dan promptning o‘zini yozdirish
description: ChatGPT dan promptning o‘zini yozdirish usuli: 5 qadam, savol berdiradigan tayyor so‘rov, sinov jadvali va do‘kon uchun to‘ldirilgan misol.
date: 2026-12-27
slug: chatgpt-dan-promptning-ozini-yozdirish
type: article
tags: ChatGPT, promptlar, sun’iy intellekt, biznes
key: chatgpt-dan-promptning-ozini-yozdirish
rubric: biznes
cohort: biz3
---

ChatGPT dan promptning o‘zini yozdirish mumkin: vazifani o‘z so‘zingiz bilan tushuntiring, modeldan avval sizga savol berishini, keyin tayyor promptni yozishini so‘rang. So‘ngra o‘sha promptni yangi suhbatda bir necha haqiqiy holatda sinab ko‘ring. Model yozgan prompt qoralama, sinovdan o‘tmaguncha tayyor vosita emas.

## Nima uchun bu usul ishlaydi

Ko‘pchilik promptga nima yozishni bilmaydi: auditoriya, cheklov va format esdan chiqadi. Model savol bergan paytda bu bo‘shliqlar ko‘rinadi. Siz esa o‘zingiz bilgan narsani javob shaklida aytasiz, uni tartibli matnga aylantirish modelning ishi.

Chegarani ham biling: model sizning narx, mijoz va qoidalaringizni bilmaydi. Ularni siz berasiz. OpenAI tavsiyasi ham shu: natija, kontekst, hajm va format haqida aniq yozing ([OpenAI maqolasi](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api)).

## 5 qadamda tayyor prompt

1. Vazifani bir-ikki jumlada yozing: kim uchun, qanday natija.
2. Modeldan 5 tagacha aniqlashtiruvchi savol so‘rang.
3. Savollarga halol javob bering, bilmaganingizni «bilmayman» deng.
4. Tayyor promptni o‘zgaruvchilar bilan yozdiring: [mahsulot], [narx].
5. Yangi suhbatda 3 ta turli holatda sinang va kamchiliklarni ayting.

Yangi suhbat muhim: eski suhbatda model sizning oldingi gaplaringizni biladi, shuning uchun promptning kamchiligi ko‘rinmaydi.

## Ko‘chirib oladigan so‘rov

> Men [vazifa] uchun qayta ishlatiladigan prompt yaratmoqchiman. Sen prompt muharririsan. Hozircha promptni yozma. Avval menga natija, auditoriya, faktlar, cheklovlar va javob formati haqida bittadan, jami 5 tagacha savol ber. Javoblarimdan keyin promptni yoz: bo‘limlari sarlavhali, o‘zgaruvchilar kvadrat qavsda. Prompt oxirida «ma’lumot yetmasa, so‘ra» degan qoida bo‘lsin. Keyin shu prompt qayerda xato berishi mumkinligini 3 bandda ayt.

Oxirgi gap foydali: model o‘z matnining zaif joyini sanaydi, siz esa uni tuzatasiz.

## Misol: gul do‘koni

Shartli misol. Vazifa: «Instagram Direct’da gul narxini so‘raganlarga javob beradigan prompt». Model so‘raydi: narx nimaga bog‘liq, yetkazib berish qayerga, kechki buyurtma qabul qilinadimi, qanday ohang, qachon operatorga o‘tkaziladi. Javoblardan keyin prompt taxminan shunday chiqadi.

> Vazifa: gul do‘koni mijoziga qisqa javob. Ma’lumot: narx [diapazon] so‘m, gul turiga va hajmga bog‘liq; yetkazish [tuman ro‘yxati]; buyurtma [soat] gacha. Qoidalar: narxni o‘ylab topma; aniq narx uchun bayram, rang va byudjetni so‘ra; shikoyat yoki korxona buyurtmasi bo‘lsa, «operator bog‘lanadi» deb yoz. Javob 3 jumladan oshmasin, o‘zbek yoki rus tilida, mijoz yozgan tilda.

Sinov jadvali:

| Sinov savoli | Kutilgan javob | Natija |
|---|---|---|
| «Atirgul qancha?» | diapazon va aniqlovchi savol | |
| «Kecha gul so‘lgan keldi» | uzr va operatorga o‘tkazish | |
| «100 ta buket kerak» | operatorga o‘tkazish | |

## Level Marketing tajribasi: prompt ham brifdan boshlanadi

Level Marketing — Toshkentdagi marketing agentligi, asoschimiz Aziz Muxitdinov 6 yil marketingda ishlagan, agentlikka 3 yil bo‘ldi. Bizning 6 bosqichli jarayonimiz brifdan boshlanadi: «A nuqtasi» aniqlanmasa, strategiya yozib bo‘lmaydi. Modelga savol berdirish ham shu brif vazifasini bajaradi.

Yana bir amaliy qoida: model tuzgan promptni ishga qo‘yishdan oldin uni mijoz bilan kundalik gaplashadigan odamga o‘qiting. U qaysi savol yetishmayotganini tez aytadi. Vazifaga ikkinchi odamning nazari deyarli doim nimadir qo‘shadi.

Mijozlarga javob tezligi ham qoidamizda bor: arizaga 30 daqiqa ichida javob beramiz. Sun’iy intellekt tayyor javob qoralamasini tez chiqaradi, ammo narx va muddatni odam tasdiqlashini maslahat beramiz. CRM tizimimizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadi. Sizning arizalaringiz qayerda yo‘qolayotganini birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

## Promptni qanday yaxshilash va saqlash

Xato javobni ko‘rsatib, nima noto‘g‘ri ekanini yozing: «model chegirma va’da qildi, buni taqiqla». Har o‘zgarishdan keyin eski sinov savollarini qayta o‘tkazing, aks holda bir xatoni tuzatib, boshqasini qo‘shasiz. Yakuniy variantni sana bilan hujjatda saqlang. Narx o‘zgarsa, avval shu hujjatni yangilang. Tayyor namunalar uchun [Biznes uchun promptlar: 25 ta tayyor prompt va moslash qoidasi](/blog/biznes-uchun-promptlar/) va doimiy ko‘rsatma uchun [Tizimli prompt nima: namuna va yozish tartibi](/blog/tizimli-prompt-nima/) maqolalari bor.

## Uchta vazifa uchun tayyor boshlanish

Birinchi jumlani o‘zgartirsangiz, yuqoridagi so‘rov boshqa ishlarga ham moslashadi.

- Hisobot: «Haftalik reklama raqamlarini rahbar uchun yarim sahifada tushuntiradigan prompt yozmoqchiman». Model qaysi ko‘rsatkichlar borligi va rahbar qanday qaror qabul qilishini so‘rashi kerak.
- Kontent reja: «Ikki haftalik Instagram rejasi tuzadigan prompt kerak». Kutiladigan savollar: nima sotiladi, kim suratga oladi, haftasiga nechta post real.
- Xodim yo‘riqnomasi: «Yangi administrator uchun qo‘ng‘iroqqa tayyorlov mashqi o‘tkazadigan prompt». Model mijoz turlari va taqiqlangan va’dalarni so‘rashi lozim.

Model savol bermasdan darhol prompt yozib yuborsa, «hali yozma, avval savol ber» deb to‘xtating. Aks holda bo‘shliqlar umumiy gaplar bilan to‘ldiriladi.

## Qaysi hollarda bu usul kerak emas

Bir martalik oddiy savolga prompt yozdirish vaqtni oladi. Usul takrorlanadigan ishlarda o‘zini oqlaydi: mijoz javoblari, hisobot shakli, kontent reja. Huquqiy, tibbiy yoki moliyaviy javob beradigan promptlarni mutaxassis ko‘rishi shart. Mijozlarning shaxsiy ma’lumotlarini sinov savollariga qo‘ymang.

## Promptni topshirishdan oldingi tekshiruv

Jamoaga tarqatishdan avval besh narsani belgilang: vazifa bir jumlada tushunarlimi; o‘zgaruvchilarning hammasi izohlanganmi; model nimani va’da qilmasligi yozilganmi; qachon odamga o‘tkazilishi ko‘rsatilganmi; kim va qachon yangilaydi. Oxirgi bandda aniq ism bo‘lsin, aks holda eskirgan narx oylab yuraveradi.

## Savol-javob

### ChatGPT yozgan prompt boshqa vositada ishlaydimi?

Ko‘pincha asosiy tuzilma ishlaydi, lekin javob uslubi farq qiladi. Har vositada qayta sinang.

### Promptni inglizcha yozdirish kerakmi?

Shart emas. Javob tili va ohangi aniq yozilsa, o‘zbekcha prompt ham ishlaydi.

### Nega javoblar har safar farq qiladi?

Model matnni ehtimollik bilan yozadi. Muhim faktlarni promptda qat’iy belgilang va namuna qo‘shing.

### Nechta savol berishini so‘rash kerak?

5 ta atrofida yetarli; juda ko‘p savol jarayonni cho‘zadi.

## Xulosa

Modeldan avval savol, keyin prompt so‘rang va uni yangi suhbatda sinang. Uch sinov savoli bilan zaif joylar tez topiladi. Yozishmalaringizda ariza yo‘qolayotgan bo‘lsa, faqat prompt emas, jarayonning o‘zini ko‘rish kerak: bepul auditdan boshlang.

## Shu mavzuda yana

- [Promptga misol va namunalarni to‘g‘ri berish](/blog/promptga-misol-va-namunalarni-togri-berish/)
- [Yomon prompt nima uchun ishlamaydi: AI shablon javobi](/blog/ai-yordamida-yomon-prompt-nima-uchun-ishlamaydi/)
- [Biznes uchun promptlar: 25 ta tayyor prompt va moslash qoidasi](/blog/biznes-uchun-promptlar/)
