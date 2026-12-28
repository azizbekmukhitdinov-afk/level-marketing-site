---
title: Loyiha menejeri uchun sun’iy intellekt: vazifalar va promptlar
description: Loyiha menejeri uchun sun’iy intellekt: pasport, reja, risk reestri va status hisobotni AI bilan qoralash tartibi, 6 ta tayyor prompt va 2 haftalik start rejasi.
date: 2026-12-11
slug: loyiha-menejeri-uchun-suniy-intellekt
type: article
tags: loyiha menejeri, sun’iy intellekt, risk reestri, status hisobot, prompt
key: loyiha-menejeri-uchun-suniy-intellekt
rubric: biznes
---

Loyiha menejeri uchun sun’iy intellekt — bu yozma ishni tezlashtiradigan yordamchi: pasport va reja qoralamasi, uchrashuv qaydlaridan vazifalar, risk reestri, status hisobot va mijozga xabar. Qaror, muddat va byudjet uchun javobgarlik esa menejerda qoladi: AI qoralama yozadi, siz tekshirib imzo qo‘yasiz.

## Loyiha menejeri uchun AI vositalari: qaysi tur nimaga yaraydi

Ko‘pchilik «AI vositasi» deganda bitta dastur nazarda tutadi. Aslida to‘rt tur bor va ular turli ishni bajaradi. Nomi emas, turi muhim: vositalar tez almashadi, vazifa esa o‘sha-o‘sha.

| Vazifa | Vosita turi | Inson nimani tekshiradi |
|---|---|---|
| Loyiha pasporti va reja qoralamasi | Chat-yordamchi (ChatGPT, Claude, Gemini turi) | Muddat, byudjet, mas’ullar haqiqiy ekanini |
| Uchrashuv qaydi → vazifalar | Transkripsiya + chat-yordamchi | Kim nimani va qachongacha olganini |
| Risk reestri | Chat-yordamchi | Ehtimol va ta’sir bahosini |
| Haftalik status hisobot | Chat-yordamchi + jadval | Raqamlar manba jadvaldan ekanini |
| Mijozga yangilanish xati | Chat-yordamchi | Ohang, va’da va muddatni |
| Vazifalarni avtomatik yaratish | Avtomatlashtirish (tracker ichidagi AI yoki Zapier turi) | Takroriy va noto‘g‘ri vazifalar yo‘qligini |

Umumiy tanishuv uchun [ChatGPT’dan foydalanish: tadbirkor uchun boshlang‘ich qo‘llanma](/blog/chatgpt-dan-foydalanish/) maqolasi yetadi. Narx va limitlar tez o‘zgargani uchun tarifni to‘lashdan oldin rasmiy sahifadan ko‘ring.

## Loyiha pasporti va rejani AI bilan qanday qoralash mumkin

Loyiha pasporti — loyihaning maqsadi, natijasi, muddati, byudjeti, mas’ullari va chegaralari yozilgan bir sahifa. Namuna va tushunchalar uchun [Loyiha menejeri kim: vazifalari va loyiha pasporti namunasi](/blog/loyiha-menejeri-kim/) maqolasini oching; bu yerda esa AI qismi.

Eng ko‘p xato — «veb-sayt loyihasi uchun reja yoz» deb so‘rash. Natija umumiy bo‘ladi. Chat-yordamchiga kontekst bering:

**Prompt 1 — pasport qoralamasi**

> Sen tajribali loyiha menejerisan. Loyiha: [nima qilinadi]. Mijoz: [soha, kompaniya hajmi]. Muddat: [sana]. Byudjet chegarasi: [so‘m]. Jamoa: [rollar]. Mijozdan nimani kutamiz: [materiallar]. Quyidagi bo‘limlar bilan bir sahifalik pasport yoz: maqsad, natija mezonlari, ishga kirmaydigan narsalar, bosqichlar, mas’ullar, asosiy risklar. Bilmagan narsangni o‘ylab topma, «aniqlashtirish kerak» deb yoz.

Oxirgi jumla muhim: u AI’ni bo‘sh joyni to‘qib to‘ldirishdan to‘xtatadi. Nega AI to‘qiydi va buni qanday ushlash kerakligini [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/) maqolasida yozganmiz.

**Prompt 2 — bosqichlarga bo‘lish**

> Quyidagi pasport asosida loyihani 5–7 bosqichga bo‘l. Har bosqich uchun: natija, taxminiy davomiylik (kunlarda), kimga bog‘liq, oldingi qaysi bosqich tugashi kerak. Jadval ko‘rinishida ber. Davomiylikni «taxminiy» deb belgila.

AI bergan davomiylik — o‘rtacha ko‘rsatkich, sizning jamoangizniki emas. O‘tgan o‘xshash loyiha bo‘yicha o‘zingiz tuzatasiz.

## Uchrashuv qaydlaridan vazifalar: AI bilan ishlash tartibi

Uchrashuvdan keyingi eng katta yo‘qotish — kelishuvlar kimdadir esda qolib, kimdadir qolmasligi. Transkripsiya xizmati matnni beradi, chat-yordamchi esa undan vazifalarni ajratadi. Ishtirokchilardan rozilik olish va protokol shabloni haqida [AI bilan uchrashuv qaydlari: protokol, rozilik va shablon](/blog/ai-bilan-uchrashuv-qaydlari/) maqolasida batafsil.

**Prompt 3 — qaydlardan vazifalar**

> Quyida uchrashuv matni. Undan faqat aytilgan narsalarni ol. Jadval tuz: vazifa | mas’ul | muddat | manba (matndagi jumla). Agar mas’ul yoki muddat aytilmagan bo‘lsa, «aytilmagan» deb yoz, o‘zing taxmin qilma. Oxirida ochiq savollar ro‘yxatini ber.

«Manba» ustuni tekshirishni 10 baravar tezlashtiradi: menejer jumlani ko‘rib, haqiqatan shunday aytilganini bir qarashda ko‘radi.

## Risk reestri va status hisobot

Risk reestri — loyiha ishdan chiqishi mumkin bo‘lgan joylar ro‘yxati: nima bo‘lishi mumkin, qanchalik ehtimol, ta’siri qanday, kim nima qiladi. AI bu yerda sizga o‘ylab ulgurmagan risklarni eslatadi; baholashni esa siz qilasiz.

**Prompt 4 — risk reestri**

> Loyiha: [qisqa tavsif]. Pasport quyida. 12 ta risk ro‘yxatini tuz. Har biri uchun: risk, belgisi (qanday bilamiz), ehtimol (past/o‘rta/yuqori), ta’sir (past/o‘rta/yuqori), oldini olish, agar yuz bersa nima qilamiz. Mijoz tomonidagi risklarni alohida ko‘rsat.

Shartli misol (veb-sayt loyihasi):

| Risk | Ehtimol | Ta’sir | Javob |
|---|---|---|---|
| Mijoz matn va rasmni kechiktiradi | Yuqori | Yuqori | Material topshirish sanasini shartnomaga yozish, 3 kunlik eslatma |
| Dizayner bandligi | O‘rta | O‘rta | Zaxira ijrochi nomini oldindan kelishish |
| Talablar yarmida o‘zgaradi | O‘rta | Yuqori | O‘zgarish so‘rovi tartibi: har o‘zgarish yozma va narxlangan |

**Prompt 5 — haftalik status hisobot**

> Quyida shu haftadagi vazifalar jadvali (bajarildi / jarayonda / kechikdi). Raqamlarni o‘zgartirma, faqat shu jadvaldan ol. Mijoz uchun 120 so‘zdan oshmaydigan status yoz: nima bajarildi, nima kechikmoqda va sababi, keyingi haftada nima, mijozdan nima kerak. Ohang: aniq va xotirjam.

Hisobot tuzilishi va qaysi raqamlar shart ekani haqida [Reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/) maqolasidan g‘oya olishingiz mumkin: prinsip bir xil — raqam manbadan, izoh matn qismi.

**Prompt 6 — mijozga qiyin xabar**

> Mijozga xabar yoz: [sabab] tufayli [bosqich] [necha] kunga kechikadi. Aybni jamoaga yoki mijozga yuklama. Yangi sana: [sana]. Mijozdan kerak: [nima]. Uch jumladan oshmasin.

## Shartli misol: bitta menejerning haftasi

Quyidagi hisob — shartli misol, sizning raqamlaringiz boshqacha bo‘ladi. Menejer bir vaqtda 4 ta loyihani yuritadi.

| Ish | Hozir (soat/hafta) | AI bilan (soat/hafta) |
|---|---|---|
| Uchrashuv qaydlari va vazifalar (6 uchrashuv) | 3 | 1,5 |
| Status hisobotlar (4 loyiha) | 2 | 1 |
| Mijozga xatlar va eslatmalar | 2 | 1,5 |
| Risk va reja yangilash | 1 | 1 |
| Jami | 8 | 5 |

Haftasiga 3 soat — oyiga taxminan 12 soat. Soatiga 40 000 so‘mlik ish vaqti deb hisoblasak, bu oyiga 480 000 so‘m. Tarif narxi bundan past bo‘lsa, foyda bor; lekin eng asosiysi pul emas, balki qaydlar bir kunda tarqatilishi va hech narsa «esdan chiqmasligi».

## Level Marketing tajribasi: loyihani tartibda ushlab turish

Level Marketing — Toshkentdagi marketing agentligi: 3 yillik tajriba, 25 dan ortiq mutaxassis (target, SMM, video, analitika), 200 dan ortiq loyiha. Loyiha boshqaruvi bizda tezkor ish bilan o‘lchanadi, chiroyli hujjat bilan emas.

Har loyihani 6 qadamda yuritamiz: brif va «A nuqta» → strategiya (reja va fakt) → kontent → ishga tushirish → optimallashtirish → hisobot va «B nuqta». «Reja va fakt» qadami AI qoralamasining eng yaxshi sinov joyi: reja matni tayyor bo‘lsa, haftalik fakt bilan solishtirish tez bo‘ladi.

Bizning amaliy qoidalarimiz, loyiha menejeriga ham tegishli:

- Oylik hisobotni mijoz ofisida shaxsan taqdim qilamiz. Shuning uchun hisobotdagi har raqamni o‘zimiz tekshiramiz: AI yozgan matn menejer ko‘zidan o‘tmay mijozga ketmaydi.
- Mutaxassislarning bonusi mijoz shartnomani uzaytirishiga bog‘liq. Bu loyihani «yopish» emas, natijaga olib borishni rag‘batlantiradi.
- Lidga 30 daqiqa ichida javob beramiz, Reels’ni 48 soatda ishlab chiqaramiz. Bunday muddatlar faqat vazifalar kim va qachongacha ekani aniq bo‘lganda ushlanadi: shuning uchun har uchrashuvdan keyin kelishuvlar yozma ro‘yxatga tushadi.
- O‘z CRM’imizda AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi. Qoida: AI eslatadi, qaror inson qo‘lida.

Bundan loyiha menejeri uchun uch xulosa chiqaramiz. Birinchi: hujjat shabloni bir marta tuziladi, AI esa uni har loyihada to‘ldirishga yordam beradi. Ikkinchi: har haftalik hisobotda raqam jadvaldan keladi, matn esa AI qoralamasidan. Uchinchi: mijoz bilan nozik gap hamisha insondan chiqadi.

Qaydlar va hisobotlarda avtomatlashtirish qayerdan boshlash kerakligini birga ko‘rib chiqmoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## AI’ga nimani topshirmaslik kerak

- **Muddat va narx bo‘yicha va’da.** AI taxmin beradi, va’da emas. Mijozga ketadigan sana — sizning javobgarligingiz.
- **Shaxsiy va maxfiy ma’lumot.** Xodim maoshi, mijoz shartnomasi, pasport ma’lumotlari — oddiy chatga yozilmaydi. Qoidalar: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).
- **Yakuniy risk bahosi.** AI ro‘yxatni to‘ldiradi, ammo sizning jamoangiz va mijozingizni bilmaydi.
- **Nizoli xabar.** Mijoz bilan ziddiyatli suhbatni qoralash mumkin, lekin yuborishdan oldin o‘zingiz o‘qing.

Kengroq ro‘yxat: [AI’ga nima topshirilmaydi: biznesdagi 7 ta qimmat xato](/blog/ai-ga-topshirmaslik-kerak/).

## 2 haftalik boshlash rejasi

1. **1–2-kun.** Bitta loyihani tanlang. Pasportni qo‘lda yozilgan variant bilan AI qoralamasini solishtiring (Prompt 1).
2. **3–5-kun.** Ikki uchrashuv qaydini Prompt 3 bilan jadvalga aylantiring; kim nimani olganini ishtirokchilar bilan tekshiring.
3. **6–8-kun.** Risk reestri (Prompt 4), mijoz bilan emas, jamoa ichida muhokama qiling.
4. **9–12-kun.** Status hisobotni Prompt 5 bilan yozib ko‘ring; har safar vaqtni o‘lchang.
5. **13–14-kun.** Natijani yozing: qaysi prompt vaqt tejadi, qaysi biri xato berdi. Ishlaganlarini umumiy hujjatga saqlang.

Prompt yozish tamoyillari uchun [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/) maqolasi yetarli.

## Savol-javob

### Loyiha menejeri uchun qaysi AI yaxshi?

Bitta «eng yaxshi» yo‘q. Boshlash uchun istalgan chat-yordamchi yetadi; keyin transkripsiya va tracker ichidagi AI qo‘shiladi. Tanlovda til (o‘zbek, rus) va ma’lumot xavfsizligi muhim.

### AI loyiha menejerini almashtiradimi?

Yozma qoralama ishini ko‘p qismini oladi, lekin kelishuv, ustuvorlikni belgilash va mijoz bilan ishonch — insonda. Menejer vaqti qaydlardan odamlarga o‘tadi.

### AI bergan muddatga ishonsa bo‘ladimi?

Yo‘q. Muddat sizning jamoangiz tezligidan va o‘tgan loyihalardan olinadi; AI faqat bosqichlarni unutmasligingizga yordam beradi.

### Loyiha menedjeri (menejer) uchun bepul variant bormi?

Ko‘p chat-yordamchilarda bepul tarif bor, lekin limit va maxfiylik shartlari boshqa. Mijoz ma’lumotini bepul tarifga kiritishdan oldin shartlarni o‘qing.

## Xulosa

Loyiha menejeri uchun AI — pasport, qayd, risk va hisobot kabi yozma ishlarda soatlar tejaydigan qoralamachi. Raqam manbadan olinadi, muddatni inson belgilaydi, maxfiy ma’lumot chatga tushmaydi. Ish jarayoningiz va hisobotlaringizni birga ko‘rib chiqishni istasangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Loyiha menejeri kim: vazifalari va loyiha pasporti namunasi](/blog/loyiha-menejeri-kim/)
- [AI bilan uchrashuv qaydlari: protokol, rozilik va shablon](/blog/ai-bilan-uchrashuv-qaydlari/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
