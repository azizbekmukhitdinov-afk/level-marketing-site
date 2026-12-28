---
title: Smeta uchun neyroset: 8 ta prompt va narxni tekshirish
description: Smeta uchun neyroset nima qiladi va nima qila olmaydi: ish ro‘yxati, miqdor formulalari, 8 ta prompt va ta’mirlash brigadasi uchun so‘mdagi hisob-kitob namunasi.
date: 2026-12-12
slug: smeta-uchun-neyroset
type: article
tags: smeta, neyroset, ta’mirlash, qurilish, prompt
key: smeta-uchun-neyroset
rubric: biznes
---

Smeta uchun neyroset — bu ish ro‘yxatini va miqdorlarni tez qoralab beradigan chat-yordamchi, lekin narx belgilovchi emas. Xonaning o‘lchamlarini bering, u ish turlarini sanab, formulalarni jadvalga soladi. Narxni esa faqat o‘zingizning prays-listingizdan oling: neyroset narxni to‘qiydi. Yakuniy smetani usta yoki smetachi tekshiradi.

## Smeta tuzish uchun neyroset: qaysi vosita turi kerak

Smeta bir necha qadamdan iborat, va har qadamga o‘z vosita turi mos keladi. “Hammasini bitta tugma bilan qiladigan” dastur haqida va’dalarga ishonmang: smeta — hisob, hisobni esa jadval bajaradi.

| Qadam | Vosita turi | Inson nimani tekshiradi |
|---|---|---|
| Xona tavsifidan ish ro‘yxati | chat-yordamchi | demontaj, tayyorlov, chiqindi chiqarish unutilmaganmi |
| Miqdor hisobi (m², m, dona) | chat-yordamchi + elektron jadval | o‘lchamlar va formulalar, eshik-derazalar ayirilganmi |
| Narx qo‘yish | o‘zingizning prays-listingiz (jadval) | neyroset narx yozmagani, faqat sizning narxlaringiz |
| Materiallar va zaxira | jadval + usta bilan kelishuv | qadoqdagi sarf me’yori, chiqit foizi |
| Mijozga taklif matni | chat-yordamchi | ohang, va’dalar, muddat va to‘lov shartlari |
| Chizma yoki reja asosida o‘lchash | rasm tahlil qiluvchi model yoki inson | masshtab: model o‘lchamlarni ko‘pincha noto‘g‘ri o‘qiydi |

Jadval bilan ishlash qoidalarini [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) maqolasida yozganmiz. Ta’mirlash bo‘yicha umumiy rasm esa [Ta’mirlash uchun sun’iy intellekt: reja, smeta va dizayn](/blog/tamirlash-uchun-suniy-intellekt/) maqolasida.

## Neyroset bilan remont smetasi: nima to‘g‘ri chiqadi, nima noto‘g‘ri

To‘g‘ri chiqadigan narsalar: ish turlarini sanash, ishlar tartibi (avval demontaj, keyin elektr, keyin tekislash), formulalarni yozib berish, “nima unutilgan” ro‘yxati.

Noto‘g‘ri chiqadigan narsalar quyidagilar:

- **Narx.** Model narxni “o‘rtacha bozor” deb o‘ylab topadi. U sizning shahringiz, ustangiz, material sifatingizni bilmaydi. Natijada smeta chiroyli ko‘rinadi, lekin raqamlari havodan olingan. Bu hodisa haqida [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/) maqolasida bor.
- **Arifmetika.** Uzun ro‘yxatda chat-yordamchi yig‘indini noto‘g‘ri chiqarishi mumkin. Shuning uchun yig‘indini har doim jadval formulasi (SUM) bajaradi, chat emas.
- **Teshiklar.** Devor yuzasidan eshik va derazani ayirishni “unutadi”, yoki ikki marta ayiradi.
- **Chiqit.** Laminat, plitka, oboy uchun zaxira foizini yozmaydi yoki o‘zi uydirma foiz aytadi.
- **Me’yorlar.** Qurilish me’yorlari va sarf normalari o‘zgaradi. Aniq me’yor kerak bo‘lsa, rasmiy hujjatning joriy tahririni oching yoki smetachidan so‘rang; neyrosetning “bu me’yor shunday” degan gapiga tayanmang.

Qoida bitta: **neyroset miqdor va tuzilmani beradi, narx va yig‘indi sizning jadvalingizdan keladi.**

## Smeta uchun neyroset: 8 ta tayyor prompt

Prompt yozishning umumiy qoidalari — [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/) maqolasida. Quyida smeta uchun nusxalash mumkin bo‘lgan sakkizta shablon. Kvadrat qavsdagi joylarni o‘zingiznikiga almashtiring.

1. **Ish ro‘yxati.** “Sen ta’mirlash smetachisisan. Xona: yotoqxona 4 × 3,5 m, shift balandligi 2,7 m, eski oboy, betonli pol. Mijoz xohlaydi: devorlarni bo‘yash, shiftni bo‘yash, laminat. Ishlarni tartib bilan jadval qilib yoz: ish nomi, o‘lchov birligi. Narx yozma.”
2. **Miqdor formulalari.** “Yuqoridagi ro‘yxat uchun har bir ish miqdorini hisoblash formulasini yoz. O‘lchamlar: eni 4, uzunligi 3,5, balandligi 2,7; eshik 0,9 × 2,1; deraza 1,4 × 1,5. Har qadamni ko‘rsat, natijani jadvalga qo‘y.”
3. **Narx faqat sizdan.** “Mana mening prays-listim (jadval). Smetaga faqat shu narxlarni qo‘y. Prays-listda yo‘q ish uchun narx o‘rniga ‘NARX YO‘Q’ deb yoz, o‘zing narx o‘ylab topma.”
4. **Nima unutilgan.** “Quyidagi smeta xonaning to‘liq ta’miri uchun. Unutilgan ishlarni ro‘yxatla: demontaj, tayyorlov, gruntovka, himoya, chiqindi chiqarish, tozalash, transport. Faqat ro‘yxat ber, narx yozma.”
5. **Materiallar.** “Ishlar ro‘yxati bo‘yicha materiallar jadvalini tuz: material, o‘lchov birligi, sarf me’yori [qadoqdagi ma’lumotdan o‘zim kiritaman], chiqit foizi uchun alohida ustun bo‘sh qolsin.”
6. **Ishlar ketma-ketligi.** “Ishlarni vaqt bo‘yicha joylashtir: qaysi ish qaysisidan keyin boshlanadi va nima uchun. Har bosqich uchun taxminiy kun sonini ustunda bo‘sh qoldir, men ustadan so‘rab to‘ldiraman.”
7. **Mijozga taklif.** “Quyidagi smetani mijoz uchun oddiy tilda qisqa taklifga aylantir: nima kiradi, nima kirmaydi, muddat, to‘lov bosqichlari. Narxlarni o‘zgartirma. Muddatga va’da berma, ‘[muddat]’ joyini bo‘sh qoldir.”
8. **Qo‘shimcha ishlar.** “Mijoz ish jarayonida yana [yangi ish] so‘radi. Qo‘shimcha ishlar uchun qisqa kelishuv xati yoz: nima qo‘shildi, qancha vaqt va pul qo‘shiladi (men beraman), mijoz tasdiqlaydi.”

Birinchi javob odatda qoralama bo‘ladi. Ikkinchi qadamda aniq tuzating: “Shiftni bo‘yash qatoriga gruntovkani alohida qator qil” yoki “Eshik oldi bo‘sag‘a hisobini qo‘sh”.

## Miqdor hisobi: formulalar jadvali

Miqdor — smetadagi eng arzon xato joyi: bir noto‘g‘ri m² butun ro‘yxatga ko‘chadi. Mana asosiy formulalar va yotoqxona misoli (4 × 3,5 m, balandlik 2,7 m, bitta eshik 0,9 × 2,1, bitta deraza 1,4 × 1,5):

| Kattalik | Formula | Misolda |
|---|---|---|
| Pol (va shift) yuzasi | eni × uzunligi | 4 × 3,5 = 14 m² |
| Devorlar perimetri | 2 × (eni + uzunligi) | 2 × 7,5 = 15 m |
| Devor yalpi yuzasi | perimetr × balandlik | 15 × 2,7 = 40,5 m² |
| Teshiklar yuzasi | eshik + deraza | 1,89 + 2,1 = 3,99 m² |
| Devor sof yuzasi | yalpi − teshiklar | 40,5 − 3,99 = 36,51 m² |
| Plintus uzunligi | perimetr − eshik eni | 15 − 0,9 = 14,1 m |

Eslatma: bo‘yash uchun ba’zi ustalar eshik-deraza qiyaliklarini alohida hisoblaydi — bu ustaning prays-listidagi qoidaga bog‘liq. Neyrosetdan shuni so‘rang: “Qaysi hollarda teshiklarni ayirmaslik kerak?” — lekin javobni o‘z ustangiz bilan solishtiring.

## Level Marketing tajribasi: ta’mirlash va qurilish lidlari narxi

Smeta mijoz so‘rovidan keyin boshlanadi, mijozni esa avval topish kerak. Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 200 dan ortiq loyiha va Meta reklama kabinetlarida $700 000 dan ortiq byudjet boshqarilgan. Ta’mirlash, qurilish va mebel egalari uchun eng foydali raqamlar shu sohalardan.

Reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma reklamalari, 2026-yil noyabrgacha):

| Soha | Loyihalar | O‘rtacha lid narxi |
|---|---|---|
| Ko‘chmas mulk va qurilish | 10 dan ortiq | $2,02 (butun mamlakat $1,29, viloyatlar $2,75) |
| Mebel va interyer | 20 dan ortiq | $4,39 |

Interyer dizayni bu ro‘yxatdagi eng qimmat lid beradi; tayyor mebel va matras $0,2–3, Direct’ga xabar esa taxminan $1,2 turadi. Bu reklama raqamlari, sotuv emas. Smeta tuzuvchi uchun undan chiqadigan qoidalar:

- **Lid narxini smeta marjasiga qo‘shing.** Shartli misol: interyer sohasida lid $4,39 bo‘lsa, 5 ta liddan 1 tasi smeta so‘raydi, 3 ta smetadan bittasi shartnomaga aylansa, bitta shartnomaga reklama xarajati 4,39 × 5 × 3 ≈ $66. Smeta qancha tez va aniq chiqsa, ikkinchi bosqich shunchalik yaxshi ishlaydi.
- **Tez javob smetadan oldin turadi.** Biz lidga 30 daqiqa ichida javob beramiz: mijoz bir necha brigadaga yozadi va birinchi javob bergan odam suhbatni boshqaradi. Neyroset smeta qoralamasini daqiqalarda chiqarsa, javob tezligi siz uchun raqobat ustunligiga aylanadi.
- **Viloyatda lid qimmatroq.** Ko‘chmas mulk va qurilishda viloyat narxi ($2,75) butun mamlakat bo‘yicha o‘rtachadan ($1,29) yuqori, shuning uchun u yerda har bir smeta so‘rovini yo‘qotmaslik muhimroq.

Ko‘chmas mulk sohasidagi ochiq ishimiz: [Global Avenue keysi: 6 oyda 100 ta kvartira sotuvi](/blog/keys-global-avenue/). Mebel yoki ta’mirlash biznesingizdagi so‘rovlar oqimini birga ko‘rib chiqish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Misol: yotoqxona ta’miri smetasi (shartli narxlar)

Quyidagi narxlar — **shartli misol**, o‘zingizning prays-listingiz bilan almashtiring. Miqdorlar yuqoridagi formulalardan olingan.

| Ish | Miqdor | Narx, so‘m | Jami, so‘m |
|---|---|---|---|
| Devor: tayyorlov va bo‘yash | 36,5 m² | 45 000 | 1 642 500 |
| Shiftni bo‘yash | 14 m² | 40 000 | 560 000 |
| Laminat yotqizish (ish) | 14 m² | 30 000 | 420 000 |
| Laminat (material, +10 % chiqit) | 15,4 m² | 150 000 | 2 310 000 |
| Plintus (material va o‘rnatish) | 15 m | 35 000 | 525 000 |
| **Oraliq jami** | | | **5 457 500** |
| Kutilmagan xarajat zaxirasi 10 % | | | 545 750 |
| **Umumiy** | | | **6 003 250** |

Vaqt (shartli): qo‘lda ish ro‘yxati, miqdor va jadval — taxminan 2 soat; neyroset bilan qoralama va jadval — 25–30 daqiqa, tekshiruv bilan birga. Tejalgan 1,5 soat bitta smetada kam ko‘rinadi, lekin haftasiga 10 ta so‘rov bo‘lsa, bu 15 soat. Narx qatori esa baribir sizning prays-listingizdan keladi.

## Smeta va tijorat taklifi: qanday bog‘lash

Smeta ichki hujjat: unda ishlar, miqdorlar va narxlar bor. Mijozga esa taklif ketadi: nima kiradi, nima kirmaydi, qancha, qachon, qanday to‘lanadi. Neyroset ikkinchisiga yordam beradi: 7-promptdagi kabi smetani taklif matniga aylantiring. Taklif tuzilishini [AI bilan tijorat taklifi va follow-up xatlar: shablon, tekshiruv](/blog/ai-bilan-tijorat-taklifi/) maqolasida batafsil yozganmiz. Qurilish firmalari uchun hisobotlar va nazorat haqida — [Qurilishda sun’iy intellekt: smeta, hisobot va taklif](/blog/qurilishda-suniy-intellekt/).

Mebel buyurtmasi ham xuddi shunday hisoblanadi: o‘lchamlar, material, furnitura, ish. Mebel firmasi egalari uchun [Mebel biznesida sun’iy intellekt: vizualizatsiya, narx, katalog](/blog/mebel-biznesida-suniy-intellekt/) maqolasida narx hisoblash g‘oyalari bor.

## Maxfiylik: mijoz ma’lumotini chatga qo‘ymang

Smeta uchun neyrosetga manzil, telefon, ismni yozish shart emas. Xona tavsifi va o‘lchamlar yetarli. Mijozning pasport nusxasi, shartnomasi, to‘liq manzili va chizmasidagi shaxsiy ma’lumotlarni yuklamang. Qaysi tarifda ma’lumot qanday saqlanishini [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/) maqolasida ko‘ring. Prays-listingiz — sizning tijorat sirringiz: umumiy chatga to‘liq yuklashdan oldin tarif qoidalarini tekshiring.

## Smetachi yoki mutaxassis qachon kerak

Neyroset qoralamasi quyidagi hollarda yetarli emas:

- tender yoki davlat buyurtmasi, rasmiy shakldagi smeta talab qilinsa;
- yuk ko‘taruvchi devorlarga tegiladigan qayta rejalashtirish, elektr, gaz, suv tizimi;
- katta ob’ekt (butun uy, tijorat binosi): bu yerda bir foiz xato ham katta pul;
- mijoz bilan nizoda hujjat sifatida smetaga tayanish kerak bo‘lganda.

Bunday hollarda neyroset yordamchi bo‘lib qoladi, hisobni va imzoni mutaxassis tasdiqlaydi.

## Savol-javob

### Neyroset smetani to‘liq o‘zi tuza oladimi?

Ish ro‘yxati va miqdor qoralamasini — ha. Narx va yakuniy yig‘indini — yo‘q. Narxlar sizning prays-listingizdan, yig‘indi jadval formulasidan, tekshiruv esa ustadan kelishi kerak.

### Smeta tuzish uchun qaysi neyroset yaxshi?

Bitta nom aytib bo‘lmaydi: vositalar tez-tez o‘zgaradi. Muhim — vosita turi: matn bilan ishlaydigan chat-yordamchi va elektron jadval. Tanlayotganda o‘zbekcha yoki ruscha tavsifni tushunishini 2–3 ta haqiqiy xonangiz bilan sinab ko‘ring.

### Neyroset chizma yoki xona rasmidan o‘lcham ola oladimi?

Ba’zi modellar rasmni “ko‘radi”, lekin masshtabni ko‘pincha xato baholaydi. O‘lchamlarni lazerli o‘lchagich bilan oling va matn ko‘rinishida kiriting.

### Smeta narxlarini neyroset bilan yangilash mumkinmi?

Faqat siz kiritgan yangi narxlar bo‘yicha. Prays-listni oyda bir marta yangilang, neyrosetga “faqat mana shu jadvaldan foydalan” deb ayting.

## Xulosa

Neyroset smeta tuzuvchining vaqtini oladigan qismini — ro‘yxat, formulalar, taklif matnini — tezlashtiradi. Narx va yig‘indi sizning qo‘lingizda qoladi. Ta’mirlash, qurilish yoki mebel biznesida so‘rovlar oqimi yetarli bo‘lmasa, Level Marketing bepul audit orqali sizning reklama va so‘rovlar tizimingizni ko‘rib chiqadi: [/ariza/](/ariza/).

## Shu mavzuda yana

- [Ta’mirlash uchun sun’iy intellekt: reja, smeta va dizayn](/blog/tamirlash-uchun-suniy-intellekt/)
- [Qurilishda sun’iy intellekt: smeta, hisobot va taklif](/blog/qurilishda-suniy-intellekt/)
- [AI bilan tijorat taklifi va follow-up xatlar: shablon, tekshiruv](/blog/ai-bilan-tijorat-taklifi/)
