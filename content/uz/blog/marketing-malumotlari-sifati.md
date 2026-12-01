---
title: Marketing ma’lumotlari sifati: oylik 20 daqiqalik audit
description: CRM va reklama ma’lumotlaridagi dubllar, bo‘sh manba, noto‘g‘ri statuslar, test lidlar va valyuta chalkashligini topish: oylik tekshiruv va jamoa qoidalari.
date: 2026-12-01
slug: marketing-malumotlari-sifati
type: article
tags: analitika, CRM, hisobot, ma’lumotlar
key: marketing-malumotlari-sifati
rubric: biznes
---

Marketing hisoboti qanchalik chiroyli bo‘lmasin, u ichidagi ma’lumotdan yaxshi bo‘la olmaydi. Agar CRM’da bitta mijoz uch marta yozilgan, manba maydoni yarim bo‘sh, test arizalar sotuvga aralashgan bo‘lsa — CPL ham, konversiya ham, kanal bo‘yicha xulosa ham noto‘g‘ri chiqadi. Bu maqolada ma’lumotdagi besh asosiy xatoni, ularni oyiga 20 daqiqada topish tartibini va xatolar qaytmasligi uchun jamoa qoidalarini ko‘rib chiqamiz.

## Nega bu biznes egasi uchun muhim

Ma’lumot sifati — texnik mavzu emas, pul mavzusi. Byudjetni qaysi kanalga qo‘shish, qaysi birini o‘chirish haqidagi qaror hisobotga qarab qabul qilinadi. Hisobot esa CRM’dagi qatorlardan yig‘iladi.

Oddiy hisob. Agar arizalarning 15% i dubl bo‘lsa, haqiqiy CPL hisobotdagidan taxminan 18% yuqori: 1 / 0,85 ≈ 1,18. Agar manbaning 30% i bo‘sh bo‘lsa, kanallar o‘rtasidagi taqqoslash uchdan bir qism ma’lumotsiz qilinadi. Xatolar bir-biriga qo‘shiladi va kichik og‘ishlar katta noto‘g‘ri qarorga aylanadi. Ikkinchi ta’sir ham bor: biznes egasi hisobotda bir-ikki marta aniq xatoni ushlasa, raqamlarga umuman ishonmay qo‘yadi va yana «his-tuyg‘u bilan» qaror qabul qiladi. Hisobotga ishonchni qaytarish ma’lumotni bir marta tartibga keltirishdan qiyinroq.

## Besh asosiy xato va ularning izi

| Xato | Qanday ko‘rinadi | Nimani buzadi |
|---|---|---|
| Dubllar | bir telefon raqami bir necha ariza | lidlar soni, CPL, konversiya |
| Bo‘sh manba | «manba» maydoni bo‘sh yoki «boshqa» | kanal bo‘yicha CAC va ROMI |
| Noto‘g‘ri statuslar | sotuv «yangi»da qolgan, rad «jarayonda» | voronka konversiyasi, prognoz |
| Test lidlar | «test», «1111», xodim raqami | lidlar soni, javob tezligi |
| Valyuta chalkashligi | so‘m va dollar bitta ustunda | daromad, o‘rtacha chek, ROAS |

### 1. Dubllar

Mijoz formani ikki marta to‘ldiradi, keyin Telegram’ga yozadi, keyin qo‘ng‘iroq qiladi — CRM’da uchta ariza. Dubllar bilan qanday ishlash, qaysi birini asosiy qilish — [CRM’dagi dubllar](/blog/crmda-dubllar/) maqolasida batafsil. Audit uchun asosiy narsa: telefon raqamini bitta formatda saqlash (masalan, `998901234567`, bo‘sh joy va «+» siz). Format bir xil bo‘lmasa, dublni hatto formula ham topa olmaydi.

### 2. Bo‘sh yoki chalkash manba

Arizaning manbasi bo‘sh bo‘lsa, u hisobotda hech qaysi kanalga yozilmaydi. Sabablari: forma UTM’ni uzatmaydi, menejer qo‘lda kiritishni unutadi, yoki bitta manba o‘nta yozilishda. Yechim — yopiq ro‘yxat va bitta lug‘at; buni [UTM nomlash standarti](/blog/utm-nomlash-standarti/) maqolasida ko‘rsatganmiz.

### 3. Noto‘g‘ri statuslar

Sotilgan mijoz «muzokara»da qolib ketgan, rad etilgan ariza «yangi»da turibdi. Natijada «liddan sotuvga» konversiya past ko‘rinadi va reklama nohaq ayblanadi. Har bir statusning aniq ta’rifi va o‘tish qoidasi bo‘lishi kerak — [CRM’da lid statuslari](/blog/crm-lid-statuslari/) maqolasida namuna bor.

### 4. Test lidlar

Formani sozlayotgan dasturchi, targetolog yoki menejer o‘zi tekshirish uchun ariza qoldiradi. Bitta-ikkita bo‘lsa sezilmaydi, lekin yangi forma ulangan oyda ular o‘nlab bo‘lishi mumkin. Ular javob tezligini ham buzadi: test arizaga hech kim qo‘ng‘iroq qilmaydi.

### 5. Valyuta chalkashligi

Bitim summasi bir menejerda so‘mda, boshqasida dollarda yozilgan. Hisobotda 1 200 so‘mlik «bitim» yoki 15 milliard dollarlik «tushum» paydo bo‘ladi. Reklama xarajati ko‘pincha dollarda, sotuv so‘mda — taqqoslash uchun bitta kurs va bitta qoida kerak, masalan, oy uchun Markaziy bankning [rasmiy kursi](https://cbu.uz/) bo‘yicha hisoblash.

## Oylik 20 daqiqalik tekshiruv

Har oyning birinchi ish kunida, oylik hisobotni tayyorlashdan oldin, o‘tgan oy arizalarini CRM’dan jadvalga eksport qiling va quyidagi 8 ta tekshiruvni o‘tkazing.

| № | Tekshiruv | Qanday | Me’yor (shartli) |
|---|---|---|---|
| 1 | Dubllar | telefon bo‘yicha COUNTIF > 1 | 5% dan kam |
| 2 | Bo‘sh manba | manba = bo‘sh yoki «boshqa» | 10% dan kam |
| 3 | Lug‘atdan tashqari manba | UNIQUE bilan ro‘yxat, lug‘at bilan solishtirish | 0 ta |
| 4 | Osilib qolgan statuslar | 14 kundan ortiq «yangi» statusda | 0 ta |
| 5 | Rad sababi yo‘q | «rad» statusi, sabab bo‘sh | 0 ta |
| 6 | Test lidlar | ism/izohda «test», xodim raqamlari | 0 ta |
| 7 | Summa chegarasi | bitim summasi odatiy diapazondan tashqarida | qo‘lda ko‘rib chiqish |
| 8 | Kabinet va CRM farqi | Meta/Google lidlari va CRM lidlari | 10% dan kam |

Me’yorlar shartli: o‘z biznesingiz uchun ularni 2–3 oylik tarixga qarab belgilang. Asosiysi — har oy bir xil tekshiruv va natijani yozib borish. Shunda ma’lumot sifati yaxshilanyaptimi yoki yomonlashyaptimi, ko‘rinadi.

Kabinetdagi va CRM’dagi lidlar soni ko‘p farq qilsa, sabablari odatda texnik — [bu yerda 7 ta sabab va tekshiruv](/blog/kabinet-va-crm-lidlar/) bor.

## Shartli misol: tozalashdan keyin hisobot qanday o‘zgaradi

Shartli misol. Klinika noyabrda reklamaga 2 000 dollar sarfladi. CRM hisoboti: 500 ta lid, CPL 4 dollar, 60 ta yozilish. Audit natijasi:

- 45 ta dubl (bir xil telefon raqami);
- 15 ta test ariza (forma ulanganda);
- 25 ta yozilish «muzokara» statusida qolgan, aslida kelgan;
- manbasi bo‘sh arizalar 120 ta, shundan 70 tasi qo‘ng‘iroq yozuvi va izohlar bo‘yicha tiklandi.

| Ko‘rsatkich | Tozalashdan oldin | Tozalashdan keyin |
|---|---|---|
| Lidlar | 500 | 440 |
| CPL | 4,00 $ | 4,55 $ |
| Yozilishlar | 60 | 85 |
| Liddan yozilishga konversiya | 12,0% | 19,3% |
| Bitta yozilish narxi | 33,3 $ | 23,5 $ |
| Manbasi noma’lum | 24% | 11% |

Rasm butunlay o‘zgardi: lid biroz qimmatroq, lekin mijoz ancha arzon. Tozalanmagan hisobotga qarab klinika rahbari reklamani «samarasiz» deb qisqartirishi mumkin edi. Haqiqatda esa muammo sotuv bo‘limining statuslarni yangilamasligida edi.

## Xatolar qaytmasligi uchun jamoa qoidalari

Tozalash — bu davolash. Profilaktika esa kiritish paytidagi qoidalar:

1. **Majburiy maydonlar.** Manba, telefon, status — ularsiz CRM arizani saqlamaydi.
2. **Ochiladigan ro‘yxatlar.** Manba, rad sababi, valyuta — erkin matn emas, ro‘yxatdan tanlash.
3. **Telefon formati.** Kiritishda avtomatik tozalash yoki namuna (`998XXXXXXXXX`).
4. **Test belgisi.** Test ariza faqat «TEST» deb boshlanadigan ism bilan qoldiriladi va darhol «test» statusiga o‘tkaziladi.
5. **Status muddati.** «Yangi» statusida 24 soatdan ortiq turgan ariza rahbarga ko‘rinadi.
6. **Bitta valyuta.** Bitim summasi — faqat so‘mda; dollardagi shartnoma kun kursi bo‘yicha qayta hisoblanadi va izohda asl summa yoziladi.
7. **Ma’lumot egasi.** Har bir maydon uchun mas’ul: manba — marketing, status va summa — sotuv bo‘limi.

Mijozlar ma’lumotini saqlashda qonun talablarini ham unutmang — bu haqda [mijozlar bazasi va shaxsga doir ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasida.

## Tekshiruv natijasini oyma-oy qanday o‘qish

Bitta tekshiruv holatni ko‘rsatadi, tekshiruvlar ketma-ketligi esa trendni. Oddiy jadval yuriting: qatorlar — oylar, ustunlar — 8 ta tekshiruv. Uch oylik shartli misol:

| Oy | Dubllar | Manbasiz | Osilgan statuslar | Test |
|---|---|---|---|---|
| Sentyabr | 11% | 27% | 34 | 9 |
| Oktyabr | 7% | 15% | 12 | 2 |
| Noyabr | 4% | 9% | 3 | 0 |

Qaror qoidasi oddiy. Agar ko‘rsatkich biror o‘zgarishdan keyin oshgan bo‘lsa (yangi forma, yangi menejer, yangi integratsiya), sababni aynan shu o‘zgarishdan qidiring. Agar u bir necha oy ketma-ket yuqori tursa, kiritish qoidasi ishlamayapti — uni og‘zaki eslatish emas, CRM’da majburiy qilish kerak. Va dubllar ulushi ikki baravar farq qiladigan ikki oyning CPL’ini taqqoslamang: bunday taqqoslash reklamadagi emas, ma’lumot sifatidagi farqni ko‘rsatadi.

## Kim nima qiladi

| Rol | Vazifa | Vaqt |
|---|---|---|
| Marketing mas’uli | 8 ta tekshiruvni o‘tkazadi, natijani yozadi | oyiga 20 daqiqa |
| Sotuv bo‘limi rahbari | statuslar va summalarni tuzatadi | oyiga 30 daqiqa |
| Biznes egasi | tekshiruv natijasini hisobot bilan birga ko‘radi | 5 daqiqa |

Muhim: tekshiruv natijasi hisobotning birinchi sahifasida turishi kerak. «Bu oy dubllar 4%, manbasiz 9%» degan qator hisobotga qanchalik ishonish mumkinligini darhol ko‘rsatadi. [Reklama hisobotida](/blog/reklama-hisoboti/) bu qator ham majburiy elementlardan biri bo‘lsin.

## Savol-javob

### Hammasini birdaniga tozalash kerakmi?

Yo‘q. O‘tgan 3 oyni tozalang — qarorlar uchun shu yetarli. Eskiroq ma’lumotni faqat yillik taqqoslash kerak bo‘lganda tozalang.

### Dublni o‘chirish kerakmi yoki birlashtirish?

Birlashtirish. O‘chirilgan dubl bilan birga uning manbasi ham yo‘qoladi, holbuki mijozning birinchi va keyingi murojaatlari qaysi kanaldan kelgani foydali ma’lumot.

### Kichik biznesga ham bu kerakmi, oyiga 50 ta ariza bo‘lsa?

Ha, hatto ko‘proq: kichik hajmda bitta xato ulushni kuchli siljitadi. 50 ta arizadan 5 ta test bo‘lsa, bu 10%.

### Buni avtomatlashtirish mumkinmi?

Qisman. Jadvalda formulalar bilan tekshiruvlarni avtomatik hisoblash mumkin, CRM’da majburiy maydonlar va ro‘yxatlar sozlanadi. Lekin status to‘g‘riligini odam ko‘rib chiqishi kerak.

## Xulosa

Ma’lumot sifati bir martalik loyiha emas, oylik odat: 8 ta tekshiruv, 20 daqiqa va kiritishdagi qoidalar. Shundan keyin hisobotdagi CPL, konversiya va kanallar taqqoslashiga ishonsa bo‘ladi. Agar hisobotlaringiz bir-biriga to‘g‘ri kelmasa, Level Marketing’ning bepul auditida reklama kabineti va CRM ma’lumotlarini birga tekshirib, uzilishlarni ko‘rsatamiz.

## Shu mavzuda yana

- [CRM’da dubllar: bitta mijoz ikki marta ariza qoldirsa](/blog/crmda-dubllar/)
- [CRM’da lid statuslari: har birining ta’rifi va o‘tish qoidasi](/blog/crm-lid-statuslari/)
- [Reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/)
