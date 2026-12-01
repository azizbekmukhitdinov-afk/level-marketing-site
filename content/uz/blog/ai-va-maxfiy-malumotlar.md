---
title: AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif
description: AI vositalariga qaysi ma’lumotni kiritmaslik kerak, biznes va shaxsiy tariflar farqi, o‘qitish sozlamalari, anonimlashtirish va shaxsga doir ma’lumotlar qonuni.
date: 2026-12-01
slug: ai-va-maxfiy-malumotlar
type: article
tags: AI, maxfiylik, shaxsiy ma’lumotlar, xavfsizlik, ChatGPT
key: ai-va-maxfiy-malumotlar
rubric: biznes
---

Xodim mijozlar bazasini ChatGPT’ga ko‘chirib «segmentlarga ajrat» deb yozadi — tez, qulay va hech kim buni xavf deb o‘ylamaydi. Lekin bu ma’lumot endi sizning nazoratingizdan chiqdi: u qaysi akkauntda, qancha saqlanadi va model o‘qitishga ishlatiladimi — bularni ko‘pchilik bilmaydi. Maqolada AI’ga nimani hech qachon kiritmaslik, biznes va shaxsiy tariflar farqi, ma’lumotni anonimlashtirish usuli va O‘zbekiston qonunchiligi bilan bog‘liq jihatlarni ko‘rib chiqamiz.

## Ma’lumot AI’ga kirgandan keyin nima bo‘ladi

AI chatiga yozilgan matn uch joyda «yashashi» mumkin:

1. **Suhbatlar tarixi** — akkauntda saqlanadi, akkauntga kirgan har kim ko‘radi. Umumiy parol bilan ishlatiladigan akkaunt bu yerda eng katta teshik.
2. **Provayder serverlari** — xavfsizlik va qonuniy talablar uchun ma’lum muddat saqlanadi.
3. **Model o‘qitish** — ba’zi tarif va sozlamalarda suhbatlar keyingi modellarni yaxshilash uchun ishlatilishi mumkin.

Uchinchi nuqta eng ko‘p qo‘rquv uyg‘otadi, lekin amalda birinchi ikkitasi ko‘proq muammo keltiradi: ishdan ketgan xodim shaxsiy akkauntida qolgan mijozlar ro‘yxati yoki o‘g‘irlangan parol.

## Hech qachon kiritmaslik kerak bo‘lgan ma’lumotlar

| Toifa | Misollar | Nega |
|---|---|---|
| Kirish ma’lumotlari | Parollar, API kalitlari, SMS kodlar, tokenlar | Akkauntni to‘g‘ridan-to‘g‘ri ochadi |
| To‘lov ma’lumotlari | Karta raqami, CVV, hisob raqamlari | Firibgarlik xavfi |
| Hujjatlar | Pasport, ID karta, JShShIR | Shaxsni o‘g‘irlash |
| Sog‘liq ma’lumotlari | Tashxislar, tahlil natijalari | Alohida nozik toifa |
| Biometrik ma’lumotlar | Yuz surati bazasi, ovoz yozuvlari | Qonunda alohida talablar |
| Tijorat siri | Tannarx tuzilmasi, imzolanmagan shartnoma, yetkazib beruvchi narxlari | Raqobat ustunligi yo‘qoladi |
| Mijozlar bazasi to‘liq holda | Ism + telefon + xarid tarixi | Shaxsga doir ma’lumotlar, rozilik doirasidan tashqari |

Qoida oddiy: agar bu ma’lumot raqobatchiga yoki ommaviy kanalga tushsa zarar bo‘ladimi? Ha bo‘lsa — anonimlashtirmasdan AI’ga bermang.

## Biznes va shaxsiy tariflar: farq nimada

Asosiy provayderlar shaxsiy (iste’molchi) va biznes mahsulotlari uchun turli qoidalarni qo‘llaydi. 2026-yil dekabr holatiga rasmiy sahifalarda yozilganlar:

| Provayder | Shaxsiy tarif | Biznes tarif va API | Manba |
|---|---|---|---|
| OpenAI (ChatGPT) | Suhbatlar o‘qitishga ishlatilishi mumkin; «Improve the model for everyone» sozlamasini o‘chirish mumkin. Vaqtinchalik chatlar o‘qitishga ishlatilmaydi, xavfsizlik uchun 30 kungacha saqlanishi mumkin | Biznes ma’lumotlari sukut bo‘yicha o‘qitishga ishlatilmaydi | [help.openai.com](https://help.openai.com/en/articles/7730893-data-controls-faq), [openai.com](https://openai.com/enterprise-privacy/) |
| Anthropic (Claude) | Foydalanuvchi maxfiylik sozlamalarida tanlaydi; incognito chatlar o‘qitishga ishlatilmaydi | Tijorat mahsulotlari va API ma’lumotlari sukut bo‘yicha o‘qitishga ishlatilmaydi | [privacy.claude.com](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training), [tijorat](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training) |
| Google (Gemini, Workspace) | Shaxsiy akkaunt sozlamalarini alohida tekshiring | Workspace mijoz ma’lumotlarini ruxsatsiz o‘qitishga ishlatmaydi | [Workspace privacy hub](https://knowledge.workspace.google.com/admin/gemini/generative-ai-in-google-workspace-privacy-hub) |

Muhim ogohlantirishlar:

- Bu qoidalar o‘zgaradi. Tarif tanlashdan oldin rasmiy sahifani o‘zingiz qayta o‘qing.
- «Like/dislike» bosish ham ahamiyatli: OpenAI va Anthropic sahifalariga ko‘ra, fikr-mulohaza bildirilgan suhbat o‘qitishga ishlatilishi mumkin.
- «O‘qitishga ishlatilmaydi» — «hech qayerda saqlanmaydi» degani emas. Saqlash muddati alohida masala.

Qaysi vositani tanlash haqida umumiy taqqoslash — [ChatGPT yoki Gemini](/blog/chatgpt-yoki-gemini/) maqolasida.

## Anonimlashtirish: ma’lumotni foydali qoldirib, xavfsiz qilish

Ko‘p vazifalar uchun AI’ga aniq ism va telefon kerak emas. Unga tuzilma va naqshlar kerak. Uch usul:

**1. Olib tashlash.** Vazifaga kerak bo‘lmagan ustunlarni o‘chiring. Sotuv tahlili uchun telefon raqami kerak emas.

**2. Almashtirish (psevdonim).** Ismni kod bilan almashtiring: «Mijoz-014». Kalit jadvali (kod → haqiqiy ism) faqat sizning kompyuteringizda qoladi. AI javobidagi kodlarni keyin o‘zingiz qaytarib almashtirasiz.

**3. Umumlashtirish.** Aniq qiymat o‘rniga oraliq bering: tug‘ilgan sana o‘rniga «25–34 yosh», manzil o‘rniga «Chilonzor», aniq summa o‘rniga «1–3 mln so‘m».

Ehtiyot bo‘lish kerak bo‘lgan joy: kichik guruhlarda bir nechta umumiy belgi birgalikda odamni tanitib qo‘yishi mumkin. «Sergeli, 50+ yosh, stomatolog» kabi kombinatsiya kichik bazada bitta odamga to‘g‘ri kelishi mumkin.

## Ishlangan misol: mijozlar bazasini segmentlash

Shartli misol. Kosmetika do‘konida 4 200 qatorli mijozlar bazasi bor: ism, telefon, tug‘ilgan sana, tuman, xaridlar soni, umumiy summa, oxirgi xarid sanasi. Ega AI yordamida qayta xarid kampaniyasi uchun segmentlar ajratmoqchi.

| Ustun | Harakat | AI’ga ketadimi |
|---|---|---|
| Ism | Kod bilan almashtirildi (M-0001…) | Faqat kod |
| Telefon | O‘chirildi | Yo‘q |
| Tug‘ilgan sana | Yosh oralig‘iga aylantirildi | Oraliq |
| Tuman | Qoldirildi | Ha |
| Xaridlar soni, summa | Qoldirildi | Ha |
| Oxirgi xarid sanasi | «Necha kun oldin» ga aylantirildi | Ha |

AI 5 ta segment taklif qildi, masalan «90+ kun xarid qilmagan, 3+ xaridli» — 610 ta kod. Ega kodlarni o‘z jadvalida telefonlarga qaytarib almashtirdi va faqat reklama xabarlariga rozilik bergan mijozlarni qoldirdi — 430 ta. Shunday qilib, AI tahlilni qildi, lekin bironta telefon raqami yoki ism tashqariga chiqmadi. Tayyorgarlikka qo‘shimcha 25 daqiqa ketdi.

## Ulanishlar: Drive, pochta va CRM

Endi AI vositalari faqat chatga yozilgan matnni emas, ulangan xizmatlarni ham o‘qiy oladi: Google Drive, pochta, kalendar, CRM. Bu qulay, lekin xavf boshqacha: siz bitta faylni emas, butun papkaga kirish huquqini berasiz. Ulashdan oldin uchta savolga javob bering:

- AI qaysi papka yoki ma’lumotlarni ko‘ra oladi — hammasinimi yoki faqat tanlanganini?
- Ulanish kimning akkaunti orqali — xodimning shaxsiy akkauntimi yoki kompaniyanikimi?
- Xodim ketganda ulanishni kim va qanday o‘chiradi?

Amaliy qoida: AI uchun alohida papka yarating va unga faqat anonimlashtirilgan yoki ommaviy bo‘lishi mumkin bo‘lgan fayllarni qo‘ying. Butun Drive yoki butun CRM’ni ulash — mijozlar bazasini to‘liq ko‘chirib tashlash bilan deyarli bir xil.

## O‘zbekiston qonunchiligi: nimani bilish kerak

Mijoz va xodim ma’lumotlariga «Shaxsga doir ma’lumotlar to‘g‘risida»gi O‘RQ-547-son Qonun amal qiladi ([lex.uz](https://lex.uz/docs/4396419)). Tadbirkor uchun amaliy xulosalar:

- ma’lumot qaysi maqsadda yig‘ilgan bo‘lsa, shu maqsadda ishlatiladi — AI tahlili bu maqsadga mos keladimi, o‘ylab ko‘ring;
- ma’lumotni uchinchi tomonga berish, shu jumladan xorijiy xizmatga, qonun talablariga mos bo‘lishi kerak;
- ma’lumotlarni saqlash joyi bo‘yicha talablar 2026-yilda o‘zgargan — batafsil [mijozlar bazasi va shaxsga doir ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasida.

AI’ga oid yangi qonun o‘zgarishlari haqida — [AI va qonun](/blog/ai-va-qonun/) maqolasida. Bu yuridik maslahat emas: murakkab holatda yurist bilan maslahatlashing va amaldagi tahririni lex.uz’da tekshiring.

## Jamoa uchun 7 ta qoida

1. Ish uchun faqat kompaniya tomonidan berilgan AI akkauntlari, shaxsiy akkauntlar emas.
2. Umumiy parol yo‘q: har bir xodimga alohida kirish, ketganda darhol o‘chiriladi.
3. Jadvalda «hech qachon kiritilmaydi» ro‘yxati osilgan bo‘ladi.
4. Mijoz va xodim ma’lumotlari faqat anonimlashtirilgan holda.
5. Tijorat siri bo‘lgan hujjatlar — faqat rahbar ruxsati bilan.
6. Fayl va ilovalarni AI’ga ulash (Drive, CRM) faqat ruxsat doirasini tekshirgandan keyin.
7. Xato kiritilgan bo‘lsa, yashirmasdan darhol rahbarga aytiladi — suhbat o‘chiriladi va kerak bo‘lsa parollar almashtiriladi.

Bu qoidalarni jamoaga qanday o‘rgatish — [jamoani AI’ga o‘rgatish](/blog/jamoani-ai-ga-orgatish/) rejasida. Rezyume bilan ishlashdagi alohida holat — [AI bilan xodim tanlash](/blog/ai-bilan-xodim-tanlash/) maqolasida, moliyaviy ma’lumotlar — [AI buxgalteriyada](/blog/ai-buxgalteriyada/).

## Savol-javob

### Pullik tarif avtomatik ravishda xavfsizmi?

Yo‘q. Shaxsiy pullik tarif (masalan, alohida foydalanuvchi obunasi) ham iste’molchi mahsuloti hisoblanishi mumkin. Biznes yoki jamoa tarifi va uning shartlarini alohida tekshiring.

### Suhbatni o‘chirsam, ma’lumot yo‘qoladimi?

Tarixdan yo‘qoladi, lekin provayder uni xavfsizlik yoki qonuniy sabablarga ko‘ra ma’lum muddat saqlashi mumkin. Shuning uchun asosiy himoya — maxfiy ma’lumotni umuman kiritmaslik.

### Juda maxfiy ma’lumotlar bilan ishlash kerak bo‘lsa-chi?

Unda biznes tarifidagi qat’iy sozlamalar yoki kompaniya ichida ishlaydigan lokal modellar haqida o‘ylash kerak. Bu qimmatroq va texnik bilim talab qiladi, shuning uchun avval anonimlashtirish yetarli emasligini tekshiring.

### Xodim shaxsiy ChatGPT’dan foydalanishini qanday nazorat qilaman?

To‘liq nazorat qilish qiyin. Samaraliroq yo‘l — yaxshi korporativ vosita berish va qoidalarni tushuntirish. Qulay rasmiy vosita bo‘lmasa, odamlar shaxsiy akkauntga qaytadi.

## Xulosa

AI bilan ishlashdagi asosiy xavf — model o‘qitish emas, nazoratsiz akkauntlar va keraksiz ma’lumot kiritish. Biznes tarifini tanlang, sozlamalarni rasmiy sahifalarda tekshiring, ma’lumotni anonimlashtiring va jamoaga 7 ta oddiy qoidani o‘rgating. Mijozlar bazangizdan reklamada to‘g‘ri foydalanmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — reklama va lidlar tizimingizni birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
- [AI va qonun: tadbirkor bilishi kerak bo‘lgan qoidalar](/blog/ai-va-qonun/)
- [ChatGPT’dan foydalanish: tadbirkor uchun boshlang‘ich qo‘llanma](/blog/chatgpt-dan-foydalanish/)
