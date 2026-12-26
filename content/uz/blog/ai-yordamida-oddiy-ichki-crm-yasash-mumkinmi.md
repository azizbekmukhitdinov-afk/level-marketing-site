---
title: AI yordamida oddiy ichki CRM yasash mumkinmi
description: AI yordamida oddiy ichki CRM yasash mumkinmi: qachon mumkin, qaysi yo‘l qulay, jadval ustunlari, tayyor prompt, shaxsiy ma’lumot qoidasi va xavflar.
date: 2026-12-27
slug: ai-yordamida-oddiy-ichki-crm-yasash-mumkinmi
type: article
tags: CRM, sun’iy intellekt, savdo, avtomatlashtirish
key: ai-yordamida-oddiy-ichki-crm-yasash-mumkinmi
rubric: biznes
cohort: biz3
---

Ha, AI yordamida oddiy ichki CRM yasash mumkin: mijozlar ro‘yxati, bosqichlar, mas’ul xodim va keyingi qo‘ng‘iroq sanasi bo‘lgan tizimni jadvalda yoki kodsiz platformada tez yig‘sa bo‘ladi. Qiyini yasash emas, balki xavfsiz saqlash, zaxira nusxa, ruxsatlar va keyinchalik tuzatishga javob beradigan odam topishdir.

## Qaysi yo‘lni tanlash kerak

Uch yo‘l bor va tanlov jamoa kattaligi hamda talabga bog‘liq.

| Yo‘l | Qachon mos | Kuchli tomoni | Zaif tomoni |
|---|---|---|---|
| Jadval (Google Sheets) | 1–3 sotuvchi, oddiy jarayon | Bugunoq boshlanadi | Huquqlar va tarix cheklangan |
| Kodsiz platforma yoki AI bilan yozilgan ilova | O‘ziga xos bosqichlar bor | Moslashtirsa bo‘ladi | Kimdir texnik mas’ul bo‘lishi kerak |
| Tayyor CRM | Telefoniya, integratsiya, ko‘p xodim | Qo‘llab-quvvatlash bor | Oylik to‘lov va o‘rganish |

Jadvalning texnik chegarasi kichik biznes uchun odatda muammo emas: [Google’ning rasmiy sahifasida](https://support.google.com/drive/answer/37603) jadval 20 million katakkacha yoki 100 MB gacha bo‘lishi yozilgan (2026-yil dekabr holatiga). Muammo boshqa joyda: tarix, ruxsatlar va eslatmalar.

## Jadvalda CRM namunasi

Bitta varaq — bitta arizalar ro‘yxati, har qator — bitta mijoz. Shartli misol:

| Ustun | Namuna qiymat |
|---|---|
| Sana | 27.12.2026 |
| Ism va telefon | Aziza, +998 90 000-00-00 |
| Manba | Instagram reklama |
| Bosqich | Yangi / Gaplashildi / Taklif / To‘lov / Rad |
| Mas’ul | Menejer 1 |
| Keyingi qadam va sana | Qayta qo‘ng‘iroq, 28.12 |
| Summa | 1 500 000 so‘m |
| Rad sababi | Narx |

Tayyor ustunlar va formulalar [Google Sheets’da CRM shablon](/blog/google-sheetsda-crm-shablon/) maqolasida berilgan.

## AI’ga beriladigan prompt

AI’ga umumiy «CRM yasab ber» demang, jarayoningizni tasvirlab bering. Nusxalab moslang:

```
Men [soha] biznesida [N] ta sotuvchi bilan ishlayman.
Mijoz yo‘li: [bosqichlar].
Google Sheets uchun CRM tuz: ustunlar, ochiladigan ro‘yxatlar,
bugun qo‘ng‘iroq qilinadigan mijozlar ro‘yxati formulasi,
manba bo‘yicha arizalar soni hisoboti.
Har bir formulani oddiy tilda tushuntir.
Haqiqiy mijoz ma’lumotini so‘rama, 5 ta soxta namuna bilan ko‘rsat.
```

Natijani soxta ma’lumotda tekshiring: bo‘sh katak, takroriy telefon, o‘tib ketgan sana bilan sinab ko‘ring.

## Level Marketing tajribasi: o‘z CRM’imizda nima muhim

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis. O‘z CRM tizimimiz bor, undagi AI yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va hali qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi. Bizda arizaga 30 daqiqa ichida javob berish mezoni bor, shuning uchun CRM avvalo «kimga, qachon qo‘ng‘iroq qilish kerak» savoliga javob berishi kerak.

Shundan kelib chiqib maslahatimiz: chiroyli grafiklardan oldin uchta narsani to‘g‘ri qiling — mas’ul odam, keyingi qadam sanasi va rad sababi. Reklama arizalari bilan savdo o‘rtasida nima yo‘qolayotganini bepul auditda ko‘rib chiqamiz: [ariza qoldiring](/ariza/).

Yana bir amaliy gap: CRM’ni sotuvchining kundalik ishiga moslang. Mas’ul odam bosqichni bir bosishda o‘zgartira olsin, izohni telefondan yoza olsin. Rahbar esa haftada bir marta manba bo‘yicha arizalar, gaplashilgan mijozlar va to‘lovlar sonini yonma-yon ko‘rsin. Shu uch raqam reklama puli qayerda ishlayotganini ko‘rsatadi.

Jamoamizda strategiya rejani natija bilan solishtirishga asoslanadi, CRM esa shu solishtirishning xom ashyosi: qaysi kanaldan qancha ariza keldi va nechtasi mijozga aylandi.

## Vibe coding bilan alohida ilova

Jadval torlik qilsa, AI yordamida kichik veb-ilova yozish mumkin; bu usul [vibe coding](/blog/vibe-coding-biznes/) deb ataladi. Ko‘rinishi tez chiqadi, lekin ishlatishdan oldin quyidagilarni tekshirtiring:

- har xodim faqat o‘ziga ruxsat etilgan mijozni ko‘radimi (server tomonida, faqat ekranda yashirish emas);
- parollar va kalitlar kod ichida ochiq turmaganmi;
- har kuni zaxira nusxa olinadimi va undan tiklab ko‘rilganmi;
- kim nimani o‘zgartirgani yozib boriladimi;
- AI yozgan kodni bitta tajribali dasturchi ko‘rib chiqqanmi.

## Zaxira va ruxsatlar: eng ko‘p unutiladigan qism

Tizim yo‘qolsa yoki xodim bazani ko‘chirib ketsa, zararni qaytarish qiyin. Shuning uchun boshidanoq oddiy tartib o‘rnating: fayl egasi shaxsiy pochta emas, kompaniya akkaunti bo‘lsin; ishdan ketgan xodimning kirishi shu kuniyoq yopilsin; haftada bir marta nusxa boshqa joyga saqlansin; sotuvchiga butun bazani yuklab olish huquqi berilmasin. Akkauntlarda ikki bosqichli kirishni yoqing.

## Shaxsiy ma’lumotlar masalasi

CRM’da ism va telefon bor, ya’ni bu shaxsiy ma’lumot. 2026-yil mart oyidagi [o‘zgartirishlarga ko‘ra](https://lex.uz/uz/docs/-8099215) biometrik, genetik ma’lumotlar va aloqa operatorlari mijozlari ma’lumotlari O‘zbekistonda saqlanishi shart, boshqa ma’lumotlarni chet elda saqlash esa belgilangan shartlar bilan mumkin. Server va xizmat tanlashda shu shartlarni huquqshunos bilan tekshiring. Saytingiz orqali ma’lumot yig‘sangiz, [maxfiylik siyosatini](/blog/maxfiylik-siyosati-sayt/) ham yozing.

## Ko‘p uchraydigan xatolar

Birinchi xato — 30 ta ustun: sotuvchi to‘ldirmaydi. Ikkinchisi — bir mijoz ikki qatorda, telefon raqamini yagona kalit qiling. Uchinchisi — tizimni yozgan odam ketsa, hech kim tuzata olmaydi: qisqa yo‘riqnoma yozib qo‘ying. To‘rtinchisi — hamma hammasini yuklab oladi.

## Ikki haftalik joriy qilish rejasi

Birinchi kunlari faqat yangi arizalarni kiriting, eski bazani keyinroq ko‘chiring. Har kuni ertalab rahbar «bugun qo‘ng‘iroq» ro‘yxatini va kechagi bo‘sh qolgan kataklarni ko‘radi. Birinchi hafta oxirida sotuvchilardan qaysi ustun ortiqcha, qaysisi yetmayotganini so‘rang. Ikkinchi hafta oxirida bitta savolga javob bering: rad etilgan mijozlarning eng ko‘p sababi nima. Javob chiqsa, tizim ishlayapti.

## Tizim foyda berayotganini qanday bilasiz

Ekranning chiroyiga emas, jamoaning xatti-harakatiga qarang: mas’ulsiz arizalar kamayyaptimi, muddati o‘tgan qo‘ng‘iroqlar ko‘rinyaptimi, rad sababi to‘ldirilyaptimi. Bir oydan keyin ham sotuvchilar shaxsiy daftarida yozayotgan bo‘lsa, jadvalni soddalashtiring va qaror qabul qilishda ishlatmaydigan maydonlarni olib tashlang.

## Savol-javob

### CRM yasash uchun dasturlashni bilish shartmi?
Jadval varianti uchun shart emas. Alohida ilova uchun tekshiradigan texnik odam kerak bo‘ladi.

### Qancha xarajat bo‘ladi?
Jadval bepul boshlanishi mumkin, AI va platformalar obunasi alohida; narxni rasmiy sahifadan tekshiring. Eng katta xarajat — sozlash va o‘rgatish vaqti.

### Qachon tayyor CRM’ga o‘tish kerak?
Qo‘ng‘iroqlar yozuvi, telefoniya, bir necha bo‘lim va murakkab ruxsatlar kerak bo‘lganda.

## Xulosa

Oddiy ichki CRM’ni AI bilan yasash real, ayniqsa boshlanishida jadval yetarli. Ma’lumot xavfsizligi va mas’ul odamni unutmang. Savdo jarayoningizni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

## Shu mavzuda yana

- [Google Sheets’da CRM shablon: ustunlar, formulalar va tartib](/blog/google-sheetsda-crm-shablon/)
- [Vibe coding biznes uchun: AI bilan dasturchisiz vosita yasash](/blog/vibe-coding-biznes/)
- [Lidlarga AI bilan javob berish: ariza → CRM → birinchi javob](/blog/lidlarga-ai-bilan-javob-berish/)
