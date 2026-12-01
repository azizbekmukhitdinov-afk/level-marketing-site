---
title: AI bilan reklama hisoboti tahlili: anomaliyalar, CPL va qarorlar
description: Ads Manager hisobotini yuklab olish, AI’dan anomaliyalarni topish va CPL o‘sishini tushuntirishni so‘rash, hisobini tekshirish va xulosani qarorlarga aylantirish.
date: 2026-12-01
slug: ai-bilan-reklama-hisoboti-tahlili
type: article
tags: AI, reklama hisoboti, CPL, Meta Ads, analitika
key: ai-bilan-reklama-hisoboti-tahlili
rubric: target
---

O‘nta kampaniya va qirqta e’loni bor reklama kabineti tadbirkor dushanba ertalab o‘qib ulgurganidan ko‘proq raqam beradi. AI butun jadvalni soniyalarda o‘qib, qayerda nimadir o‘zgarganini aytadi. Shu bilan birga u o‘zgarishni noto‘g‘ri hisob bilan ishonch bilan tushuntirishi ham mumkin. Bu maqolada hisobotni qanday yuklab olish, qaysi promptlardan foydalanish, javobni qanday tekshirish va uni qarorlarga qanday aylantirishni ko‘rib chiqamiz.

## AI nima beradi va qayerda xato qiladi

Reklama hisobotida AI uchta ishda kuchli: o‘nlab qatorlar orasidan chetga chiqqanlarni topadi, ikki davrni solishtiradi va o‘zgarishni oddiy tilda tushuntiradi. Zaif tomonlari: katta jadvallarda arifmetika (noto‘g‘ri qo‘shishi mumkin), jadvaldan tashqarida nima bo‘lganini bilmaslik (narx o‘zgargan, menejer ta’tilda, sayt ishlamagan) va biznesingizning haqiqiy maqsadini bilmaslik. Shuning uchun AI gipotezalar beradi, qarorni esa kontekstni biladigan odam qabul qiladi.

AI’ni ishga solishdan oldin hisobotning o‘zida kerakli raqamlar borligiga ishonch hosil qiling: [reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/).

## 1-qadam. To‘g‘ri ma’lumotni yuklab oling

Ads Manager’da ko‘rinib turgan jadvalni faylga eksport qilish mumkin (CSV yoki Excel; eksport menyusi jadval ustida joylashgan). Ekranda nima bo‘lsa, o‘sha yuklanadi, shuning uchun avval ko‘rinishni tayyorlang.

- **Daraja:** kampaniyalar emas, e’lonlar. Muammo odatda bitta kreativ yoki bitta guruhda bo‘ladi.
- **Davr:** ikki teng davr, masalan oxirgi 7 kun va undan oldingi 7 kun. Yoki kunlar bo‘yicha bo‘lingan bir oy.
- **Ustunlar:** sarf, ko‘rsatishlar, qamrov, chastota, CPM, havola bosishlari, CTR (havola), natijalar, natija narxi. Lid-forma uchun lidlar, xabarlar uchun boshlangan suhbatlar. Ustun to‘plamlari haqida — [Meta hisobot ustunlari](/blog/meta-hisobot-ustunlari/).
- **Bo‘linish:** dinamikani tahlil qilish uchun kunlar bo‘yicha; joylashuv, yosh yoki hudud bo‘yicha faqat kerak bo‘lganda ([Meta hisobotida breakdown](/blog/meta-breakdown-hisobot/)).

Reklama hisobotida odatda mijozlarning shaxsiy ma’lumotlari bo‘lmaydi, lid fayllarida esa bor. Ism va telefon raqamlari bor lid fayllarini AI xizmatiga yuklamang — umumlashtirilgan statistika bilan ishlang.

## 2-qadam. AI’dan so‘rashdan oldin CPL formulasini tushuning

Lid narxi bitta raqam emas, zanjir:

| Bo‘g‘in | Formula | Unga nima ta’sir qiladi |
|---|---|---|
| CPM | Sarf ÷ ko‘rsatishlar × 1 000 | Auksion, auditoriya hajmi, mavsum, raqobat |
| CTR | Bosishlar ÷ ko‘rsatishlar | Kreativ, taklif, chastota, kreativ charchashi |
| Lidga konversiya | Lidlar ÷ bosishlar | Forma yoki landing, taklif, yuklanish tezligi |
| CPL | CPM ÷ (1 000 × CTR × konversiya) | Uchalasi birga |

CPL oshgan bo‘lsa, uchta bo‘g‘indan biri yomonlashgan. AI’ning vazifasi — qaysi biri ekanini ko‘rsatish. Lid narxi asoslari — [lid narxi (CPL) nima](/blog/lid-narxi-cpl-qanday-kamaytirish/) maqolasida.

## 3-qadam. Ishlaydigan promptlar

AI’ga kontekst, ma’lumot va qat’iy format bering. Uchta prompt haftalik tahlilning katta qismini qoplaydi.

**Anomaliyalar.**

> Quyida Meta Ads eksporti, e’lonlar darajasi, ikki davr. Maqsadimiz: lid-forma orqali lidlar, maqsadli CPL 30 000 so‘m. Top: 1) CPL kabinet o‘rtachasidan 50% dan ko‘proq yuqori bo‘lgan e’lonlar; 2) chastotasi 3 dan yuqori va CTR’i tushayotgan e’lonlar; 3) byudjetning 10% idan ko‘pini sarflab, lid bermagan e’lonlar. Har biri uchun nomi, raqamlari va bitta gipoteza ber. Hisob-kitobni ko‘rsat. Faylda yo‘q ma’lumotni to‘qima.

**CPL o‘zgarishi.**

> 1-davr va 2-davrni butun kabinet va har bir kampaniya bo‘yicha solishtir. CPL o‘zgarishini CPM, CTR va bosishdan lidga konversiya o‘zgarishlariga ajrat. Jadval ber: metrika, 1-davr, 2-davr, o‘zgarish %. Keyin o‘zgarishning katta qismini qaysi bo‘g‘in tushuntirishini ayt.

**Qarorlar qoralamasi.**

> Tahlil asosida har bir e’lon uchun harakat taklif qil: qoldirish, kreativni almashtirish, byudjetni kamaytirish, o‘chirish, test qilish. Qoidalar: 1 000 dan kam ko‘rsatishli e’lonni o‘chirma; o‘rganish bosqichidagi guruhni baholama; byudjetni bir martada 20% dan ko‘p o‘zgartirma. Har bir taklifni «aniq» yoki «tekshirish kerak» deb belgila.

Oxirgi promptdagi qoidalar — sizning qoidalaringiz, chegaralarni kabinetingizga moslang. AI aniq qoidalarga o‘zi qoida o‘ylab topishidan ko‘ra ancha yaxshi amal qiladi.

## 4-qadam. Sog‘lom fikr tekshiruvi: byudjetni saqlaydigan 10 daqiqa

AI tahlili asosida bu tekshiruvlarsiz hech qachon harakat qilmang.

- **Jami.** AI javobidagi umumiy sarf va lidlar soni Ads Manager bilan mos kelishi kerak. Mos kelmasa, AI faylni noto‘g‘ri o‘qigan.
- **Tanlab qayta hisoblash.** Ikki-uchta e’lonning CPL’ini jadvalda o‘zingiz qayta hisoblang.
- **Kichik sonlar.** 2 ta lid va 90 000 so‘mlik CPL’li e’lon anomaliya emas, shovqin. AI’dan chegaradan past qatorlarni e’tiborsiz qoldirishni so‘rang.
- **Atributsiya.** Ikkala davrda atributsiya sozlamasi bir xil ekaniga ishonch hosil qiling, aks holda solishtirish ma’nosiz.
- **CRM.** Kabinet va CRM’dagi lidlar ko‘pincha farq qiladi. Kabinetda 120, CRM’da 90 bo‘lsa, 90 ni tahlil qiling; qarang: [kabinetdagi lidlar va CRM mos kelmasa](/blog/kabinet-va-crm-lidlar/).
- **Tashqi voqealar.** Sotuv bo‘limidan so‘rang: narx o‘zgardimi, telefon ishladimi, bayram bo‘ldimi?

## Raqamli misol

Shartli misol. Bitta kampaniya, ikki hafta ketma-ket bir xil byudjet: har haftaga 3 000 000 so‘m.

| Metrika | 1-hafta | 2-hafta | O‘zgarish |
|---|---|---|---|
| CPM | 30 000 so‘m | 36 000 so‘m | +20% |
| Ko‘rsatishlar | 100 000 | 83 333 | −17% |
| CTR | 1,2% | 0,9% | −25% |
| Bosishlar | 1 200 | 750 | −38% |
| Bosishdan lidga konversiya | 10% | 10% | 0% |
| Lidlar | 120 | 75 | −38% |
| CPL | 25 000 so‘m | 40 000 so‘m | +60% |

Ajratish: CPL — bu CPM’ni CTR va konversiyaga bo‘lish. CPM 1,2 baravar oshdi, CTR oldingi darajasining 0,75 qismiga tushdi, demak CPL 1,2 ÷ 0,75 = 1,6 baravar, ya’ni 60% ga oshdi. Konversiya o‘zgarmadi — forma aybdor emas. O‘sishning asosiy qismi CTR’dan, chastota ustuni esa 2-haftada 3,4 ni ko‘rsatdi, 1-haftada 1,9 edi. Ehtimoliy sabab — [kreativ charchashi](/blog/kreativ-charchashi/); qaror — ikkita yangi kreativ qo‘shish va 5–7 kundan keyin qayta tekshirish. CPM o‘sishi qisman mavsum, qisman auksion «jazolaydigan» CTR pasayishi.

AI vositasi aynan shu xulosani berishi mumkin. Sizning vazifangiz — arifmetikani tekshirish (jadvalda ikki daqiqa) va sotuv bo‘limidan boshqa hech narsa o‘zgarmaganini aniqlash.

## 5-qadam. Qarorlar jadvali

Tahlilni aniq signallar bilan harakatlarga aylantiring.

| Signal | Ehtimoliy sabab | Harakat |
|---|---|---|
| CTR tushyapti, chastota 3 dan yuqori | Kreativ charchashi | Yangi kreativlar, taklifni qoldirish |
| CPM oshyapti, CTR barqaror | Auksion, mavsum, tor auditoriya | Auditoriyani kengaytirish, mavsumni hisobga olish, bir hafta vahima qilmaslik |
| CTR barqaror, konversiya tushyapti | Forma, landing, taklif | Forma, sahifa tezligi, taklifni tekshirish |
| CPL me’yorda, CRM lidlar yomon deydi | Noto‘g‘ri auditoriya yoki juda oson forma | Saralovchi savol qo‘shish, targetingni tekshirish |
| Bitta e’lon byudjetni lidsiz olyapti | Algoritm tanlovi ishlamadi | O‘chirish, yangi variantlarni test qilish |
| Hammasi barqaror | — | Tegmaslik; bosqichma-bosqich kengaytirish |

Oxirgi qator muhim: AI o‘zgarish kerak bo‘lmaganda ham o‘zgarish taklif qilishga moyil. Barqaror kampaniya — bu natija.

## Biz hisobotlar bilan qanday ishlaymiz

Level Marketing’da har oy mijoz ofisida taqdim etiladigan hisobot bilan yakunlanadi: reja va fakt, A nuqtadan B nuqtagacha. AI tayyorgarlikni tezlashtiradi, lekin xulosalarni kabinet, mijoz va sotuv bo‘limini biladigan mutaxassis chiqaradi.

## Savol-javob

### Reklama hisobotini tahlil qilish uchun qaysi AI yaxshi?

Jadval fayllarini qabul qiladigan va hisoblay oladigan har qanday yordamchi. Vosita prompt va tekshiruvlardan kamroq ahamiyatga ega. Agar xizmat fayl ustida kod bajara olsa, uning arifmetikasi odatda «xayolan» hisoblashdan ishonchliroq.

### Hisobotni AI bilan qanchalik tez-tez tahlil qilish kerak?

Haftada bir marta — anomaliyalarni tez tekshirish, oyda bir marta — reja va fakt bo‘yicha to‘liq tahlil. Har kunlik tahlil odatda juda ko‘p o‘zgarishlarga va o‘rganishning qayta boshlanishiga olib keladi.

### AI byudjetni avtomatik boshqara oladimi?

Reklama platformalarida allaqachon o‘z avtomatik optimizatsiyasi bor. Alohida AI’ga inson tasdig‘isiz byudjetlarga to‘g‘ridan-to‘g‘ri kirish berish xavfli: ma’lumotni bir marta noto‘g‘ri o‘qish oylik byudjetni sarflab yuborishi mumkin. AI’ni tahlil va takliflar uchun ishlating, tasdiqni insonga qoldiring.

### AI raqamlari Ads Manager bilan mos kelmasa-chi?

Tahlilni tashlang va sababini toping: noto‘g‘ri fayl, aralashgan davrlar, birlashgan ustunlar, o‘nlik vergullar. Keyin AI’dan ishlatgan formulalarini ko‘rsatishni so‘rang va qayta tekshiring.

## Xulosa

AI katta reklama jadvalini daqiqalarda anomaliya va gipotezalarning qisqa ro‘yxatiga aylantiradi. Bu faqat yaxshi ma’lumot, tushunarli CPL formulasi, qat’iy promptlar va arifmetikani 10 daqiqalik tekshirish bilan foydali. Qaror jadvaldan tashqarida nima bo‘lganini biladigan odamda qoladi. Reklama kabinetingizga ikkinchi nigoh kerak bo‘lsa, Level Marketing bepul audit o‘tkazadi — byudjet qayerda yo‘qolayotganini va birinchi navbatda nimani o‘zgartirish kerakligini ko‘rsatamiz.

## Shu mavzuda yana

- [Reklama chastotasi: bir odamga necha marta ko‘rsatish kerak](/blog/reklama-chastotasi/)
- [Atributsiya oynasi Meta’da: hisobotdagi natijani qanday o‘qish](/blog/meta-atributsiya-oynasi/)
- [CTR nima: reklama bosilish darajasini hisoblash va oshirish](/blog/ctr-nima/)
