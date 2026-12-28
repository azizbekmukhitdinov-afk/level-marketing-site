---
title: Call markaz uchun sun’iy intellekt: AI operator nimaga qodir
description: AI operator va ovozli agent o‘zbek va rus tilida bugun nimaga yetadi, qo‘ng‘iroqni matnga o‘girish, sifat bahosi, operator maslahati va odam bilan xarajat hisobi.
date: 2026-12-11
slug: call-markaz-uchun-suniy-intellekt
type: article
tags: call markaz, AI operator, qo‘ng‘iroq tahlili, ovozli agent, sotuv
key: call-markaz-uchun-suniy-intellekt
rubric: sotuv
---

Call markaz uchun sun’iy intellekt — to‘rt xil vosita: qo‘ng‘iroqni matnga aylantirish, sifat bahosi (QA), operatorga maslahat va chatdagi avtomatik javob. «AI operator» (ovozli agent) esa eng murakkabi: o‘zbek va rus tili aralash tez gapirishda uning sifati hali har bir biznesda alohida sinovdan o‘tishi kerak. Maqolada nima real, nima sinov talab qiladi va xarajat hisobi bor.

## AI operator nima va nimaga o‘xshaydi

AI operator (ovozli agent) — mijoz qo‘ng‘iroq qilganda nutqni tushunib, matn yaratadigan va uni ovozga aylantiradigan dastur. U uch qismdan iborat: nutqni matnga o‘girish, javob tuzadigan til modeli va matnni ovozga aylantirish. Zanjirning eng zaif joyi odatda birinchisi — nutqni to‘g‘ri eshitish.

AI operator va oddiy IVR («1 ni bosing») farqi: IVR menyuga bog‘liq, AI esa erkin gapni tushunishga urinadi. Lekin erkin gap — xato ehtimoli ham demak. «AI agent» tushunchasi haqida umumiy ma’lumot — [AI-agent nima](/blog/ai-agent-nima/).

## AI operator o‘zbek va rus tilida: bugun nima real

Quyida faqat tekshirilgan narsalar (2026-yil dekabr holatiga):

- O‘zbekcha nutqni matnga o‘girish xizmatlari bor: Aisha o‘z saytida o‘zbekcha qo‘ng‘iroq va audiolar uchun STT ilovasi va API borligini yozadi; aralash o‘zbek-rus nutqda sifat audio tiniqligi, atamalar va tillar almashishiga bog‘liq deb ta’kidlaydi ([Aisha](https://aisha.group/en/uzbek-speech-to-text)).
- Muxlisa AI — UZINFOCOM e’lonida o‘zbek tili uchun nutqni tanish va ovozlash platformasi sifatida tasvirlangan ([UZINFOCOM](https://uzinfocom.uz/news/481)).
- Whisper (OpenAI’ning ochiq modeli) til ro‘yxatida o‘zbekchani qo‘llab-quvvatlaydi, lekin loyiha sahifasida sifat tilga qarab keskin farq qilishi aytilgan ([Whisper](https://github.com/openai/whisper)).
- ElevenLabs o‘zbekcha matnni ovozga aylantirish xizmatini taklif qiladi ([ElevenLabs](https://elevenlabs.io/text-to-speech/uzbek)).

Biz tekshira olmagan narsa: bu bo‘laklarni birlashtirib, telefon liniyasida o‘zbek va rus tilini aralash gapiradigan mijoz bilan to‘liq suhbatni uzluksiz olib boradigan tayyor mahsulot qanchalik ishonchli. Shuning uchun «bizda AI operator bor, u hammasini hal qiladi» degan va’dalarga ishonmang, o‘z yozuvlaringizda sinang. Mahalliy xizmatlar ro‘yxati — [o‘zbek tilidagi AI xizmatlar](/blog/ozbek-tilidagi-ai-xizmatlar/), Whisper haqida — [Whisper AI nima](/blog/whisper-ai-biznes-uchun/).

### 50 ta qo‘ng‘iroqli sinov: qanday tekshirasiz

1. Haqiqiy 50 ta qo‘ng‘iroq yozuvini oling (turli mijoz, shovqinli holat, uz/ru aralash).
2. Har bir xizmatda ularni matnga aylantiring.
3. Har bir yozuvdan 5 ta muhim joyni tekshiring: ism, telefon raqami, narx, sana, mahsulot nomi.
4. Xato sonini sanang: 50 × 5 = 250 ta muhim joydan nechtasi noto‘g‘ri.
5. Xatolar raqam va ismlarda ko‘p bo‘lsa, AI’ni mustaqil operator emas, faqat yordamchi sifatida ishlating.

## Call markazda AI: vazifa → vosita → odam tekshiruvi

| Vazifa | Vosita turi | Odam nimani tekshiradi |
|---|---|---|
| Qo‘ng‘iroqni matnga aylantirish | transkripsiya | ism, raqam, narx, sana |
| Sifat bahosi (QA) | chat-yordamchi + mezonlar | pastroq ball olgan qo‘ng‘iroqlarni o‘zi eshitadi |
| Qo‘ng‘iroq xulosasi va keyingi qadam | chat-yordamchi | CRM’ga yozishdan oldin |
| Operatorga maslahat (agent assist) | chat-yordamchi | tavsiya noto‘g‘ri bo‘lsa, operator qaror qiladi |
| Takroriy savollarga chatda javob | chatbot | murakkab savolni odamga uzatish |
| Mijoz e’tirozlari xaritasi | chat-yordamchi | tahlil hajmi va misollar |
| Ovozli agent (AI operator) | nutq + til modeli + ovoz | sinov, odamga uzatish qoidalari |

## Sifat bahosi: qo‘ng‘iroqni matnga o‘girish va mezonlar

Rahbar ko‘pincha qo‘ng‘iroqlarning 3–5 foizini eshitadi. AI esa hammasini matnga aylantirib, mezonlar bo‘yicha baholay oladi va faqat past ball olganlarini eshitishga beradi. Bu call markaz uchun AI’ning eng aniq foydasi. Mezonlar va ishlash tartibi — [AI bilan qo‘ng‘iroq tahlili](/blog/ai-qongiroq-tahlili/).

**QA prompti (nusxa ko‘chiring):**

> Sen call markaz sifat nazoratchisisan. Quyidagi qo‘ng‘iroq matnini 6 mezon bo‘yicha 0–2 ball bilan bahola: salomlashish, ehtiyojni aniqlash, taklif, e’tirozga javob, keyingi qadam, hurmatli ohang. Har bir ball uchun matndan iqtibos keltir. Matnda yo‘q narsani taxmin qilma. Oxirida: mijoz xohlagan narsa, keyingi qadam va sanasi, operatorga 2 ta maslahat. Matn: [transkript]

Eslatma: transkripsiya xatosi bahoga ta’sir qiladi. «Operator narx aytmadi» degan xulosa aslida matnga o‘girishdagi xato bo‘lishi mumkin — shuning uchun past ballni odam eshitib tasdiqlaydi. Qo‘ng‘iroqni yozishdan oldin mijozni ogohlantirish va roziligi — [qo‘ng‘iroqni yozib olish](/blog/qongiroqni-yozib-olish-rozilik/).

## Operatorga maslahat: qo‘ng‘iroq paytida yordam

Operator suhbat paytida savol oladi: «shu mahsulot omborda bormi», «bo‘lib to‘lash shartlari qanday». AI bu javoblarni sizning bilim bazangizdan topib beradi. Muhim shart: AI faqat siz bergan matn (narxlar, shartlar, FAQ) asosida javob beradi.

**Maslahat prompti:**

> Sen operator yordamchisisan. Quyida kompaniya bilim bazasi: [narxlar, shartlar, FAQ]. Mijoz savoli: [savol]. Faqat bazadagi ma’lumotdan foydalanib 2 jumlali javob ber. Agar bazada javob bo‘lmasa, «bazada yo‘q, rahbarga uzating» deb yoz. Narxni o‘zing to‘qima.

Operatorning kundalik ishi va skripti — [call markaz operatori kim](/blog/call-markaz-operatori-kim/) va [sotuv skripti](/blog/sotuv-skripti/).

## Avval chat: nega ovozdan oldin matn

Ovozli agent o‘zbek-rus tili, shovqin va tezlik tufayli xavfliroq. Chat esa soddaroq: mijoz matn yozadi, xato ko‘rinadi, javobni odam tezda tuzatadi. Shuning uchun tartib:

1. Eng ko‘p so‘raladigan 10 ta savolga Telegram/Instagram chatida avtomatik javob.
2. Murakkab savol va «odam bilan gaplashmoqchiman» — operatorga.
3. Qo‘ng‘iroqlarni matnga aylantirib, tahlil.
4. Eng oxirida — ovozli agent sinovi, oddiy mavzularda (ish vaqti, manzil).

Telegram orqali ariza yig‘ish — [Telegram bot orqali arizalar](/blog/telegram-bot-orqali-arizalar/).

## Level Marketing tajribasi: qo‘ng‘iroq — reklama natijasining yarmi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis, 30 dan ortiq brend va 200 dan ortiq loyiha, Meta reklama kabinetlarida 700 000 dollardan ko‘p byudjet. Reklama arizani keltiradi, sotuv esa telefonda hal bo‘ladi, shuning uchun qo‘ng‘iroq sifatini ham o‘zimiz kuzatamiz.

O‘z CRM’imizda AI yordamchi bor: u savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi. Bu qoidaning mantiqi oddiy: qo‘ng‘iroq qilinmagan lid ham yo‘qotilgan lid. Shuning uchun biz arizaga 30 daqiqa ichida javob berishni qoida qilganmiz. Sizning call markazingizga ham shu tartibda boshlang: avval qo‘ng‘iroq qilinmagan lidlarni toping, keyin sifatni baholang.

Ikkinchi kuzatuv — B2B va ishlab chiqarish sohasida: reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi taxminan $1,89 (taxminan 20 000 lid, 37 000 dollar atrofidagi byudjet). Bu sohada ko‘pincha forma o‘rniga «qo‘ng‘iroq qilish» tugmasi yaxshiroq ishlaydi, ya’ni telefon ishlovchi odamga bevosita tushadi. Demak, B2B’da call markaz tayyorgarligi reklama natijasiga to‘g‘ridan-to‘g‘ri ta’sir qiladi. Ulgurji asboblar bo‘yicha ochiq keysimiz: [TEH keysi: elektr asboblari ulgurjichisi onlayn savdoga chiqdi — $0,51 dan 18 661 ta murojaat](/blog/keys-teh-elektr-asboblar/).

Raqamlar — reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi, sotuv natijasi emas. Qo‘ng‘iroqlaringiz va reklamangizni birga ko‘rib chiqishimiz uchun [bepul audit arizasini qoldiring](/ariza/).

## Xarajat mantiqi: odam operator yoki AI

Shartli misol (raqamlar illyustrativ, o‘z raqamlaringizga almashtiring). Call markazga oyiga 3 000 ta kiruvchi qo‘ng‘iroq keladi, o‘rtacha suhbat 3 daqiqa. Jami: 3 000 × 3 = 9 000 daqiqa = 150 soat. Operator oyiga 160 soatdan taxminan 120 soatini suhbatga sarflaydi (qolgani kutish va yozuv).

| Ko‘rsatkich | Hozir | Chat va avtomatik javobdan keyin |
|---|---|---|
| Takroriy savollar (narx, manzil, ish vaqti) | 40% = 1 200 ta | chatga o‘tgan 50% = 600 ta |
| Operatorga qo‘ng‘iroq | 3 000 | 2 400 |
| Operator soati | 150 soat | 120 soat |
| Kerakli operator | 150 / 120 = 1,25 | 120 / 120 = 1,0 |

Agar bir operatorning oylik umumiy xarajati shartli 5 500 000 so‘m bo‘lsa, tejam 0,25 × 5 500 000 = 1 375 000 so‘m, undan AI xizmat narxi ayriladi. Xulosa: kichik hajmda AI operator odamni deyarli «almashtirmaydi» — tejash 1 ta ishchi o‘rnining bir qismi. Katta hajmda (kuniga yuzlab qo‘ng‘iroq) va tungi smenada hisob o‘zgaradi.

Sifat bahosining hisobi aniqroq: 150 soatlik qo‘ng‘iroqning 5 foizini tinglash = 7,5 soat. AI hammasini matnga aylantirib, past ball olgan 10 foizini (15 soat) tinglashga beradi: eshitiladigan hajm 2 baravar ko‘p, lekin 100 foiz qo‘ng‘iroq tekshiriladi. Xarajatlar umumiy ko‘rinishi — [AI xarajatlari](/blog/ai-xarajatlari/).

## AI’ga nimani topshirmaslik kerak

- **Shikoyat va nizo.** Ranjigan mijoz bilan gaplashishni odamga uzating.
- **To‘lov ma’lumotlari.** Karta raqami, kod va parollarni AI’ga yuborilgan matnga kiritmang.
- **Yakuniy narx va chegirma.** Narxni faqat odam yoki bazadagi tasdiqlangan ro‘yxat belgilaydi.
- **Rozilik va maxfiylik.** Qo‘ng‘iroq yozuvi va matn — shaxsga doir ma’lumot ([lex.uz, O‘RQ-547](https://lex.uz/docs/4396419)). Yozish haqida mijozni ogohlantiring, yozuvlarga kirishni cheklang.
- **Odamga uzatish yo‘li.** Har qanday avtomatik javobda mijoz «operator bilan bog‘lanish»ni tanlay olishi kerak.

## 2 haftalik boshlash rejasi

| Kun | Nima qilasiz |
|---|---|
| 1–2 | Barcha kiruvchi qo‘ng‘iroqlar va qo‘ng‘iroq qilinmagan lidlarni sanang |
| 3–5 | 50 ta yozuv bilan matnga aylantirish sinovini o‘tkazing |
| 6–7 | 6 mezonli QA shaklini yozing, 10 ta qo‘ng‘iroqni qo‘lda baholab, AI bahosi bilan solishtiring |
| 8–9 | Eng ko‘p 10 ta savol uchun bilim bazasi (narx, shart, manzil) tuzing |
| 10–11 | Chatda avtomatik javob sinovi, odamga uzatish tugmasi |
| 12–13 | Operatorlarga maslahat promptini sinash |
| 14 | Natijani hisoblang: javob tezligi, o‘tkazib yuborilgan lidlar, QA bali |

## Savol-javob

### AI operator nima?
Bu mijoz qo‘ng‘irog‘ida nutqni tushunib, javobni ovozga aylantiradigan dastur. O‘zbek-rus aralash nutqda uning sifatini o‘z yozuvlaringizda sinash kerak.

### AI operator odam operatorni almashtiradimi?
Takroriy oddiy savollarni qisman. Shikoyat, narx kelishuvi va murakkab sotuvda odam qoladi. Kichik hajmda tejash odatda 1 ishchi o‘rnining bir qismi.

### AI o‘zbekcha qo‘ng‘iroqni to‘g‘ri tushunadimi?
O‘zbekcha nutqni matnga o‘giradigan xizmatlar bor, lekin sifat audio tiniqligiga va aralash tilga bog‘liq. Ism, raqam va narxlarda xato bo‘lishi mumkin: 50 ta yozuvda sinab ko‘ring.

### AI qo‘ng‘iroqlarni tinglashni almashtiradimi?
Hammasini matnga aylantirib, past baholilarini ajratadi. Ammo past ballni odam tinglab tasdiqlashi kerak.

## Xulosa

Call markaz uchun AI eng ishonchli joyda — qo‘ng‘iroqni matnga o‘girish, sifat bahosi, operatorga maslahat va chatdagi takroriy savollar. Ovozli AI operatorni o‘zbek va rus nutqida o‘z yozuvlaringizda sinamay ishga tushirmang. Avval qo‘ng‘iroq qilinmagan lidlarni yo‘qotmang, keyin sifatni, eng oxirida avtomatikani qo‘shing. Reklama va qo‘ng‘iroq jarayoningizni Level Marketing’ning bepul auditida ko‘rib chiqamiz.

## Shu mavzuda yana

- [AI bilan qo‘ng‘iroq tahlili: sotuv bo‘limini nazorat qilish](/blog/ai-qongiroq-tahlili/)
- [Call markaz operatori: vazifalari, KPI va tayyor skript](/blog/call-markaz-operatori-kim/)
- [Sotuv menejeri uchun sun’iy intellekt: 6 vazifa va promptlar](/blog/sotuv-menejeri-uchun-suniy-intellekt/)
