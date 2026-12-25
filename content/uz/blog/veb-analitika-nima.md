---
title: Veb-analitika nima: ko‘rsatkichlar va boshlash tartibi
description: Veb-analitika nima: sayt ma’lumotini yig‘ish va tahlil qilish, asosiy ko‘rsatkichlar, vositalar, hodisalar ro‘yxati, haftalik hisobot namunasi va xatolar.
date: 2026-12-25
slug: veb-analitika-nima
type: article
tags: veb-analitika, GA4, sayt, ko‘rsatkichlar
key: veb-analitika-nima
rubric: target
cohort: biz
---

**Veb-analitika** — saytga kim kelgani, qayerdan kelgani, nima qilgani va qayerda ketganini o‘lchab, shu ma’lumot asosida qaror qabul qilish. Maqsad chiroyli grafik emas, aniq javob: qaysi kanal ariza beryapti, qaysi sahifa yo‘qotyapti va byudjetni qayerga ko‘chirish kerak.

## Veb-analitika nimani o‘lchaydi

To‘rtta savol guruhi bor.

| Savol | Ko‘rsatkich namunasi |
|---|---|
| Kim va qayerdan keldi? | manba, qurilma, shahar, yangi yoki qaytgan |
| Nima qildi? | ko‘rilgan sahifalar, bosishlar, aylantirish |
| Maqsadga yetdimi? | ariza, qo‘ng‘iroq, xarid, konversiya |
| Qayerda ketdi? | chiqish sahifasi, voronkadagi yo‘qotish |

Bu savollarning har biri qarorga olib borsin. Javobi hech narsani o‘zgartirmaydigan raqamni hisobotga qo‘shmang.

## Asosiy vositalar

Ko‘p saytlarda [Google Analytics 4](/blog/google-analytics-4/) va Yandex Metrica ishlatiladi. Bosishlar va sessiya yozuvlari uchun [Microsoft Clarity](/blog/microsoft-clarity-biznes-uchun/) kabi vositalar qo‘shiladi. Qidiruvdagi ko‘rinish uchun esa Google Search Console kerak. Vosita tanlashda narx emas, qaysi savolga javob berishi muhim.

## Hodisalarni rejalash

Sozlashdan oldin qog‘ozga yozing: qaysi harakat biznes uchun qimmatli.

| Harakat | Hodisa nomi (namuna) | Muhimlik |
|---|---|---|
| Telefon raqamini bosish | call_click | yuqori |
| Forma yuborish | lead_submit | yuqori |
| Telegram’ga o‘tish | tg_click | o‘rtacha |
| Narx sahifasini ko‘rish | price_view | o‘rtacha |
| 75% aylantirish | scroll_75 | past |

Yuqori muhimlikdagilarni asosiy hodisa (key event) qilib belgilang.

## Manbani yozib borish

Har bir reklama havolasiga [UTM-belgilar](/blog/utm-belgilar/) qo‘shing. Belgisiz trafik «direct» yoki noma’lum bo‘lib qoladi va qaysi e’lon ishlayotganini bilmaysiz. Nomlash bo‘yicha bitta qoida tuzing: kichik harf, lotin, bo‘sh joysiz.

## Konversiyani qanday hisoblash

Konversiya — maqsadga yetganlar ulushi: **konversiya = maqsadli harakatlar ÷ sessiyalar × 100%**. Shartli misol: 2 000 sessiyadan 60 ta ariza kelsa, konversiya 3%. Maqsad turli bo‘lishi mumkin: ariza, qo‘ng‘iroq, ro‘yxatdan o‘tish, xarid. Har biri alohida sanaladi, aralashtirilmaydi. Bir sessiyada ikki marta yuborilgan formani ikki ariza deb hisoblamaslik uchun sozlamani tekshiring.

Konversiyani oshirishning ikki yo‘li bor: sahifani yaxshilash yoki sifatliroq trafik keltirish. Qaysi biri muammo ekanini manbalar bo‘yicha kesim ko‘rsatadi: bitta manbada past, qolganida yaxshi bo‘lsa, muammo auditoriyada.

## Level Marketing tajribasi: hisobot qarorga olib borsin

Toshkentdagi agentligimiz oylik hisobotni mijozning ofisida shaxsan taqdim etadi, jarayon esa olti bosqich: brief va boshlang‘ich nuqta, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. Hisobotda raqam bilan birga keyingi qadam yozilishi kerak deb maslahat beramiz.

Shuni ham eslatamiz: hamma ariza saytdan kelmaydi. Meta lid-formalaridagi kabinetlarimizda klinikalarda o‘rtacha lid $0,49, ta’limda $1,59, B2B va ishlab chiqarishda $1,89. Bunday arizalar sayt analitikasida ko‘rinmaydi, ularni CRM’da manba bilan yozish shart. CRM’imizdagi AI yordamchi qo‘ng‘iroqsiz lidlarni eslatadi. Kanallaringizni bir jadvalda ko‘rmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

Hisobotdagi har bir ko‘rsatkich yoniga uch narsani yozing: o‘tgan davr bilan farqi, ehtimoliy sababi va mas’ul odam bajaradigan bitta ish. Shunda uchrashuv raqam o‘qishga emas, qarorga aylanadi.

## Haftalik hisobot namunasi

Shartli misol, o‘quv markazi:

| Manba | Sessiya | Ariza | Konversiya |
|---|---|---|---|
| Instagram reklama | 1 800 | 54 | 3,0% |
| Qidiruv (organik) | 900 | 36 | 4,0% |
| Telegram | 300 | 6 | 2,0% |
| To‘g‘ridan-to‘g‘ri | 500 | 15 | 3,0% |

Xulosa: qidiruv kam trafik bersa ham eng yaxshi konversiyaga ega, demak kontentga sarmoya kiritish mantiqli. Instagram hajm beradi, unda kreativlarni alohida solishtirish kerak. Haftasiga bitta yarim soatlik ko‘rib chiqish yetarli: nima o‘zgardi, nega va nima qilamiz.

## Voronka bilan bog‘lash

Raqamlarni bosqichlarga ajrating: kelish, sahifani o‘rganish, ariza, qo‘ng‘iroq, sotuv. Eng katta yo‘qotish bo‘lgan bosqichni birinchi tuzating. Sayt raqami yaxshi bo‘lib, sotuv past bo‘lsa, muammo analitikada emas, arizani qayta ishlashda. Bu zanjirni [uchdan-uchgacha analitika](/blog/uchdan-uchgacha-analitika/) yopadi.

## Boshlash chek-listi

1. Analitika kodini o‘rnating va ishlayotganini test rejimida tekshiring.
2. 3–5 ta asosiy hodisani belgilang.
3. O‘z xodimlaringiz tashriflarini filtrlang.
4. Reklama havolalariga UTM qo‘ying.
5. Domenni qidiruv konsoliga qo‘shing.
6. Oylik maqsad yozing: masalan, arizalar soni.

## Ko‘p uchraydigan xatolar

- faqat tashrif soniga quvonish;
- hodisalarni sozlamasdan xulosa qilish;
- ma’lumot to‘planmasdan bir kunlik o‘zgarishga qarab qaror qilish;
- reklama kabineti va analitika raqamlari farqidan vahima qilish: ular turlicha sanaydi, asosiysi bitta manbani tanlab, dinamikani kuzatish;
- shaxsiy ma’lumotni hodisa parametriga yozib yuborish.

Maxfiylik siyosatida qanday ma’lumot yig‘ilishini yozing, talablarni [lex.uz](https://lex.uz) dan tekshiring.

## Ma’lumot sifati

Qaror faqat ma’lumot ishonchli bo‘lsa ishlaydi. Oyiga bir marta uch narsani tekshiring: hodisalar hali ham yuborilyaptimi, noma’lum manbali trafik ulushi o‘smadimi, botlar yoki ichki tashriflar hisobga tushmayaptimi. Sayt yangilangandan keyin ham shu tekshiruvni takrorlang. Kuzatuv buzilganini bir oydan keyin bilsangiz, o‘sha oyni tiklab bo‘lmaydi.

Ma’lumotga kirish huquqlarini ham tartibga soling: hisob biznes egasining nomida bo‘lsin, pudratchiga kerakli darajada ruxsat bering va shartnoma tugagach olib tashlang.

## Birinchi oy rejasi

Birinchi hafta — o‘rnatish va hodisalar. Ikkinchi hafta — manbalarni UTM bilan tartibga solish. Uchinchi hafta — birinchi hisobot va eng zaif sahifani aniqlash. To‘rtinchi hafta — bitta o‘zgarish va natijani kutish. Shu tartib ortiqcha grafiklarsiz ishlaydigan odatga aylanadi.

## Savol-javob

### Veb-analitika kichik saytga kerakmi?
Ha, hatto bitta sahifali saytda ham ariza va qo‘ng‘iroqni sanash foydali.

### Qancha vaqt oladi?
Boshlang‘ich sozlash bir necha soat, keyin haftalik qisqa ko‘rib chiqish.

### Kim yuritadi?
Kichik biznesda targetolog yoki egasi; katta loyihada analitik.

## Xulosa

Veb-analitika savoldan boshlanadi, vositadan emas. Uchta muhim hodisa, toza UTM va haftalik ko‘rib chiqish bilan boshlang.

## Shu mavzuda yana

- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/)
- [Uchdan-uchgacha analitika: reklamadan to‘lovgacha zanjir](/blog/uchdan-uchgacha-analitika/)
