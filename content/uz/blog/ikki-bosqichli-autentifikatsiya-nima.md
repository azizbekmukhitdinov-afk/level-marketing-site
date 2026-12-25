---
title: Ikki bosqichli autentifikatsiya nima va qanday yoqiladi
description: Ikki bosqichli autentifikatsiya nima: parolga qo‘shimcha ikkinchi tasdiq. Usullari, Telegram, Google va reklama kabinetida yoqish hamda zaxira kodlar.
date: 2026-12-25
slug: ikki-bosqichli-autentifikatsiya-nima
type: article
tags: ikki bosqichli autentifikatsiya, 2FA, parol, xavfsizlik
key: ikki-bosqichli-autentifikatsiya-nima
rubric: biznes
cohort: biz
---

Ikki bosqichli autentifikatsiya (2FA) — bu akkauntga kirishda paroldan tashqari yana bir tasdiq so‘raladigan himoya usuli. Masalan, telefondagi ilova bergan kod yoki qurilmada bosiladigan tasdiq. Parol o‘g‘irlansa ham, firibgar ikkinchi omilsiz kira olmaydi.

## Autentifikatsiya omillari

Tasdiqlash uch xil narsaga tayanadi.

| Omil | Misol |
|---|---|
| Bilaman | parol, PIN |
| Menda bor | telefon, xavfsizlik kaliti |
| Menman | barmoq izi, yuz |

Ikki bosqichli tizim kamida ikki xil omilni birlashtiradi. Ikkita parol so‘rash bu hisoblanmaydi.

## Ikkinchi bosqich usullari

| Usul | Qulayligi | Ishonchliligi |
|---|---|---|
| SMS kod | sodda | o‘rtacha: raqam o‘g‘irlanishi mumkin |
| Ilovadagi kod (authenticator) | internetsiz ham ishlaydi | yaxshi |
| Telefondagi tasdiq | bir bosishda | yaxshi, lekin shoshib tasdiqlamang |
| Passkey yoki apparat kalit | juda qulay | fishingga chidamli |

Imkon bo‘lsa SMS o‘rniga ilova yoki passkey tanlang. Faqat SMS bo‘lsa ham, himoyasiz qolgandan yaxshi.

## Qanday yoqiladi

Har xizmatda nomi biroz farq qiladi: «Ikki bosqichli tekshiruv», «Two-step verification» yoki «Ikki omilli autentifikatsiya».

- **Google:** hisob sozlamalari, xavfsizlik bo‘limi.
- **Telegram:** sozlamalar, maxfiylik va xavfsizlik, «Ikki bosqichli tekshiruv» — qo‘shimcha parol va tiklash pochtasi.
- **Instagram va Facebook:** hisob markazi, parol va xavfsizlik.
- **Reklama kabineti va biznes akkaunt:** barcha administratorlarga talab qilish sozlamasini yoqing.

Menyu nomlari yangilanishi mumkin, shuning uchun xizmatning rasmiy yordam sahifasini tekshiring.

## Zaxira kodlar va tiklash

Yoqayotganda xizmat zaxira kodlar beradi. Telefon yo‘qolsa, ular yagona yo‘l bo‘lishi mumkin. Ularni telefondan boshqa joyda, masalan [parol menejerida](/blog/bitwarden-biznes-uchun/) yoki qulflangan joyda qog‘ozda saqlang. Tiklash pochtasi va raqami o‘zingizniki va ishlayotgan bo‘lsin. Telefonni almashtirishdan oldin authenticator ilovasini yangisiga ko‘chiring.

## Misol: kichik do‘kon uchun himoya jadvali

Quyidagi jadval shartli misol: Toshkentdagi internet do‘konda uch kishi ishlaydi. Har bir xizmat bo‘yicha kim javobgar va qaysi ikkinchi omil ishlatilishi oldindan yozib qo‘yiladi.

| Xizmat | Kim kiradi | Ikkinchi omil | Zaxira yo‘li |
|---|---|---|---|
| Korporativ pochta | egasi, menejer | ilovadagi kod | zaxira kodlar seyfda |
| Reklama kabineti | egasi, targetolog | ilovadagi kod yoki passkey | ikkinchi administrator |
| Telegram kanal | egasi, SMM mutaxassisi | qo‘shimcha parol | tiklash pochtasi |
| Domen va hosting | egasi | passkey | kodlar qog‘ozda |

Jadvalni o‘zingizga ko‘chiring va bo‘sh qolgan katakni toping: aynan shu joy zaif bo‘ladi. Umumiy raqamdan foydalanadigan akkauntlar ham xatarli, chunki SMS kimga borayotgani noma’lum bo‘lib qoladi.

## Ko‘p uchraydigan xatolar

- Zaxira kodlarni faqat telefon galereyasida skrinshot qilib saqlash.
- Tiklash pochtasi sifatida ketgan xodimning manzilini qoldirish.
- Bir akkauntni butun jamoa bitta parol bilan ishlatishi.
- Kirayotgan odamni tekshirmasdan telefondagi «Ha, bu men» tugmasini bosish.
- SIM kartani almashtirayotganda ulangan xizmatlarni yangilamaslik.

Har bir xatoning davosi oddiy: shaxsiy kirish huquqi, ro‘yxat va choraklik tekshiruv.

## Level Marketing tajribasi: kabinetda hamma uchun himoya

Level Marketing — Toshkentdagi marketing agentligi. Biz 30 dan ortiq brend bilan ishlaganmiz va Meta kabinetlarida 600 000 dollardan ortiq byudjet boshqarganmiz. Reklama kabinetiga bir necha odam kiradi: egasi, targetolog, ba’zan pudratchi. Zanjir eng zaif akkaunt qadar kuchli, shuning uchun himoyani faqat egasida emas, hammada yoqishni maslahat beramiz.

Yana tavsiya: ikkinchi administratorni belgilang va zaxira kodlarni kompaniya saqlasin. Xodim telefonini yo‘qotsa, ish to‘xtamaydi. Kirish huquqlari tartibini [bepul auditda ko‘rib chiqamiz](/ariza/).

Amalda eng ko‘p savol ketgan xodimdan keyin chiqadi: kirish kimda qoldi va kod qaysi telefonga boradi. Shuning uchun har bir yangi loyihada avval kirish huquqlari ro‘yxatini tuzishni, reklama kabinetini esa kompaniya nomida ochishni tavsiya qilamiz. Bu ro‘yxat bir sahifaga sig‘adi, ammo kerak bo‘lganda soatlab qidiruvdan qutqaradi.

## Qaysi akkauntlardan boshlash kerak

Tartib bunday: avval pochta, chunki boshqa parollar shu orqali tiklanadi. Keyin bank va to‘lov ilovalari, reklama kabineti va sahifalar, domen va hosting, messenjer, CRM. Jadval tuzing va har qatorga «yoqilgan» belgisini qo‘ying.

## Ikkinchi himoya ham chetlab o‘tilishi mumkin

2FA kuchli to‘siq, lekin mutlaq emas. [Fishing](/blog/fishing-nima/) sayti parol bilan birga kodni ham so‘rab, darhol ishlatishi mumkin. Shuning uchun kodni hech kimga aytmang, kutilmagan tasdiq so‘rovini rad eting va parolni darhol almashtiring. Passkey bu xavfni ancha kamaytiradi, chunki u faqat haqiqiy saytda ishlaydi.

## Xodimlar uchun tartib

Bir sahifalik qoida: qaysi xizmatda 2FA majburiy, qaysi usul tanlanadi, telefon yo‘qolsa kimga aytiladi, ketgan xodim kirishi qachon yopiladi. Yangi xodimga birinchi kuni o‘rgating va yiliga bir marta tekshiring. Umumiy [kiberxavfsizlik rejasi](/blog/kiberxavfsizlik-nima/) bilan birga yuriting.

## Telefonni almashtirishdan oldin

Eng og‘riqli holat — yangi telefonga o‘tgach, kod ilovasi bo‘sh qolishi. Buning oldini olish uchun eski qurilmani sotishdan yoki tozalashdan avval ilovani yangisiga ko‘chiring, har bir muhim akkauntga bir marta sinov kirishi qiling va zaxira kodlar joyida ekanini tekshiring. Ko‘p ilovalarda hisoblarni ko‘chirish yoki bulutga zaxiralash funksiyasi bor; uni yoqsangiz, o‘sha bulut akkaunti ham himoyalangan bo‘lishi kerak.

Raqamingiz o‘zgarsa, SMS orqali tasdiqlaydigan xizmatlarni ro‘yxat bo‘yicha birma-bir yangilang. Eski raqam boshqa odamga berilishi mumkin, va o‘shanda tasdiq kodlari unga boradi.

## Qachon passkey tanlash kerak

Passkey — parol o‘rniga qurilmangizdagi kalit: kirishda barmoq izi, yuz yoki ekran qulfi bilan tasdiqlaysiz. U saytning aniq manziliga bog‘lanadi, shuning uchun nusxa sahifada ishlamaydi. Ko‘p odam uchun kod yozishdan ko‘ra qulay ham.

Lekin bir narsani oldindan o‘ylang: kalit qaysi qurilmada saqlanadi va u yo‘qolsa nima bo‘ladi. Muhim akkauntda kamida ikki yo‘l bo‘lsin, masalan asosiy telefondagi passkey va seyfdagi zaxira kod. Jamoaviy akkauntda passkey bitta xodimning shaxsiy telefonida qolib ketmasin: har bir odamga alohida kirish huquqi bering va har kim o‘z kalitini yaratsin.

Xizmat passkey’ni qo‘llamasa, ilovadagi kod bilan davom eting. Asosiysi, ikkinchi qulf umuman bo‘lmasligidan qochish.

## Savol-javob

### 2FA va 2SV farqi bormi?

Kundalik nutqda bir ma’noda ishlatiladi. Qat’iy ma’noda 2FA ikki xil omil talab qiladi.

### Telefonim yo‘qolsa nima qilaman?

Zaxira kod yoki tiklash pochtasi orqali kiring va eski qurilmani seanslardan chiqaring.

### SMS kod xavfsizmi?

Himoyasiz holatdan yaxshi, ammo ilova yoki passkey kuchliroq.

### Har safar kod so‘raladimi?

Ko‘p xizmatlar tanish qurilmani eslab qoladi va kodni kamroq so‘raydi.

## Xulosa

Ikki bosqichli autentifikatsiya eng arzon va samarali himoyalardan biri. Bugun pochtadan boshlang va zaxira kodlarni saqlab qo‘ying.

## Shu mavzuda yana

- [Fishing nima: turlari, belgilari va himoyalanish yo‘llari](/blog/fishing-nima/)
- [Kiberxavfsizlik nima: tahdidlar va biznes uchun reja](/blog/kiberxavfsizlik-nima/)
- [Bitwarden nima: jamoa uchun parol menejeri, narx va qoidalar](/blog/bitwarden-biznes-uchun/)
