---
title: Core Web Vitals: LCP, INP va CLS oddiy tilda
description: Core Web Vitals nima: LCP, INP va CLS me’yorlari, dala va laboratoriya ma’lumotlari, PageSpeed Insights va Search Console’da tekshirish, kichik sayt uchun tuzatishlar.
date: 2026-11-30
slug: core-web-vitals
type: article
tags: Core Web Vitals, sayt tezligi, SEO, PageSpeed Insights
key: core-web-vitals
rubric: target
---

Core Web Vitals — bu Google sahifadan foydalanish qulayligini o‘lchaydigan uchta ko‘rsatkich: LCP (asosiy kontent qancha tez yuklanadi), INP (sahifa bosish va yozishga qancha tez javob beradi) va CLS (yuklanish paytida elementlar qanchalik «sakraydi»). Ular real foydalanuvchilar ma’lumotlari asosida hisoblanadi va Google ularni yaxshi sahifa tajribasining bir qismi deb biladi. Quyida har bir ko‘rsatkich nimani bildirishini, me’yorlarni, ularni qayerda tekshirishni va O‘zbekistondagi kichik biznes saytlarida eng ko‘p uchraydigan muammolarni qanday tuzatishni ko‘rib chiqamiz.

## Uchta ko‘rsatkich va ularning me’yorlari

Google [web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds) saytida quyidagi chegaralarni beradi:

| Ko‘rsatkich | Nimani o‘lchaydi | Yaxshi | Yaxshilash kerak | Yomon |
|---|---|---|---|---|
| LCP — Largest Contentful Paint | Ekrandagi eng katta element (banner, sarlavha, rasm) qachon ko‘rindi | 2,5 s gacha | 2,5–4 s | 4 s dan ko‘p |
| INP — Interaction to Next Paint | Bosish, teginish yoki yozishdan keyin sahifa qancha tez javob berdi | 200 ms gacha | 200–500 ms | 500 ms dan ko‘p |
| CLS — Cumulative Layout Shift | Yuklanish paytida kontent qanchalik siljidi | 0,1 gacha | 0,1–0,25 | 0,25 dan ko‘p |

Ikki muhim detal. Birinchidan, baho [75-persentil bo‘yicha](https://web.dev/articles/vitals) beriladi: tashriflarning kamida 75 foizi «yaxshi» zonada bo‘lishi kerak. Mobil va kompyuter alohida hisoblanadi. Ikkinchidan, INP 2024-yil 12-martda [FID o‘rniga](https://web.dev/blog/inp-cwv-march-12) asosiy ko‘rsatkichga aylangan. Eski maqolalarda FID haqida o‘qisangiz, bu endi joriy me’yor emas.

## Har bir ko‘rsatkich amalda nimani anglatadi

**LCP — «sahifa ochildimi?» hissi.** Odam reklamani bosdi va oq ekranga qaraydi. Eng katta element — odatda bosh sahifadagi katta banner yoki slayder. Kichik saytlarda LCP ko‘pincha 3–5 MB’lik banner surati, sekin hosting yoki yuklanishni to‘xtatib turuvchi skriptlar tufayli yomonlashadi.

**INP — «tugma ishlayaptimi?» hissi.** Foydalanuvchi «Ariza qoldirish» tugmasini bosdi, lekin bir soniya hech narsa bo‘lmadi. Sababi — brauzer band: chat vidjeti, bir nechta analitika kodi, animatsiyali slayder. Telefonda bu sezilarli.

**CLS — «bosmoqchi bo‘lgan joyim qochib ketdi» hissi.** Matn o‘qilyapti, birdan yuqoridan banner chiqib, hamma narsa pastga suriladi va odam noto‘g‘ri tugmani bosadi. Sabablari: o‘lchami ko‘rsatilmagan rasmlar, kech yuklanadigan reklama bloklari va pop-up’lar, shrift almashishi.

## Dala va laboratoriya ma’lumotlari

Bu farqni tushunmaslik — eng ko‘p uchraydigan chalkashlik.

| | Dala ma’lumotlari (field) | Laboratoriya ma’lumotlari (lab) |
|---|---|---|
| Manba | Real Chrome foydalanuvchilari (CrUX hisoboti) | Lighthouse — bitta sinov yuklanishi |
| Davr | Oxirgi 28 kun | Hozirgi bir lahza |
| Qayerda | PageSpeed Insights yuqori qismi, Search Console | PageSpeed Insights pastki qismi, Chrome DevTools |
| Nimaga kerak | Haqiqiy holatni baholash | Sababini topish va tuzatishni tekshirish |
| Kamchiligi | Kam trafikli saytda ma’lumot bo‘lmasligi mumkin | Real tarmoq va telefonlarni to‘liq aks ettirmaydi |

[PageSpeed Insights hujjatlariga](https://developers.google.com/speed/docs/insights/v5/about) ko‘ra, Core Web Vitals bahosi LCP, INP va CLS’ning 75-persentili «yaxshi» bo‘lganda o‘tgan hisoblanadi. 0 dan 100 gacha bo‘lgan «Performance» ball esa laboratoriya bahosi: 90 va undan yuqori — yaxshi, 50–89 — yaxshilash kerak, 50 dan past — yomon. Ya’ni yashil 95 ball va «Core Web Vitals o‘tmadi» bir vaqtda bo‘lishi mumkin.

Kichik saytlarda ko‘pincha «yetarli ma’lumot yo‘q» degan yozuv chiqadi. Bu xato emas: trafik CrUX statistikasi uchun kam. Bunda laboratoriya testiga va o‘z kuzatuvingizga tayaning.

## Core Web Vitals reytingga qanday ta’sir qiladi

Google [Core Web Vitals sahifasida](https://developers.google.com/search/docs/appearance/core-web-vitals) yaxshi ko‘rsatkichlar uning asosiy reyting tizimlari mukofotlashga intiladigan narsaga mos kelishini aytadi va ularga erishishni tavsiya qiladi. Lekin bu kafolat emas: tezkor, ammo so‘rovga javob bermaydigan sahifa yuqoriga chiqmaydi. Kontent va moslik birinchi o‘rinda, tezlik esa o‘xshash sahifalar orasida va foydalanuvchi qolib-qolmasligida rol o‘ynaydi. Umumiy rasm uchun — [SEO nima](/blog/seo-nima/).

Biznes uchun yana bir sabab bor: reklama. Siz har bir bosish uchun pul to‘laysiz, sekin sahifa esa bu bosishlarning bir qismini yo‘qotadi. Bu hisob-kitob [sayt tezligi](/blog/sayt-tezligi/) maqolasida batafsil.

## Shartli misol: mebel do‘koni sayti

Raqamlar shartli misol. Toshkentdagi mebel do‘koni saytini konstruktorda yasagan. Mobil telefonda PageSpeed Insights natijasi:

| Ko‘rsatkich | Boshida | Asosiy sabab | Tuzatish | Keyin |
|---|---|---|---|---|
| LCP | 5,2 s | Bosh sahifada 4 MB’lik slayder, 5 ta katta surat | Slayder o‘rniga bitta WebP banner (180 KB), qolgan rasmlar «lazy» | 2,3 s |
| INP | 380 ms | 3 ta chat vidjeti, ikki marta o‘rnatilgan analitika kodi | Bitta chat qoldirildi, dubl kod olib tashlandi | 170 ms |
| CLS | 0,31 | O‘lchamsiz rasmlar, yuqoridan chiqadigan aksiya paneli | Rasmlarga width/height, panel uchun oldindan joy | 0,05 |

Ishga taxminan 2 kun ketdi. Dala ma’lumotlari 28 kunlik bo‘lgani uchun Search Console’dagi yangilanish darhol emas, bir necha hafta ichida ko‘rinadi. Shu davrda laboratoriya testi va saytdagi ariza konversiyasini kuzatish mantiqiy.

## Kichik saytlar uchun tez tuzatishlar

| Muammo | Qaysi ko‘rsatkichga ta’sir | Tuzatish | Qiyinlik |
|---|---|---|---|
| Katta JPG/PNG rasmlar | LCP | WebP/AVIF, kerakli o‘lchamga kesish, siqish | Oson |
| Bosh ekrandagi slayder | LCP, CLS | Bitta statik banner | Oson |
| Rasm va bannerlarda o‘lcham yo‘q | CLS | width/height yoki aspect-ratio | Oson |
| Ko‘p chat va vidjetlar | INP | Bittasini qoldirish, kechiktirib yuklash | O‘rtacha |
| Dubl analitika va piksellar | INP | Hammasini bitta Tag Manager orqali, dubllarni o‘chirish | O‘rtacha |
| Sekin yoki uzoq hosting | LCP | Tezroq tarif, CDN, keshlash | O‘rtacha |
| Ko‘p shriftlar | LCP, CLS | 1–2 shrift, kerakli og‘irliklar, font-display | O‘rtacha |
| Og‘ir konstruktor shabloni | Hammasi | Yengilroq shablon yoki saytni qayta qurish | Qiyin |

Konstruktor va dasturchi o‘rtasidagi tanlov haqida — [biznes uchun sayt yasash](/blog/sayt-yasash/) maqolasida.

## Amalda qanday tekshirish

- **PageSpeed Insights.** Sahifa manzilini kiriting, avval «Mobil» tabini o‘qing. Yuqori qism — dala ma’lumotlari, pastki qism — laboratoriya va tavsiyalar. Faqat bosh sahifani emas, reklama yuboriladigan sahifani ham tekshiring.
- **Google Search Console → Core Web Vitals hisoboti.** U URL’larni o‘xshash sahifalar guruhiga ajratadi va qaysi guruh «yomon» ekanini ko‘rsatadi. Sozlash — [Google Search Console](/blog/google-search-console/) qo‘llanmasida.
- **Chrome DevTools → Lighthouse va Performance.** Muammoli skriptni topish uchun.
- **Google Sheets jurnali.** Har oy: sana, sahifa, LCP, INP, CLS (mobil), nima o‘zgartirildi. Shunda qaysi o‘zgarish yordam berganini bilasiz.

## Qaror qoidalari

- **Mobil birinchi.** Instagram va Telegram reklamasi asosan telefonda ko‘riladi, shuning uchun mobil natijani asos qiling.
- **LCP 4 soniyadan oshsa — reklamani kengaytirishdan oldin tuzating.**
- **CLS yomon bo‘lsa, birinchi rasm o‘lchamlari va pop-up’larni tekshiring** — bu eng arzon tuzatish.
- **INP yomon bo‘lsa, birinchi uchinchi tomon skriptlarini sanang.** Har bir vidjet «foydasi bormi?» savolidan o‘tsin.
- **Yaxshi zonaga chiqdingizmi — to‘xtang.** 2,3 s ni 1,9 s ga tushirish odatda kontent va reklamadan kam foyda beradi.

## Keng tarqalgan xatolar va afsonalar

- **«Performance 100 bo‘lishi shart».** Ball laboratoriya bahosi; maqsad — real foydalanuvchilar uchun yaxshi zona.
- **Faqat kompyuterda tekshirish.** Ofisdagi tez internetda hammasi yaxshi ko‘rinadi, mijozning telefonida esa yo‘q.
- **Bir marta tekshirib unutish.** Yangi vidjet yoki banner qo‘shildi — ko‘rsatkichlar yana yomonlashdi.
- **«Tezlashtirish plaginlari» uyumi.** Bir nechta optimallashtirish plagini bir-biriga xalal berib, saytni sekinlashtirishi mumkin.
- **Tezlik — hammasi deb o‘ylash.** Tez, ammo tushunarsiz taklifli sahifa baribir ariza bermaydi.

## Savol-javob

### Core Web Vitals yomon bo‘lsa, sayt qidiruvdan chiqib ketadimi?

Yo‘q. Google kontent va so‘rovga moslikni birinchi o‘ringa qo‘yadi. Lekin yaxshi ko‘rsatkichlar Google tavsiya qiladigan sahifa tajribasining bir qismi va ular foydalanuvchi saytda qolishiga ta’sir qiladi.

### Nega PageSpeed Insights «ma’lumot yetarli emas» deydi?

Dala ma’lumotlari Chrome foydalanuvchilarining oxirgi 28 kunlik statistikasidan olinadi. Saytga tashrif kam bo‘lsa, statistika yig‘ilmaydi. Bunda laboratoriya testi va o‘z kuzatuvlaringizdan foydalaning.

### FID hali ham kerakmi?

Yo‘q. 2024-yil 12-martdan boshlab INP uning o‘rnini egallagan. Hisobotlarda va maqsadlarda INP’ga qarang.

### Tuzatishdan keyin natija qachon ko‘rinadi?

Laboratoriya testida — darhol. Search Console va PageSpeed’dagi dala ma’lumotlari 28 kunlik davrni qamraydi, shuning uchun to‘liq yangilanish bir necha haftaga cho‘ziladi.

## Xulosa

Core Web Vitals uchta oddiy savolga javob beradi: sahifa tez ochiladimi, tugmalar darhol ishlaydimi va kontent sakramaydimi. Kichik saytlarda ko‘p muammolar rasmlar, slayderlar va ortiqcha vidjetlardan kelib chiqadi va ularni bir-ikki kunda tuzatsa bo‘ladi. Saytingiz reklama trafigini qanchalik yo‘qotayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — sayt va reklama yo‘lini birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
- [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/)
