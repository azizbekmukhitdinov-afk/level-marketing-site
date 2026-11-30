---
title: Telegram admin huquqlari: kimga qaysi huquqni berish kerak
description: Telegram kanal va guruhda admin huquqlarini taqsimlash: post, tahrir, o‘chirish, admin qo‘shish, anonimlik, xodim ketganda nima qilish va egalikni o‘tkazish shartlari.
date: 2026-12-01
slug: telegram-admin-huquqlari
type: article
tags: telegram, xavfsizlik, kanal boshqaruvi, jamoa
key: telegram-admin-huquqlari
rubric: biznes
---

Biznesning Telegram kanali odatda bir necha kishi qo‘lida bo‘ladi: SMM menejer, sotuv bo‘limi, dizayner, ba’zan agentlik. Muammo shundaki, ko‘pchilik yangi xodimga «hamma narsani yoqib» beradi, keyin esa u ishdan ketganda kanalda kim nima qila olishini hech kim bilmaydi. Bu maqolada qaysi rolga qaysi huquq kerakligi, xodim ketganda qanday tozalash va egalikni o‘tkazish qoidalarini ko‘rib chiqamiz.

## Nega admin huquqlari biznes uchun muhim

Kanal — bu pulga sotib olingan aktiv. Shartli misol: kanalda 18 000 obunachi bor va har bir obunachi reklama orqali o‘rtacha 3 000 so‘mga tushgan. Demak, kanalni qayta yig‘ish 54 mln so‘m turadi. Agar «Admin qo‘shish» huquqi bor xodim xafa bo‘lib ketsa yoki uning akkaunti buzilsa, u boshqa adminlarni olib tashlashi, postlarni o‘chirishi yoki kanal nomini o‘zgartirishi mumkin. Shuning uchun huquqlar «ishonch» emas, balki vazifa bo‘yicha beriladi.

Akkauntlarning o‘zini qanday himoya qilish haqida [biznes akkaunt xavfsizligi](/blog/biznes-akkaunt-xavfsizligi/) maqolasida yozganmiz. Bu yerda esa kanal ichidagi rollar haqida gap boradi.

## Huquqlar qayerda sozlanadi

Kanal yoki guruh nomiga bosing → «Tahrirlash» (qalam belgisi) → «Administratorlar» → «Admin qo‘shish». Kerakli odamni tanlaganingizdan so‘ng huquqlar ro‘yxati chiqadi va har birini alohida yoqish yoki o‘chirish mumkin. Ilova versiyasiga qarab menyu nomlari biroz farq qilishi mumkin, shuning uchun ilovangizdagi so‘zlarga qarang.

Telegram’ning [Bot API hujjatida](https://core.telegram.org/bots/api#chatadministratorrights) admin huquqlarining to‘liq ro‘yxati bor. Asosiylari:

- **Xabar yuborish** (faqat kanalda) — post joylash va kanal statistikasini ko‘rish.
- **Boshqalar xabarini tahrirlash** (kanalda) — boshqa adminlar postini o‘zgartirish va qadash.
- **Boshqalar xabarini o‘chirish.**
- **Kanal ma’lumotini o‘zgartirish** — nom, rasm, tavsif va boshqa sozlamalar.
- **Havola orqali taklif qilish** — taklif havolalarini yaratish.
- **Storis joylash, tahrirlash, o‘chirish.**
- **Efirlarni boshqarish** (video chat va jonli efir).
- **Yangi admin qo‘shish** — o‘z huquqlarining bir qismini boshqalarga berish.
- **Anonim qolish** (guruhlarda) — admin xabarlari uning nomi bilan emas, guruh nomidan chiqadi.
- Guruhlarda qo‘shimcha: **foydalanuvchilarni cheklash/bloklash**, **xabar qadash**, **mavzularni boshqarish**.

Muhim nuance: Bot API hujjatiga ko‘ra, har qanday admin huquqi «chatni boshqarish» huquqini ham o‘z ichiga oladi: hodisalar jurnalini ko‘rish, yashirin a’zolarni ko‘rish va hokazo. Ya’ni hatto eng kichik huquq bergan odam ham ba’zi ichki ma’lumotlarni ko‘radi.

## Rollar bo‘yicha huquqlar jadvali

Quyidagi jadval — kichik va o‘rta biznes uchun boshlang‘ich nuqta. Uni o‘z jamoangizga moslang.

| Rol | Post | Tahrir (boshqalar) | O‘chirish | Ma’lumot | Taklif havolasi | Admin qo‘shish |
|---|---|---|---|---|---|---|
| Egasi (asoschi) | ha | ha | ha | ha | ha | ha |
| Zaxira admin (ikkinchi rahbar) | ha | ha | ha | ha | ha | ha |
| SMM menejer | ha | ha | yo‘q | yo‘q | ha | yo‘q |
| Kopirayter / dizayner | ha | yo‘q | yo‘q | yo‘q | yo‘q | yo‘q |
| Sotuv menejeri (izohlar guruhida) | yo‘q | yo‘q | ha (guruhda) | yo‘q | yo‘q | yo‘q |
| Bot (tugmali post, rejalash) | ha | ha | kerak bo‘lsa | yo‘q | kerak bo‘lsa | yo‘q |
| Agentlik | ha | ha | kelishuv bo‘yicha | yo‘q | ha | yo‘q |

Qoida oddiy: «Admin qo‘shish» va «Kanal ma’lumotini o‘zgartirish» huquqlari faqat egasi va bitta zaxira odamda bo‘ladi. Agentlikka ham bu huquqlar shart emas: post joylash, tahrirlash va havola yaratish yetarli.

Bot uchun ham shu mantiq: unga faqat ishi uchun kerak bo‘lgan huquqni bering. Masalan, [tugmali post](/blog/kanalda-tugmali-post/) joylovchi botga post yuborish va tahrir huquqi kifoya.

## Anonim admin va imzo: qachon kerak

Guruhda «Anonim qolish» yoqilsa, admin yozgan xabar guruh nomidan ko‘rinadi. Bu rasmiy e’lonlar uchun qulay, lekin sotuvda zararli: mijoz qaysi menejer bilan gaplashayotganini bilmaydi va keyin uni topa olmaydi. Izohlarda savollarga javob beradigan sotuv menejerlari ochiq nom bilan ishlagani yaxshi.

Kanalda esa teskari holat: postlar sukut bo‘yicha kanal nomidan chiqadi. Sozlamalarda «Imzo qo‘yish» funksiyasini yoqsangiz, har bir post ostida muallif ismi ko‘rinadi. Bu ichki nazorat uchun foydali: kim qaysi postni joylagani darhol ko‘rinadi. Mijozlar uchun esa ba’zan ortiqcha — qaroringizni brendingizga qarab qiling.

## Hodisalar jurnali: kim nima qildi

Guruh va kanallarda «So‘nggi amallar» (Recent Actions) bo‘limi bor. [Telegram FAQ](https://telegram.org/faq) ma’lumotiga ko‘ra, u oxirgi 48 soat ichida chatda nima bo‘lganini ko‘rsatadi: kim postni o‘chirdi, kim admin qo‘shdi, kim nomni o‘zgartirdi.

48 soat — qisqa muddat. Shuning uchun:

- Har kuni yoki kamida har ikki kunda jurnalga qarash egasi yoki zaxira adminning vazifasi bo‘lsin.
- Muhim o‘zgarish (nom, rasm, havolalar, adminlar ro‘yxati) bo‘lsa, skrinshot olib, ichki chatga saqlang.
- Postlar arxivini alohida saqlang: o‘chirilgan postni jurnaldan ko‘rish mumkin, lekin 48 soatdan keyin bu imkoniyat yo‘qoladi.

Kanal ko‘rsatkichlarini kuzatish haqida [Telegram kanal statistikasi](/blog/telegram-kanal-statistikasi/) maqolasiga qarang.

## Xodim ketganda: 7 qadamli tozalash

Ko‘p kompaniyalar xodim ketganidan keyin oylar o‘tib ham uni admin sifatida qoldiradi. Quyidagi ro‘yxatni oxirgi ish kunida bajaring:

1. Adminlar ro‘yxatidan uni olib tashlang (Tahrirlash → Administratorlar → ism → «Adminlikdan olish»).
2. U yaratgan taklif havolalarini tekshiring va keraksizlarini bekor qiling. Ular manba hisobi uchun ishlatilgan bo‘lsa, yangi havola yarating.
3. U qo‘shgan adminlar va botlarni ko‘rib chiqing: «Admin qo‘shish» huquqi bor odam boshqalarni ham tayinlagan bo‘lishi mumkin.
4. Rejalashtirilgan postlarni tekshiring — u qoldirgan e’lonlar kerakli vaqtga to‘g‘ri kelishiga ishonch hosil qiling.
5. Izohlar guruhi va boshqa ish guruhlaridan ham chiqaring.
6. Umumiy akkaunt yoki bot tokenlaridan foydalangan bo‘lsa, parol va tokenlarni almashtiring.
7. «So‘nggi amallar»ni 48 soat davomida kuzatib boring.

Bu ro‘yxatni HR yoki ofis menejeri jarayoniga qo‘shing, shunda u xotiraga bog‘liq bo‘lmaydi.

## Egalikni o‘tkazish: qoidalar

Kanal egasi (creator) bitta bo‘ladi. Egalikni boshqa odamga o‘tkazish uchun avval uni admin qiling, so‘ng uning huquqlarini tahrirlash oynasida «Egalikni o‘tkazish» tugmasini toping. Telegram tasdiqlash uchun ikki bosqichli tekshiruv (bulutli parol) talab qiladi.

Telegram’ning [rasmiy API hujjatida](https://core.telegram.org/method/channels.editCreator) egalikni o‘tkazish metodi uchun quyidagi xatolar ko‘rsatilgan: ikki bosqichli tekshiruv yoqilmagan bo‘lsa, parol 24 soatdan kamroq vaqt oldin o‘zgartirilgan bo‘lsa yoki sessiya 24 soatdan yangi bo‘lsa, o‘tkazish rad etiladi. Ilovadagi aniq shartlar o‘zgarishi mumkin, shuning uchun o‘tkazishdan oldin ilovaning o‘zida tekshiring.

Amaliy tavsiyalar:

- Kanal egasi kompaniya asoschisining shaxsiy akkaunti bo‘lsin, xodim yoki agentlikniki emas.
- Ikki bosqichli tekshiruvni hozir yoqing — egalikni o‘tkazish kerak bo‘lib qolgan kuni emas.
- Egalikni o‘tkazish yakuniy amal: qaytarib olish uchun yangi egasi sizga qayta o‘tkazishi kerak bo‘ladi.

Kanal yaratishdagi boshlang‘ich sozlamalar haqida [Telegram kanal ochish](/blog/telegram-kanal-ochish/) qo‘llanmasida batafsil yozilgan.

## Ishlangan misol: klinika kanali

Shartli misol. Toshkentdagi stomatologiya klinikasining kanalida 9 500 obunachi bor. Unda 6 nafar admin: bosh shifokor (egasi), administrator, SMM menejer, dizayner, ikkita sotuv menejeri. Tekshiruv paytida ma’lum bo‘ldi:

- 6 kishidan 5 tasida «Admin qo‘shish» huquqi bor.
- Bir yil oldin ketgan SMM menejer hali ham admin.
- Izohlarda javob beradigan sotuv menejerlari anonim, mijozlar ularni ajrata olmaydi.

O‘zgarishdan keyin:

| Ko‘rsatkich | Oldin | Keyin |
|---|---|---|
| Adminlar soni | 6 | 5 |
| «Admin qo‘shish» huquqi borlar | 5 | 2 |
| «Ma’lumotni o‘zgartirish» huquqi borlar | 6 | 2 |
| Anonim sotuv menejerlari | 2 | 0 |
| Jurnalni tekshirish | hech qachon | har kuni 5 daqiqa |

Huquq bergan odamlar soni 5 dan 2 ga tushdi — xavf manbalari 2,5 baravar kamaydi. Sarflangan vaqt: bir soat sozlash va kuniga 5 daqiqa nazorat.

## Ko‘p uchraydigan xatolar

- **Hammaga to‘liq huquq.** «Tezroq bo‘lsin» deb berilgan huquqlar keyin unutiladi.
- **Ega — xodim.** Kanalni yaratgan SMM menejer ketsa, egalik u bilan birga ketadi.
- **Zaxira admin yo‘q.** Egasi akkauntiga kira olmay qolsa, kanalni boshqaradigan ishonchli odam bo‘lishi kerak.
- **Botlarga ortiqcha huquq.** Tashqi servis boti buzilsa, u kanalingizga zarar yetkazishi mumkin.
- **Jurnalga qaramaslik.** 48 soatdan keyin dalil yo‘qoladi.

## Savol-javob

### Agentlikka kanal egaligini berish kerakmi?

Yo‘q. Agentlikka post joylash, tahrirlash va havola yaratish yetarli. Egalik va admin qo‘shish huquqi doim kompaniya rahbarida qolsin.

### Admin postni o‘chirsa, qaytarib bo‘ladimi?

Kanaldan o‘chirilgan postni tiklash imkoniyati yo‘q. Lekin «So‘nggi amallar»da 48 soat davomida uning matni ko‘rinadi — undan nusxa olib, qayta joylashingiz mumkin.

### Bitta odam bir nechta kanalda admin bo‘lsa, xavfmi?

Xavf huquqlar to‘plamida, kanallar sonida emas. Muhimi — har bir kanalda faqat kerakli huquqlar yoqilgan bo‘lsin va xodim ketganda barcha kanallardan bir vaqtda chiqarilsin.

### Egasi akkauntini yo‘qotsa nima bo‘ladi?

Shuning uchun zaxira admin va ikki bosqichli tekshiruv kerak. Aniq holatlar bo‘yicha Telegram yordam xizmatiga murojaat qilish mumkin, lekin oldindan himoyalanish ancha ishonchli.

## Xulosa

Admin huquqlari — bu kanal xavfsizligining eng oddiy, lekin eng ko‘p e’tiborsiz qoladigan qismi. Rollarni jadvalga yozing, «Admin qo‘shish» huquqini ikki kishigacha qisqartiring, ketgan xodimlarni o‘sha kuni chiqaring va jurnalni muntazam ko‘rib chiqing. Agar Telegram kanalingiz va reklama akkauntlaringiz qanchalik himoyalanganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — kanal, sozlamalar va reklamani birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Biznes akkaunt xavfsizligi: Instagram va Telegram himoyasi](/blog/biznes-akkaunt-xavfsizligi/)
- [Telegram kanal ochish: biznes uchun qadamma-qadam qo‘llanma](/blog/telegram-kanal-ochish/)
- [Telegram kanal statistikasi: o‘qish va oylik hisobot tuzish](/blog/telegram-kanal-statistikasi/)
