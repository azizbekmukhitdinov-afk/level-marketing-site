---
title: IndexNow nima va qanday ishlatiladi: qo‘llanma
description: IndexNow nima: sahifa o‘zgarishi haqida qidiruv tizimlariga darhol xabar beruvchi protokol. Kalit fayl, so‘rov namunasi, qo‘llab-quvvatlovchilar va cheklovlar.
date: 2026-12-26
slug: indexnow-nima-va-qanday-ishlatiladi
type: article
tags: seo, indexnow, indeksatsiya, sayt
key: indexnow-nima-va-qanday-ishlatiladi
rubric: target
cohort: biz2
---

IndexNow — bu saytda sahifa qo‘shilgani, o‘zgargani yoki o‘chirilgani haqida qidiruv tizimlariga darhol xabar beradigan ochiq protokol. Bot o‘zi kelishini kutmaysiz: sayt manzilni yuboradi. Xabar indeksatsiyani kafolatlamaydi, faqat o‘zgarishni tezroq sezdirishga yordam beradi. Google bu protokol ishtirokchilari ro‘yxatida yo‘q.

## Qaysi tizimlar qo‘llab-quvvatlaydi

[IndexNow’ning rasmiy ro‘yxatida](https://www.indexnow.org/searchengines.json) Bing, Yandex, Seznam, Naver, Yep, Internet Archive va Amazonbot bor (2026-yil dekabr holatiga). Ro‘yxatda Google yo‘q, shuning uchun Google uchun [sitemap](/blog/sitemap-xml/) va [Search Console](/blog/google-search-console/) baribir kerak.

## IndexNow va sitemap farqi

| Mezon | IndexNow | Sitemap |
|---|---|---|
| Kim boshlaydi | sayt xabar yuboradi | bot faylni o‘qiydi |
| Nimani bildiradi | aynan hozir o‘zgargan manzil | saytdagi sahifalar ro‘yxati |
| Qachon foydali | narx, qoldiq, yangi sahifa | butun sayt tuzilmasi |
| Birga ishlatiladimi | ha | ha |

## Qanday ulanadi

WordPress, Shopify, Wix, Bitrix24, OpenCart va boshqa tizimlarda tayyor integratsiya yoki plagin bo‘lishi mumkin — ro‘yxat [IndexNow FAQ sahifasida](https://www.indexnow.org/faq). Avval shuni tekshiring. Qo‘lda ulash tartibi:

1. 8–128 belgili kalit yarating (lotin harflari, raqam va chiziqcha).
2. Nomi kalitga teng `.txt` fayl yarating, ichiga kalitni yozing.
3. Faylni saytning ildiz papkasiga yuklang va brauzerda ochilishini tekshiring.
4. O‘zgargan manzilni yuboring.

[Hujjatdagi](https://www.indexnow.org/documentation) bitta manzil uchun so‘rov shakli:

```
https://<qidiruv-tizimi>/indexnow?url=https://example.uz/yangi-sahifa/&key=SIZNING-KALITINGIZ
```

Bir nechta manzil uchun POST so‘rovi ishlatiladi, bittasida 10 000 tagacha URL:

```json
{"host":"example.uz","key":"SIZNING-KALITINGIZ",
 "urlList":["https://example.uz/a/","https://example.uz/b/"]}
```

200 javobi faqat manzil qabul qilinganini bildiradi.

## Qachon yuborish kerak, qachon yo‘q

Yangi mahsulot, narx yoki mavjudlik o‘zgarishi, yangi maqola, o‘chirilgan sahifa — yuborishga arziydi. O‘zgarmagan sahifalarni har kuni qayta yuborish ma’nosiz va cheklovga (429 javobi) olib kelishi mumkin. Hujjat bo‘yicha har bir yuborilgan URL saytning skanerlash kvotasiga kiradi.

| Hodisa (shartli do‘kon) | Yuborish | Izoh |
|---|---|---|
| Yangi divan modeli | ha | sahifa e’lon qilingach |
| Narx yangilandi | ha | bir marta |
| Dizayn rangi o‘zgardi | yo‘q | mazmun o‘zgarmagan |
| Tovar o‘chirildi | ha | 404 yoki yo‘naltirish bilan |

## Level Marketing tajribasi: tezlik zanjirining davomi

Level Marketing — Toshkentda 3 yildan beri ishlaydigan marketing agentlik, 200 dan ortiq loyiha tajribamiz bor. Tezlik bizning ish uslubimizning bir qismi: Reels’ni 48 soatda tayyorlaymiz, lidga 30 daqiqa ichida javob beramiz.

Bu mantiqni saytga ham tatbiq etishni maslahat beramiz: aksiya yoki narx o‘zgarsa, sahifani darhol yangilang va IndexNow orqali xabar bering. Aks holda qidiruvda eski shart ko‘rinib, mijoz qo‘ng‘iroqda hayron bo‘lishi mumkin. Lekin protokol sotuvni o‘zi yaratmaydi: sahifada telefon, ariza shakli va tushunarli taklif bo‘lishi kerak. Saytingizdan ariza kelish yo‘lini birga ko‘rib chiqamiz — [bepul auditga yoziling](/ariza/).

Amalda buni mas’ul odamga bog‘lang: narx yoki aksiyani o‘zgartiradigan xodim sahifani yangilash va xabar yuborishni ham o‘z ro‘yxatiga qo‘shsin. Plagin avtomatik yuborsa ham, oyda bir marta jurnalni ochib, so‘rovlar o‘tayotganini tekshirib turing.

## Ishlamasa nimani tekshirish kerak

- Kalit fayli ochilmaydi yoki ichidagi matn kalitga mos emas.
- Manzil boshqa domenga tegishli.
- Kalit ildizda emas, lekin `keyLocation` ko‘rsatilmagan.
- Manzil URL qoidasi bo‘yicha kodlanmagan.
- Sahifada `noindex` yoki robots.txt taqiqi bor.

Natijani [Bing Webmaster Tools](/blog/bing-webmaster-tools-nima-va-qanday-ishlatiladi/) panelida kuzating.

## Kichik do‘kon uchun joriy etish rejasi

Quyidagi reja shartli, lekin ko‘p saytga mos keladi:

1. **1-kun.** CMS va SEO plaginida IndexNow sozlamasi borligini aniqlang.
2. **2-kun.** Kalit faylni joylang yoki plaginni yoqing.
3. **3-kun.** Bitta yangilangan sahifani sinov uchun yuboring va javob kodini yozib oling.
4. **1-hafta.** Webmaster panelida manzil qabul qilinganini tekshiring.
5. **1-oy.** Yuborilgan va indekslangan sahifalarni solishtiring.

## Javob kodlari nimani anglatadi

| Kod | Ma’nosi | Harakat |
|---|---|---|
| 200 | qabul qilindi | hech narsa qilmang, kuzating |
| 202 | qabul qilindi, kalit tekshirilmoqda | birozdan keyin qarang |
| 400 | so‘rov formati xato | parametrlarni tekshiring |
| 403 | kalit yaroqsiz | fayl va matnni solishtiring |
| 422 | manzil domenga yoki kalitga mos emas | host va URL’ni to‘g‘rilang |
| 429 | so‘rov juda ko‘p | yuborishni kamaytiring |

## Xavfsizlik va tartib

Kalit fayli ochiq turadi, lekin kalitni keraksiz joylarga tarqatmang: uni bilgan odam sizning nomingizdan manzil yuborishi mumkin. Pudratchi almashsa, yangi kalit yarating. Test saytini (masalan, `test.example.uz`) protokolga ulamang, aks holda tayyor bo‘lmagan sahifalar qidiruv tizimiga taklif qilinadi. Sayt ko‘chirilganda eski va yangi manzillar uchun yo‘naltirishni tekshirib, keyin o‘zgargan URL’larni yuboring.

## IndexNow’dan nimani kutmaslik kerak

Protokol sahifaning sifatini yaxshilamaydi va o‘rnini ko‘tarmaydi. Matni juda qisqa, boshqa sahifani takrorlaydigan yoki foydasiz sahifa xabar yuborilgandan keyin ham indekslanmasligi mumkin. IndexNow hujjati ham qidiruv tizimi ichki tekshiruvlar asosida sahifani skanerlash yoki indekslamaslikni o‘zi hal qilishini aytadi. Shu sababli avval mazmunni tartibga keltiring: aniq sarlavha, tushunarli narx yoki shart, aloqa usuli. Keyin xabar yuboring. Natijani bir-ikki kunda emas, bir necha hafta ichida baholang va indekslangan sahifalar ro‘yxatini yuborilganlar bilan solishtiring.

## Savol-javob

### IndexNow pullikmi?

Protokol ochiq va undan foydalanish uchun to‘lov yo‘q.

### Google’da tezroq chiqishga yordam beradimi?

Google ishtirokchilar ro‘yxatida yo‘q, shuning uchun bunga tayanmang.

### Har bir tizimga alohida yuborish kerakmi?

Protokol ishtirokchilari xabarni o‘zaro ulashadi, shuning uchun odatda bittasiga yuborish kifoya.

### Kalitni o‘zgartirsa bo‘ladimi?

Ha. Yangi kalit va unga mos faylni joylang, plagin yoki skriptdagi sozlamani yangilang va sinov manzilini yuboring. Javob 200 yoki 202 bo‘lsa, eski faylni o‘chirishingiz mumkin. O‘zgarish sanasini yozib qo‘ying, keyin xato chiqsa sababini topish oson bo‘ladi.

## Xulosa

Avval CMS’ingizda tayyor integratsiya borligini tekshiring, kalit faylni qo‘ying va faqat haqiqiy o‘zgarishlarni yuboring. Sayt qidiruvdan ariza bermayotgan bo‘lsa, [bepul auditdan](/ariza/) boshlang.

Bugungi birinchi qadam: CMS sozlamalarida IndexNow bor-yo‘qligini tekshiring va natijani dasturchiga yozib yuboring. Tayyor bo‘lmasa, bitta sinov sahifasi bilan boshlang hamda javob kodini sana bilan qayd qiling.

## Shu mavzuda yana

- [Sitemap.xml nima: sayt xaritasini to‘g‘ri tuzish va yuborish](/blog/sitemap-xml/)
- [Bing Webmaster Tools nima va qanday ishlatiladi: qadamlar](/blog/bing-webmaster-tools-nima-va-qanday-ishlatiladi/)
- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
