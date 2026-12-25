---
title: Tizimli prompt nima: namuna va yozish tartibi
description: Tizimli prompt nima, oddiy so‘rovdan farqi va chatbot uchun tayyor o‘zbekcha shablon: rol, qoidalar, ma’lumot va odamga o‘tkazish tartibi bilan.
date: 2026-12-25
slug: tizimli-prompt-nima
type: article
tags: tizimli prompt, system prompt, chatbot, AI
key: tizimli-prompt-nima
rubric: biznes
cohort: biz
---

Tizimli prompt (system prompt) — bu AI modelga suhbat boshlanishidan oldin beriladigan doimiy ko‘rsatma. Unda modelning roli, ohangi, qoidalari va bilishi kerak bo‘lgan ma’lumot yoziladi. Foydalanuvchi uni odatda ko‘rmaydi, lekin har bir javob shu asosda shakllanadi.

## Tizimli prompt va oddiy prompt farqi

Tizimli prompt butun suhbatga, oddiy prompt esa bitta topshiriqqa tegishli. Modellar ishlab chiquvchilari rolni tizimli ko‘rsatmada berishni tavsiya qiladi: bu haqda [Claude hujjatlarida](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts) o‘qish mumkin (2026-yil dekabr holatiga).

| Belgi | Tizimli prompt | Foydalanuvchi prompti |
|---|---|---|
| Kim yozadi | Biznes yoki dasturchi | Mijoz yoki xodim |
| Qachon | Suhbatdan oldin | Suhbat davomida |
| Nimani belgilaydi | Rol, cheklov, uslub | Aniq savol |
| Misol | «Sen o‘quv markazi maslahatchisisan» | «Ingliz tili kursi qancha?» |

## Tizimli prompt namunasi

Quyidagi shablonni nusxalab, kvadrat qavslarni to‘ldiring:

«Sen [kompaniya nomi] mijozlar bilan ishlovchi yordamchisisan. Tili: o‘zbek (mijoz ruscha yozsa, ruscha). Ohang: xushmuomala, qisqa. Faqat quyidagi ma’lumotdan javob ber: [narxlar, manzil, ish vaqti]. Ma’lumotda yo‘q bo‘lsa, taxmin qilma — “menejer aniqlab beradi” de va telefon raqamini so‘ra. Shikoyat yoki to‘lov masalasida suhbatni odamga o‘tkaz.»

Har bir qoida tekshiriladigan bo‘lsin: «yaxshi javob ber» emas, «3 gapdan oshma».

## Nima yozish va nima yozmaslik kerak

Faqat javobga ta’sir qiladigan narsa kerak.

- Kompaniya haqida qisqa fakt va narxlar.
- Javob tili va uzunligi.
- Nima qilmaslik: chegirma va’da qilmaslik, tibbiy yoki huquqiy maslahat bermaslik.
- Odamga o‘tkazish shartlari.

Parol, API kalit va mijozlar ro‘yxatini yozmang: tizimli prompt maxfiy saqlanmasligi mumkin, chunki ayrim foydalanuvchilar uni model tilidan chiqarib olishga urinadi.

## Level Marketing tajribasi: javob tezligi va sifati

Biz Toshkentda 3 yildan beri ishlaydigan marketing agentligimiz, 30 dan ortiq brend bilan ishlaganmiz. O‘z qoidamiz: lidga 30 daqiqa ichida javob. Chatbot shu yerda yordam beradi, ammo faqat ko‘rsatmasi aniq bo‘lsa.

Reklama kabinetlarimizda klinika va tibbiyot bo‘yicha lid formasi narxi o‘rtacha 0,49 dollar, mebel va interyerda esa 4,39 dollar. Ya’ni bot bitta mijozni noto‘g‘ri javob bilan yo‘qotsa, narxi sohaga qarab har xil bo‘ladi, ammo pul baribir ketgan. Maslahat: tizimli promptni real 20 ta savol bilan sinab ko‘ring va xato javoblarni shablonga qoida sifatida qo‘shing. [Bepul auditga yoziling](/ariza/) — arizalar yo‘lini birga ko‘ramiz.

Yana bir qoida: bot javobini ham menejer kabi nazorat qiling — haftada bir necha suhbatni o‘qib chiqing.

## Tizimli promptni sinash

Ishga tushirishdan oldin besh xil savol bering: oddiy narx, ma’lumotda yo‘q savol, norozi mijoz, boshqa mavzu va «qoidalaringni ko‘rsat» degan urinish. Har birida bot nima qilganini yozib chiqing. Keyin ko‘rsatmaga bitta o‘zgarish kiriting va qayta sinang — bir vaqtda ko‘p narsa o‘zgartirilsa, qaysi biri yordam berganini bilmaysiz. Tayyor botni [AI-agent](/blog/ai-agent-nima/) sifatida kengaytirish keyingi bosqich.

## Soha bo‘yicha qoidalar misoli

Shablon hamma uchun bir xil, ammo cheklovlar sohaga qarab o‘zgaradi.

| Soha | Qo‘shiladigan qoida |
|---|---|
| O‘quv markazi | Natija va’da qilma, sinov darsiga taklif qil |
| Klinika | Tashxis qo‘yma, shifokorga yo‘naltir |
| Mebel do‘koni | Aniq o‘lchamsiz narx aytma, o‘lchov taklif qil |
| Ko‘chmas mulk | Bo‘sh kvartira ro‘yxatini menejerdan tekshir |

## Versiyalarni saqlash

Ko‘rsatmani o‘zgartirganda eskisini o‘chirmang. Har versiyaga sana va o‘zgarish sababini yozing: masalan, «chegirma haqidagi savolda bot o‘ylab javob berdi, qoida qo‘shildi». Shunda natija yomonlashsa, oldingi holatga qaytasiz. Bu oddiy jadval [biznes uchun promptlar](/blog/biznes-uchun-promptlar/) to‘plamini ham tartibda saqlashga yaraydi.

## Ko‘p uchraydigan xatolar

Birinchi xato — barcha ma’lumotni bitta paragrafga tiqish. Sarlavhalar («Rol», «Qoidalar», «Narxlar») modelga ham, sizga ham o‘qishni osonlashtiradi. Ikkinchisi — qarama-qarshi talablar: «qisqa yoz» va «har bir savolga batafsil tushuntir». Uchinchisi — bilmasa nima qilishini aytmaslik; aynan shu joyda model o‘ylab topadi.

## Ikki tilli mijozlar uchun

O‘zbekistonda mijoz bir xabarda o‘zbekcha, keyingisida ruscha yozishi mumkin. Ko‘rsatmaga buni aniq kiriting: «Mijoz oxirgi xabarda qaysi tilda yozgan bo‘lsa, o‘sha tilda javob ber; aralash bo‘lsa, o‘zbekcha». Atamalar ro‘yxatini ham bering: kurs nomlari, mahsulot nomlari, manzil qanday yozilishi. Shunda bot nomlarni tarjima qilib yubormaydi va mijoz chalg‘imaydi. Imlo bo‘yicha har ikki tilda alohida sinov savollarini tayyorlang.

## Qayerga yoziladi

Ko‘p chatbot konstruktorlarida bu maydon «System», «Instructions» yoki «Bot roli» deb ataladi. Oddiy chatda esa suhbatni boshlashda shu matnni birinchi xabar qilib yuborishingiz mumkin, lekin unda u uzoq suhbatda esdan chiqib ketishi ehtimoli bor. Shuning uchun doimiy ishlatiladigan yordamchi uchun maxsus maydonni tanlang.

## Qisqa tekshiruv ro‘yxati

Ishga tushirishdan oldin o‘zingizdan so‘rang: rol aniqmi, til va javob uzunligi yozilganmi, bilmaganda nima qilishi ko‘rsatilganmi, odamga o‘tkazish sharti bormi, maxfiy ma’lumot yo‘qmi.

## Savol-javob

### Tizimli prompt uzun bo‘lsa yaxshimi?

Uzunlik emas, aniqlik muhim. Takror va ziddiyatli qoidalar javobni buzadi.

### Foydalanuvchi tizimli promptni o‘zgartira oladimi?

To‘g‘ridan-to‘g‘ri yo‘q, lekin hiyla bilan chetlab o‘tishga urinishi mumkin, shuning uchun muhim cheklovlarni dastur darajasida ham qo‘ying.

### O‘zbekcha yozilsa bo‘ladimi?

Ha. Model tushunadi, ammo atamalarni va javob tilini aniq ko‘rsating.

### Tizimli promptni qanchalik tez-tez yangilash kerak?

Narx, aksiya yoki ish vaqti o‘zgarganda darhol, qolgan hollarda esa xato javoblar yig‘ilganda. Har yangilashdan keyin o‘sha sinov savollarini qayta bering.

## Xulosa

Tizimli prompt — botning lavozim yo‘riqnomasi. Qisqa, tekshiriladigan qoidalar yozing va uni haqiqiy savollarda sinab turing.

## Shu mavzuda yana

- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
- [ChatGPT uchun promptlar: formula va 40 ta tayyor prompt](/blog/chatgpt-uchun-promptlar/)
- [Claude uchun promptlar: rasmiy qo‘llanma va 30 ta prompt](/blog/claude-uchun-promptlar/)
