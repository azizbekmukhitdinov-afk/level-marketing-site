---
title: GA4 voronka tadqiqoti: qadamlar, kesimlar va tushib qolish joyi
description: GA4’da Funnel exploration qanday quriladi: qadamlarni belgilash, ochiq va yopiq voronka, qurilma va manba kesimi, foydalanuvchi qaysi sahifada ketib qolishini topish.
date: 2026-12-01
slug: ga4-voronka-hisoboti
type: article
tags: GA4, Google Analytics, voronka, sayt analitikasi
key: ga4-voronka-hisoboti
rubric: target
---

Saytga reklama trafigi kelyapti, lekin arizalar kam — demak, odamlar qayerdadir tushib qolyapti. GA4’dagi voronka tadqiqoti (Funnel exploration) aynan shu joyni ko‘rsatadi: qaysi qadamda, qaysi qurilmada va qaysi manbadan kelganlar ko‘proq ketishini. Bu maqolada voronkani noldan qurish, sozlamalarni to‘g‘ri tanlash va natijani qarorga aylantirishni ko‘rib chiqamiz.

## Voronka tadqiqoti qayerda va nimaga kerak

GA4’da ikki xil hisobot bor: standart hisobotlar (Reports) va tadqiqotlar (Explore). Voronka tadqiqoti Explore bo‘limida joylashgan va o‘zingiz belgilagan qadamlar ketma-ketligida foydalanuvchilar qanday o‘tishini ko‘rsatadi. Standart hisobotlar «saytga nechta odam kirdi» degan savolga javob beradi, voronka esa «ular qayerda to‘xtadi» degan savolga.

Boshlashdan oldin ikkita narsani tekshiring:

- **Hodisalar yig‘ilyaptimi.** Voronka faqat GA4’ga kelayotgan hodisalardan quriladi. Asosiy sozlash haqida — [Google Analytics 4 qo‘llanmasi](/blog/google-analytics-4/)da.
- **Ma’lumotlarni saqlash muddati.** Google yordam markaziga ko‘ra, oddiy GA4 property’da hodisa ma’lumotlarini saqlash muddati 2 yoki 14 oy bo‘lishi mumkin va bu sozlama aynan tadqiqotlarga ta’sir qiladi, standart hisobotlarga emas ([manba](https://support.google.com/analytics/answer/7667196)). Agar 2 oy turgan bo‘lsa, o‘tgan yilgi mavsum bilan voronkani solishtira olmaysiz. Admin bo‘limida tekshirib, 14 oyga o‘zgartiring.

## Qadamlarni to‘g‘ri belgilash

Google ma’lumotlariga ko‘ra, voronkada 10 tagacha qadam bo‘lishi mumkin, qadam sharti hodisa yoki o‘lcham (dimension) qiymati orqali beriladi, metrikalar orqali emas ([manba](https://support.google.com/analytics/answer/9327974)). Amalda 3–5 qadam eng yaxshi o‘qiladi.

Xizmat ko‘rsatadigan sayt uchun namunaviy voronka:

| Qadam | Shart | Izoh |
|---|---|---|
| 1. Xizmat sahifasini ko‘rish | page_view, sahifa yo‘li /xizmatlar/ ni o‘z ichiga oladi | reklama shu sahifalarga olib keladi |
| 2. Formani boshlash | form_start | kengaytirilgan o‘lchov (enhanced measurement) yig‘adi |
| 3. Ariza | generate_lead yoki «rahmat» sahifasi ko‘rilishi | faqat muvaffaqiyatli yuborishda |

Onlayn do‘kon uchun klassik zanjir: view_item → add_to_cart → begin_checkout → purchase. Bu haqda batafsil — [onlayn do‘kon analitikasi](/blog/onlayn-dokon-analitikasi/) maqolasida.

Kengaytirilgan o‘lchov forma bilan ishlash uchun form_start va form_submit hodisalarini yig‘adi ([manba](https://support.google.com/analytics/answer/9216061)). Lekin form_submit ba’zan forma xato bilan qaytganda ham yoziladi, shuning uchun oxirgi qadam sifatida server javobidan keyin yuboriladigan generate_lead yoki «rahmat» sahifasini ishlatish ishonchliroq. Oraliq qadamlar foydaliligi haqida — [mikrokonversiyalar](/blog/mikrokonversiyalar/) maqolasida.

## Ochiq va yopiq voronka

Bu eng ko‘p chalkashtiriladigan sozlama.

| | Yopiq voronka | Ochiq voronka |
|---|---|---|
| Kirish | faqat 1-qadamdan | istalgan qadamdan |
| Nimani ko‘rsatadi | belgilangan yo‘lni boshidan bosib o‘tganlar | har bir qadamga qancha odam yetgani |
| Qachon ishlatish | reklama sahifasidan arizagacha bo‘lgan yo‘lni tekshirish | odamlar formaga boshqa sahifalardan ham kelsa |

Google tavsifiga ko‘ra, yopiq voronkada foydalanuvchi faqat birinchi qadamdan kira oladi, ochiq voronkada esa istalgan qadamdan ([manba](https://support.google.com/analytics/answer/9327974)). Reklama sahifasini baholash uchun yopiq voronka kerak: aks holda formaga bosh sahifadan kelganlar ham hisobga kirib, landing aslida qanchalik yaxshi ishlayotganini bilmay qolasiz.

## «Bevosita» va «bilvosita», vaqt cheklovi

Har bir qadam uchun keyingi qadam qanday kelishini tanlash mumkin:

- **Bilvosita keyin (indirectly followed by)** — qadamlar orasida boshqa harakatlar bo‘lishi mumkin. Ko‘pchilik holatlar uchun shu to‘g‘ri.
- **Bevosita keyin (directly followed by)** — keyingi qadam darhol kelishi kerak. Bu juda qattiq shart: oraliqda bitta scroll hodisasi ham zanjirni uzadi.
- **Ichida (within)** — qadam oldingisidan keyin qancha vaqt ichida bo‘lishi kerakligi. Masalan, formani boshlagandan keyin 30 daqiqa ichida ariza.

Yana bir muhim qoida: Google yordamiga ko‘ra, sana oralig‘ida foydalanuvchi bosib o‘tgan faqat birinchi qadamlar ketma-ketligi hisoblanadi. Ya’ni bitta odamni ikki marta ariza qoldirgan deb ko‘rmaysiz — voronka odamlarni sanaydi, sessiyalarni emas.

## Qurilma va manba kesimida

Voronkaning asosiy kuchi — kesim (breakdown). Bitta umumiy voronka «60% formani tashlab ketadi» deydi, kesim esa kim tashlab ketayotganini ko‘rsatadi.

Eng foydali kesimlar:

- **Qurilma toifasi** — mobil va kompyuter. Mahalliy reklama trafigining katta qismi mobil, shuning uchun mobil voronka asosiysi.
- **Sessiya manbasi / kanali** — Instagram, Google, Telegram. Bu yerda UTM belgilari to‘g‘ri qo‘yilgan bo‘lishi shart, aks holda trafik «direct» yoki noaniq manbalarga tushadi. Qanday belgilash — [UTM belgilar](/blog/utm-belgilar/) maqolasida.
- **Landing sahifa** — qaysi kirish sahifasi yaxshiroq olib boradi.

Google yordamiga ko‘ra, kesimda foydalanuvchi unga tegishli bo‘lgan qiymatning faqat birinchisiga yoziladi. Ya’ni avval telefondan, keyin kompyuterdan kirgan odam bir marta hisoblanadi. Bundan tashqari, 4 tagacha segmentni solishtirish mumkin — masalan, «reklamadan kelganlar» va «organik».

## Tushib qolish sahifasini topish

Qayerda yo‘qotish katta ekanini ko‘rgach, sababini qidiring. Buning uchun uchta vosita bor:

- **Keyingi harakat (next action).** O‘lcham tanlaysiz (masalan, sahifa nomi), va GA4 har bir qadamdan keyin eng ko‘p qilingan 5 ta harakatni ko‘rsatadi. Agar formani boshlagandan keyin odamlar «Narxlar» sahifasiga o‘tib ketayotgan bo‘lsa, formadan oldin narx haqida savol hal qilinmagan. Google ogohlantiradi: «(no next action)» har doim ham ketib qolishni anglatmaydi.
- **O‘tgan vaqtni ko‘rsatish (show elapsed time).** Qadamlar orasidagi o‘rtacha vaqt. Formada 3 daqiqa — bu ko‘p maydon yoki tushunarsiz telefon formati belgisi.
- **Trend voronka (trended funnel).** Qadamlar vaqt bo‘yicha chiziq grafigi. Sayt yangilangan kuni konversiya tushganini shu yerda ko‘rasiz.

Sababni topgach, uni sahifada tasdiqlang: telefonda formani o‘zingiz to‘ldirib ko‘ring, sahifa tezligini tekshiring ([sayt tezligi](/blog/sayt-tezligi/) bo‘yicha maqola), xato xabarlarini qidiring.

## Ishlangan misol (shartli misol)

Ta’mirlash xizmati sayti, bir oy, yopiq voronka, qurilma kesimida:

| Qadam | Mobil | Kompyuter |
|---|---|---|
| 1. Xizmat sahifasi | 4 000 | 1 000 |
| 2. Formani boshlash | 600 (15%) | 200 (20%) |
| 3. Ariza | 180 (30%) | 120 (60%) |
| Umumiy konversiya | 4,5% | 12% |

Birinchi qarashda «mobil trafik sifatsiz» deyish oson. Lekin 1→2 qadamdagi farq kichik (15% va 20%), katta farq 2→3 da: mobilda formani boshlaganlarning faqat 30% i yakunlaydi, kompyuterda 60%. O‘tgan vaqt mobilda 3 daqiqa, kompyuterda 1 daqiqa. Muammo trafikda emas, mobil formada.

Tekshiruv: telefonda forma 7 ta maydondan iborat, telefon raqami maskasi +998 ni ikki marta yozdiradi. Maydonlar 3 taga qisqartirildi, maska tuzatildi. Agar mobilda forma yakunlanishi 45% ga chiqsa, 600 × 45% = 270 ariza — xuddi shu byudjetda oyiga +90 ariza. Bu reklamani qayta sozlashdan ko‘ra tezroq va arzonroq.

## Tipik xatolar

- **Saqlash muddati 2 oy.** Tadqiqotlarda eski ma’lumot ko‘rinmaydi.
- **Juda keng qadam.** «Istalgan page_view» birinchi qadam bo‘lsa, voronka hech narsa demaydi.
- **form_submit ni ariza deb hisoblash.** Server tasdig‘idan keyingi hodisani ishlating.
- **UTM yo‘q.** Manba kesimi bo‘sh yoki chalkash bo‘ladi.
- **Kichik raqamlardan xulosa.** 20 kishilik qadamda 10% farq tasodif bo‘lishi mumkin. Davrni uzaytiring.
- **GA4 va CRM ni solishtirmaslik.** Voronka saytdagi xatti-harakatni ko‘rsatadi, sotuvni emas. Arizalar sonini CRM bilan solishtirib turing.

## Savol-javob

### Standart hisobotlarda voronka yo‘qmi?

Standart hisobotlar umumiy raqamlarni beradi. O‘z qadamlaringiz, ochiq yoki yopiq rejim, kesim va keyingi harakat bilan voronka Explore bo‘limidagi Funnel exploration orqali quriladi.

### Voronka nechta qadamdan iborat bo‘lishi kerak?

GA4 10 tagacha qadamga ruxsat beradi, lekin 3–5 qadam yetarli. Har bir qadam aniq qarorga xizmat qilishi kerak: agar qadamni olib tashlasangiz va qaror o‘zgarmasa, u ortiqcha.

### Google Ads konversiyalari bilan voronka bog‘liqmi?

To‘g‘ridan-to‘g‘ri emas. Voronka saytdagi yo‘lni ko‘rsatadi, Google Ads konversiyalari esa reklamani optimallashtirish uchun. Lekin bir xil hodisani (masalan, generate_lead) ikkalasida ishlatish raqamlarni solishtirishni osonlashtiradi — [Google Ads konversiyalari](/blog/google-ads-konversiya-sozlash/) maqolasiga qarang.

### GA4 interfeysi o‘zgarsa-chi?

Google menyular va nomlarni vaqti-vaqti bilan yangilaydi. Bu yerdagi sozlamalar nomi joriy yordam sahifasiga asoslangan; ishlashdan oldin rasmiy yordam markazidagi amaldagi tavsifni tekshiring.

## Xulosa

GA4 voronka tadqiqoti — reklama byudjetini oshirmasdan arizalarni ko‘paytirishning eng tez yo‘llaridan biri. 3–5 aniq qadam belgilang, reklama sahifasi uchun yopiq voronkani tanlang, qurilma va manba bo‘yicha kesing, keyingi harakat va o‘tgan vaqt orqali sababni toping va uni sahifada tasdiqlang. Saytingiz reklama trafigini qayerda yo‘qotayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Mijoz yo‘lidagi to‘siqlar: xaridor qayerda tushib qoladi](/blog/mijoz-yolidagi-tosiqlar/)
- [Sotuv voronkasi nima: oddiy so‘zlar bilan](/blog/sotuv-voronkasi/)
- [Konversiya nima: formulasi, hisoblash va oddiy misollar](/blog/konversiya-nima/)
