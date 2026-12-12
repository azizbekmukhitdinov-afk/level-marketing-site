---
title: Outlook nima: biznes pochta, kalendar va info@kompaniya.uz
description: Outlook nima, bepul Outlook.com va Microsoft 365 Business farqi, o‘z domenida pochta, qoidalar, shablonlar va SPF/DKIM sozlash ro‘yxati. Tayyor chek-list bilan.
date: 2026-12-13
slug: outlook-biznes-uchun
type: article
tags: outlook, biznes pochta, microsoft 365, korporativ pochta, kalendar
key: outlook-biznes-uchun
rubric: biznes
---

Outlook — Microsoft’ning pochta, kalendar va kontaktlar dasturi. U ikki shaklda uchraydi: bepul Outlook.com (shaxsiy manzil, masalan ism@outlook.com) va Microsoft 365 tarkibidagi biznes Outlook, unda pochta o‘z domeningizda ishlaydi (info@kompaniya.uz). Biznes uchun asosiy farq aynan shu manzil va jamoaviy boshqaruv.

## Outlook nima va uning ikki xil ko‘rinishi

Outlook deganda odamlar uchta narsani nazarda tutadi, shuning uchun avval ularni ajratib olamiz.

- **Outlook.com (Outlook mail)** — bepul veb-pochta. Microsoft yordam sahifasiga ko‘ra, Microsoft 365 obunasiz akkauntda pochta, kontakt va kalendar uchun 15 GB joy beriladi ([manba](https://support.microsoft.com/en-us/Outlook/storage-limits-in-outlook-com)).
- **Outlook ilovasi (kompyuter, telefon, veb)** — pochtani ochuvchi dastur. U Gmail, Yahoo, Yandex va boshqa pochtalarni ham ulay oladi, ya’ni pochtangiz Microsoft’da bo‘lishi shart emas.
- **Microsoft 365 Business tarkibidagi Outlook** — o‘z domeningizda pochta qutisi, umumiy kalendar, administrator paneli va xodimlarni qo‘shish-o‘chirish imkoniyati bilan.

Kompyuterdagi «yangi Outlook» (Windows uchun) va klassik Outlook ham bor. Ularning farqi interfeys va ba’zi qo‘shimchalarni qo‘llashda; kundalik ish uchun pochta, kalendar va qidiruv ikkalasida bor. Qaysi biri sizning versiyangizda ochilishini Microsoft’ning o‘z yangilanish sahifasidan tekshiring.

## Outlook login va Outlook sign in: qanday kiriladi

Outlook login — outlook.com yoki office.com orqali Microsoft akkaunt bilan kirish. Biznes akkaunt bilan ish manzili (ism@kompaniya.uz) va parol kiritiladi; tashkilot administratori ikki bosqichli tasdiqni yoqishi mumkin.

Amaliy qoidalar:

1. Xodim ketganda uning pochtasini o‘chirmang, avval boshqa xodimga yo‘naltiring (forwarding) yoki umumiy qutiga o‘tkazing, aks holda mijozlar yozuvlari yo‘qoladi.
2. Parolni umumiy Telegram guruhga yubormang; administrator har bir kishiga alohida akkaunt ochsin.
3. Ikki bosqichli tasdiqni hamma uchun yoqing: pochta qutisi — barcha servislarning «kaliti», chunki parolni tiklash xatlari shu yerga keladi.

## Nega info@kompaniya.uz bepul manzildan yaxshiroq

B2B savdoda birinchi xat ko‘pincha shartnoma yoki tender bilan bog‘liq bo‘ladi. Xaridor kompaniya xatni ochishdan oldin manzilga qaraydi. Domenli manzil quyidagilarni beradi:

- **Ishonch.** «kompaniya.uz» manzili «kompaniya2024@gmail.com»ga qaraganda tashkilotga o‘xshaydi; sayt va vizitka bilan mos keladi.
- **Nazorat.** Xodim ketsa, kirish huquqini administrator yopadi, xatlar kompaniyada qoladi.
- **Yetkazib berish.** O‘z domeningizdagi xatlar to‘g‘ri sozlangan SPF/DKIM bilan spamga kamroq tushadi (pastda chek-list).
- **Bir nechta rol manzili.** info@, sales@, hr@ — har biri alohida qutiga yoki umumiy qutiga ulanadi.

Bu qoida mijozlar xatlarini yig‘adigan saytingizga ham tegishli: saytdagi forma xabarlari info@ ga tushadi. Lid nima va unga qanday tez javob berish haqida [lid nima](/blog/lid-nima/) maqolasida yozganmiz.

## Outlook narxi: bepul va Microsoft 365 Business

Narxlar 2026-yil dekabr holatiga Microsoft’ning AQShdagi rasmiy sahifasi bo‘yicha keltirilgan; mintaqa, valyuta va soliqqa qarab o‘zgaradi, shuning uchun xarid oldidan o‘z mamlakatingiz uchun sahifani tekshiring ([Microsoft 365 biznes pochta tariflari](https://www.microsoft.com/en-us/microsoft-365/outlook/outlook-business-email-plans-and-pricing)). O‘zbekistondan to‘lov qabul qilinishi yoki hamkor orqali rasmiylashtirish mumkinligi rasmiy sahifada kafolatlanmaydi — bu masalani xarid qilishdan oldin Microsoft yoki rasmiy hamkor bilan aniqlang.

| Variant | Narxi (AQSh sahifasi) | Domenli pochta | Kimga mos |
|---|---|---|---|
| Outlook.com | bepul | yo‘q (outlook.com manzili) | yakka tadbirkor, boshlang‘ich bosqich |
| Microsoft 365 Business Basic | taxminan $6 / foydalanuvchi / oy, yillik to‘lov | ha | 2–50 kishilik jamoa |
| Exchange Online Plan 1 | taxminan $4 / foydalanuvchi / oy | ha, faqat pochta | faqat pochta kerak bo‘lsa |

## Outlook bilan ishlaydigan uchta amaliy usul

### 1. O‘z domenida korporativ pochta

Eng katta foyda shu. Domen kompaniya nomida ro‘yxatdan o‘tgan bo‘lishi, DNS yozuvlariga kira olishingiz kerak. Administrator markazida domen qo‘shiladi, Microsoft ko‘rsatgan MX, SPF va DKIM yozuvlari domen provayderingiz panelida kiritiladi. Rasmiy qo‘llanma: [DKIM sozlash (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dkim-configure).

### 2. Umumiy kalendar va mijozlarni yozish

Outlook kalendarida jamoa a’zolarining bandligi ko‘rinadi, uchrashuv taklifi yuboriladi. Microsoft 365 ba’zi rejalarida onlayn yozilish sahifasi (Bookings) ham bor; qaysi rejaga kirishini xarid oldidan rasmiy sahifadan tekshiring. Agar jamoa Google bilan ishlasa, taqqoslash uchun [Google Calendar biznes uchun](/blog/google-calendar-biznes-uchun/) maqolasini ko‘ring, videouchrashuvlar uchun esa [Microsoft Teams haqida maqola](/blog/microsoft-teams-biznes-uchun/) bor.

### 3. Qoidalar va shablonlar bilan kiruvchi so‘rovlarni saralash

Qoida (rule) — «agar xat shunday bo‘lsa, shunday qil» degan avtomatik buyruq. Shablon — tayyor javob matni. Ikkalasi birgalikda kiruvchi so‘rovlar bilan ishlashni tartibga soladi.

Namuna sozlama (shartli):

- Qoida 1: mavzusida «narx» yoki «prays» so‘zi bo‘lgan xatlar → «Narx so‘rovi» papkasiga va qizil kategoriya.
- Qoida 2: saytdagi forma xabarlari (jo‘natuvchi forma@kompaniya.uz) → «Yangi lidlar» papkasi.
- Shablon: «Assalomu alaykum! So‘rovingiz uchun rahmat. Narx va muddat bo‘yicha 30 daqiqa ichida javob beramiz. Qulay vaqt: [vaqt]».

## Level Marketing tajribasi: pochta va tezkor javob bir-biriga bog‘liq

Biz Toshkentdagi marketing agentligimiz: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis, 50 dan ortiq loyiha va Meta kabinetlarida $600 000 dan ortiq reklama byudjeti boshqarganmiz. Shu tajribadan bitta aniq xulosa: reklama lidni olib keladi, lekin lid birinchi javobga qarab «issiq» yoki «sovuq» bo‘ladi. Shuning uchun lid xabari tushadigan manzil va uni kuzatuvchi odam reklamaning o‘zi kabi muhim.

Bizning ichki qoidamiz — lidga 30 daqiqa ichida javob berish. Pochta bu qoidaga qanday bog‘lanadi: forma xabari ulashilgan umumiy qutiga tushsa va telefonda bildirishnoma yoqilgan bo‘lsa, javob muddati qisqaradi; xabar bitta xodimning shaxsiy Gmail’ida qolib ketsa, u ta’tilga chiqqanda lid yo‘qoladi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi sohaga qarab farq qiladi (Meta lid-forma reklamasi, 2026-yil noyabrgacha):

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Ko‘chmas mulk va qurilish | $2,02 |
| Mebel va interyer | $4,39 |

Bu reklama raqamlari, sotuv emas. Mebel yoki B2B’da bitta lid $2–4 tursa, uning javobsiz qolishi ko‘proq pul yoqish demakdir. B2B’da qo‘ng‘iroq tugmasi ko‘pincha formadan yaxshiroq ishlaydi, shunda xat qutisi faqat rasmiy yozishmalar uchun qoladi. B2B tajribamiz bilan [ulgurji asboblar keysi](/blog/keys-teh-elektr-asboblar/) bilan tanishishingiz mumkin.

Bizda yana bir qoida: oylik hisobotni mijoz ofisida shaxsan taqdim etamiz. Xuddi shunday, jamoangizda ham «kim qaysi xatga javob beradi» aniq bo‘lsa, savdo uzilmaydi. Reklamangiz va lid yo‘lini bepul audit qilishimiz mumkin: [ariza qoldiring](/ariza/).

## Outlook va Copilot: nima tasdiqlangan

Microsoft rasmiy sahifasiga ko‘ra, Copilot Chat mos Microsoft 365 obunasi bo‘lgan Entra akkauntlari uchun qo‘shimcha to‘lovsiz mavjud, lekin Basic’da u cheklangan. To‘liq Microsoft 365 Copilot esa pullik qo‘shimcha (AQSh sahifasida Business varianti taxminan $18 / foydalanuvchi / oydan). Outlook ichida xat qoralamasini yozish yoki uzun yozishmani qisqartirish aynan shu pullik Copilot bilan bog‘liq; o‘zbek tilidagi so‘rovlarda sifatini o‘zingiz sinab baholang. Batafsil: [Microsoft Copilot biznes uchun](/blog/copilot-dan-foydalanish/).

Bepul varianti: Outlook matnini ChatGPT, Claude yoki Gemini’ga ko‘chirib qisqartirtirish mumkin. Maxfiylik qoidasi: mijoz telefon raqami, shartnoma summasi va parol bo‘lgan xatni tashqi AI’ga qo‘ymang; kerak bo‘lsa, ismlar va summalarni almashtirib yuboring.

## Outlook yoki Gmail: neytral taqqoslash

| Mezon | Outlook / Microsoft 365 | Google Workspace (Gmail) | Yandex 360 |
|---|---|---|---|
| Domenli pochta | ha, pullik reja | ha, pullik reja | ha, pullik reja |
| Bepul shaxsiy pochta | Outlook.com | Gmail | Yandex pochta |
| Ofis hujjatlari bilan bog‘lanish | Word, Excel | Docs, Sheets | Yandex hujjatlar |
| Narx va xarid | rasmiy sahifada | rasmiy sahifada | rasmiy sahifada |
| O‘zbekistondan to‘lov | tekshirish kerak | tekshirish kerak | tekshirish kerak |

Tanlash qoidasi: jamoa Word/Excel/Teams bilan ishlasa — Outlook; Google hujjatlarida ishlasa — Gmail; hammasi qanday bo‘lsa ham eng muhimi — pochta o‘z domeningizda bo‘lishi.

## Hisoblash: 5 kishilik jamoa uchun narx (shartli misol)

Shartli misol: 5 xodim, Business Basic taxminan $6/oy. Shartli kurs — 1 USD = 12 500 so‘m.

- Oyiga: 5 × $6 = $30 ≈ 375 000 so‘m.
- Yiliga: $360 ≈ 4 500 000 so‘m.

Taqqoslash: B2B savdoda o‘rtacha buyurtma 8 000 000 so‘m deb faraz qilsak (shartli), yiliga bitta yo‘qotilgan buyurtma pochta xarajatining deyarli ikki barobariga teng. Domenli pochta va yaxshi sozlangan SPF/DKIM yetkazib berishni yaxshilaydi, lekin bu «kafolat» emas; natijani o‘z xatlaringiz bo‘yicha kuzating. Konversiyani qanday o‘lchash haqida: [konversiya nima](/blog/konversiya-nima/).

## Sozlash chek-listi: SPF, DKIM, DMARC

1. Domen sizning nomingizda ro‘yxatdan o‘tganini va DNS’ga kirishni tekshiring.
2. Microsoft 365 administrator markazida domenni qo‘shing va tasdiqlang.
3. MX yozuvini Microsoft ko‘rsatganiga o‘zgartiring (eski pochta ishlamay qolmasligi uchun avval nusxa saqlang).
4. SPF yozuvi bitta bo‘lsin; ikkita SPF yozuvi xato hisoblanadi.
5. DKIM’ni yoqing va yozuvlarni DNS’ga kiriting.
6. DMARC yozuvini «none» rejimida qo‘shib, hisobotlarni kuzating, keyin qat’iylashtiring.
7. Ikki bosqichli tasdiqni yoqing va test xatini boshqa provayderga (Gmail, Yandex) yuborib spam papkasini tekshiring.

## Savol-javob

### Outlook bepulmi?

Outlook.com va brauzerdagi veb-pochta bepul. O‘z domeningizdagi pochta (info@kompaniya.uz) pullik rejani talab qiladi. Narxlar rasmiy sahifada o‘zgarib turadi.

### Outlook va Gmail’ni bir vaqtda ishlatsa bo‘ladimi?

Ha. Outlook ilovasiga Gmail akkauntini ham ulash mumkin, shunda ikkala pochta bir oynada ko‘rinadi. Lekin korporativ xatlar uchun alohida, o‘z domeningizdagi manzilni asosiy qiling.

### Outlook yuklab olish kerakmi?

Majburiy emas: veb-versiya brauzerda ishlaydi. Kompyuter dasturi oflayn rejim va katta fayllar bilan qulayroq; Windows’da u Microsoft’ning rasmiy do‘konidan yoki Microsoft 365 hisobingizdan o‘rnatiladi.

### Xodim ketsa, xatlar nima bo‘ladi?

Administrator qutini boshqa xodimga biriktirishi yoki arxivlashi mumkin. O‘chirishdan oldin yozishmalarni saqlab qoling.

## Xulosa

Outlook uchun asosiy qaror — pochtani o‘z domeningizga o‘tkazish va SPF/DKIM’ni sozlash; bepul manzildan keyingi eng arzon ishonch ko‘rsatkichi. Reklama, forma va pochta bir zanjir ekanini unutmang. Zanjirning qayeri uzilayotganini ko‘rmoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Microsoft Teams nima: bepul tarif, narxi va ish chatlari qoidasi](/blog/microsoft-teams-biznes-uchun/)
- [Google Calendar biznes uchun: onlayn yozilish sahifasi va jamoa](/blog/google-calendar-biznes-uchun/)
- [Microsoft Copilot biznes uchun: Word, Excel, Outlook va Teams](/blog/copilot-dan-foydalanish/)
