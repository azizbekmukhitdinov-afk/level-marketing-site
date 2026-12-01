---
title: Uchdan-uchgacha analitika: reklamadan to‘lovgacha zanjir
description: Uchdan-uchgacha analitika: reklama, ariza, bitim va to‘lovni bitta zanjirga bog‘lash. Minimal to‘plam (UTM, forma, CRM, jadval), qurish tartibi va uzilishlar.
date: 2026-12-01
slug: uchdan-uchgacha-analitika
type: article
tags: uchdan-uchgacha analitika, UTM, CRM, ROMI, atributsiya
key: uchdan-uchgacha-analitika
rubric: target
---

Reklama kabineti «300 ta ariza» deydi, buxgalteriya «oy tushumi 106 mln so‘m» deydi, lekin qaysi kampaniya qaysi pulni olib kelganini hech kim ayta olmaydi. Uchdan-uchgacha analitika aynan shu bo‘shliqni yopadi: har bir to‘lovni uni keltirgan reklamagacha kuzatadi. Bu maqolada zanjir qanday bog‘lanishini, kichik biznesga qaysi minimal vositalar yetarliligini, qurish tartibini va zanjir odatda qayerda uzilishini ko‘rib chiqamiz.

## Zanjir nimadan iborat

Uchdan-uchgacha analitika — bu murakkab dastur emas, balki to‘rtta bo‘g‘inni bitta identifikator bilan bog‘lash qoidasi. Har bir bo‘g‘in keyingisiga «yorliq» uzatishi kerak.

| Bo‘g‘in | Qayerda yashaydi | Keyingisiga nima uzatadi |
|---|---|---|
| Reklama | Meta, Google Ads, Yandex, Telegram | Havoladagi UTM-belgilar va klik ID |
| Ariza | Sayt formasi, lid-forma, bot, qo‘ng‘iroq | Manba, kampaniya, e’lon maydonlari |
| Bitim | CRM | Ariza ID, manba, kampaniya, summa |
| To‘lov | Kassa, bank, buxgalteriya | Bitim ID yoki mijoz telefoni |

Zanjirning qaysidir joyida yorliq yo‘qolsa, keyingi barcha raqamlar «noma’lum» bo‘lib qoladi. Shuning uchun asosiy ish — vositalarni sotib olish emas, har bir uzatish nuqtasini tekshirish.

Masalan, Google Ads avtoteg yoqilganda havolaga gclid parametrini qo‘shadi; Google [yordam sahifasi](https://support.google.com/google-ads/answer/3095550) ogohlantiradiki, saytdagi redirektlar bu parametrni saqlab qolishi kerak. UTM-belgilar uchun ham xuddi shu qoida amal qiladi.

## Minimal to‘plam: to‘rtta vosita

Ko‘p tadbirkorlar uchdan-uchgacha analitikani faqat pullik servis bilan qilish mumkin deb o‘ylaydi. Aslida oyiga bir necha yuz arizagacha bo‘lgan biznesga quyidagi to‘plam yetadi.

| Vosita | Vazifasi | Narxi |
|---|---|---|
| UTM-belgilar | Har bir reklama havolasida manba, kanal, kampaniya | Bepul |
| Formadagi yashirin maydonlar | UTM qiymatlarini ariza bilan birga CRM’ga yuborish | Bepul yoki sayt konstruktori ichida |
| CRM | Ariza → bitim → to‘lov statuslari va summalar | CRM tarifi |
| Jadval (Google Sheets) | Reklama sarfi va CRM eksportini birlashtirish | Bepul |

Jadval o‘rniga keyinchalik [Looker Studio hisoboti](/blog/looker-studio-hisobot/)ni ulash mumkin, lekin ma’lumot tartibi bir xil qoladi. UTM yozish qoidalari [UTM-belgilar](/blog/utm-belgilar/) maqolasida batafsil berilgan.

## Qadamma-qadam qurish

1. **Nomlash lug‘ati.** utm_source va utm_medium uchun ruxsat etilgan qiymatlar ro‘yxati, kampaniya nomi shabloni (masalan, kanal_mahsulot_oy). Barcha yozuvlar kichik harflarda.
2. **Havolalarni belgilash.** Har bir e’lon, bio-havola, Telegram post va QR-kodda UTM bo‘lsin. Google Ads’da avtoteg yoqilganini tekshiring.
3. **Formaga yashirin maydonlar.** Sayt formasi sahifa manzilidan UTM qiymatlarini o‘qib, yashirin maydonlarga yozadi. Agar mijoz sahifadan sahifaga o‘tsa, qiymatlarni cookie’da saqlang; buni [Google Tag Manager](/blog/google-tag-manager/) orqali sozlash qulay.
4. **Lid-formalar va botlar.** Meta lid-formasi ulanishida kampaniya va e’lon nomi CRM maydonlariga tushishini tekshiring — usullar [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/) maqolasida. Botda har kanal uchun alohida start-parametrli havola ishlating.
5. **Qo‘ng‘iroqlar va Direct.** Menejer birinchi suhbatda manbani so‘raydi va ro‘yxatdan tanlaydi. Bu maydon majburiy.
6. **Bitim va to‘lov.** Bitim ariza kartochkasidan yaratiladi, shunda manba avtomatik ko‘chadi. To‘lov qilinganda summa va sana kiritiladi; bo‘lib to‘lashda har bir to‘lov alohida.
7. **Birlashtirish.** Har hafta reklama sarfini (kun, kanal, kampaniya) va CRM eksportini (ariza sanasi, kampaniya, status, to‘langan summa) jadvalda kampaniya nomi bo‘yicha birlashtiring. Natija — kampaniya bo‘yicha CAC va ROMI.

Ixtiyoriy sakkizinchi qadam — sotuvlarni reklama tizimiga qaytarish, shunda algoritm arizaga emas, to‘lovga qarab optimallashadi. Bu haqda [Meta oflayn konversiyalar](/blog/meta-oflayn-konversiyalar/) maqolasida yozilgan.

## Shartli misol: kampaniyalar bo‘yicha natija

Quyidagi raqamlar shartli misol. Oylik reklama sarfi 30 mln so‘m, yalpi marja 40%.

| Kampaniya | Sarf, mln | Arizalar | Bitimlar | To‘laganlar | Tushum, mln | Yalpi foyda, mln | ROMI |
|---|---|---|---|---|---|---|---|
| Instagram lid-forma | 15 | 300 | 18 | 16 | 48 | 19,2 | 28% |
| Google qidiruv | 10 | 120 | 15 | 14 | 49 | 19,6 | 96% |
| Telegram Ads | 5 | 80 | 3 | 3 | 9 | 3,6 | −28% |
| Jami | 30 | 500 | 36 | 33 | 106 | 42,4 | 41% |

ROMI bu yerda (yalpi foyda − sarf) ÷ sarf formulasi bilan hisoblangan; batafsil [ROMI hisoblash](/blog/romi-hisoblash/) maqolasida. Kabinet bo‘yicha Instagram yetakchi: arizalarning 60% i undan. Zanjir esa boshqacha manzara beradi: Google qidiruvi har bir so‘m reklamaga uch baravar ko‘proq foyda keltiradi, Telegram Ads esa hozircha zararda. Qaror: Telegram kampaniyasini bir oyga to‘xtatib, uning 5 mln so‘mini qidiruvga bosqichma-bosqich o‘tkazish va CAC o‘sishini kuzatish.

Bu misoldagi nozik jihat: «To‘laganlar» ustuni bo‘lmaganda Instagram’ning 18 ta bitimi yaxshi ko‘rinardi. To‘lovgacha yetib bormagan bitimlar ham reklama xarajatini oqlamaydi.

## Zanjir qayerda uziladi

| Uzilish | Belgisi | Yechim |
|---|---|---|
| Redirekt yoki qisqa havola UTM’ni kesadi | Saytda «direct» trafik ko‘payadi | Havolani oxirgi manzilga to‘g‘ridan-to‘g‘ri qo‘ying |
| Forma yashirin maydonlarni yubormaydi | CRM’da manba bo‘sh | Test ariza qoldirib, kartochkani tekshiring |
| Mijoz sahifalar orasida yurib, UTM yo‘qoladi | Bosh sahifadan kelganlar manbasiz | UTM’ni cookie’da saqlang |
| Qo‘ng‘iroq va Direct qo‘lda kiritiladi | «Noma’lum» manba 20% dan ko‘p | Majburiy maydon va ro‘yxat |
| Dublikatlar | Arizalar kabinetdan ko‘p | Telefon bo‘yicha birlashtirish |
| Bitim ariza kartochkasidan alohida yaratiladi | Bitimda manba yo‘q | Bitimni faqat arizadan yaratish |
| To‘lov CRM’ga kiritilmaydi | Tushum kassadan kam | Buxgalter bilan haftalik solishtirish |
| Kampaniya nomlari o‘zgartiriladi | Jadvalda kalitlar mos kelmaydi | Nomni ishga tushirgandan keyin o‘zgartirmaslik |

Kabinet va CRM raqamlari farqini qanday tekshirish — [kabinet va CRM mos kelmasa](/blog/kabinet-va-crm-lidlar/) maqolasida. Har oy 20 ta tasodifiy to‘lovni olib, ularni reklamagacha orqaga kuzatib chiqing: 20 tadan 17 tasi to‘liq zanjirga ega bo‘lsa, tizim ishlayapti.

## Har bir bo‘g‘in uchun kim javobgar

Zanjir texnika tufayli emas, bo‘g‘in «hech kimniki» bo‘lgani uchun uziladi. Har bir qadamga egasi va oddiy tekshiruvni biriktiring.

| Bo‘g‘in | Egasi | Tekshiruv | Qanchalik tez-tez |
|---|---|---|---|
| Havolalarni belgilash | Marketolog | Barcha faol e’lonlarda lug‘at bo‘yicha UTM bor | Har bir ishga tushirishda |
| Forma va yashirin maydonlar | Marketolog yoki dasturchi | Test ariza CRM’ga manba bilan yetib boradi | Haftada bir va sayt o‘zgarganda |
| Qo‘ng‘iroq va Direct manbasi | Sotuv rahbari | «Noma’lum» ulushi 10–15% dan kam | Haftada bir |
| CRM’dagi bitim va to‘lov | Sotuv rahbari va buxgalter | CRM tushumi kassaga mos | Haftada bir |
| Jadval va xulosalar | Marketolog | Kampaniyalar bo‘yicha CAC va ROMI yangilangan | Haftada bir |

## Birinchi oyda nimani kutish kerak

Ishga tushirishdan keyingi birinchi haftalarda raqamlar avvalgidan yomonroq ko‘rinadi va bu normal holat. Ilgari manbasiz arizalar hisobotga tushmas edi, endi ular ko‘rinadi. Birinchi oyning odatiy manzarasi: arizalarning 25–40% i manbasiz, bir nechta kampaniya kabinetda va CRM’da turlicha nomlangan, to‘lovlar kechikib kiritilgan. «Noma’lum» ulushi 15% dan pastga tushmaguncha byudjet bo‘yicha xulosa chiqarmang.

Ikkinchi kutish kerak bo‘lgan narsa — kechikish. Agar arizadan to‘lovgacha o‘rtacha uch hafta o‘tsa, noyabr uchun to‘liq ROMI faqat dekabr oxirida aniq bo‘ladi. Shuning uchun hisobotning ikki versiyasiga qarang: tezkor (shu haftaning arizalari va bitimlari) va aniq (o‘tgan oy arizalari kogortasi bo‘yicha to‘lovlar).

## Qachon pullik servis kerak

Tayyor uchdan-uchgacha analitika servislari qo‘ng‘iroqlarni dinamik raqamlar bilan kuzatadi va ma’lumotni avtomatik yig‘adi. Ular oyiga yuzlab qo‘ng‘iroq, ko‘p kanal va katta byudjet bo‘lganda o‘zini oqlaydi. Kichik biznesda avval yuqoridagi to‘plamni ishlatib ko‘ring: agar jadval bilan zanjir 80% dan ko‘p to‘lovni qamrab olsa, pullik servisdan qo‘shimcha foyda kam bo‘ladi. CRM ichida qaysi hisobotlar kerakligi [CRM’dagi marketing hisobotlari](/blog/crm-marketing-hisobotlari/) maqolasida yozilgan.

## Savol-javob

### Uchdan-uchgacha analitika atributsiya bilan bir xilmi?

Yo‘q. Uchdan-uchgacha analitika — zanjirni bog‘lash, atributsiya esa bir mijoz bir necha kanaldan kelganda qiymatni qanday taqsimlash qoidasi. Avval zanjir kerak, keyin atributsiya modeli tanlanadi.

### Naqd to‘lovlarni qanday bog‘lash mumkin?

Kassir yoki menejer to‘lovni CRM’dagi bitimga telefon raqami orqali bog‘laydi. Asosiysi — to‘lov CRM’ga kiritilishi, qanday usulda to‘langanidan qat’i nazar.

### Qancha vaqtda ishga tushadi?

Sayt va CRM tayyor bo‘lsa, minimal to‘plamni 1–2 haftada sozlash mumkin. Birinchi ishonchli oylik natija esa sotuv sikli tugagandan keyin ko‘rinadi.

### Instagram profiliga o‘tib, keyin yozgan mijozlarni qanday hisoblash mumkin?

Ularda UTM bo‘lmaydi, shuning uchun manbani menejer so‘raydi. Profil orqali keladigan ulush katta bo‘lsa, bio-havolaga alohida UTM qo‘ying va Direct’dagi birinchi savolga manba so‘rovini qo‘shing.

## Xulosa

Uchdan-uchgacha analitika — bu reklama, ariza, bitim va to‘lovni bitta yorliq bilan bog‘lash intizomi. UTM lug‘ati, formadagi yashirin maydonlar, majburiy manba maydoni va haftalik jadval kichik biznesga qaysi kampaniya foyda keltirishini ko‘rsatish uchun yetarli. Level Marketing ishni A nuqtasi va reja-fakt strategiyasidan boshlaydi, oy oxirida esa natijani mijoz ofisida B nuqtasi sifatida taqdim etadi. Zanjiringiz qayerda uzilayotganini bilmoqchi bo‘lsangiz, bepul auditga yoziling.

## Shu mavzuda yana

- [Atributsiya modellari: oxirgi klikdan data-driven’gacha](/blog/atributsiya-modellari/)
- [Reklama bor, sotuv yo‘q: muammoni bosqichma-bosqich qanday topish](/blog/reklama-sotuv-bermasa/)
- [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/)
