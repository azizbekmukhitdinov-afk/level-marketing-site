---
title: AI rekruter nima: nima qiladi, kimga kerak va xavflari
description: AI rekruter nima, rezyume saralash va chat-intervyu botlari nimani qiladi, kichik kompaniyaga qachon kerak. Tanlash jadvali, tayyor prompt va ma’lumot qoidalari.
date: 2026-12-11
slug: ai-rekruter
type: article
tags: AI rekruter, rezyume saralash, HR, xodim tanlash, sun’iy intellekt
key: ai-rekruter
rubric: biznes
---

AI rekruter — bu nomzodlar bilan ishlashning takrorlanadigan qismini bajaradigan dastur: rezyumeni o‘qib saralaydi, chat yoki ovozli bot orqali dastlabki savollar beradi, suhbat vaqtini kelishadi. U odam o‘rnida ishga qabul qilmaydi: kimni olish haqidagi qaror va mas’uliyat rahbarda qoladi. Kichik kompaniyaga ko‘pincha tayyor mahsulot emas, prompt va jadval yetarli.

## AI rekruter turlari: qaysi vazifani qaysi tur bajaradi

«AI rekruter» deb odatda to‘rt xil narsani atashadi. Ularni aralashtirmaslik muhim, chunki narxi, xavfi va foydasi har xil.

| Tur | Nima qiladi | Qayerda foydali | Odam nimani tekshiradi |
|---|---|---|---|
| Rezyume saralash | Rezyumeni mezonlarga solishtiradi, ball qo‘yadi | Yuzlab ariza kelganda | Rad etilganlar ro‘yxatidan tanlama |
| Chat-bot (Telegram, sayt) | Dastlabki 5–7 savolni so‘raydi, javoblarni jadvalga yozadi | Ommaviy yollash, savollar bir xil | Javoblarning to‘g‘riligi, g‘alati holatlar |
| Ovozli bot | Nomzodga qo‘ng‘iroq qilib qisqa so‘rov o‘tkazadi | Call-markaz, kuryer, sotuvchi | Yozuvni tinglash, o‘zbek va rus aralashuvi |
| Rejalashtiruvchi | Suhbat vaqtini kelishadi, eslatma yuboradi | Har qanday hajmda | Vaqt to‘qnashuvi |

Ovozli botda ehtiyot bo‘ling: ovozli bot o‘zbek va rus tilidagi aralash nutqni, shevani va telefon shovqinini har doim ham to‘g‘ri tushunmaydi. Sotib olishdan oldin o‘z nomzodlaringizning real yozuvlarida sinab ko‘ring.

## AI rekruter nima qiladi va nimani qilmaydi

AI rekruter nima qiladi? U hajmni oladi: 200 ta rezyumeni bir tomonda o‘qiydi, har bir nomzodga bir xil savol beradi, hech kimni javobsiz qoldirmaydi. Bu uning kuchli tomoni — izchillik va tezlik.

Nimani qilmaydi:

- nomzodning motivatsiyasi va jamoaga mosligini ishonchli baholamaydi — u matn va javoblarga qaraydi, odamga emas;
- rezyumedagi yolg‘onni o‘zi topmaydi; u yozilganini o‘qiydi;
- ish haqi va shartlar bo‘yicha kelishuvni yakunlamaydi;
- kimni olishni hal qilmaydi. Bu qaror va uning oqibati sizda.

Shu sababli yaxshi model oddiy: AI ro‘yxatni qisqartiradi, odam ro‘yxatdan tanlaydi. «AI hammasini o‘zi hal qiladi» degan va’da — sotuvchining gapi, amaliy qoida emas. Umumiy fikr uchun [AI bilan xodim tanlash](/blog/ai-bilan-xodim-tanlash/) maqolasini ham o‘qing.

## Kichik kompaniyaga AI rekruter kerakmi

Qaror jadvali sodda. Asosiy savol — oyiga nechta nomzod bilan ishlaysiz va ularning savollari qanchalik bir xil.

| Vaziyat | Nima yetarli |
|---|---|
| Oyiga 1–2 vakansiya, 10–30 ta ariza | ChatGPT yoki o‘xshash yordamchi + Google Sheets jadvali |
| Oyiga 3–5 vakansiya, 30–100 ta ariza | Prompt + jadval + Telegram’da savollar formasi |
| Ommaviy yollash: bir vaqtda 10+ o‘rin, 150+ ariza | Chat-bot yoki saralash mahsuloti ko‘rib chiqiladi |
| Call-markaz, kuryerlar, mavsumiy xodimlar | Chat-bot + rejalashtiruvchi, qo‘ng‘iroq qismi inson |

**Shartli misol (taxminiy raqamlar).** Savdo kompaniyasi 12 ta sotuvchi yollaydi, 240 ta ariza keldi. Rezyumeni qo‘lda ko‘rish o‘rtacha 3 daqiqa: 240 × 3 = 720 daqiqa, ya’ni 12 soat. Prompt bilan dastlabki saralashda 240 ta rezyumeni jadvalga solish va natijani ko‘zdan kechirish taxminan 2 soat oladi, shundan so‘ng 60 ta nomzod qoladi. Qo‘shimcha 20 ta rad etilgan rezyumeni qo‘lda tekshirish — yana 1 soat. Jami 3 soat: 12 soat o‘rniga, ya’ni 9 soat tejaladi. Undan ham muhimi, ariza kelgan kuni javob olgan nomzod boshqa joyga ketib qolmaydi.

Bu hisobda mahsulotning o‘zi kerak emas edi. Mahsulot 150+ ariza va qaytariluvchi vakansiyalarda o‘zini oqlaydi, chunki sozlash vaqti ko‘p suhbatga bo‘linadi.

## Prompt + jadval: mahsulotsiz AI rekruter

Mahsulot sotib olmasdan boshlash uchun mezonlarni yozing va rezyumeni saralashni AI’ga bering. Mana nusxa ko‘chirish uchun prompt:

```
Sen HR yordamchisisan. Vakansiya: [lavozim]. Majburiy mezonlar: [3–4 ta, masalan: 1 yil sotuv tajribasi, o‘zbek va rus tili, Toshkentda yashash]. Qo‘shimcha afzallik: [2 ta]. 
Quyidagi rezyumeni o‘qi va jadval qilib javob ber: ism YO‘Q (faqat nomer [N]), har bir majburiy mezon uchun «ha / yo‘q / aniq emas» va rezyumedagi tasdiqlovchi jumla, so‘ng 1 qatorda xulosa. 
Yosh, jins, oilaviy holat, millat, rasmga qarab xulosa chiqarma. Rezyumeda yo‘q narsani taxmin qilma — «aniq emas» deb yoz.
Rezyume: [matn]
```

Muhim jihatlar: ism va aloqa ma’lumotini matndan olib tashlang (nomer bilan almashtiring), AI’dan jumlani keltirishni so‘rang — shunda tekshirish oson, va «aniq emas» opsiyasini bering, aks holda model bo‘shliqni o‘zi to‘ldiradi. Prompt yozish bo‘yicha batafsil: [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/), tayyor to‘plam: [HR uchun promptlar](/blog/hr-uchun-promptlar/).

## Level Marketing tajribasi: hajm, tezlik va tekshiruv

Level Marketing — Toshkentdagi marketing agentligi, 3 yil bozorda; 25 dan ortiq mutaxassis ishlaydi, 200 dan ortiq loyiha va 700 000 dollardan ko‘p reklama byudjeti bilan ishlaganmiz. Reklama arizalari bilan ishimizdagi uchta fakt yollash uchun uchta maslahat beradi.

Birinchi qoida — tezlik. Reklama arizasiga biz 30 daqiqa ichida javob beramiz, chunki kechikkan lid sovib ketadi. Nomzod ham xuddi shunday: vakansiyaga ariza qoldirgan odam bir necha joyga yozadi, birinchi javob bergan kompaniya ustun bo‘ladi. Shuning uchun AI rekruterning eng foydali qismi ko‘pincha «saralash» emas, «hech kim javobsiz qolmasin»: avtomatik qabul xabari va aniq muddat.

Ikkinchi qoida — nazorat. O‘zimizning CRM’da AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlar haqida eslatadi. Nomzodlar oqimida ham shu mantiqni tavsiya qilamiz: bot «jim qolgan» nomzodlarni eslatsin, qaror esa odamda qolsin.

Uchinchisi — ma’lumot bilan ishlash. Biz o‘z reklamamizning taxminan 3 000 ta videosini matnga aylantirib, hook rate, hold rate va lid narxini solishtirganmiz. Ko‘p sonli rezyume uchun ham shunga o‘xshash tartibni tavsiya qilamiz: avval matn, keyin ko‘rsatkich, so‘ng odamning xulosasi. AI birinchi o‘qishni qiladi, siz esa tanlamani qo‘lda ko‘rasiz va jadvaldagi har bir «yo‘q»ni bir marta asosli tekshirasiz.

| Qoida | Bizda, reklamada | Yollash uchun maslahat |
|---|---|---|
| Javob muddati | Lidga 30 daqiqa | Nomzodga 1 ish kuni |
| Eslatma | CRM’dagi AI yordamchi: qo‘ng‘iroqsiz lidlar | Bot: javobsiz qolgan nomzodlar |
| Sifat tekshiruvi | CRM’dagi AI yordamchi: sotuv qo‘ng‘iroqlari | Rahbar: AI rad etganlardan tanlama |

Sizda ham ariza oqimi bor-u, uni tartiblash qiyin bo‘lsa, bepul auditga [ariza qoldiring](/ariza/): jarayonni birga ko‘rib chiqamiz.

## Xolislik, rozilik va shaxsiy ma’lumotlar

Rezyume — shaxsiy ma’lumot. O‘zbekistonning «Shaxsga doir ma’lumotlar to‘g‘risida»gi qonuni (LRU-547, 2019-yil 2-iyul) ma’lumotni qayta ishlashga rozilikni va avtomatlashtirilgan qaror bo‘yicha qoidalarni belgilaydi: 24-moddaga ko‘ra, faqat avtomatik qayta ishlashga asoslangan va huquqiy oqibat keltiradigan qarorga qarshi bo‘lish huquqi bor, istisnolar — yozma rozilik, shartnoma yoki qonun ([lex.uz](https://lex.uz/docs/4831939)). Amaliy xulosa: AI «rad etdi» desa, bu yakuniy qaror bo‘lmasin; odam ko‘rib chiqsin va nomzod buni bilsin.

Yevropa Ittifoqining AI to‘g‘risidagi Qonuni (Regulation 2024/1689) Ilova III bo‘yicha arizalarni tahlil qilish, filtrlash va nomzodni baholash uchun AI’ni yuqori xavfli deb hisoblaydi ([Annex III](https://artificialintelligenceact.eu/annex/3/)). O‘zbekistonda bunday alohida qoida yo‘q, lekin xalqaro talab shuni ko‘rsatadi: bu sohada ehtiyotkorlik odatiy me’yor. Qonun talablarini o‘z yuristingiz bilan tekshiring.

Xolislik uchun: mezonlarni oldindan yozing; yosh, jins, oilaviy holat va rasm bo‘yicha saralashni taqiqlang; rad etilganlardan tanlamani qo‘lda ko‘ring. Ma’lumotni qaysi tarifda yuborish haqida — [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## Nomzod tajribasi: bot suhbatni buzmasligi uchun

Ish qidirayotgan odam botga javob yozishga tayyor, agar buning evaziga tez va tushunarli javob olsa. Aks holda u bot oldida tashlab ketadi.

Nomzodga botdan gaplashayotgani aytilsin. Savollar 5–7 tadan oshmasin. «Raqam bosing» o‘rniga oddiy so‘roq bering. Bot natijani qachon aytishini yozsin («2 ish kuni ichida»). Va inson bilan bog‘lanish yo‘lini qoldiring — telefon yoki Telegram.

## Mahsulot sotib olishdan oldin 8 savol

1. Nomzod ma’lumoti qayerda saqlanadi va qancha vaqt?
2. O‘zbek tilidagi rezyume va ovozni sinab ko‘rish mumkinmi?
3. Rad etilgan nomzodning sababini ko‘rsatadimi?
4. Mezonlarni o‘zim o‘zgartira olamanmi?
5. Ma’lumot modelni o‘qitishga ishlatiladimi?
6. Sinov davri va bekor qilish shartlari qanday?
7. Telegram va CRM bilan ulanadimi?
8. O‘zbekistonda ishlashi tasdiqlanganmi (to‘lov, til, qo‘llab-quvvatlash)?

Bu savollarga yozma javob bermasa, uni ishonchli deb hisoblamang. Mahsulot nomlarini bu yerda ataylab keltirmaymiz: narx va imkoniyat tez o‘zgaradi, uni sotuvchining rasmiy saytidan tekshiring.

## Savol-javob

### AI rekruter nima va «ii rekruter» degani nima?

Bu rezyumeni saralaydigan, nomzodga savol beradigan va suhbat vaqtini kelishadigan dastur yoki yordamchi. U ro‘yxatni qisqartiradi, ammo ishga olish qarorini qabul qilmaydi.

### HR xodimlar uchun AI nima qiladi?

Kadrlar bo‘limi xodimi uchun AI vakansiya matni, rezyume saralash, savollar ro‘yxati va adaptatsiya hujjatlarini tezlashtiradi. Batafsil: [HR uchun sun’iy intellekt](/blog/hr-uchun-suniy-intellekt/).

### Vakansiya uchun neyrotarmoq nima yozadi?

Neyrotarmoq vakansiya matni, mezonlar va intervyu savollarining qoralamasini beradi. Ish haqi va shartlarni o‘zingiz kiriting, matnni ishga qo‘yishdan oldin o‘qib chiqing.

### AI HR’ni almashtiradimi?

Yo‘q, vazifalarning bir qismini oladi: saralash, rejalashtirish. Suhbat, nizo, shartlar kelishuvi va mas’uliyat odamda qoladi. Mavzu bo‘yicha alohida maqola: [AI HR’ni almashtiradimi](/blog/ai-hr-ni-almashtiradimi/).

## Xulosa

AI rekruter kichik biznes uchun sehrli tugma emas: bu hajmni kamaytiruvchi vosita. Oyiga bir-ikki vakansiya bo‘lsa, prompt va jadval yetadi; ommaviy yollashda chat-bot va rejalashtiruvchi foyda beradi. Har holda qaror odamda, ma’lumot himoyalangan va nomzod javobsiz qolmaydi. Marketing orqali ham ariza oqimini tartibga solmoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [AI bilan xodim tanlash: vakansiya, saralash va yakuniy qaror](/blog/ai-bilan-xodim-tanlash/)
- [HR uchun sun’iy intellekt: 6 vazifa va 8 ta tayyor prompt](/blog/hr-uchun-suniy-intellekt/)
- [HR uchun promptlar: 22 ta tayyor prompt va tekshiruv](/blog/hr-uchun-promptlar/)
