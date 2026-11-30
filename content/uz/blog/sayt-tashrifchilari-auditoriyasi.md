---
title: Sayt tashrifchilari auditoriyasi: sahifa, hodisa va vaqt
description: Meta’da sayt tashrifchilari auditoriyasini sahifa, hodisa va saytda o‘tkazilgan vaqt bo‘yicha qurish, 180 kunlik muddat, xizmat va do‘kon uchun tayyor segmentlar.
date: 2026-12-01
slug: sayt-tashrifchilari-auditoriyasi
type: article
tags: meta ads, retargeting, meta pixel, custom auditoriya
key: sayt-tashrifchilari-auditoriyasi
rubric: target
---

Saytga kirgan odamlar — reklamada eng arzon qaytariladigan auditoriya, lekin ko‘p kabinetlarda ular bitta «hamma tashrifchilar, 180 kun» ro‘yxatiga tashlab qo‘yiladi. Natijada narxni kecha ko‘rgan odam va yarim yil oldin blog o‘qigan odam bir xil reklama oladi. Bu maqolada sayt auditoriyasini sahifa, hodisa va vaqt bo‘yicha qanday bo‘lish, qaysi muddat qaysi biznesga mos kelishi va byudjetni auditoriya hajmidan qanday hisoblashni ko‘rib chiqamiz.

## Nima kerak: Pixel, Conversions API va hodisalar

Sayt auditoriyasi Meta Pixel yig‘gan ma’lumotdan quriladi. Pixel faqat bosh sahifada emas, saytning barcha sahifalarida turishi kerak, aks holda sahifa bo‘yicha segmentlar bo‘sh chiqadi. Brauzer cheklovlari tufayli Pixel hamma tashrifni ko‘rmaydi, shuning uchun server tomonidan Conversions API ulash tavsiya etiladi. O‘rnatish qo‘llanmasi: [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/).

Sahifa ko‘rishdan tashqari, muhim harakatlar hodisa (event) sifatida yuborilishi kerak: ViewContent (mahsulot yoki xizmat sahifasi), AddToCart (savatcha), InitiateCheckout (rasmiylashtirish), Lead (ariza), Purchase (xarid). Hodisalarsiz siz faqat URL bo‘yicha ishlaysiz, bu esa forma popup’da ochiladigan yoki URL o‘zgarmaydigan saytlarda ishlamaydi.

## Auditoriya qurishning 4 usuli

Ads Manager’da «Custom auditoriya» → «Sayt» manbasini tanlaganda bir nechta qoida turi chiqadi:

| Qoida | Qanday ishlaydi | Qachon foydali |
|---|---|---|
| Barcha tashrifchilar | Saytdagi har qanday sahifa | Kichik sayt va kam trafik, keng retargeting |
| Muayyan sahifalar | URL «o‘z ichiga oladi» yoki «teng» | Narx, xizmat, kategoriya sahifalari |
| Saytda o‘tkazilgan vaqt | Eng faol 25%, 10% yoki 5% tashrifchilar | Trafigi katta saytda «eng qiziqqanlar»ni ajratish |
| Hodisa bo‘yicha | ViewContent, AddToCart, Lead, Purchase | Do‘kon va ariza formasi bor sayt |

Har bir qoidada muddat (retention) 1 dan 180 kungacha belgilanadi — bu chegara [Meta dasturchilar hujjatida](https://developers.facebook.com/docs/marketing-api/audiences/guides/website-custom-audiences) ko‘rsatilgan. Qoidalarni birlashtirish (VA/YOKI) va istisno qilish mumkin: masalan, «savatchaga qo‘shgan, LEKIN xarid qilmagan». Hodisa qoidalarida chastota yoki qiymat bo‘yicha qo‘shimcha filtr ham bor (masalan, mahsulot sahifasini 2 martadan ko‘p ochganlar).

## Muddatni qanday tanlash

Muddat — odam auditoriyada qancha kun turishi. U xarid siklidan kelib chiqadi: odam odatda o‘ylab, solishtirib, qaror qilishiga qancha vaqt ketadi.

| Biznes turi | Xarid sikli | Asosiy oynalar |
|---|---|---|
| Kiyim, kosmetika, gul | Bir necha kun | 3, 7, 14 kun |
| Xizmatlar (klinika, o‘quv markazi) | 1–4 hafta | 7, 30, 60 kun |
| Mebel, ta’mir, texnika | 1–3 oy | 14, 30, 90 kun |
| Ko‘chmas mulk, qimmat uskuna | 3–6 oy va undan ko‘p | 30, 90, 180 kun |

Qoida oddiy: oyna qanchalik qisqa bo‘lsa, odam shunchalik iliq va taklif shunchalik to‘g‘ridan-to‘g‘ri bo‘ladi. 180 kundan uzun sikl uchun sayt auditoriyasi yetmaydi — ariza qoldirganlarni CRM’dan mijozlar ro‘yxati sifatida yuklang. Barcha manbalar xaritasi: [Meta custom auditoriyalar](/blog/meta-custom-auditoriyalar/).

## Xizmat biznesi uchun segmentlar

Xizmat saytida «savatcha» yo‘q, asosiy signal — qaysi sahifani ko‘rgani va ariza qoldirgani. Tayyor sxema:

- **Narx sahifasi, 14 kun, ariza qoldirmaganlar.** Eng iliq segment. Reklama: narxga nima kirishini tushuntiruvchi video yoki birinchi konsultatsiya taklifi, lid-formaga havola.
- **Xizmat sahifasi, 30 kun.** Har bir xizmat uchun alohida segment (masalan, implant va tish oqartirish). Reklama: shu xizmat bo‘yicha natija va jarayon.
- **Blog o‘qiganlar, 60 kun.** Hali sovuqroq. Reklama: foydali ekspert kontenti, keyin ariza.
- **Ariza qoldirganlar (Lead), 30 kun.** Retargetingdan va sovuq kampaniyalardan istisno qilinadi, ularga menejer qo‘ng‘iroq qiladi.

Landing tuzilmasi va qaysi bloklar ariza olib kelishi haqida: [Landing sahifa: ariza olib keladigan tuzilma](/blog/landing-sahifa/).

## Onlayn do‘kon uchun segmentlar

Do‘konda hodisalar zanjiri tayyor, shuning uchun segmentlar voronka bosqichlariga mos tuziladi:

| Segment | Muddat | Istisno | Reklama g‘oyasi |
|---|---|---|---|
| Mahsulotni ko‘rgan (ViewContent) | 14 kun | AddToCart | Ko‘rgan mahsulot, sharhlar, yetkazib berish shartlari |
| Savatchaga qo‘shgan | 7 kun | Purchase | Savatchani eslatish, bepul yetkazish chegarasi |
| Rasmiylashtirishni boshlagan | 3 kun | Purchase | To‘lov usullari, savollarga javob |
| Xarid qilgan | 30–180 kun | — | Sovuq kampaniyalardan istisno, keyinroq qo‘shimcha tovar |

Katalogli do‘konlarda bu segmentlarni Advantage+ katalog reklamasi avtomatik ishlatadi, lekin oddiy kampaniyada ham qo‘lda qurish mumkin.

## Saytda o‘tkazilgan vaqt bo‘yicha auditoriya qachon ishlaydi

«Eng faol 25% tashrifchilar» qoidasi foizda ishlaydi: Meta tashrifchilarni saytda o‘tkazgan vaqti bo‘yicha tartiblaydi va yuqori qismini oladi. Shuning uchun u faqat trafik yetarli bo‘lganda ma’noli. Oyiga 1 500 tashrif bo‘lsa, 30 kunlik eng faol 10% — atigi bir necha o‘nlab odam, ularga reklama deyarli chiqmaydi. Oyiga 20 000 va undan ko‘p tashrifda esa bu qoida blog yoki katalogni chuqur o‘rganganlarni ajratib beradi.

Yana bir nozik joy: ko‘p vaqt har doim qiziqish emas. Sahifa sekin yuklansa yoki narx topilmasa ham odam uzoq qoladi. Shuning uchun vaqt bo‘yicha auditoriyani sahifa yoki hodisa bilan birga ishlating: «xizmat sahifasini ochgan VA eng faol 25%».

## Segmentlarni kampaniyalarga qanday joylash

Har bir segment uchun alohida kampaniya ochish kichik byudjetda auditoriyalarni maydalab yuboradi va algoritm o‘qishga ulgurmaydi. Amaliy sxema:

- **Bitta retargeting kampaniyasi**, ichida 2–3 ta reklama to‘plami: «issiq» (narx, savatcha, 3–14 kun), «iliq» (xizmat yoki mahsulot sahifasi, 30 kun) va kerak bo‘lsa «sovuqroq» (blog, 60–90 kun).
- **To‘plamlar bir-birini istisno qiladi:** iliq to‘plamdan issiq segment chiqariladi, aks holda bitta odam ikki to‘plamda raqobatlashadi.
- **Har bir to‘plamda o‘z kreativi**, va reklamalar har 2–3 haftada yangilanadi, chunki kichik auditoriya bir xil reklamadan tez charchaydi.

Bunday tuzilma sovuq kampaniyadan alohida turadi va sovuq kampaniyada barcha sayt tashrifchilari va mijozlar istisno qilinadi.

## Shartli misol: byudjetni auditoriya hajmidan hisoblash

Ko‘p xato retargetingga «qancha qolgan bo‘lsa shuncha» byudjet berishdan kelib chiqadi. To‘g‘ri yo‘l — auditoriya hajmidan hisoblash:

**Kunlik byudjet = auditoriya hajmi × kuniga maqsadli ko‘rsatish soni × CPM / 1 000**

Shartli misol. Kiyim do‘konining «savatchaga qo‘shgan, 7 kun, xarid qilmagan» auditoriyasida 400 kishi bor. Bitta odamga kuniga 1,5 marta ko‘rsatishni maqsad qilamiz, 1 000 ta ko‘rsatish narxi (CPM) 20 000 so‘m.

- 400 × 1,5 = 600 ko‘rsatish kuniga
- 600 × 20 000 / 1 000 = 12 000 so‘m kuniga

Agar bu auditoriyaga kuniga 50 000 so‘m qo‘yilsa, 2 500 ko‘rsatish chiqadi — har bir odamga kuniga 6 dan ortiq. Bu reklamaning zerikarli bo‘lishiga va natija arzonlashmasdan narx oshishiga olib keladi. Haqiqatda Meta auditoriyaning hammasiga yetib bormaydi, shuning uchun hisobdan keyin hisobotdagi chastotani (Frequency) haftasiga bir tekshiring.

Xizmat uchun xuddi shu hisob. Klinika saytiga oyiga 6 000 kishi kiradi, narx sahifasini 14 kun ichida ko‘rganlar — taxminan 700 kishi (shartli). Kuniga 1 marta ko‘rsatish va 18 000 so‘m CPM bilan: 700 × 1 × 18 000 / 1 000 = 12 600 so‘m kuniga, oyiga ~380 000 so‘m. Bu sovuq kampaniyaga nisbatan kichik summa, lekin eng iliq odamlarni qamrab oladi.

## Ko‘p uchraydigan xatolar

- **URL qoidasi juda keng.** «price» so‘zi blog maqolasi manzilida ham uchrasa, blog o‘quvchilari ham «narx ko‘rganlar»ga tushadi. URL’larni oldindan ro‘yxatlab chiqing.
- **Forma popup’da, URL o‘zgarmaydi.** «Rahmat» sahifasi yo‘q bo‘lsa, ariza qoldirganlarni URL bo‘yicha ajrata olmaysiz — Lead hodisasini sozlang.
- **Istisno yo‘q.** Ariza qoldirgan yoki xarid qilgan odam yana bir hafta «ariza qoldiring» reklamasini ko‘radi.
- **Bitta reklama hamma segmentga.** Segment bo‘lish faqat har biriga alohida xabar bo‘lsa foyda beradi.
- **Natijani oxirgi bosishga qarab baholash.** Retargeting ko‘pincha xaridni «yakunlaydi» va hisobotda o‘zidan ko‘ra yaxshiroq ko‘rinadi. Qanday o‘qish haqida: [Atributsiya oynasi Meta’da: hisobotdagi natijani qanday o‘qish](/blog/meta-atributsiya-oynasi/).

Instagram’dagi iliq odamlar ham shu retargetingga qo‘shilishi mumkin: [Faollik auditoriyasi](/blog/faollik-auditoriyasi/).

## Savol-javob

### Saytim kichik, oyiga 1 000 tashrif. Sayt auditoriyasi kerakmi?

Ha, lekin segmentlarni ko‘paytirmang. 30–60 kunlik «barcha tashrifchilar» auditoriyasidan ariza qoldirganlarni chiqarib tashlash va Instagram faollik auditoriyasi bilan birlashtirish yetarli.

### 180 kundan uzoq odamlarni qanday saqlash mumkin?

Sayt auditoriyasi bunga imkon bermaydi. Ariza qoldirgan yoki xarid qilganlarni CRM’dan mijozlar ro‘yxati sifatida yuklang — ularda muddat yo‘q.

### Auditoriya hajmi nima uchun sayt statistikasidan kichik?

Meta faqat o‘z foydalanuvchilari bilan solishtira olgan tashrifchilarni hisoblaydi, brauzer cheklovlari va cookie’dan bosh tortish ham ta’sir qiladi. Conversions API ulash farqni kamaytiradi.

### Yangi auditoriya qachon to‘ladi?

Auditoriya yaratilgan paytdan boshlab emas, Pixel o‘rnatilgandan beri yig‘ilgan ma’lumotdan quriladi. Pixel yangi bo‘lsa, ro‘yxat sekin-asta to‘ladi.

## Xulosa

Sayt tashrifchilari auditoriyasi kuchli bo‘lishi uchun uchta narsa kerak: barcha sahifalarda Pixel va asosiy hodisalar, xarid sikliga mos bir nechta oyna, va har bir segmentga alohida xabar hamda istisno. Byudjetni auditoriya hajmidan hisoblang va chastotani kuzating. Saytingiz trafigidan qanday segmentlar chiqishini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga ariza qoldiring.

## Shu mavzuda yana

- [Meta custom auditoriyalar: 5 turi, hajmi va qayerda ishlatish](/blog/meta-custom-auditoriyalar/)
- [Retargeting: sotib olmaganlarni qanday qaytarish mumkin](/blog/retargeting-qanday-ishlaydi/)
- [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/)
