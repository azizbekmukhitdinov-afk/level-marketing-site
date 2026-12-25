---
title: AI workflow nima: ish jarayoni, turlari va namuna sxema
description: AI ish jarayoni (workflow) nima: agentdan farqi, asosiy sxemalar, arizaga javob berishning tayyor namunasi, so‘mda hisob va joriy etish tartibi.
date: 2026-12-25
slug: ai-ish-jarayoni-workflow-nima
type: article
tags: AI workflow, avtomatlashtirish, AI agent, biznes
key: ai-ish-jarayoni-workflow-nima
rubric: biznes
cohort: biz
---

AI workflow — bu sun’iy intellekt ishtirok etadigan, oldindan belgilangan qadamlar ketma-ketligidan iborat ish jarayoni. Masalan: ariza keldi → AI mavzusini aniqladi → javob qoralamasi tayyorlandi → menejer tasdiqladi → CRM yangilandi. Qadamlar va shartlarni odam oldindan belgilaydi.

## Workflow va AI agent farqi

Anthropic’ning [agentlar haqidagi maqolasida](https://www.anthropic.com/engineering/building-effective-agents) farq shunday tushuntiriladi: workflow’da modellar va vositalar oldindan yozilgan yo‘l bo‘yicha boshqariladi, agentda esa model o‘z jarayoni va vositalarini o‘zi tanlaydi.

| Jihat | Workflow | Agent |
|---|---|---|
| Yo‘l | oldindan belgilangan | model tanlaydi |
| Natija | bashorat qilsa bo‘ladi | o‘zgaruvchan |
| Nazorat | oson | qiyinroq |
| Narx | hisoblash oson | qadamlar soniga bog‘liq |
| Qachon | takroriy, aniq vazifa | ochiq, noaniq vazifa |

Agent tushunchasi batafsil [AI-agent nima](/blog/ai-agent-nima/) maqolasida. Ko‘p hollarda oddiy workflow yetadi.

## Asosiy sxemalar

- **Zanjir**: natija bosqichma-bosqich keyingisiga o‘tadi (matn → tekshiruv → tarjima).
- **Yo‘naltirish**: so‘rov turiga qarab turli tarmoqqa (shikoyat, narx, texnik savol).
- **Parallel**: bir nechta tekshiruv bir vaqtda.
- **Tekshirib yaxshilash**: bir model yozadi, boshqasi baholaydi.

Odam tasdiqlaydigan nuqta deyarli har sxemada foydali.

## Namuna: o‘quv markazida ariza jarayoni

Shartli misol, qadamlar va mas’ullar bilan:

| Qadam | Kim bajaradi | Natija |
|---|---|---|
| 1. Instagram yoki sayt arizasi keldi | tizim | CRM’da yozuv |
| 2. Savol turini aniqlash | AI | kurs, narx, jadval |
| 3. Javob qoralamasi | AI | tayyor matn |
| 4. Tekshirish va yuborish | menejer | mijozga javob |
| 5. Javobsiz bo‘lsa eslatma | tizim | vazifa |
| 6. Haftalik hisobot | tizim + rahbar | yaxshilash |

Eng muhimi — 4-qadam: narx va joy sonini AI o‘ylab topmasligi kerak.

## Foydani so‘mda hisoblash (shartli misol)

Oyiga 500 ta savol keladi, qoralama har biriga 3 daqiqa tejaydi: 1 500 daqiqa = 25 soat. Menejer soati 30 000 so‘m bo‘lsa, tejash 750 000 so‘m. Vosita va xizmat oyiga 400 000 so‘m bo‘lsa, sof foyda 350 000 so‘m, ustiga tezroq javob. Xatoni tekshirish vaqtini ham hisobga oling; raqamlaringiz boshqacha bo‘lsa, natija teskari chiqishi mumkin. Xarajat tarkibi [AI xarajatlari](/blog/ai-xarajatlari/) maqolasida.

## Level Marketing tajribasi: eslatma eng foydali qadam bo‘lishi mumkin

Level Marketing’da o‘z CRM tizimimizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi. Bu katta «hamma narsani qiladigan» tizim emas, balki aniq vazifali bo‘g‘in: ariza yo‘qolmasligiga xizmat qiladi. Mijoz bilan ishlashda 30 daqiqa ichida javob berishga intilamiz, va jarayon shu qoidaga qurilsa, natijani o‘lchash oson.

Maslahatimiz: birinchi workflow’ni eng ko‘p unutiladigan qadamdan boshlang, keyin qoralama va saralashni qo‘shing. Jarayoningizni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Jarayonni kim kuzatishini ham yozib qo‘ying: eslatma kelib, hech kim javob bermasa, avtomatika foyda bermaydi. Rahbar haftada bir marta ochiq qolgan vazifalarni ko‘rsa, tartib saqlanadi.

Shunda qaysi bosqichda ariza tiqilib qolayotgani ham ko‘rinadi. Avval qog‘ozda, keyin dasturda sinab ko‘ring: shunda keraksiz qadamlar erta ko‘rinadi.

## Joriy etish tartibi

1. Hozirgi jarayonni qog‘ozga chizing.
2. Eng ko‘p vaqt yoki xato beradigan qadamni toping.
3. Kirish va chiqish ma’lumotini aniq yozing.
4. Vosita tanlang: CRM ichidagi avtomatika yoki [n8n](/blog/n8n-qanday-ishlatiladi/) kabi konstruktor.
5. 20 ta haqiqiy misolda sinang.
6. Odam tasdiqlaydigan nuqta qo‘ying.
7. Bir oy o‘lchang, keyin kengaytiring.

Xato bo‘lganda nima qilinishi ham yozilsin: tizim javob bermasa, ariza kimga o‘tadi.

## Tipik xatolar

- Tartibsiz jarayonni avtomatlashtirish — tartibsizlik tezlashadi.
- Mas’ulni belgilamaslik.
- Javobni tekshirmasdan mijozga yuborish.
- Shaxsiy ma’lumotni keraksiz qadamga uzatish.
- Natijani o‘lchamaslik.

## Boshqa sohalar uchun uchta tayyor g‘oya

Quyidagilar shartli misollar, o‘z biznesingizga moslang:

| Soha | Kirish | AI qadami | Odam qadami |
|---|---|---|---|
| Klinika | Telegram’ga savol | bo‘limni aniqlash | ro‘yxatdan o‘tkazish |
| Onlayn do‘kon | qaytarish so‘rovi | sababni toifalash | qaror |
| Qurilish mollari | ulgurji so‘rov | ro‘yxatdan hisob qoralamasi | narxni tasdiqlash |

Har bir workflow uchun bitta sahifa yozing: nima ishga tushiradi, qaysi qadamlar bor, kim javobgar, muvaffaqiyat nima bilan o‘lchanadi. Shu hujjat bo‘lmasa, ssenariyni tuzgan odam ketganda hech kim tushunmaydi.

## Sinov rejasi

Ishga tushirishdan oldin qiyin misollarni ham tekshiring: bo‘sh xabar, ikki tilda yozilgan savol, jahl bilan yozilgan shikoyat, mavzuga aloqasiz so‘rov. Har birida tizim nima qilishi kerakligini oldindan yozing. Noaniq holatda eng to‘g‘ri javob — odamga o‘tkazish. Bir hafta davomida natijalarni qo‘lda ko‘rib chiqing va faqat shundan keyin nazoratni kamaytiring.

## Qachon workflow kerak emas

Oyiga bir-ikki marta bo‘ladigan ishni avtomatlashtirish qurishdan qimmatroq tushadi. Qoidasi har safar o‘zgaradigan yoki xatosi juda qimmat qaror ham nomzod emas: avval jarayonni barqaror qiling.

## Natijani qaysi raqamlar bilan o‘lchash

Ishga tushirishdan oldin bir hafta davomida hozirgi holatni yozib oling, keyin solishtiring. To‘rtta raqam yetadi: arizaga birinchi javobgacha o‘tgan vaqt, javobsiz qolgan arizalar soni, xodim tuzatgan qoralamalar ulushi va oyiga sarflangan pul. Tuzatishlar ko‘p bo‘lsa, muammo modelda emas, unga berilgan ma’lumotda bo‘lishi mumkin: narx ro‘yxati eskirgan yoki qoida noaniq yozilgan. Har oy bitta eng ko‘p takrorlanadigan xatoni tuzating va natijani qayta o‘lchang.

## Ma’lumot tartibi nega hal qiluvchi

Workflow unga berilgan ma’lumotdan yaxshi ishlay olmaydi. Ishga tushirishdan oldin narx ro‘yxati, jadval va shartlarni bitta joyga yig‘ing va kim yangilashini belgilang. CRM’dagi holat nomlari ham bir xil bo‘lsin: «yangi», «aloqada», «to‘langan» kabi. Bitta xodim holatni yangilamasa, eslatma noto‘g‘ri odamga boradi. Shuning uchun ba’zan birinchi ish AI emas, maydonlar va holatlarni tartibga solishdir.

## Savol-javob

### Workflow uchun dasturchi kerakmi?

Oddiy zanjir kodsiz vositada quriladi. Murakkab ulanish uchun dasturchi kerak bo‘lishi mumkin: [API nima](/blog/api-nima/).

### Workflow’ni qayerdan boshlash kerak?

Kuniga takrorlanadigan, natijasi tekshiriladigan bitta vazifadan.

### Agent yaxshiroqmi?

Har doim emas. Aniq qadamli ishda workflow arzon va bashoratli.

### AI xato qilsa-chi?

Tekshiruv nuqtasi va xatolarni yozib borish jurnali bo‘lsin.

## Xulosa

AI workflow — AI bosqichlari bor aniq ish tartibi. Kichikdan, o‘lchov bilan boshlang. [Bepul audit](/ariza/) orqali birinchi nuqtani tanlaymiz.

## Shu mavzuda yana

- [Multi-agent tizim nima: tuzilishi, misol va narxi](/blog/multi-agent-tizim-nima/)
- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
- [API nima: oddiy misollar bilan biznes uchun tushuntirish](/blog/api-nima/)
