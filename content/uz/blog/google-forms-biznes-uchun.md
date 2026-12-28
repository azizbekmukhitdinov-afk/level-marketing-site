---
title: Google Forms nima: so‘rovnoma, test va Telegram’ga uzatish
description: Google Forms nima, so‘rovnoma va test (quiz) yaratish qadamlari, 2026 limitlari, Gemini imkoniyatlari va javoblarni Telegram’ga yuboradigan tayyor Apps Script.
date: 2026-12-12
slug: google-forms-biznes-uchun
type: article
tags: google forms, so‘rovnoma, test yaratish, google sheets, telegram
key: google-forms-biznes-uchun
rubric: biznes
---

Google Forms — Google’ning onlayn so‘rovnoma, forma va test yaratish xizmati: savollar tuzasiz, havola yuborasiz, javoblar real vaqtda diagrammalarga va Google Sheets jadvaliga tushadi. Yordam markazi aytishicha, shakl forms.google.com’da Google hisobi bilan yaratiladi. Quyida 2026-yil dekabr holatiga imkoniyatlar, limitlar, 3 ta biznes ssenariysi va javoblarni Telegram’ga yuborish.

## Google Forms nima va nimaga kerak

Google Forms mijoz so‘rovnomasi, ish uchun ariza, mijoz yoki xodim uchun test, tadbirga ro‘yxatdan o‘tish va ichki buyurtma shakli uchun mos. Forma Google Drive’da saqlanadi, javoblar esa formaning o‘zida yoki bog‘langan Google Sheets’da.

Narxi haqida: Google yordam sahifalarida Forms uchun alohida narx ko‘rsatilmagan; biznes uchun Google Workspace tariflari mavjud, shaxsiy hisob bilan esa boshlash mumkin. Joriy shartlarni workspace.google.com’da tekshiring. «Google Forms yuklab olish» deb qidirsangiz: alohida o‘rnatish kerak emas, xizmat brauzerda va Google ilovalarida ishlaydi.

## Google Forms yaratish: 5 qadam

1. forms.google.com’ga kiring va «Blank form» (bo‘sh forma) ni tanlang. Yoki Google Sheets’da «Tools → Create a new form» orqali yarating: javoblar shu jadvalga tushadi.
2. Forma nomini yozing va savollarni qo‘shing.
3. Muhim savollarga «Required» (majburiy) belgisini qo‘ying.
4. «Responses» bo‘limida «Link to Sheets»ni bosib javoblarni jadvalga ulang.
5. Havolani yuboring va o‘zingiz bir marta to‘ldirib ko‘ring.

Rasmiy qo‘llanma: [Google Forms bilan ishlash](https://support.google.com/docs/answer/6281888).

## Savol turlari va limitlar

Yordam markazi bo‘yicha savol turlari: qisqa javob, paragraf, bitta tanlov, bir nechta tanlov (checkbox), ro‘yxat, fayl yuklash, chiziqli shkala, reyting (3 dan 10 gacha), ikki turdagi jadval, sana va vaqt. Forma ichida 300 tagacha element (savol, tavsif, rasm, video) va 75 tagacha bo‘lim bo‘lishi mumkin ([Formani tahrirlash](https://support.google.com/docs/answer/2839737)).

Muhim cheklovlar:

| Cheklov | Nima demak |
|---|---|
| Fayl yuklash savoli | javob beruvchi Google hisobiga kirishi shart; fayllar egasining Drive’idagi yangi papkaga tushadi |
| 2026-yil sentyabrdan | har bir formaga 1 GB umumiy hajm va 500 ming javob chegarasi (foydalanuvchi yuklagan fayllar hisobga kirmaydi) |
| Javob chegarasi | yopish sanasi yoki javoblar soni bo‘yicha qo‘yiladi |

Birinchi cheklov amalda muhim: rezyume yoki chek rasmini so‘rasangiz, hamma ham Google hisobiga kirmaydi. Bunday holda faylni Telegram orqali yuborishni so‘rang.

## Google Forms test yaratish: quiz rejimi

Google forms test yaratish uchun forma yarating, tepada «Settings» (Sozlamalar) → «Make this a quiz» (Buni test qiling) ni yoqing. Keyin har bir savolda «Answer key» (javob kaliti) ni bosing, to‘g‘ri javobni tanlang va ball qo‘ying ([test yaratish va baholash](https://support.google.com/docs/answer/7032287)).

Test kaliti quyidagi savol turlarida ishlaydi: qisqa javob, bitta tanlov, checkbox, ro‘yxat va jadvallar. Natijani darhol yoki qo‘lda tekshirgandan keyin chiqarish mumkin; email yig‘ilsa, ballni pochtaga yuborish mumkin. Responses bo‘limida eng ko‘p xato qilingan savollar, o‘rtacha va median ball ko‘rinadi.

### Hisob-kitob (shartli misol)

Shartli misol: yangi sotuvchilar uchun mahsulot bilimi testi, 20 savol, har biri 1 ball, o‘tish chegarasi — 14 ball (70 %). 12 nafar xodim topshirdi, 9 nafari o‘tdi: 75 %. Hisobotda «eng ko‘p xato qilingan savol»ni ko‘rib, 3 savoldan ko‘p kishi adashgan mavzuni o‘quv uchrashuvida qayta tushuntirasiz. Chegara va savol soni shartli; o‘zingizniki bilan almashtiring.

## Google Forms bilan 3 ta biznes ssenariysi

### 1. Xarididan keyin mijoz so‘rovnomasi

5–7 savol: 0–10 shkalada tavsiya qilish ehtimoli (bu NPS), nima yoqdi, nima yoqmadi, qayta xarid qilasizmi, aloqa uchun ixtiyoriy raqam. Hisoblash: [NPS nima](/blog/nps-nima/); savollar shabloni: [mijozlar so‘rovnomasi](/blog/mijoz-sorovnomasi-savollari/). Qoida: formaning boshida nima uchun so‘ralayotganini bitta gapda yozing.

### 2. Ishga ariza formasi

Ism, telefon, lavozim, tajriba (paragraf), ish boshlash sanasi (sana turi), rezyume havolasi (matn, fayl yuklash o‘rniga). Bo‘limga bo‘lish va shartli o‘tish yordam beradi: lavozimga qarab keyingi bo‘limga yo‘naltirasiz.

### 3. Xodim yoki o‘quvchi uchun test

Yuqoridagi quiz rejimi: kirish testi, sinov muddati oxiridagi test, o‘quv markazda oraliq nazorat. Email yig‘ishni yoqing, shunda natijani shaxsga bog‘lash mumkin.

## Javoblarni Telegram yoki CRM’ga yuborish

Forma javoblari avval Google Sheets’ga tushishi kerak (ulash ko‘rsatmasi: [javoblarni saqlash joyi](https://support.google.com/docs/answer/2917686)). Undan keyin ikki yo‘l bor:

- **Oddiy:** Forms’da «Get email notifications for new responses» (yangi javoblar haqida pochta xabari) ni yoqing.
- **Telegram:** jadvalga bog‘langan Apps Script. Telegram’da @BotFather’da bot oching, botni guruhga qo‘shing, so‘ng jadval menyusidan «Extensions → Apps Script»ni oching va kodni qo‘ying:

```
function onFormSubmit(e) {
  var p = PropertiesService.getScriptProperties();
  var r = e.namedValues;
  var text = "Yangi ariza\nIsm: " + r["Ism"][0] + "\nTelefon: " + r["Telefon"][0];
  UrlFetchApp.fetch("https://api.telegram.org/bot" + p.getProperty("TOKEN") + "/sendMessage", {
    method: "post",
    payload: { chat_id: p.getProperty("CHAT_ID"), text: text }
  });
}
```

Kodda «Ism» va «Telefon» — formangizdagi savol sarlavhalari bilan aynan bir xil bo‘lishi kerak. Tokenni kodga yozmang: «Project settings → Script properties»da TOKEN va CHAT_ID nomi bilan saqlang. Keyin triggerlar bo‘limida «onFormSubmit» funksiyasiga «From spreadsheet → On form submit» triggerini qo‘shing. CRM uchun ham shu sxema: bir xil funksiya orqali CRM’ning API manziliga so‘rov yuboriladi; umumiy mantiq: [Telegram va CRM integratsiyasi](/blog/telegram-crm-integratsiya/), jadval bilan ishlash: [Google Sheets marketolog uchun](/blog/google-sheets-marketolog-uchun/).

## Level Marketing tajribasi: forma lidni emas, uni tashlab ketishni boshqaradi

Level Marketing — Toshkentdagi 3 yoshli marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjet. Forma haqida gap ketganda biz uni ariza yo‘lining bir qismi sifatida ko‘ramiz: reklamadagi har bir lid pul turadi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha (Meta lid-forma reklamalari, 2026-yil noyabrgacha) bitta lid narxi sohaga qarab farqlanadi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asboblar do‘konlari | $0,39 |
| Klinikalar va tibbiyot | $0,49 |
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Mebel va interer | $4,39 |

Bundan amaliy qoidalar:
- Mebel yoki interyerda bitta tashlab ketilgan ariza $4 dan ortiq yo‘qotish; shuning uchun forma qisqa bo‘lishi va javob 30 daqiqa ichida berilishi kerak. Biz arizaga shu muddatda javob berishni qoida qilganmiz.
- B2B’da forma o‘rniga qo‘ng‘iroq tugmasi ko‘pincha yaxshiroq ishlaydi: savollar ko‘p bo‘lsa, odam ketadi.
- Bepul birinchi qadam (sinov darsi, konsultatsiya) lidni bir necha barobar arzonlashtiradi; Google formada ham shu taklifni birinchi qatorga qo‘ying.
- Forma savollari sifatsiz arizalarni kesishi mumkin: [lid-forma savollari](/blog/lid-forma-savollari/).

Mijozlar fikrini tizimli yig‘ish uchun [bepul audit uchun ariza qoldiring](/ariza/): reklamadan arizagacha bo‘lgan yo‘lni birga ko‘rib chiqamiz.

## Gemini va sun’iy intellekt: nima tasdiqlangan

Google yordam markazida Forms uchun Gemini imkoniyatlari («Generate questions» — savollarni mavzu bo‘yicha yaratish, «Help me create a form» — oddiy promptdan to‘liq forma, «Summarize responses» — ochiq javoblarni mavzulashtirish) Google Workspace Experiments dasturi doirasida ko‘rsatilgan. Bu dastur shaxsiy Google hisobi uchun, ba’zi tillar va 170 dan ortiq mamlakatda mavjud; Workspace hisoblari uchun u mavjud emas ([dastur haqida](https://support.google.com/docs/answer/13447104)).

O‘zbekistonda va o‘zbek tilida bu funksiyalar sizda ochilishini tasdiqlay olmaymiz: ular hisobingizda ko‘rinishini o‘zingiz tekshiring. Agar yo‘q bo‘lsa, ChatGPT, Claude yoki Gemini’ga shu promptni bering va savollarni formaga qo‘lda ko‘chiring:

«Toshkentdagi stomatologiya klinikasi uchun tashrifdan keyingi so‘rovnoma tuz: 6 ta savol, biri 0–10 shkalada tavsiya, biri ochiq savol, o‘zbek tilida, qisqa va hurmatli ohangda».

## Google Forms yetmay qolganda

- Saytdagi lid-forma: Google Forms dizayni cheklangan, sayt ichiga joylash va analitika (konversiya) qiyinroq. Variant: [Typeform nima](/blog/typeform-biznes-uchun/).
- To‘lov: Forms to‘lov qabul qilmaydi.
- Meta lid-formani CRM’ga ulash: [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/).
- Katta oqim: har bir forma uchun 500 ming javob chegarasi.

## Maxfiylik: shaxsiy ma’lumotlar

Formada telefon, ism va rezyume to‘playsiz — bu shaxsiy ma’lumotlar. Qoidalar:

- Formaning boshida nima uchun to‘planayotganini yozing va kerak bo‘lmagan savolni so‘ramang.
- Javob jadvaliga faqat kerakli xodimlarni qo‘ying: forma va bog‘langan jadval ruxsatlari alohida sinxronlashmaydi.
- Javoblar Google serverlarida saqlanadi: shaxsiy ma’lumotlar qonuni talablarini lex.uz’da tekshiring yoki yurist bilan maslahatlashing.
- Eski javoblarni yuklab olib o‘chiring: o‘chirilgan javoblarni qaytarib bo‘lmaydi.

## Savol-javob

### Google Forms nima?

Bu Google’ning so‘rovnoma, forma va test yaratish xizmati; javoblar real vaqtda diagramma va Google Sheets’ga tushadi.

### Google Forms’da test qanday yaratiladi?

Sozlamalarda «Make this a quiz»ni yoqing, har bir savolga javob kaliti va ball qo‘ying, natijani ko‘rish usulini tanlang.

### Javoblarni Telegram’ga yuborsa bo‘ladimi?

Ha: Sheets’ga ulang va Apps Script orqali bot API’siga so‘rov yuboring (kod yuqorida). Tokenni script xususiyatlarida saqlang.

### Google Forms’da fayl yuklash mumkinmi?

Ha, lekin javob beruvchi Google hisobiga kirishi kerak va fayllar sizning Drive’ingizga tushadi.

## Xulosa

Google Forms — so‘rovnoma, ariza va test uchun tez va sodda vosita; Sheets va Apps Script bilan u arizalarni Telegram’ga yetkazadi. Cheklovlari — dizayn, to‘lov va fayl yuklash uchun Google hisobi. Arizalaringiz yo‘lini reklamadan sotuvgacha tekshirish uchun Level Marketing’ning bepul auditiga [ariza qoldiring](/ariza/).

## Shu mavzuda yana

- [Typeform nima: bepul tarif, narxi va lid-quiz namunasi (2026)](/blog/typeform-biznes-uchun/)
- [Mijozlar so‘rovnomasi: 7–10 savollik shablon va xatolar](/blog/mijoz-sorovnomasi-savollari/)
- [NPS nima: mijoz sodiqlik indeksini qanday hisoblash va oshirish](/blog/nps-nima/)
