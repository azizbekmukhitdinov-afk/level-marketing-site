---
title: Logistikada sun’iy intellekt: 6 vazifa va tayyor promptlar
description: Logistika kompaniyasida AI nima qila oladi: so‘rovga javob, tarif matni, hujjat tekshiruvi, marshrut jadvali. Promptlar, hisob-kitob va 2 haftalik reja.
date: 2026-12-10
slug: logistikada-suniy-intellekt
type: article
tags: logistika, sun’iy intellekt, yuk tashish, prompt, avtomatlashtirish
key: logistikada-suniy-intellekt
rubric: biznes
---

Logistikada sun’iy intellekt — bu yuk tashish kompaniyasining yozishmalar, narx takliflari, hujjat tekshiruvi va jadvallar bilan bog‘liq qo‘l mehnatini kamaytiradigan yordamchi. U mashinani haydamaydi va tarifni o‘zi belgilamaydi: matn tayyorlaydi, jadvalni tahlil qiladi, odam esa raqam va hujjatni yakuniy tekshiradi.

## Logistikada AI qo‘llanilishi: nimada foyda, nimada shov-shuv

Katta kompaniyalar sun’iy intellektni yo‘l prognozi, omborxona robotlari va yuk bilan ishlash tizimlarida ishlatadi. Bu bizning o‘lchamimizga mos emas: u uchun alohida dastur, katta ma’lumotlar bazasi va dasturchilar kerak.

O‘rta va kichik ekspeditor yoki yuk tashish kompaniyasida foyda boshqa joyda — kunlik takrorlanadigan ishda. Dispetcher kuniga o‘nlab bir xil savolga javob yozadi: «Toshkentdan Samarqandga 20 tonna qancha turadi?», «Yuk qayerda?», «Qaysi hujjat kerak?». Aynan shu qismni AI tezlashtiradi.

Quyidagi jadval vazifa, vosita turi va odam nimani tekshirishini ko‘rsatadi.

| Vazifa | Vosita turi | Odam nimani tekshiradi |
|---|---|---|
| So‘rovga javob va taklif matni | Chat-yordamchi | Narx, muddat, yuk turi |
| Mijozga yuk holati haqida xabar | Chat-yordamchi + shablon | Haqiqiy holat va vaqt |
| Hujjatdagi nomuvofiqlikni topish | Chat-yordamchi (fayl yuklash) | Asl hujjat, imzo, bojxona kodi |
| Yo‘nalish va yuklash jadvali | Jadval + AI | Mashina sig‘imi, haydovchi dam olishi |
| Qo‘ng‘iroq va ovozli xabar konspekti | Transkripsiya | Raqamlar va kelishuv |
| Ko‘p tilli javob (uz, ru, en) | Tarjima/chat | Atamalar, Incoterms |

## 1-vazifa: so‘rovga javob va narx taklifi

Mijoz yozadi: «Andijondan Toshkentga 3 tonna mebel». Dispetcher narx, muddat va shartlarni yozishi kerak. AI ularni tayyor shablonga soladi, siz esa raqamni o‘zingiz qo‘yasiz.

Prompt namunasi: «Sen logistika kompaniyasining dispetcherisan. Mijoz so‘rovi: [matn]. Quyidagi ma’lumot bo‘yicha qisqa taklif yoz: yo‘nalish [..], yuk [..], narx [..] so‘m, yuklash muddati [..]. Narxni o‘zing o‘ylab topma, bo‘sh joyga [narx] deb yoz. Ohang: rasmiy, 5 gapdan oshmasin.»

Muhim qoida: narxni AI’ga hech qachon hisoblatmang. Narxni siz tarif jadvalingiz bo‘yicha qo‘yasiz, AI esa faqat matnni chiroyli yig‘adi. Taklif tuzishning umumiy usullari uchun [AI bilan tijorat taklifi va follow-up xatlar](/blog/ai-bilan-tijorat-taklifi/) maqolasini ko‘ring.

## 2-vazifa: yuk holati haqida mijozga xabar

Mijozlarning eng ko‘p savoli — «yuk qayerda?». Haydovchi yo‘ldan ovozli xabar yuborsa, dispetcher uni mijozga mos yozuvga aylantiradi.

Prompt: «Quyidagi haydovchi xabarini mijozga tushunarli, 2 gapli xabarga aylantir. Faqat xabardagi faktlarni ishlat: [matn]. Taxminiy kelish vaqtini o‘zing qo‘shma.» Ovozni matnga aylantirish uchun transkripsiya vositasi ishlatiladi; o‘zbek tilidagi sifatni oldin 10 ta xabarda sinab ko‘ring.

## 3-vazifa: hujjatlarni tekshirish (ayniqsa chet el yuklari)

Invoys, yuk xati (CMR), packing list: bir xil ma’lumot uchta hujjatda mos kelmasa, chegarada kechikish bo‘ladi. AI uchta hujjat matnini solishtirib, farqlarni sanab beradi: vazn, qadoqlar soni, yuboruvchi nomi.

Prompt: «Quyida uchta hujjat matni. Yuboruvchi, oluvchi, yuk nomi, brutto va netto vazn, joylar soni bo‘yicha farqlarni jadvalda ko‘rsat. Farq yo‘q bo‘lsa, ‘farq yo‘q’ deb yoz. Taxmin qilma.»

Bu yerda AI faqat «ikkinchi juft ko‘z». Bojxona qoidalari, kodlar va to‘lovlar bo‘yicha rasmiy manbaga qarang, masalan [customs.uz](https://customs.uz). AI’ning bojxona kodi yoki stavka haqidagi javobini o‘zingiz tekshirmay ishlatmang; bunday xatolar haqida [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/) maqolasida yozilgan. Maxfiy hujjatlarni kiritishdan oldin [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) qoidalarini o‘qing.

## 4-vazifa: yo‘nalish va yuklash jadvali

Ertangi reys uchun 14 ta buyurtma va 6 ta mashina bor. Jadvalni Excel yoki Google Sheets’ga solib, AI’dan guruhlashni so‘rash mumkin: bir tomonga ketayotgan yuklarni birlashtirish, mashina sig‘imidan oshmasligini ko‘rsatish.

Prompt: «Jadvalda buyurtmalar: manzil, vazn, hajm, muddat. Mashinalar: sig‘im 20 t va 82 m³. Buyurtmalarni mashinalarga taqsimla, har mashina uchun jami vazn va hajmni ko‘rsat, sig‘imdan oshganini belgila. Haydovchining ish va dam vaqtini hisobga olma, buni men tekshiraman.» Formulalar bilan ishlash haqida — [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/).

Real marshrut optimallashtirish kerak bo‘lsa, tayyor xizmat bor: masalan, Google Maps Platform’ning Route Optimization API xizmati bir necha mashina va to‘xtash joylari uchun yo‘l rejasini vaqt oynalari va sig‘im cheklovlari bilan tuzadi ([rasmiy tavsif](https://developers.google.com/maps/documentation/route-optimization/overview)). Uni ulash dasturchi ishi, shuning uchun avval jadval usulida boshlang.

## 5-vazifa: qo‘ng‘iroq va uchrashuv konspekti

Dispetcher telefonda narx va muddat kelishadi, keyin esa «men shunday demagan edim» tortishuvi boshlanadi. Qo‘ng‘iroqni yozib olish (mijozga xabar berib) va qisqa konspektga aylantirish bahsni kamaytiradi. Bunga [AI bilan qo‘ng‘iroq tahlili](/blog/ai-qongiroq-tahlili/) maqolasi yaqin.

## 6-vazifa: uch tilda javob

Hamkorlar uz, ru va en tilida yozadi. AI javobni tilga o‘giradi, lekin Incoterms (FCA, DAP kabi) va yuk atamalarini siz belgilagan lug‘at bo‘yicha qoldirishi kerak. Promptga lug‘atni qo‘shing: «Quyidagi atamalarni o‘zgartirma: ...». Batafsil: [AI bilan tarjima](/blog/ai-bilan-tarjima/).

## Level Marketing tajribasi: logistika va B2B mijozlarni topish

Biz Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz: 50 dan ortiq loyiha va Meta reklama kabinetlarida boshqargan $600 000 dan ortiq byudjet. Logistika alohida soha sifatida portfelimizda yo‘q, lekin B2B va ishlab chiqarish bo‘yicha 10+ loyiha bilan ishlaganmiz, shu tajriba mos tushadi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha ko‘rsatkichlar (lid-forma reklamasi, 2026-yil noyabrgacha; bu reklama raqamlari, sotuv emas):

| Yo‘nalish | Reklama xarajati | Lidlar | O‘rtacha lid narxi |
|---|---|---|---|
| B2B va ishlab chiqarish | ≈ $37 000 | ≈ 20 000 | $1,89 |
| Shundan Toshkent | — | — | $2,18 |
| Shundan viloyatlar | — | — | $1,33 |

Bundan amaliy xulosa: B2B mijozga forma emas, ko‘pincha «qo‘ng‘iroq qilish» tugmasi yaxshi ishlaydi. Logistikada ham shunday: yukni tashlamoqchi bo‘lgan kishi tez narx so‘raydi. Shuning uchun lid kelgach, 30 daqiqa ichida javob berish qoidasini AI shablonlari bilan ushlab turish ayniqsa foydali. Biz o‘zimiz ham shu qoida bilan ishlaymiz.

Yana ikki fakt. Birinchisi: biz o‘zimizning taxminan 3 000 ta reklama videomizni transkripsiya qilib, hook va ushlab turish ko‘rsatkichlarini lid narxi bilan solishtirdik. Xulosa: AI faqat tahlilni tezlashtiradi, ammo qaysi gap ishlayotganini mijoz javobi ko‘rsatadi. Ikkinchisi: CRM’imizdagi AI-yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi. Logistikada ham xuddi shu: eng qimmat yo‘qotish — javobsiz qolgan so‘rov.

Ulgurji B2B savdoning ochiq keysi: [TEH keysi](/blog/keys-teh-elektr-asboblar/). Sizning kompaniya uchun mijoz oqimini qanday qurishni [bepul audit](/ariza/) doirasida ko‘rib chiqamiz.

## Misol: 40 ta so‘rov, dispetcher vaqti (shartli misol)

Kompaniyada kuniga 40 ta so‘rov keladi. Hozir har biriga javob tayyorlash 12 daqiqa oladi: so‘rovni o‘qish, narx qo‘yish, matn yozish, tarjima. AI bilan matn va tarjima tayyor bo‘lgach, dispetcher faqat raqamni qo‘yadi va o‘qib chiqadi: taxminan 5 daqiqa.

- Tejalgan vaqt: 40 × 7 daqiqa = 280 daqiqa ≈ 4,7 soat kuniga.
- Dispetcher soati shartli 25 000 so‘m deb olinsa: 4,7 × 25 000 ≈ 117 000 so‘m kuniga.
- Ish kuni 22 kun bo‘lsa, oyiga ≈ 2,6 mln so‘m yoki ≈ 100 soat.

Bu shartli misol: sizning sonlaringiz boshqa bo‘ladi. Lekin asosiy foyda soatda emas, tezlikda: mijoz bir necha kompaniyadan narx so‘raydi va birinchi javob bergan ko‘pincha gaplashishga tushadi.

## AI’ga nima topshirmaslik kerak

- **Yakuniy narx va tarif.** AI yo‘l, yoqilg‘i va to‘lov omillarini bilmaydi. Narxni faqat jadvaldan oling.
- **Bojxona kodi, stavka, rasmiy qoida.** Faqat rasmiy saytdan tekshiring.
- **Xavfli yuk va sertifikat masalalari.** Mutaxassis qaror qiladi.
- **Mijoz va haydovchi shaxsiy ma’lumoti.** Pasport, telefon, mashina raqamini ommaviy AI xizmatiga bermang; kerak bo‘lsa, ismni «Mijoz A» bilan almashtiring.
- **Yuk holati haqida taxmin.** «Taxminan ertaga yetadi» deb yozish orqali va’da bermang; faqat tasdiqlangan ma’lumotni yuboring.

Umumiy ro‘yxat: [AI’ga nima topshirilmaydi](/blog/ai-ga-topshirmaslik-kerak/). Jamoa uchun qoidalarni [kompaniyada AI siyosati](/blog/kompaniya-ai-siyosati/) shabloni bilan yozib qo‘ying.

## AI agentlar logistikada: tayyormisiz?

«AI-agent» deganda mijozga o‘zi javob beradigan va tizimga yozadigan dastur tushuniladi. Logistikada bu istiqbolli, lekin xavfi ham katta: noto‘g‘ri narx yoki va’da kompaniyaga qimmat tushadi. Avval odam tasdiqlaydigan «qoralama» rejimida boshlang. Agentlar haqida: [AI-agent nima](/blog/ai-agent-nima/). Arizalarni Telegram orqali yig‘ish uchun: [Telegram bot orqali arizalar](/blog/telegram-bot-orqali-arizalar/).

## 2 haftalik boshlash rejasi

| Kun | Ish |
|---|---|
| 1–2 | Eng ko‘p takrorlanadigan 10 ta savolni yozib chiqing |
| 3–4 | Taklif va holat xabari shablonlarini AI bilan tayyorlang |
| 5–7 | 1 dispetcher sinab ko‘radi, vaqtni o‘lchaydi |
| 8–9 | Hujjat solishtirish promptini 10 ta eski hujjatda sinang |
| 10–11 | Jadval bo‘yicha yuklash qoralamasini sinang |
| 12–14 | Natijani hisoblang, qoidalar varag‘ini yozing, jamoaga o‘rgating |

Promptlarni yaxshilash uchun [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/) va [ChatGPT’dan foydalanish](/blog/chatgpt-dan-foydalanish/) qo‘llanmalari yetadi.

## Savol-javob

### Logistikada AI qo‘llanilishi qaysi vazifadan boshlanadi?

Eng arzon boshlanish — so‘rovlarga javob shablonlari va yuk holati xabarlari. Ular xavfsiz, natijasi birinchi haftadayoq ko‘rinadi.

### AI marshrutni o‘zi tuzib bera oladimi?

Kichik jadvalda taqsimlash qoralamasini beradi, lekin haydovchi dam olishi, yo‘l holati va mashina cheklovlarini odam tekshiradi. Katta hajm uchun maxsus marshrut xizmati kerak.

### AI dispetcherni almashtiradimi?

Yo‘q. U matn va jadval ishini kamaytiradi, lekin mijoz bilan kelishuv, favqulodda holat va mas’uliyat dispetcherda qoladi.

### Mijoz hujjatlarini AI’ga yuklash xavfsizmi?

Faqat shaxsiy ma’lumotsiz va kompaniya qoidasi ruxsat bergan xizmatda. Pasport, narx shartnomasi va bank rekvizitlarini ommaviy xizmatga bermang.

## Xulosa

Logistikada AI katta robotlar haqida emas, javobni tezlashtirish va hujjatdagi xatoni ushlash haqida. Bitta vazifadan boshlang, vaqtni o‘lchang, narxni esa har doim o‘zingiz qo‘ying. Mijoz oqimini AI bilan ham, reklama bilan ham oshirish bo‘yicha Level Marketing’ning bepul auditidan foydalanishingiz mumkin.

## Shu mavzuda yana

- [AI bilan tijorat taklifi va follow-up xatlar: shablon, tekshiruv](/blog/ai-bilan-tijorat-taklifi/)
- [B2B mijoz qidirish: kompaniyalarni topishning 9 kanali](/blog/b2b-mijoz-qidirish/)
- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
