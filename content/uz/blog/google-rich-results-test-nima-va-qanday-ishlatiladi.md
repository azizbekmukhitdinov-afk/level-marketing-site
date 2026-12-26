---
title: Google Rich Results Test nima va qanday ishlatiladi
description: Google Rich Results Test nima: mikrorazmetkani bepul tekshirish vositasi. URL va kod bo‘yicha test, xatolarni o‘qish va mahalliy biznes uchun JSON-LD namunasi.
date: 2026-12-26
slug: google-rich-results-test-nima-va-qanday-ishlatiladi
type: article
tags: seo, mikrorazmetka, google, schema
key: google-rich-results-test-nima-va-qanday-ishlatiladi
rubric: target
cohort: biz2
---

Google Rich Results Test — bu Google’ning bepul vositasi: sahifadagi tuzilgan ma’lumotlar (mikrorazmetka) qidiruvda kengaytirilgan natija bera oladimi-yo‘qmi, shuni tekshiradi. Sahifa manzilini yoki kod parchasini kiritasiz, u topilgan turlarni, xato va ogohlantirishlarni ko‘rsatadi. Ro‘yxatdan o‘tish talab qilinmaydigan oddiy sinovdan boshlash mumkin.

## Rich results nima

Bu oddiy ko‘k havoladan boyroq ko‘rinish: masalan, mahsulot narxi, maqola rasmi yoki yo‘l ko‘rsatkich (breadcrumb). Qaysi turlar qo‘llanishi [Google’ning tuzilgan ma’lumotlar ro‘yxatida](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) berilgan. Muhim yangilik: FAQ kengaytirilgan natijasi 2026-yil 7-maydan boshlab qidiruvda ko‘rsatilmaydi, buni [rasmiy FAQ hujjati](https://developers.google.com/search/docs/appearance/structured-data/faqpage) tasdiqlaydi.

## Qanday tekshiriladi

[Yordam sahifasiga](https://support.google.com/webmasters/answer/7445569) ko‘ra, tartib shunday:

1. [Rich Results Test](https://search.google.com/test/rich-results) sahifasini oching.
2. «URL» yoki «Code» tanlang: ochiq sahifa manzili yoki kod parchasi.
3. Qurilma turini tanlang — standart holatda smartfon.
4. Testni ishga tushiring.
5. Topilgan elementlarni oching va xatoli qatorni ko‘ring.

Parol bilan yopilgan yoki kompyuteringizda turgan sahifa to‘g‘ridan-to‘g‘ri tekshirilmaydi. Vosita JSON-LD, RDFa va Microdata formatlarini tushunadi.

## Natijani qanday o‘qish kerak

| Xabar | Ma’nosi | Nima qilish |
|---|---|---|
| Valid items | element to‘g‘ri | sahifani e’lon qilish mumkin |
| Ogohlantirish bilan | tavsiya etilgan maydon yo‘q | imkon bo‘lsa to‘ldiring |
| Invalid | majburiy maydon yoki format xato | tuzatmasdan qoldirmang |
| No items detected | razmetka topilmadi | kod sahifaga chiqqanini tekshiring |
| URL cannot be crawled | Google sahifaga kira olmadi | robots.txt va noindex’ni ko‘ring |

To‘g‘ri natija kengaytirilgan ko‘rinishni kafolatlamaydi: Google uni ko‘rsatish yoki ko‘rsatmaslikni o‘zi hal qiladi.

## JSON-LD namunasi: mahalliy biznes

Quyidagi kodni o‘z ma’lumotingizga moslang (nom, manzil va raqam shartli):

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Namuna Mebel",
  "telephone": "+998900000000",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Toshkent",
    "streetAddress": "Namuna ko‘chasi, 1",
    "addressCountry": "UZ"
  },
  "openingHours": "Mo-Sa 09:00-19:00"
}
```

Sahifada ko‘rinmaydigan ma’lumotni razmetkaga yozmang. Turlar va qoidalar [Schema markup maqolasida](/blog/schema-markup/) batafsil.

## Level Marketing tajribasi: razmetka va biznes natijasi

Level Marketing — Toshkentdagi marketing agentlik, 3 yillik faoliyat davomida 30 dan ortiq brend bizga ishongan. Texnik tekshiruvlar foydali, lekin biz ularni maqsad deb hisoblamaymiz: mijozga kerak narsa — qo‘ng‘iroq va ariza.

Shuning uchun maslahatimiz: razmetkani tuzatgandan keyin Search Console’da bosishlar va CTR’ni, saytda esa arizalar sonini kuzating. O‘zgarish sanasini yozib qo‘ying, aks holda uni reklama yoki mavsum ta’siridan ajratolmaysiz. Ishlarimizda reja bilan haqiqiy natijani solishtirib, oylik hisobotni mijoz ofisida shaxsan taqdim etamiz — razmetka ishlarini ham shunday o‘lchanadigan vazifa qilib qo‘ying. Saytingiz va reklamangiz holatini birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Ustuvorlikni ham to‘g‘ri tanlang: avval eng ko‘p tashrif oladigan va ariza qabul qiladigan sahifalarni tekshiring. Qolgan sahifalarni shablon bo‘yicha guruhlab, har guruhdan bittadan sinab ko‘rish kifoya, chunki bir shablondagi xato odatda hamma sahifada takrorlanadi.

## Test va Search Console hisobotlari farqi

Rich Results Test bitta sahifani hozirgi holatida tekshiradi. [Google Search Console](/blog/google-search-console/) esa Google indekslagan sahifalar bo‘yicha umumiy hisobot beradi. Yangi shablon chiqarishdan oldin test, chiqargandan keyin hisobot — to‘g‘ri tartib shu. Yangi sahifa qidiruvga qachon tushishi bu ikki vositaga bog‘liq emas.

## Qaysi razmetka turi qaysi sahifaga mos

| Sahifa | Mos tur | Nimani tekshirish |
|---|---|---|
| Kompaniya bosh sahifasi | Organization | nom, logotip, aloqa |
| Filial yoki salon | LocalBusiness | manzil, ish vaqti, telefon |
| Tovar sahifasi | Product | narx, valyuta, mavjudlik |
| Maqola | Article | sarlavha, sana, muallif, rasm |
| Bo‘lim yo‘li | BreadcrumbList | tartib va havolalar |
| Kurs ro‘yxati | Course list | kurs nomi va tashkilot |

Narx so‘mda bo‘lsa, valyuta kodi `UZS` yoziladi. Narx o‘zgarganda razmetka ham yangilanishi kerak, aks holda sahifadagi matn bilan kod farq qiladi.

## Ko‘p uchraydigan xatolar va sababi

Birinchi xato — majburiy maydon bo‘sh qolishi, odatda shablon ma’lumotni bazadan ololmaydi. Ikkinchisi — sintaksis: ortiqcha vergul yoki yopilmagan qavs butun blokni o‘qilmas qiladi. Uchinchisi — bir sahifada bir-biriga zid ikki blok, masalan plagin va mavzu (theme) alohida razmetka chiqaradi. To‘rtinchisi — sahifada yo‘q baho yoki sharhlarni kodga yozish; bu Google qoidalariga zid va jazo chorasiga olib kelishi mumkin. Tuzatishdan keyin kodni avval «Code» rejimida, e’lon qilgach esa «URL» rejimida qayta tekshiring.

## Dasturchiga topshiriq namunasi

> Tovar sahifasi shabloniga Product razmetkasi qo‘shilsin: nom, rasm, tavsif, narx (UZS), mavjudlik bazadan olinsin. Uchta sahifada Rich Results Test xatosiz o‘tsin. Sharh bo‘lmasa, baho maydoni chiqmasin. Natija skrinshot bilan topshirilsin.

Bunday aniq topshiriq ortiqcha yozishmani kamaytiradi va ishni qabul qilishni osonlashtiradi.

## Natijani hujjatlashtirish

Har tekshiruvdan keyin qisqa yozuv qoldiring: sahifa manzili, sana, topilgan turlar, xatolar soni, mas’ul odam va tuzatish muddati. Testni bir necha hafta o‘tgach yana takrorlang, ayniqsa sayt mavzusi, plagin yoki narxlar bazasi yangilangan bo‘lsa: bunday o‘zgarishlar razmetkani bildirmasdan buzishi mumkin. Jamoada bir nechta odam ishlasa, shu jadval kim nimani tuzatganini ko‘rsatadi va bir xil xatoni ikki marta qidirishga yo‘l qo‘ymaydi. Pudratchi bilan ishlaganda ham shu yozuvni ish qabuli hujjatiga qo‘shing.

## Savol-javob

### Vosita pullikmi?

Yo‘q, bepul.

### Xato bo‘lsa, sayt reytingi tushadimi?

Xatoli element kengaytirilgan ko‘rinishda qatnashmaydi. Bu odatiy qidiruvdagi o‘rin haqida alohida xulosa emas.

### Plagin razmetka qo‘shsa ham tekshirish kerakmi?

Ha. Plagin noto‘g‘ri tur yoki bo‘sh maydon qo‘yishi mumkin.

### Kodni tuzatgandan keyin natija qachon yangilanadi?

Test sahifaning hozirgi holatini darrov ko‘rsatadi. Qidiruvdagi ko‘rinish va Search Console hisoboti esa sahifa qayta skanerlangandan keyin o‘zgaradi, bunga vaqt ketadi. Kesh yoqilgan bo‘lsa, testdan oldin uni tozalang, aks holda eski kod tekshirilishi mumkin. Muhim sahifani Search Console’dagi URL tekshiruvidan qayta indekslashga yuborish ham mumkin.

## Xulosa

Har yangi shablonni e’lon qilishdan oldin testdan o‘tkazing, majburiy maydon xatolarini tuzating va natijani Search Console’da kuzating. Saytdan ariza kam kelsa, [bepul auditdan](/ariza/) boshlang.

## Shu mavzuda yana

- [Schema markup nima: mikrorazmetka va rich natijalar 2026](/blog/schema-markup/)
- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
- [Rank Math nima va qanday ishlatiladi: sozlash qo‘llanmasi](/blog/rank-math-nima-va-qanday-ishlatiladi/)
