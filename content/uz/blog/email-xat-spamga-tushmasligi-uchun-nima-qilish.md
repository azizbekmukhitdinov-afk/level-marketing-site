---
title: Email xat spamga tushmasligi uchun nima qilish: ro‘yxat
description: Email xat spamga tushmasligi uchun nima qilish: SPF, DKIM, DMARC, rozilik bilan yig‘ilgan baza, bekor qilish tugmasi, matn va tekshiruv ro‘yxati.
date: 2026-12-27
slug: email-xat-spamga-tushmasligi-uchun-nima-qilish
type: article
tags: email rassilka, spam, SPF DKIM, mijozlar bazasi
key: email-xat-spamga-tushmasligi-uchun-nima-qilish
rubric: sotuv
cohort: biz3
---

Email xat spamga tushmasligi uchun uch narsani tartibga soling: domeningizni SPF, DKIM va DMARC bilan tasdiqlang, faqat rozilik bergan odamlarga yozing va har xatda oson bekor qilish havolasini qoldiring. Keyin xabarlar foydali bo‘lsin va shikoyat ulushini kuzating. Sehrli so‘zlar ro‘yxati yordam bermaydi.

## Nima uchun xat spamga tushadi

Pochta xizmati yuboruvchini va qabul qiluvchilarning munosabatini baholaydi.

| Sabab | Qanday ko‘rinadi | Nima qilish |
|---|---|---|
| Domen tasdiqlanmagan | Xat «via» yozuvi bilan yoki rad etiladi | SPF, DKIM, DMARC sozlang |
| Rozilik yo‘q | Odamlar «Spam» tugmasini bosadi | Bazani obuna bilan yig‘ing |
| Eski manzillar | Ko‘p qaytgan xatlar | Bazani tozalang |
| Bekor qilish qiyin | Shikoyat ko‘payadi | Bir bosishli chiqish |
| Yolg‘on mavzu | Ochiladi va tez yopiladi | Mavzu matnga mos bo‘lsin |
| Birdan katta jo‘natma | Yangi domen shubhali ko‘rinadi | Hajmni bosqichma-bosqich oshiring |

## Google talablari: nima majburiy

[Gmail yuboruvchilari uchun qoidalarda](https://support.google.com/a/answer/81126?hl=en) (2026-yil dekabr holatiga) barcha yuboruvchilarga SPF yoki DKIM sozlash va Postmaster Tools’dagi spam shikoyati ulushini 0,3 foizdan past saqlash talab qilinadi. Kuniga 5 000 dan ko‘p xat yuboradiganlar uchun SPF, DKIM va DMARC uchalasi kerak, reklama xatlarida esa bir bosishli bekor qilish hamda matnda aniq ko‘rinadigan obunani to‘xtatish havolasi bo‘lishi shart.

Boshqa pochta xizmatlarining o‘z qoidalari bor, lekin shu tartib umumiy gigiyena sifatida foydali.

## SPF, DKIM, DMARC oddiy tilda

- **SPF** — domeningiz nomidan qaysi serverlar xat yuborishi mumkinligi ro‘yxati.
- **DKIM** — xatga qo‘yiladigan raqamli imzo: yo‘lda o‘zgartirilmaganini ko‘rsatadi.
- **DMARC** — tekshiruvdan o‘tmagan xat bilan nima qilishni va hisobot qayerga borishini belgilaydi.

Uchalasi domen DNS sozlamalarida qo‘shiladi. Aniq yozuvlarni rassilka xizmati beradi, ularni domen paneliga kiritasiz. O‘zingiz qilolmasangiz, domen yoki pochtani boshqaradigan mutaxassisga topshiring. Bepul pochta manzilidan (masalan, shaxsiy qutidan) ommaviy xat yubormang, o‘z domeningizdan foydalaning.

## Bazani qanday toza saqlash

Sotib olingan yoki internetdan yig‘ilgan manzillarga yubormang. Obuna formasida nima yuborilishini va qancha tez-tez kelishini yozing. Qaytgan (bounce) manzillarni ro‘yxatdan chiqaring, uzoq vaqt ochmaganlarga alohida «hali qiziqasizmi?» xati yuboring va javob bo‘lmasa to‘xtating. Shaxsiy ma’lumotlarni saqlash bo‘yicha asosiy eslatmalar [email marketing](/blog/email-marketing/) maqolasida.

## Jo‘natishdan oldin tekshiruv ro‘yxati

1. Yuboruvchi nomi tanish: kompaniya nomi.
2. Mavzu satri xatdagi mazmunga mos.
3. Matn faqat bitta katta rasmdan iborat emas.
4. Havolalar o‘z domeningizga olib boradi va ishlaydi.
5. Bekor qilish havolasi ko‘rinib turadi.
6. O‘zingizga va hamkasbga sinov xati yuborildi.
7. Xat telefonda o‘qiladi.

Sinov xati «Spam»ga tushsa, avval xat sarlavhasida SPF va DKIM natijasini tekshiring.

## Level Marketing tajribasi: kanalni mijozdan kelib chiqib tanlash

Level Marketing — Toshkentdagi marketing agentlik: 3 yillik ish, 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Loyihalarimizda jarayon brif va boshlang‘ich nuqtadan boshlanadi, keyin strategiyada reja va fakt yoziladi. Email uchun amaliy maslahat: birinchi xatdan oldin shu nuqtani yozib oling — bazada nechta manzil bor, ular qayerdan kelgan, so‘nggi xat qachon yuborilgan.

Shu uch javob noaniq bo‘lsa, texnik sozlama yordam bermaydi. Kichik biznesda esa ko‘pincha email asosiy emas, yordamchi kanal: mijoz qayerda javob berishini ma’lumot bilan tekshiring. Marketing kanallaringizni birga ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

Yana bir amaliy qadam: domen, pochta xizmati va rassilka platformasiga kim kirishi mumkinligini yozib qo‘ying. Pudratchi almashganda DNS paroli yo‘qolsa, bitta yozuvni tuzatish ham haftalarga cho‘ziladi.

## Xat spamga tushib qolsa

Jo‘natishni vaqtincha kamaytiring va faqat oxirgi oylarda xat ochgan yoki sayt orqali obuna bo‘lganlarga yozing. DNS yozuvlarini tekshiring, shikoyat ulushini ko‘ring, qaytgan manzillarni olib tashlang. Obunachilardan xatni «spam emas» deb belgilashni so‘rash foydali, lekin asosiy davo — bazaning sifati. Natija bir kunda o‘zgarmaydi: obro‘ asta-sekin tiklanadi.

## Uch bosqichli tiklash rejasi: shartli misol

Toshkentdagi o‘quv markazida 4 000 manzilli eski baza bor deylik va oxirgi xatlar spamga tushmoqda. Hammasiga birdan yozish vaziyatni yomonlashtiradi. Mana namunaviy reja:

| Bosqich | Kimga | Hajm | Nimani kuzatamiz | Keyingi bosqichga shart |
|---|---|---|---|---|
| 1-hafta | Oxirgi 3 oyda xat ochgan yoki bosganlar | 300 | Qaytgan xat, shikoyat | Shikoyat 0,3% dan past |
| 2–3-hafta | Saytdan obuna bo‘lgan faol bo‘lmaganlar | 800 | Ochilish, bosish, chiqish | Chiqishlar keskin oshmasligi |
| 4-hafta | Qolganlarga «hali qiziqasizmi?» xati | qolgan | Javob | Javob bermaganlar ro‘yxatdan chiqadi |

Hajmlar misol uchun berilgan, qat’iy norma emas. Har bosqichda natija yomonlashsa, to‘xtab sababini toping.

## Matn va ko‘rinish

Xat oddiy xabarga o‘xshasin. Bitta asosiy harakat qoldiring, katta hajmli ilovalar o‘rniga havola bering va xatning matnli qismini ham yozing. Qisqartirilgan notanish havolalar va haddan tashqari ko‘p bosh harf, undov belgisi ishonchni pasaytiradi. Xat oxirida kompaniya nomi, aloqa ma’lumoti va obuna qayerdan olinganini eslating: «Siz bu xatni saytimizdagi forma orqali obuna bo‘lganingiz uchun oldingiz». Odam kimligingizni eslasa, shikoyat tugmasini kamroq bosadi.

## Obuna formasi qanday bo‘lishi kerak

Toza baza shu yerdan boshlanadi. Formada email maydoni yonida nima yuborilishini bir jumlada yozing: «oyiga 2 marta yangi guruhlar va foydali maqolalar». Reklama xatlariga rozilik belgisi oldindan qo‘yilgan bo‘lmasin, odam o‘zi belgilasin. Ro‘yxatdan o‘tgach tasdiqlash havolasini yuborsangiz, xato yozilgan va begona manzillar bazaga tushmaydi. Har bir manzil yoniga sana va manbani saqlang: qayerdan kelgani noma’lum manzil keyin shikoyat manbasiga aylanadi. Qog‘ozda yoki yarmarkada yig‘ilgan manzillarga birinchi xatda qayerda tanishganingizni eslating.

## Savol-javob

### «Chegirma», «bepul» so‘zlari spamga olib boradimi?

Bitta so‘z odatda hal qiluvchi emas. Yuboruvchi obro‘si va qabul qiluvchilar munosabati muhimroq.

### Bekor qilish havolasi mijozni yo‘qotmaydimi?

Ketmoqchi bo‘lgan odam havola bo‘lmasa «Spam» tugmasini bosadi, bu ancha zararli.

### Spam shikoyati ulushini qayerda ko‘raman?

Gmail uchun Google Postmaster Tools’da, o‘z domeningizni tasdiqlaganingizdan keyin.

### Kichik bazaga DMARC kerakmi?

5 000 dan kam yuborsangiz ham sozlash tavsiya etiladi: domen nomingizdan soxta xat yuborilishidan himoya beradi.

## Xulosa

Domenni tasdiqlang, faqat rozilik bergan bazaga yozing, chiqishni osonlashtiring va shikoyatni kuzating. Shunda xatlar kirish qutisiga borish ehtimoli ancha oshadi, ammo hech kim yuz foiz kafolat bera olmaydi.

## Shu mavzuda yana

- [Email marketing: O‘zbekistonda kimga kerak va qanday boshlash](/blog/email-marketing/)
- [Spam nima: turlari, belgilari va himoyalanish](/blog/spam-nima/)
- [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/)
