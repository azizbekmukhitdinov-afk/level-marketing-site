---
title: Dars jadvali uchun neyroset: 8 ta prompt va tekshiruv
description: Dars jadvali va ish grafigi uchun neyroset: cheklovlarni jadval qilib berish, to‘qnashuvlarni tekshirish, 8 ta prompt va o‘quv markazi hamda kafe uchun hisob-kitob misoli.
date: 2026-12-12
slug: dars-jadvali-uchun-neyroset
type: article
tags: dars jadvali, ish grafigi, neyroset, o‘quv markazi, prompt
key: dars-jadvali-uchun-neyroset
rubric: biznes
---

Dars jadvali uchun neyroset — bu o‘qituvchilar, xonalar va guruhlar cheklovlarini jadval ko‘rinishida olib, jadval qoralamasini tuzib beradigan chat-yordamchi. U variant taklif qiladi, lekin to‘qnashuvlarni o‘zi kafolatlamaydi: bir o‘qituvchi ikki joyda bo‘lib qolishi mumkin. Shuning uchun asl jadval elektron jadvalda turadi, neyroset esa qoralama beradi.

## Jadval tuzish uchun neyroset: qaysi vosita turi kerak

Jadval — bu cheklovlar bilan o‘yin. Neyroset “variant” yaratadi, elektron jadval esa uni “tekshiradi”. Ikkalasini aralashtirmang.

| Qadam | Vosita turi | Inson nimani tekshiradi |
|---|---|---|
| Cheklovlarni yig‘ish | oddiy elektron jadval (Excel, Google Sheets) | hamma o‘qituvchi, xona, guruh va vaqt kiritilganmi |
| Jadval qoralamasi | chat-yordamchi | har bir dars joyiga qo‘yilganmi, soat soni to‘g‘rimi |
| To‘qnashuv tekshiruvi | jadval formulasi (COUNTIFS) | bir o‘qituvchi, xona yoki guruh ikki marta bandmi |
| Qo‘lda tuzatish | jadval | o‘qituvchining shaxsiy iltimoslari, dam olish kunlari |
| Xabar yuborish | chat-yordamchi yoki xabar shabloni | ota-onaga yoki xodimga to‘g‘ri vaqt yuborilganmi |

Jadval bilan ishlash qoidalari [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) maqolasida bor, marketolog uchun jadval namunasi esa [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/) maqolasida.

## Cheklovlarni jadval qilib bering

Jadval sifati bitta narsaga bog‘liq: cheklovlar qanchalik aniq berilgani. “O‘qituvchi band” deb yozish kam; “Dilnoza dushanba va chorshanba 16:00 dan keyin ishlaydi” deb yozing. Cheklovlarni ikkiga bo‘ling:

| Tur | Ma’nosi | Misol |
|---|---|---|
| Qat’iy (buzib bo‘lmaydi) | bir o‘qituvchi bir vaqtda bitta guruhda; bir xonada bitta guruh; guruh bir vaqtda ikki joyda emas | Dilnoza 17:00 da ikkita guruhda bo‘la olmaydi |
| Qat’iy (shart) | xonaning sig‘imi, laboratoriya yoki kompyuter xonasi | 15 kishilik guruh 12 o‘rinli xonaga sig‘maydi |
| Yumshoq (yaxshi bo‘ladi) | bolalar kunning ikkinchi yarmida charchaydi; murakkab fan ertalab | matematika birinchi yoki ikkinchi darsda |
| Yumshoq (qulaylik) | o‘qituvchi uchun “oyna” bo‘lmasin; kunlar bir tekis | haftada 3 kun ishlasin, ketma-ket emas |

Promptga qat’iy cheklovlarni “buzma”, yumshoqlarini “iloji boricha” deb yozing. Shunda neyroset ikkalasini farqlaydi va qaysi yumshoq qoida buzilganini aytib beradi.

## Dars jadvali uchun neyroset: 8 ta tayyor prompt

Umumiy qoidalar — [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/) maqolasida. Quyida sakkizta shablon. Kvadrat qavsdagi joylarni o‘zingiznikiga almashtiring, jadvalni matn sifatida nusxalab qo‘ying.

1. **O‘quv markazi jadvali.** “Sen o‘quv markazi jadvalini tuzuvchisan. Mana ma’lumotlar (jadval): guruhlar [nomi, haftada necha dars], o‘qituvchilar [qaysi kunlari ishlaydi], xonalar [sig‘imi]. Qat’iy qoidalar: bir o‘qituvchi, xona va guruh bir vaqtda ikki joyda bo‘lmasin. Natijani jadval qilib ber: kun, vaqt, guruh, o‘qituvchi, xona.”
2. **Maktab jadvali qoralamasi.** “Maktab uchun 5-sinflar haftalik jadvalini tuz: har fan bo‘yicha dars soni [jadval]. Qat’iy: bir o‘qituvchi bir vaqtda bir sinfda. Yumshoq: murakkab fanlar kunning birinchi yarmida, kuniga 5 tadan ko‘p dars bo‘lmasin.”
3. **Tekshiruv.** “Quyidagi jadvalda to‘qnashuvlarni top: bir o‘qituvchi, xona yoki guruh bir vaqtda ikki joyda bo‘lgan qatorlarni ro‘yxatla. Hech narsani o‘zgartirma, faqat ro‘yxat ber.”
4. **Tuzatish.** “Yuqoridagi to‘qnashuvlarni minimal o‘zgarish bilan bartaraf et: faqat kerakli darslarni ko‘chir va qaysi darsni qaysi vaqtdan qaysi vaqtga ko‘chirganingni yoz.”
5. **Ish grafigi (smena).** “[Kafe/do‘kon/call-markaz] uchun 4 haftalik smena grafigini tuz. Ish vaqti: [08:00–22:00], har smenada kamida [2] xodim. Xodimlar: [ro‘yxat va ularning dam olish kunlari]. Har xodimga haftasiga [5] smena. Natija: xodim × kun jadvali.”
6. **Almashtirish.** “[Xodim] [sana] kuni ishlay olmaydi. Grafikni minimal o‘zgartirib, uni kim almashtirishi mumkinligini 3 variantda ko‘rsat, har birida kimning haftalik smena soni oshishini yoz.”
7. **Shaxsiy haftalik reja.** “Mening haftam: [majburiy ishlar va vaqti]. Qo‘shish kerak: sport 3 marta, o‘qish 5 soat, oila uchun 1 kechqurun. Dam olish uchun har kuni 30 daqiqa qoldir. Jadval ber va qaysi talab sig‘mayotganini aytib o‘t.”
8. **Xabar.** “Jadval o‘zgargani haqida ota-onalarga qisqa xabar yoz: nima o‘zgardi, yangi vaqt [ma’lumot], qulay bo‘lmasa kimga yozish kerak. Rasmiy, iliq ohangda, 4 gapdan oshmasin.”

Ba’zi dasturlar va chatlar uzun jadvalni to‘liq qaytarmaydi: katta jadvalni kunlar bo‘yicha qismlarga bo‘lib so‘rang.

## To‘qnashuvlarni tekshirish: neyrosetga ishonmang, formulaga ishoning

Neyroset “to‘qnashuv yo‘q” deb ishonch bilan yozishi mumkin, lekin jadvalda ikki marta bandlik bor-yo‘qligini aniq formula ko‘rsatadi. Tayyor qoida: jadvalda ustunlar — kun (C), vaqt (D), o‘qituvchi (E), xona (F), guruh (G). To‘qnashuv belgisini H ustuniga quyidagicha qo‘ying:

```
=COUNTIFS($C$2:$C$200;C2;$D$2:$D$200;D2;$E$2:$E$200;E2)>1
```

Bu formula bir kunda, bir vaqtda, bir o‘qituvchi ikki qatorda uchrasa TRUE beradi. Xuddi shu formulani xona (F) va guruh (G) ustunlari uchun ham yozing. Ba’zi sozlamalarda bo‘laklar nuqtali vergul o‘rniga vergul bilan ajratiladi. Shartli formatlash bilan TRUE qatorlarni qizil rangga bo‘yang: jadvalga qaragan odam darrov ko‘radi.

Shuningdek, jami dars sonini tekshiring: guruh talab qilgan soat soni jadvaldagi qatorlar soniga teng bo‘lishi kerak. Mehnat qonunchiligidagi ish vaqti va dam olish qoidalarini (xodim grafigi uchun) joriy rasmiy hujjatdan tekshiring: neyrosetning “qonunga muvofiq” degan gapiga tayanmang.

## Level Marketing tajribasi: bo‘sh o‘rin jadvalda ham, reklamada ham pul

Jadval aslida o‘rinlar xaritasi: har bir bo‘sh o‘rin — yo‘qotilgan daromad. O‘quv markazi uchun bu reklama bilan bog‘liq. Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 200 dan ortiq loyiha, 30 dan ortiq brend va Meta kabinetlarida $700 000 dan ortiq reklama byudjetini boshqarganmiz. Ta’lim sohasida 25 dan ortiq loyiha bilan ishlaganmiz.

Reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma reklamalari, 2026-yil noyabrgacha): ta’lim sohasida taxminan $146 000 sarf, taxminan 92 000 lid, o‘rtacha lid narxi $1,59.

| Ko‘rsatkich | Lid narxi |
|---|---|
| Toshkent | $1,27 |
| Viloyatlar | $2,13 |
| Til maktablari | odatda $2–4 |

Bu reklama raqamlari, sotuv emas. Ulardan jadval egasi uchun qoidalar:

- **Bo‘sh o‘rinni lid narxida hisoblang.** Shartli misol: guruhda 12 o‘rin, 9 tasi band, 3 tasi bo‘sh. Har 6 ta liddan 1 tasi yozilsa, 3 o‘rinni to‘ldirishga 18 lid kerak: Toshkentda 18 × $1,27 ≈ $23, viloyatda 18 × $2,13 ≈ $38. Jadvalda to‘lmagan guruh shu summa demak.
- **Bepul birinchi qadam lidni bir necha baravar arzonlashtiradi.** Sinov darsi yoki master-klass jadvalda alohida “bo‘sh” oyna bo‘lsin: unga mijoz yozilsa, asosiy guruh to‘ladi.
- **30 daqiqa ichida javob bering.** Lid vaqti bilan jadval vaqti ham mos kelishi kerak: ota-ona “qaysi kuni bor?” deb so‘raganda aniq javob berish uchun jadval doim yangilangan bo‘lsin.

Haydovchilik maktabidagi guruhlar oqimi bilan ishlash tajribamiz: [Express School avtomaktabi keysi: oyiga 40 tadan 300+ o‘quvchiga](/blog/keys-express-school-avtomaktab/). O‘quv markazingiz uchun reklama va guruhlar to‘lish tezligini birga ko‘rib chiqish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Misol 1: o‘quv markazi, 6 guruh, 3 o‘qituvchi, 2 xona (shartli)

Shartli misol. Har guruh haftada 2 dars (jami 12 dars). Har xonada kuniga 3 ta slot (17:00, 18:30, 20:00), haftada 5 kun.

| Hisob | Natija |
|---|---|
| Sig‘im: 2 xona × 5 kun × 3 slot | 30 slot |
| Kerakli darslar: 6 guruh × 2 | 12 dars |
| Bandlik | 12 / 30 = 40 % |
| Har o‘qituvchiga | 12 / 3 = 4 dars haftasiga |

Sig‘im yetarli, demak qiyinchilik — cheklovlarda: masalan, ikki o‘qituvchi faqat 17:00 dan keyin bo‘sh. Shunda bu 2 o‘qituvchining darslari 17:00, 18:30 va 20:00 slotlariga tushadi va to‘qnashuv xavfi oshadi. Vaqt (shartli): qo‘lda jadval va uni tuzatish ~3 soat; neyroset qoralamasi, formula tekshiruvi va tuzatish bilan ~1 soat. Eng katta tejash — o‘qituvchi bilan kelishuvdan keyingi qayta tuzatishda.

## Misol 2: kafe uchun smena grafigi (shartli)

Shartli misol: kafe haftada 7 kun ishlaydi, har kuni 2 smena (ertalab va kechki), har smenada 2 xodim kerak. Bir xodim haftasiga ko‘pi bilan 5 smena ishlaydi.

- Kerak: 7 kun × 2 smena × 2 xodim = 28 smena haftasiga.
- Bir xodim: 5 smena. 28 / 5 = 5,6 — demak kamida 6 xodim kerak.
- 5 xodim bilan 25 smena yopiladi, 3 smena bo‘sh qoladi.

Bu hisobni neyroset emas, oddiy bo‘linma ko‘rsatadi, shuning uchun grafik so‘rashdan oldin buni o‘zingiz hisoblang: agar xodim yetmasa, hech qanday prompt grafikni “sig‘dirib” bermaydi. Kichik call-markaz yoki operatorlar jadvali uchun [Kichik call-markaz ochish: telefoniya, CRM, smena va xarajat](/blog/call-markaz-ochish/) maqolasida smena hisobi bor.

## Maktab jadvali: nima uchun neyroset faqat qoralama beradi

Maktab jadvali — eng murakkab ko‘rinish: ko‘p sinf, ko‘p fan, umumiy o‘qituvchilar, sport zali, laboratoriya, ikki smena. Katta maktabda bu uchun maxsus jadval dasturlari bor. Neyroset kichik maktab yoki o‘quv markazi uchun qoralama berishi mumkin, lekin yakuniy jadvalni ma’muriyat tasdiqlaydi va o‘quv yuklamasi talablarini rasmiy hujjatdan tekshiradi. O‘qituvchilar uchun boshqa vazifalar haqida — [O‘qituvchi uchun neyroset: dars rejasi, test va 7 ta prompt](/blog/oqituvchi-uchun-neyroset/) va [AI o‘quv markazida: darslar, ota-onalar va arizalar](/blog/ai-oquv-markazida/).

## Maxfiylik

Jadval uchun o‘qituvchi va xodimlarning ismi yetarli, telefon va shaxsiy ma’lumotlar kerak emas. Chatga “T1, T2, T3” kabi kodlar bilan yuboring, javobni esa o‘zingizning jadvalingizda ismlarga almashtiring. Ota-onalar va o‘quvchilar ro‘yxatini yuklamang. Qoidalar: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).

## Savol-javob

### Maktab dars jadvalini neyroset bilan tuzish mumkinmi?

Qoralamani — ha, kichik maktab yoki sinflar guruhi uchun. Yakuniy jadvalni to‘qnashuvlarga tekshirib, ma’muriyat tasdiqlashi kerak. Katta maktab uchun maxsus jadval dasturi qulayroq.

### Ish grafigi uchun neyroset qanday yordam beradi?

Smenalarni taqsimlash, almashtirish variantlarini topish va xodimlarga xabar yozishda. Xodimlar sonining yetarliligini esa oddiy hisob bilan o‘zingiz tekshiring.

### Neyroset jadvaldagi to‘qnashuvlarni topa oladimi?

Ba’zan, lekin ishonchli emas: uzun jadvalda xato qiladi. COUNTIFS kabi formula ishonchliroq, neyrosetga esa tuzatish variantlarini so‘rang.

### Jadvalni qaysi dasturda saqlash kerak?

Elektron jadvalda (Excel yoki Google Sheets): u asosiy manba bo‘lib qoladi, neyroset faqat qoralama beradi va tahrir qiladi.

## Xulosa

Neyroset jadval qoralamasi va xabarlarni tez beradi, formula esa to‘qnashuvlarni ushlaydi, asosiy manba esa elektron jadvalda qoladi. O‘quv markazi egasi uchun muhim bo‘lgan narsa — guruhlar to‘lishi: Level Marketing bepul auditda reklamangiz va arizalaringizni ko‘rib chiqadi: [/ariza/](/ariza/).

## Shu mavzuda yana

- [AI o‘quv markazida: darslar, ota-onalar va arizalar](/blog/ai-oquv-markazida/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Kichik call-markaz ochish: telefoniya, CRM, smena va xarajat](/blog/call-markaz-ochish/)
