---
title: Telegram post formatlash: qalin, spoiler, iqtibos va havola
description: Telegram kanal postini formatlash: qalin, kursiv, spoiler, iqtibos, yashirin havola, custom emoji, matn uzunligi limiti va havola previewini sozlash.
date: 2026-12-01
slug: telegram-post-formatlash
type: article
tags: Telegram, kanal, post, formatlash, kopirayting
key: telegram-post-formatlash
rubric: smm
---

Telegram kanalda matn ko‘pincha telefon ekranida, transportda, bir qo‘lda o‘qiladi. Bir xil ma’lumotni yaxlit «devor» ko‘rinishida yoki aniq tuzilma bilan berish o‘qilish va bosishlar soniga sezilarli ta’sir qiladi. Bu maqolada Telegram’dagi formatlash vositalari, ular qayerda joylashgani, matn uzunligi limitlari, havola previewi va biznes posti uchun tayyor shablon haqida gaplashamiz.

## Telegram’da qanday formatlash turlari bor

Telegram dasturchilar hujjatida ([Bot API, Formatting options](https://core.telegram.org/bots/api#formatting-options)) xabar ichidagi formatlash turlari sanab o‘tilgan: qalin, kursiv, tagiga chizilgan, ustidan chizilgan, spoiler, iqtibos (blockquote), yig‘iladigan iqtibos, monospace kod, kod bloki, matnga yashirilgan havola va custom emoji. Oddiy foydalanuvchi ilovasida ham deyarli shularning hammasi bor.

| Format | Nima qiladi | Biznes postida qachon kerak | Qachon zarar qiladi |
|---|---|---|---|
| Qalin | Asosiy fikrni ajratadi | Narx, muddat, taklifning o‘zi | Har jumlada bo‘lsa, hech narsa ajralmaydi |
| Kursiv | Yumshoq urg‘u | Izoh, mijozning savoli | Uzun abzasda o‘qish qiyinlashadi |
| Spoiler | Matnni bosilguncha yashiradi | Viktorina javobi, «sirli» chegirma | Asosiy taklifni yashirsangiz, ko‘pchilik ko‘rmaydi |
| Iqtibos | Matnni chiziq bilan alohida blokka oladi | Mijoz fikri, shart-qoidalar | Butun postni iqtibosga olish |
| Yig‘iladigan iqtibos | Uzun blokni yopiq holda ko‘rsatadi | Batafsil shartlar, tarkib, jadval o‘rniga ro‘yxat | Muhim ma’lumotni ichiga yashirish |
| Monospace | Bosganda nusxa olinadi | Promokod, manzil, buyurtma raqami | Oddiy so‘zlarga qo‘llash |
| Yashirin havola | So‘zga havola biriktiradi | «Ro‘yxatdan o‘tish», «Narxlar» kabi aniq harakat | Havola nima ekani tushunarsiz bo‘lsa |

Bot API sahifasida yana bir muhim tafsilot bor: ichki havolani bosganda Telegram foydalanuvchiga to‘liq manzilni ko‘rsatib, «Open this link?» deb so‘raydi. Ya’ni yashirin havola odamni aldamaydi, lekin manzil notanish domen bo‘lsa, ishonch tushadi. Shuning uchun havolani o‘z saytingiz yoki botingizga bering.

## Formatlash qayerda: telefon va kompyuter

Menyu nomlari ilova versiyasiga qarab o‘zgaradi, lekin mantiq bir xil:

- **Telefonda.** Matnni yozing, kerakli qismni belgilang — chiqqan menyuda «Formatlash» (yoki «Format») bo‘limi ochiladi: qalin, kursiv, spoiler, iqtibos, havola va boshqalar.
- **Telegram Desktop’da.** Matnni belgilab, sichqonchaning o‘ng tugmasi orqali formatlash menyusini oching. Ko‘p versiyalarda klaviatura yorliqlari ham ishlaydi: Ctrl+B — qalin, Ctrl+I — kursiv, Ctrl+K — havola. Yorliqlar ro‘yxati versiyaga qarab farq qiladi, shuning uchun menyudan tekshiring.
- **Iqtibos.** 2023-yildagi yangilanishdan beri istalgan matnga iqtibos formatini qo‘shish mumkin ([Telegram blogi](https://telegram.org/blog/reply-revolution)).

Agar SMM mutaxassisi postni kompyuterda tayyorlab, keyin telefondan tekshirsa, eng kam xato chiqadi: ekran kichik bo‘lganda qayerda matn uzilishi darhol ko‘rinadi.

## Matn uzunligi: qancha belgi sig‘adi

Bot API’da oddiy matnli xabar uchun limit 4096 belgi, rasm yoki video ostidagi izoh (caption) uchun esa 1024 belgi deb ko‘rsatilgan ([core.telegram.org](https://core.telegram.org/bots/api#sendmessage)). Ilovadan Premium akkaunt bilan joylaganda limitlar boshqacha bo‘lishi mumkin — joriy qiymatni ilovada tekshiring.

Amaliy xulosa: agar rasm bilan uzun matn kerak bo‘lsa, izoh 1024 belgidan oshib ketadi va post ikkiga bo‘linadi. Ikkita yo‘l bor:

- matnni qisqartirib, rasm ostida faqat asosiy taklifni qoldirish;
- rasmsiz matnli post qilib, havola previewi orqali vizual qo‘shish.

2026-yil iyul oyida Telegram Premium foydalanuvchilari uchun kengaytirilgan matn muharririni chiqardi: sarlavhalar, jadvallar, ro‘yxatlar, kod bloklari va matn orasiga rasm-video qo‘yish. Blogga ko‘ra, unda bitta xabarga 32 768 belgigacha yozish mumkin ([Telegram blogi](https://telegram.org/blog/communities-editor-invisible-messages)). Bu funksiya kanal postlarida qanday ko‘rinishini va eski ilova versiyalarida qanday chiqishini joylashdan oldin sinab ko‘ring.

Belgi limiti — bu maksimum, maqsad emas. Kanal postining ishlaydigan uzunligi odatda bitta ekran: sarlavha qatori, 3–5 ta qisqa abzas yoki ro‘yxat va bitta harakatga chaqiruv.

## Havola previewi: kichik sozlama, katta farq

Postga havola qo‘shsangiz, Telegram sahifaning sarlavhasi, tavsifi va rasmidan preview yasaydi. 2023-yildan beri uni boshqarish mumkin: rasm o‘lchamini kattalashtirish yoki kichraytirish, previewni matndan yuqori yoki pastga qo‘yish va bir nechta havola bo‘lsa, qaysi biri ko‘rinishini tanlash ([Telegram blogi](https://telegram.org/blog/reply-revolution)).

Bu yerda biznes uchun ikki qoida bor:

- **Preview saytingizdagi meta-teglardan olinadi.** Sahifa sarlavhasi va tavsifi yomon yozilgan bo‘lsa, preview ham yomon chiqadi. Bu haqda [meta title](/blog/meta-title-nima/) maqolasida batafsil yozganmiz.
- **Bitta postda bitta asosiy havola.** Uchta havola bo‘lsa, odam qaysi birini bosishni bilmaydi. Qo‘shimcha havolalarni pastga, kichikroq qilib qo‘ying yoki [tugmali post](/blog/kanalda-tugmali-post/) formatiga o‘ting.

## Custom emoji va boost bezaklari

Custom (animatsiyali) emoji’lar Telegram Premium funksiyasi. Ularni xabar matni va media izohiga qo‘shish mumkin, Premium’siz foydalanuvchilar ham ularni ko‘radi ([Telegram blogi, 2022](https://telegram.org/blog/custom-emoji)). Demak, postni Premium’li admin joylasa, obunachilar uni to‘liq ko‘radi.

Kanal darajasi (boost) ham bezakka ta’sir qiladi: Premium FAQ’dagi jadvalda ma’lum darajalardan boshlab havola va iqtiboslar uchun rang uslublari hamda logotip ochilishi ko‘rsatilgan ([Telegram Premium FAQ](https://telegram.org/faq_premium)). Aniq daraja kanal hajmiga qarab o‘zgaradi, shuning uchun kanal sozlamalaridagi «Boosts» bo‘limini tekshiring.

Custom emoji uchun bitta qoida: u brendning «imzosi» bo‘lishi kerak, gulchambar emas. Postda 1–3 ta emoji ro‘yxat belgisi yoki urg‘u vazifasini bajaradi, 15 ta emoji esa matnni bolalar kitobiga aylantiradi.

## Shartli misol: o‘quv markazining kurs posti

Quyidagi raqamlar — shartli misol, tadqiqot natijasi emas. Toshkentdagi ingliz tili markazi kanalida 4 200 obunachi bor. Markaz yangi IELTS guruhi haqida ikki xil post sinab ko‘rdi.

**A varianti** — 1 100 belgili yaxlit matn, formatlashsiz, oxirida uzun havola. Post 1 900 ko‘rish oldi, ro‘yxatdan o‘tish havolasini 38 kishi bosdi, 6 ta ariza keldi.

**B varianti** — o‘sha ma’lumot, lekin tuzilma bilan:

- birinchi qatorda qalin sarlavha: guruh boshlanish sanasi va natija;
- 4 punktli ro‘yxat: davomiylik, dars soni, o‘qituvchi, narx;
- shartlar yig‘iladigan iqtibos ichida;
- «Bepul sinov darsiga yozilish» — matnga yashirilgan havola, u lid formaga olib boradi.

| Ko‘rsatkich | A varianti | B varianti |
|---|---|---|
| Ko‘rishlar | 1 900 | 2 000 |
| Havola bosildi | 38 | 74 |
| CTR (bosish / ko‘rish) | 2,0% | 3,7% |
| Ariza | 6 | 13 |
| Arizaga konversiya (ariza / bosish) | 15,8% | 17,6% |

Formula oddiy: CTR = bosishlar / ko‘rishlar × 100. Misolda ko‘rishlar deyarli o‘zgarmagan — formatlash ko‘proq odamni olib kelmaydi, u kelganlarning ko‘proq qismini harakatga undaydi. Shuning uchun bunday testni kamida 2–3 juft postda takrorlang: bitta post bo‘yicha xulosa chiqarish xavfli. Bosishlarni o‘lchash uchun havolaga [UTM-belgilar](/blog/utm-belgilar/) qo‘shing.

## Qadamma-qadam: kanal posti shabloni

Bu shablon do‘kon, klinika, kafe yoki B2B ta’minotchi uchun ham ishlaydi:

1. **Birinchi qator — qalin.** Preview’da va bildirishnomada aynan shu qator ko‘rinadi. Unda foyda yoki yangilik bo‘lsin: «3-dekabrdan yangi IELTS guruhi — 12 hafta».
2. **Bo‘sh qator.** Telegram’da abzaslar orasidagi bo‘sh joy eng arzon dizayn.
3. **Asosiy ma’lumot — ro‘yxat.** 3–5 punkt, har biri bitta qator. Narx va muddatni qalin qiling.
4. **Ishonch bloki — iqtibos.** Mijoz fikri, kafolat yoki litsenziya haqida bitta jumla.
5. **Batafsil shartlar — yig‘iladigan iqtibos.** Kimga kerak bo‘lsa ochadi, qolganlar uchun post qisqa qoladi.
6. **Bitta harakatga chaqiruv.** Yashirin havola yoki tugma: «Narxlarni ko‘rish», «Sinov darsiga yozilish». [CTA](/blog/cta-nima/) aniq bo‘lsin.
7. **Telefondan tekshiruv.** Joylashdan oldin postni o‘zingizga yoki test kanalga yuboring.

## Ko‘p uchraydigan xatolar

- **Hamma narsa qalin.** Agar postning yarmi qalin bo‘lsa, ko‘z hech narsaga to‘xtamaydi. Qoida: bitta abzasda ko‘pi bilan bitta qalin ibora.
- **Ustidan chizilgan eski narx.** Chegirmani ko‘rsatishning yaxshi usuli, lekin narx haqiqiy bo‘lishi va chegirma shartlari yozilgan bo‘lishi kerak.
- **Spoiler ostida asosiy taklif.** O‘yin uchun yaxshi, sotuv uchun yomon: ko‘pchilik bosmaydi.
- **Uzun yalang‘och havola.** UTM-belgili 150 belgili manzil postni buzadi. Uni so‘zga yashiring.
- **Har postda boshqa uslub.** Bir kuni emoji-ro‘yxat, ertasi raqamli ro‘yxat, keyin iqtibos. Kanal uchun 2–3 ta doimiy shablon tanlang.
- **Previewni tekshirmaslik.** Saytdagi sahifa eski rasm bilan preview bersa, butun post arzon ko‘rinadi.

Formatlash yaxshi matnning o‘rnini bosmaydi. Agar taklifning o‘zi zaif bo‘lsa, avval [reklama matni](/blog/reklama-matni/) tuzilmasiga qayting.

## Savol-javob

### Formatlangan postni keyin tahrirlasa bo‘ladimi?

Ha, kanal posti joylangandan keyin ham tahrirlanadi va formatlash saqlanadi. Lekin bildirishnoma qayta yuborilmaydi: xatoni tuzatish mumkin, yangi e’lon sifatida qayta «ko‘tarib» bo‘lmaydi.

### Spoiler va iqtibos eski ilovalarda ko‘rinadimi?

Telegram yangi funksiyalarni eski versiyalar uchun soddalashtirilgan holda ko‘rsatadi. Asosiy ma’lumotni faqat yangi formatga bog‘lamang — matn formatlashsiz ham tushunarli bo‘lishi kerak.

### Custom emoji uchun kanalga Premium kerakmi?

Custom emoji’ni joylash uchun admin akkauntida Premium kerak. Obunachilarga kerak emas — ular emoji’ni ko‘radi. Kanalning bezak uslublari esa boost darajasiga bog‘liq.

### Post uchun ideal uzunlik qancha?

Universal raqam yo‘q. Telefonda bitta ekranga sig‘adigan post odatda yaxshi o‘qiladi. O‘z kanalingizda qisqa va uzun postlarni [kanal statistikasi](/blog/telegram-kanal-statistikasi/) orqali solishtiring.

## Xulosa

Telegram formatlashining vazifasi bitta: o‘quvchiga 5 soniyada «nima, qancha, qachon va keyin nima qilish kerak» degan savolga javob berish. Qalin sarlavha, qisqa ro‘yxat, yig‘iladigan shartlar va bitta aniq havola — ko‘p kanal uchun shuning o‘zi yetarli. Agar kanalingiz ko‘rish olib, ariza bermayotgan bo‘lsa, Level Marketing’ning bepul auditiga yoziling: postlar, havolalar va voronkani ko‘rib, qayerda mijoz yo‘qolayotganini aytib beramiz.

## Shu mavzuda yana

- [Kanaldagi tugmali post: bot orqali joylash va bosishni sanash](/blog/kanalda-tugmali-post/)
- [Kopirayting nima: biznes uchun sotadigan matn yozish asoslari](/blog/kopirayting-nima/)
- [Telegram kanal statistikasi: o‘qish va oylik hisobot tuzish](/blog/telegram-kanal-statistikasi/)
