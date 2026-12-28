---
title: Qwen qanday ishlatiladi: rejimlar, prompt va API kalit
description: Qwen qanday ishlatiladi: birinchi savoldan hujjat, rasm va veb-qidiruvgacha, tayyor prompt shabloni, to‘ldirilgan misol, so‘mda hisob va API kalit olish.
date: 2026-12-24
slug: qwen-qanday-ishlatiladi
type: article
tags: Qwen, Qwen Chat, prompt, sun’iy intellekt, API kalit
key: qwen-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Qwen shunday ishlatiladi: [chat.qwen.ai](https://chat.qwen.ai/) saytiga yoki rasmiy ilovaga kirasiz, rejimni tanlaysiz, vazifani kim uchun, qanday ma’lumot bilan va qaysi shaklda kerakligini yozib yuborasiz. Javobni tekshirib, aniqlashtiruvchi xabar bilan yaxshilaysiz. Murakkab ishga chuqur o‘ylash, yangi ma’lumotga veb-qidiruv yoqiladi.

Quyida birinchi 10 daqiqadagi qadamlar, qaysi vazifaga qaysi rejim, tayyor prompt shabloni, to‘ldirilgan misol, xodim vaqtini so‘mda hisoblash va API kalit olish tartibi bor. Bu mustaqil qo‘llanma: Qwen yoki Alibaba sahifasi emas, parol va to‘lov ma’lumotini so‘ramaymiz.

## Boshlashdan oldin: kirish va ilova

Akkaunt ochish va kirish usullari (email, Google, GitHub, Apple) [Qwen kirish](/blog/qwen-kirish/) maqolasida, ilovani o‘rnatish esa [Qwen yuklab olish](/blog/qwen-yuklab-olish/) sahifasida. Telefon yoki kompyuterga hech narsa o‘rnatmasdan, brauzerda ham ishlasa bo‘ladi. [Foydalanish shartlariga](https://qwen.ai/termsservice) ko‘ra xizmatdan foydalanish uchun yosh cheklovi bor, ro‘yxatdan o‘tishda shartlarni o‘qing.

Bepul boshlash mumkin, pullik Lite, Plus va Pro tariflari limitni oshiradi: tafsilotlar [Qwen narxi](/blog/qwen-narxi/) va [Qwen bepul](/blog/qwen-bepul/) maqolalarida.

## Qwen’dan foydalanish: birinchi suhbat

1. Yangi suhbat oching.
2. Model tanlagich va rejim tugmasini toping. Qwen o‘z [e’lonida](https://qwen.ai/blog?id=qwen3.5) uch rejimni tasvirlagan: **Auto** (o‘zi qancha o‘ylashni tanlaydi), **Thinking** (qiyin masalani chuqur o‘ylaydi) va **Fast** (tez javob). Ekrandagi nomlar versiyaga qarab farq qilishi mumkin.
3. Yozish maydoniga vazifani to‘liq yozing, keyin yuboring.
4. Javobni o‘qib, «qisqaroq», «jadval qil», «birinchi punktni misol bilan yoz» kabi aniqlik kiriting.
5. Mavzu butunlay o‘zgarsa, yangi suhbat oching: eski ko‘rsatmalar yangi javobga aralashmasin.

[Ilovaning rasmiy tavsifi](https://apps.apple.com/uz/app/id6757738627) matn va tarjimadan tashqari rasm yaratish va tahrirlash, rasm ichidagi matnni o‘qish, video yaratish, veb-qidiruv, chuqur o‘ylash, taqdimot va kod yozish imkoniyatlarini sanaydi. Har bir tugma sizning versiyangizda bo‘lishi shart emas, va ayrimlari tarifga bog‘liq.

## Qaysi vazifaga qaysi rejim

| Vazifa | Tanlang | Nima qo‘shing |
|---|---|---|
| Qisqa post, sarlavha, tarjima | Fast yoki Auto | ohang va uzunlik |
| Smeta, jadval, mantiqiy hisob | Thinking | barcha raqamlar va formula |
| Bozor yoki yangi narx haqida savol | veb-qidiruv | «manba havolasini ko‘rsat» |
| Uzun hujjatdan xulosa | fayl yuklash | qaysi savolga javob kerak |
| Reklama uchun vizual g‘oya | rasm yaratish | format, ranglar, matnsiz yoki matnli |
| Landing qoralamasi | veb-sahifa yaratish | maqsad, bo‘limlar, tugma matni |

Qoida: oddiy ishga og‘ir rejim vaqtni oladi, hisob-kitobga tez rejim esa xato xavfini oshiradi.

## Yaxshi prompt: 5 qismli shablon

Qwen savolning o‘zidan sizning biznesingizni bilmaydi. Quyidagini nusxa oling va kvadrat qavslarni to‘ldiring:

```
Vazifa: [nima kerak, bitta gapda].
Kim uchun: [xaridor kim, qayerda yashaydi].
Ma’lumot: [mahsulot, narx, muddat, shartlar].
Shakl: [necha variant, necha qator, qaysi til].
Cheklov: [yangi fakt qo‘shma, va’da berma;
ma’lumot yetmasa savol ber].
```

## To‘ldirilgan misol: mebel do‘koni (shartli)

```
Vazifa: oshxona mebeli uchun Telegram e’loni yoz.
Kim uchun: Toshkentda yangi uyga ko‘chayotgan oilalar.
Ma’lumot: MDF fasad, o‘lcham bo‘yicha, muddat 20 kun,
narx metriga 1 800 000 so‘mdan, o‘lchov bepul.
Shakl: 2 variant, har biri 5 qator, o‘zbek tilida.
Cheklov: «eng arzon», «kafolatlangan» so‘zlarini ishlatma,
berilmagan fakt qo‘shma. Yetishmasa savol ber.
```

Javobni uch joyda tekshiring: narx va muddat o‘zgarmaganmi, sizda yo‘q xususiyat (masalan, «import furnitura») qo‘shilmaganmi, o‘zbekcha matn jonli eshitiladimi. Keyin bir xabar bilan to‘g‘rilang: «2-variantni qoldir, birinchi qatorda muammoni ayt, tugmaga “O‘lchovga yozilish” deb yoz».

## Yana 3 ta tayyor so‘rov

**E’tirozga javob:**

```
Mijoz «qimmat» dedi. Mahsulot: [nomi, narxi, nimasi bilan
farqlanadi]. 2 ta javob yoz: biri 2 gap, biri misol bilan.
Chegirma va kafolat va’da qilma.
```

**Tarjima:**

```
Quyidagi ruscha xatni o‘zbekchaga o‘gir. Ohang: hurmatli,
sodda. Raqam, ism va sanalarni o‘zgartirma. Noaniq joyni
alohida ko‘rsat.
```

**Kontent-reja:**

```
Toshkentdagi [biznes turi] uchun 2 haftalik kontent-reja tuz.
Jadval: kun, mavzu, format, birinchi qator. Xaridor: [kim].
Bizda yo‘q aksiya va faktlarni o‘ylab topma.
```

Har biridan keyin natijani o‘zingiz tahrirlang. Yaxshi chiqqan so‘rovni umumiy hujjatga saqlang: keyingi xodim noldan boshlamaydi.

## Telefonda ishlash

Ilovada tartib o‘sha: yangi suhbat, rejim, vazifa. Narxnoma yoki yuk xatini suratga olib, jadvalga ko‘chirishni so‘rang, keyin raqamlarni qog‘oz bilan solishtiring. Versiyangizda ovozli kiritish bo‘lsa, qoralama tez yoziladi, lekin ism va summani ko‘z bilan tekshiring. Mikrofon va kamera ruxsatini faqat vazifaga kerak bo‘lganda bering.

## Uzun hujjat va rasm bilan ishlash

Hujjatni yuklab, savolni aniq bering: «Shartnomadagi to‘lov muddati, jarima va bekor qilish shartlarini jadval qil, har biriga bet raqamini yoz». Bet raqami talab qilinsa, javobni o‘zingiz tez solishtirasiz. Rasm yuklaganda ham xuddi shunday: «Chekdagi summani o‘qi, noaniq raqam bo‘lsa, ayt».

Mijoz ma’lumoti, pasport, bank rekvizitlari va ichki narxni yuklamang. Qoidalar [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasida.

## Veb-qidiruv va chuqur tadqiqot

Kurs, qonun yoki raqobatchi narxi kabi tez o‘zgaradigan savolda qidiruvni yoqing. «Manbalarni havola bilan ber» deb yozing va har bir raqam uchun havolani ochib ko‘ring: model manbani noto‘g‘ri o‘qishi yoki eskisini olishi mumkin. Soliq va huquqiy masalada yakuniy javob sifatida faqat rasmiy saytga tayaning.

## Level Marketing tajribasi: AI javobini ishga qanday aylantiramiz

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis bor va 200 dan ortiq loyiha amalga oshirilgan. Har qanday AI, jumladan Qwen bilan ishlaganda ham bizning maslahatimiz bitta: natijani kim tekshirishini oldindan belgilang.

Agentlikdagi ish 6 bosqichdan iborat: brif va A nuqta, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot va B nuqta. Shu mantiqni Qwen’ga ham qo‘llash qulay. Avval A nuqtani yozing: hozir bitta e’lon yoki javobga necha daqiqa ketadi va nechta xato chiqadi. Keyin Qwen’ni faqat bitta bosqichga, masalan kontent qoralamasiga ulang. Ikki haftadan so‘ng vaqt va xatolarni qayta o‘lchang.

Kreativni baholashda taassurotga tayanmaslik kerak. Biz o‘zimizning taxminan 3 000 ta reklama videomizni transkripsiya qilib, hook rate, hold rate va lid narxini solishtirganmiz. Sizda ham shunday oddiy jadval bo‘lsin: matn varianti, sarflangan pul, kelgan ariza. Meta lead-forma reklamalari bo‘yicha o‘rtacha ariza narxi kabinetlarimizda nishaga qarab keskin farq qiladi: ta’limda taxminan $1,59, mebel va interyerda $4,39, B2B’da $1,89. Demak, «AI yozgan matn zo‘r» degan xulosa o‘z nishangiz raqamisiz hech narsa bermaydi.

Ariza kelsa, javobni kechiktirmang: AI qoralama tayyorlaydi, mijozga esa 30 daqiqa ichida odam javob berishi kerak. Reklama va javob jarayonini birga ko‘rib chiqmoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Vaqt hisobi: obuna o‘zini oqlaydimi

Shartli misol. Do‘kon oyiga 40 ta mahsulot kartochkasi yozadi. Qo‘lda bittasi 15 daqiqa, Qwen qoralamasi va tekshiruv bilan 5 daqiqa.

| Ko‘rsatkich | Qo‘lda | Qwen bilan |
|---|---|---|
| 40 kartochka | 10 soat | 3 soat 20 daqiqa |
| Xodim soati (shartli) | 40 000 so‘m | 40 000 so‘m |
| Mehnat qiymati | 400 000 so‘m | 133 333 so‘m |

Tejash taxminan 266 700 so‘m. 2026-yil 24-dekabr kursida ($1 = 12 064,88 so‘m, [cbu.uz](https://cbu.uz/uz/arkhiv-kursov-valyut/)) Lite $4 taxminan 48 300 so‘m. Bepul limit yetmasa, pullik tarif bu holatda o‘zini oqlaydi. Lekin kartochkalarni tekshirish o‘rtacha 10 daqiqaga chiqsa, tejash 133 000 so‘mga tushadi. Shuning uchun o‘z vaqtingizni o‘lchang.

## Qwen API kalitini qanday olish

Bot yoki saytga ulash kerak bo‘lsa, chat obunasi emas, API kalit kerak. [Rasmiy yo‘riqnoma](https://www.alibabacloud.com/help/en/model-studio/get-api-key) bo‘yicha:

1. Alibaba Cloud akkaunti bilan Model Studio konsoliga kiring.
2. API Key sahifasida yuqori o‘ngdan hududni tanlang (xalqaro foydalanuvchiga odatda Singapur). Har hududning kaliti va manzili alohida.
3. **Create API Key** tugmasini bosib, workspace va ruxsatlarni tanlang.
4. Kalitni shu zahoti saqlang: to‘liq ko‘rinishi faqat yaratilganda chiqadi.
5. Kalitni kodga yozmasdan, muhit o‘zgaruvchisida saqlang va hech kimga yubormang.

Kalit turlari ham bor: odatiy sarfga qarab to‘lov `sk-` bilan, Token Plan va Coding Plan `sk-sp-` bilan boshlanadi; kalitni mos Base URL bilan juftlang, aks holda 401 yoki 403 xatosi chiqadi. Narxlar [rasmiy jadvalda](https://www.alibabacloud.com/help/en/model-studio/model-pricing): masalan, qwen3.8-flash uchun 1 million token kirishi $0,15, chiqishi $0,47. Bepul kvota shartlari va hisobdan himoya [Qwen bepul](/blog/qwen-bepul/) maqolasida.

## Cheklovlar, filtr va «senzurani olib tashlash»

Qwen ham boshqa chatlar kabi ayrim so‘rovlarga javob bermasligi yoki xavfsizlik ogohlantirishini ko‘rsatishi mumkin. Filtrni aylanib o‘tish usullarini tavsiya qilmaymiz: bu [foydalanish shartlari](https://qwen.ai/termsservice)ga zid bo‘lishi va akkauntni yo‘qotishga olib kelishi mumkin. Ish vazifangiz xato bloklansa, so‘rovni aniqroq yozing: kim uchun va nima maqsadda kerakligini ayting. Texnik xato matnlari [Qwen ishlamayapti](/blog/qwen-ishlamayapti/) sahifasida.

## Ko‘p uchraydigan xatolar

- **Bir qatorli so‘rov.** «Reklama yoz» desangiz, umumiy javob olasiz. Shablondan foydalaning.
- **Javobni tekshirmaslik.** Narx, sana va ismni har doim solishtiring.
- **Hamma vazifaga bitta suhbat.** Eski ko‘rsatma yangi ishga aralashadi.
- **Maxfiy ma’lumot yuklash.** Ishonchingiz komil bo‘lmasa, yubormang.
- **O‘zbekcha matnga ko‘r ishonish.** Ona tilida so‘zlashuvchi o‘qib chiqsin.
- **API kalitni chatga yoki GitHub’ga tashlash.** Oshkor bo‘lsa, darhol o‘chirib, yangisini yarating.

Sifat model va versiyaga qarab o‘zgaradi. Qwen ochiq og‘irlikdagi modellarining biznesga qanday mos kelishi [Qwen AI nima](/blog/qwen-biznes-uchun/) maqolasida, boshqa vositalar bilan taqqoslash [AI vositalari taqqoslash](/blog/ai-vositalari-taqqoslash/) sahifasida.

## Savol-javob

### Qwen qanday ishlatiladi?

Saytda yoki ilovada kirib, rejim tanlaysiz va vazifani ma’lumot, shakl hamda cheklov bilan yozasiz. Javobni tekshirib, aniqlashtirasiz.

### Qwen’ni o‘rnatish shartmi?

Yo‘q, brauzerda ishlaydi. Ilova va lokal o‘rnatish alohida maqolada.

### Qwen API kalitini qayerdan olish mumkin?

Alibaba Cloud Model Studio’dagi API Key sahifasidan. Chat obunasi bilan kalit bir narsa emas.

### Qwen’da senzurani qanday olib tashlash mumkin?

Bunday yo‘llarni tavsiya qilmaymiz. So‘rovni maqsad va kontekst bilan aniqroq yozing.

## Xulosa

Bugun bitta real vazifani oling, 5 qismli shablonni to‘ldiring va javobni uch joyda tekshiring. Ikki hafta vaqt va xatoni yozib boring: shunda Qwen sizga kerakmi yoki yo‘qmi, raqam bilan bilasiz. AI va reklamani birga sozlash uchun [bepul audit so‘rang](/ariza/).

## Shu mavzuda yana

- [Qwen AI nima: bepul chat, o‘zbek tili va ochiq modellar](/blog/qwen-biznes-uchun/)
- [Qwen narxi: Lite, Plus, Pro obunalari va API to‘lovi](/blog/qwen-narxi/)
- [Qwen ishlamayapti: xato matnlari va yechimlar](/blog/qwen-ishlamayapti/)
