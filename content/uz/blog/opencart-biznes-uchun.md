---
title: OpenCart nima: bepul do‘kon dvigateli, xarajat va xavfsizlik
description: OpenCart nima, nima bepul va nima pullik, 12 oylik shartli xarajat hisobi, Click/Payme modullarini tekshirish va WooCommerce, Shopify, Tilda bilan taqqoslash.
date: 2026-12-12
slug: opencart-biznes-uchun
type: article
tags: OpenCart, internet do‘kon, onlayn savdo, CMS, do‘kon dvigateli
key: opencart-biznes-uchun
rubric: sotuv
---

OpenCart — PHP’da yozilgan ochiq kodli internet do‘kon dvigateli: katalog, savat, buyurtmalar va to‘lov modullari tayyor holda keladi. Dvigatelning o‘zi bepul, rasmiy saytda "oylik to‘lov yo‘q" deb yozilgan; lekin hosting, domen, shablon, modullar va dasturchi ishi uchun pul ketadi. Yagona tayyor ichki AI-vositasi yo‘q, tavsiflarni tashqi neyrosetda yozasiz.

## OpenCart nima va kim uni ishlab chiqadi

OpenCart (opencart.com) o‘zini ochiq kodli platforma deb tanishtiradi. Rasmiy sahifada: platformani yuklab olish va yangilash bepul, forumdagi hamjamiyat yordami bepul, alohida tijoriy yordam esa pullik. Sahifada 13 000 dan ortiq modul va shablonlar bozori ko‘rsatilgan ([opencart.com](https://www.opencart.com/)).

GitHub’dagi rasmiy sahifada eng so‘nggi reliz sifatida 4.1.0.4 versiyasi belgilangan ([github.com/opencart/opencart](https://github.com/opencart/opencart/releases)). Qaysi versiyani qo‘yishni dasturchi bilan kelishing: eski 3.x uchun ko‘p tayyor modullar bor, 4.x yangiroq arxitektura.

Rasmiy bosh sahifada litsenziya matni ko‘rinmadi. Dvigatelni tijoriy loyihada ishlatishdan oldin GitHub’dagi LICENSE faylini o‘qing.

## OpenCart nima uchun MDH dasturchilariga yoqadi

Sabab sodda: dvigatel yengil, arxitekturasi tushunarli va unga yozilgan modullar, shablonlar va forum javoblari juda ko‘p. Rus tilida ham katta hamjamiyat (opencartforum) bor, shuning uchun O‘zbekistondagi dasturchilar uni yaxshi biladi.

Foydasi egasi uchun: dasturchini topish oson va u o‘z yo‘lini biladi. Xavfi: ko‘p modullar uchinchi tomondan chiqadi va sifati turlicha. Har modulni sinov saytida tekshiring.

## OpenCart bepul degani nimani anglatadi

"Bepul" faqat dvigatelga tegishli. Do‘kon ishga tushishi uchun quyidagilar kerak:

| Xarajat | Bepulmi | Izoh |
|---|---|---|
| Dvigatel | Ha | rasmiy saytdan yuklanadi |
| Hosting (PHP + MySQL) | Yo‘q | o‘z serveringiz yoki ijara |
| Domen | Yo‘q | yillik to‘lov, qarang: [domen va hosting nima](/blog/domen-va-hosting-nima/) |
| Shablon | Qisman | bepul ham, pullik ham bor |
| To‘lov va yetkazish modullari | Qisman | har modul alohida |
| Sozlash va dizayn | Yo‘q | dasturchi vaqti |
| Yangilash va xavfsizlik | Yo‘q | doimiy ish, har oy |

OpenCart Cloud — rasmiy sahifada tilga olingan hostingli variant; narxi sahifada ko‘rsatilmagan, shuning uchun summa aytmaymiz. Narxni opencart.com’dan o‘zingiz ko‘ring.

## OpenCart xarajati: 12 oylik hisob

Shartli misol (haqiqiy narxlar emas, o‘zingizning takliflaringizga almashtiring). 300 ta mahsulotli kichik do‘kon, USD hisobida:

| Band | Hisob | Summa |
|---|---|---|
| Hosting | $5 × 12 oy | $60 |
| Domen | yiliga | $15 |
| Pullik shablon | bir martalik | $60 |
| Dasturchi: o‘rnatish, shablon, katalog | bir martalik | $600 |
| Yangilash va zaxira nusxa | 2 soat × $15 × 12 oy | $360 |
| **Jami 12 oy** | | **$1 095** |

Bu taxminan $91 oyiga. Ko‘pchilik shu yerda xato qiladi: faqat birinchi oyni hisoblab, "bepul" deb qo‘yadi, yilning oxirida esa yangilash va buzilgan modul uchun alohida hisob keladi. Umumiy rejalash uchun [onlayn do‘kon ochish xarajatlari](/blog/onlayn-dokon-ochish-xarajatlari/) maqolasiga qarang.

## OpenCart’da to‘lov: Click, Payme, Uzum

O‘zbekistonda do‘kon uchun Click, Payme va boshqa to‘lov tizimlari ahamiyatli. OpenCart uchun tayyor modul bormi, qaysi versiyaga mos va kim qo‘llab-quvvatlaydi — bu har bir provayderning rasmiy hujjatiga bog‘liq. Biz buni tasdiqlay olmadik, shuning uchun va‘da bermaymiz.

Qoida: modul sotib olishdan oldin to‘lov provayderidan yozma javob oling: "OpenCart 4.x uchun rasmiy integratsiya bormi, test muhiti bormi, kim xato bo‘lsa javob beradi". Agar modul yo‘q bo‘lsa, to‘lov havolasi bilan ishlash ham mumkin, qarang: [Click va Payme ulash](/blog/click-payme-ulash/).

## OpenCart’da AI: mahsulot tavsifini qanday yozish

OpenCart’ning rasmiy sahifasida ichki AI-funksiyalari haqida gap yo‘q. Shuning uchun AI tashqarida ishlaydi: ChatGPT, Claude yoki Gemini’da tavsif yozib, admin paneliga qo‘yasiz. Bunda ma’lumotni siz kiritasiz, shuning uchun tashqi servisga mijoz shaxsiy ma’lumotini yubormang.

Nusxalab ishlatiladigan prompt:

```
Sen internet-do‘kon kopirayterisan. Quyidagi ma’lumot bo‘yicha mahsulot
sahifasi uchun tavsif yoz: 1) 2 gaplik qisqa tavsif, 2) 5 ta bullet
(xususiyat → foyda), 3) 80 so‘zli to‘liq matn, 4) SEO title (60 belgigacha).
Faqat berilgan faktlarni ishlat, o‘ylab topma. Til: o‘zbekcha, oddiy.
Mahsulot: [nomi, material, o‘lcham, narx, kafolat, yetkazish]
```

Natijani har doim tekshiring: o‘lcham, kafolat va narx faktlari noto‘g‘ri chiqishi mumkin. Katta katalog uchun [mahsulot tavsifi uchun neyroset](/blog/mahsulot-tavsifi-uchun-neyroset/) va [internet do‘kon uchun sun’iy intellekt](/blog/internet-dokon-uchun-suniy-intellekt/) maqolalarida ish tartibi bor.

## Level Marketing tajribasi: do‘kon ochilgach trafik qayerdan keladi

Biz Toshkentdagi marketing agentlikmiz: 3 yildan beri ishlaymiz, 200 dan ortiq loyiha va Meta reklama kabinetlarida $700 000 dan ko‘p byudjet boshqarganmiz. Dvigatel tanlash — birinchi qadam; do‘kon ochilgach asosiy savol bitta: arizalar qayerdan keladi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma reklamasi, Nov 2026 gacha, bu sotuv emas, reklama raqamlari):

| Nisha | Lid narxi |
|---|---|
| Elektronika va asboblar do‘konlari | $0.39 |
| Mebel va interyer | $4.39 |

Bu raqamlardan amaliy xulosa. Birinchidan, tovar kategoriyasi lid narxini o‘nlab baravar o‘zgartiradi, shuning uchun reklama byudjetini do‘kon dvigateliga emas, aynan o‘z kategoriyangiz narxiga qarab rejalang. Ikkinchidan, muddatli to‘lov bor do‘konlarda elektronika lidi $0.16–0.47 oralig‘ida bo‘ladi: demak, to‘lov sahifasini sayt tez ochilganda ham ko‘rsatib qo‘ying. Uchinchidan, Toshkent auditoriyasi ko‘pchilik nishada butun mamlakatdan qimmatroq, shuning uchun geografiyani birinchi haftada bo‘lib sinang.

Dvigatelga qaytsak: agar sayt sekin ochilsa yoki buyurtma formasi ishlamasa, reklamaga ketgan pul yo‘qoladi. Shuning uchun ishga tushirishdan oldin telefonda buyurtmani oxirigacha o‘zingiz bering. Elektronika do‘konining ochiq keysi: [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/).

Do‘kon yoki reklama bo‘yicha bepul audit kerak bo‘lsa, [ariza qoldiring](/ariza/): ko‘rib, nimani tuzatishni aytamiz.

## OpenCart xavfsizligi va texnik xizmat

Ochiq dvigatelda xavfsizlik egasining ishi. Eng muhim narsalar:

- PHP versiyasi yangi bo‘lsin. php.net’da 2026-yil dekabr holatiga 8.2 va 8.3 faqat xavfsizlik tuzatishlari rejimida, 8.4 va undan yuqori faol qo‘llab-quvvatlanadi; 8.1 va undan eskisi tugagan ([php.net/supported-versions](https://www.php.net/supported-versions.php)). Hostingdagi versiyani tekshiring.
- Admin papkasini standart nomdan o‘zgartiring, kuchli parol va ikki bosqichli himoya qo‘ying.
- Har kuni avtomatik zaxira nusxa, oyda bir marta tiklashni sinab ko‘ring.
- Faqat ishonchli modullar o‘rnating, ishlatilmaydiganini o‘chiring.
- Mijoz ma’lumotlarini saqlaysiz, shuning uchun HTTPS majburiy.

Eslatma: sayt sekin bo‘lsa, kategoriya sahifalari ham Google’da pastga tushadi. SEO asoslari: [onlayn do‘kon SEO](/blog/onlayn-dokon-seo/).

## OpenCart, WooCommerce, Shopify va Tilda: neytral taqqoslash

Quyidagi jadval umumiy mezonlar bo‘yicha (narx va tafsilotlarni har xizmatning rasmiy sahifasida tekshiring):

| Mezon | OpenCart | WooCommerce | Shopify | Tilda |
|---|---|---|---|---|
| Turi | o‘z hostingingizdagi dvigatel | WordPress plagini | yopiq xizmat (obuna) | konstruktor |
| Kod egaligi | sizda | sizda | platformada | platformada |
| Hosting kerakmi | ha | ha | yo‘q | yo‘q |
| Texnik xizmat | sizda | sizda | platformada | platformada |
| Katalog hajmi | katta bo‘lishi mumkin | katta bo‘lishi mumkin | katta | kichik katalog uchun |
| Dasturchi kerakmi | ko‘pincha ha | ko‘pincha ha | kam | yo‘q |
| O‘zbekistonda to‘lov | provayderdan so‘rang | provayderdan so‘rang | alohida tekshiring | integratsiyani tekshiring |

Boshqa variantlar: [WooCommerce](/blog/woocommerce-biznes-uchun/), [Shopify Magic](/blog/shopify-magic-biznes-uchun/) va [Tilda AI](/blog/tilda-ai-biznes-uchun/).

## OpenCart kimga kerak va kimga kerak emas

Kerak: 100 dan ortiq mahsulot, o‘z dasturchisi yoki doimiy hamkori bor, kodni o‘zi boshqarishni xohlaydigan do‘kon. Kerak emas: 10–20 mahsulot, texnik xodimi yo‘q va tezroq ochilishi kerak bo‘lgan biznes; unga konstruktor yaxshiroq.

Qaror qoidasi: agar "saytni kim yangilaydi va buzilsa kim tuzatadi" degan savolga 10 soniyada aniq ism ayta olmasangiz, OpenCart’ni olmang.

## Savol-javob

### OpenCart bepulmi?

Dvigatelning o‘zi bepul va oylik to‘lovsiz, deb rasmiy saytda yozilgan. Lekin hosting, domen, shablon, modullar va dasturchi ishi pullik, shuning uchun to‘liq xarajat yuqoridagi misoldagidek yiliga yuzlab dollar bo‘ladi.

### OpenCart 3 yoki OpenCart 4 qaysi biri yaxshi?

Yangi do‘kon uchun odatda 4.x tanlanadi, chunki u joriy tarmoq. Lekin kerakli to‘lov va yetkazish modullari qaysi versiyaga chiqqanini oldindan tekshiring: modul yo‘q bo‘lsa, versiya afzalligi yo‘qoladi.

### OpenCart demo’ni qayerdan ko‘rish mumkin?

Rasmiy saytda demo bo‘limi bo‘lishi mumkin; sahifani opencart.com’da o‘zingiz tekshiring. Eng ishonchli yo‘l: hostingda sinov saytini qo‘yib, 5–10 mahsulot bilan buyurtma jarayonini sinab ko‘rish.

### OpenCart’ni WooCommerce bilan almashtirish qiyinmi?

Mahsulotlarni CSV orqali ko‘chirish mumkin, lekin shablon, modullar va URL manzillar qayta quriladi. Manzillar o‘zgarsa, 301 yo‘naltirish qo‘ying, aks holda Google’dagi o‘rin tushadi.

## Xulosa

OpenCart — katalogi katta, dasturchisi bor do‘konlar uchun moslashuvchan va egalik sizda bo‘lgan yechim, lekin "bepul" so‘zi xarajatni yashiradi. Avval 12 oylik hisobni yozing, to‘lov modulini provayderdan tasdiqlating va xavfsizlik uchun mas’ul odamni belgilang. Do‘kon yoki reklamangizni Level Marketing’ning bepul auditida ko‘rib chiqamiz.

## Shu mavzuda yana

- [Shopify Magic nima: Sidekick, narxi va O‘zbekistonda to‘lov](/blog/shopify-magic-biznes-uchun/)
- [Tilda AI nima: sayt generatsiyasi, limitlar va narx](/blog/tilda-ai-biznes-uchun/)
- [Internet do‘kon uchun sun’iy intellekt: 7 vazifa va promptlar](/blog/internet-dokon-uchun-suniy-intellekt/)
