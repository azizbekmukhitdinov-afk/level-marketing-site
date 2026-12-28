---
title: DDoS hujumi paytida sayt egasi nima qiladi: 8 qadam
description: DDoS hujumi paytida sayt egasi nima qiladi: tekshirish, provayderga murojaat, himoyani yoqish, mijozlarni xabardor qilish, qayd va tayyor xat namunasi.
date: 2026-12-27
slug: ddos-hujumi-paytida-sayt-egasi-nima-qiladi
type: article
tags: DDoS, sayt xavfsizligi, hosting, Cloudflare, biznes
key: ddos-hujumi-paytida-sayt-egasi-nima-qiladi
rubric: biznes
cohort: biz3
---

DDoS hujumi paytida sayt egasi avval bu hujum ekanini tekshiradi, keyin hosting provayderi va himoya xizmatiga murojaat qiladi, himoya rejimini yoqadi, mijozlarga boshqa aloqa yo‘lini bildiradi, loglar va vaqtni saqlaydi. Serverni tinimsiz qayta yoqish yordam bermaydi. Pul talab qilinsa, to‘lamang va huquqni muhofaza qiluvchi organlarga murojaat qiling.

DDoS — ko‘plab qurilmadan bir vaqtda so‘rov yuborib, saytni ishlamay qoldirishga urinish. Boshqa hujumlar bilan farqi [kiberxavfsizlik nima](/blog/kiberxavfsizlik-nima/) sahifasidan boshlab o‘qing.

## Avval tekshiring: bu haqiqatan DDoSmi

Sayt ochilmasligining sabablari ko‘p: hosting uzilishi, to‘lanmagan domen, xato yangilanish yoki reklamadan kutilmagan oqim. [CISA tushuntirishida](https://www.cisa.gov/news-events/news/understanding-denial-service-attacks) belgilar sifatida g‘ayrioddiy sekinlik va saytga kirib bo‘lmaslik keltiriladi, ammo ular oddiy nosozlikda ham uchraydi.

| Belgi | DDoS ehtimoli | Nima tekshiriladi |
|---|---|---|
| So‘rovlar keskin ko‘paygan, manbalar tarqoq | yuqori | server yoki CDN statistikasi |
| Hamma so‘rov bitta sahifaga | o‘rtacha-yuqori | kirish loglari |
| Reklama yoki post chiqqan kuni oqim | past | analitika manbalari |
| Xato 500, yangilanishdan keyin | past | oxirgi o‘zgarishlar |
| Domen muddati tugagan | yo‘q | ro‘yxatchi kabineti |

## Sakkiz qadamli harakat

1. **Vaqtni yozing.** Muammo boshlangan daqiqa va skrinshot.
2. **Hosting bilan bog‘laning.** Hujum tarmoq darajasida bo‘lsa, faqat provayder to‘sa oladi.
3. **Himoya xizmatini yoqing.** Cloudflare ishlatsangiz, [DDoS himoyasi barcha tariflarda mavjud](https://developers.cloudflare.com/ddos-protection/), og‘ir holatda esa «Under Attack» rejimini yoqish mumkin.
4. **Keraksiz og‘ir funksiyalarni vaqtincha o‘chiring:** qidiruv, hisobot, fayl yuklash.
5. **Mijozlarni xabardor qiling:** Telegram kanal, Instagram va telefon.
6. **Reklamani to‘xtating yoki boshqa sahifaga yo‘naltiring**, aks holda pul ishlamayotgan saytga ketadi.
7. **Loglarni saqlang,** server joyi to‘lib qolmasin.
8. **Kerak bo‘lsa, xabar bering:** [Kiberxavfsizlik markazi](https://csec.uz/uz/) saytida hodisalar bo‘yicha raqam 555-02-1010 ko‘rsatilgan (2026-yil dekabr holatiga).

## «Under Attack» rejimi nima qiladi

[Cloudflare hujjatiga](https://developers.cloudflare.com/fundamentals/reference/under-attack-mode/) ko‘ra, bu rejim dastur darajasidagi (7-qatlam) hujumni yumshatish uchun tashrif buyuruvchiga qo‘shimcha tekshiruv sahifasini ko‘rsatadi. U so‘nggi choralardan biri sifatida mo‘ljallangan: analitika va ayrim integratsiyalarga ta’sir qiladi. Shuning uchun hujum tugagach o‘chiring va to‘lov, API yoki bot so‘rovlari buzilmaganini tekshiring. Sozlash haqida [Cloudflare nima](/blog/cloudflare-biznes-uchun/) maqolasida.

## Provayderga xat namunasi

> Assalomu alaykum. Saytimiz [domen] [sana, soat] dan beri ochilmayapti yoki juda sekin. So‘rovlar soni odatdagidan keskin ko‘p. DDoS hujumiga shubha qilyapmiz. Iltimos, tarmoq statistikasini tekshiring, mavjud filtrlashni yoqing va qanday choralar ko‘rilganini yozib bering. Aloqa uchun: [ism, telefon].

## Level Marketing tajribasi: reklama to‘xtab qolmasin

Level Marketing — Toshkentdagi marketing agentligi, biz 200 dan ortiq loyihada ishlaganmiz va 700 000 dollardan ortiq reklama budjetini Meta kabinetlarida boshqarganmiz. Reklama ishlaydigan biznesda sayt ishlamasligi darhol pulga aylanadi.

Maslahatimiz: oldindan zaxira yo‘l tayyorlang. Meta’ning o‘z lid formasi yoki Telegram’dagi ariza shakli saytga bog‘liq emas, sayt yiqilganda ariza qabulini vaqtincha shunga o‘tkazish mumkin. Kim reklamani o‘chirishga haqli ekani va qaysi raqamga qo‘ng‘iroq qilinishi bir varaqda yozilgan bo‘lsin. Shunda hujum tunda yoki dam olish kuni boshlansa ham, odamlar o‘ylanib o‘tirmaydi.

Zaxira formani ham oldindan bir marta sinab ko‘ring: ariza qayerga tushadi va uni kim ko‘radi.

Ariza yo‘lingizdagi zaif joylarni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

## Nima qilmaslik kerak

- Hujumchiga pul to‘lash: to‘lov tinchlik kafolati emas.
- O‘zingiz «javob hujumi» qilish: bu ham noqonuniy.
- Internetdan noma’lum «himoya» skriptini serverga qo‘yish.
- Loglarni joy ochish uchun hisobsiz o‘chirib tashlash.
- Hammasi tinchigach sababni o‘rganmaslik.

## Hujumdan keyin: tahlil va tayyorgarlik

Bir-ikki kun ichida qisqa hisobot yozing: qachon boshlandi, qachon tiklandi, nima yordam berdi, nima kechikdi. CISA’ning [DDoS bo‘yicha qo‘llanmasi](https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf) oldindan javob rejasi tuzishni tavsiya qiladi. Server haqiqiy IP manzili ochiq qolmaganini, provayder bilan aloqa raqami yangi ekanini va zaxira nusxa tiklanishini tekshiring.

## Zarar miqdorini hisoblash (shartli misol)

Saytdan kuniga 20 ariza keladi, shulardan 10 % xarid qiladi, o‘rtacha xarid foydasi 400 000 so‘m. Bir kunlik to‘xtash: 20 × 10 % × 400 000 = 800 000 so‘m yo‘qotilgan foyda, unga bekor sarflangan reklama ham qo‘shiladi. Agar reklamaga kuniga 500 000 so‘m ketsa, jami 1 300 000 so‘m. Bu hisob himoyaga oyiga qancha sarflash mantiqli ekanini ko‘rsatadi.

## Oldindan tayyorlanadigan bir varaqli reja

Hujum paytida odam shoshadi, shuning uchun kerakli ma’lumot oldindan yozib qo‘yiladi:

| Savol | Javob (to‘ldiring) |
|---|---|
| Hosting qo‘llab-quvvatlash raqami va shartnoma raqami | ____ |
| Domen qaysi ro‘yxatchida, kim kira oladi | ____ |
| DNS boshqaruvi qayerda | ____ |
| Himoya xizmatini kim yoqadi | ____ |
| Mijozlarga xabar matnini kim yozadi | ____ |
| Zaxira ariza shakli manzili | ____ |

Varaqni faqat saytda yoki serverda saqlamang: ular ishlamay qolganda ochib bo‘lmaydi. Bitta nusxa telefonda, bittasi qog‘ozda tursin. Har olti oyda raqamlarni qo‘ng‘iroq qilib tekshiring.

## Mijozlarga xabar namunasi

> Saytimizda vaqtinchalik uzilish bor, ustida ishlayapmiz. Buyurtma va savollar uchun Telegram: [manzil], telefon: [raqam]. To‘lovni faqat odatdagi rekvizitlarimizga qiling: uzilish vaqtida yangi karta raqami yubormaymiz.

Oxirgi gap muhim: firibgarlar uzilishdan foydalanib, sizning nomingizdan yozishi mumkin.

Uzilishdan keyin mijozlarga qisqa «tiklandi» xabarini ham yuboring va shu kunlarda kelgan arizalarni bittalab tekshiring: ayrimlari yo‘qolgan bo‘lishi mumkin.

## Savol-javob

### DDoS’da ma’lumot o‘g‘irlanadimi?

DDoS’ning maqsadi ishdan chiqarish. Ammo u boshqa urinishni yashirishi mumkin, shuning uchun kirishlar va fayllarni ham tekshiring.

### Kichik sayt ham nishon bo‘ladimi?

Ha, raqobat, tovlamachilik yoki tasodifiy tanlov sababli bo‘lishi mumkin.

### Arzon hosting himoya qiladimi?

Shartnomaga bog‘liq. Provayderdan filtrlash bor-yo‘qligini va hujumda nima qilishini yozma so‘rang.

### Hujum qancha davom etadi?

Aniq aytib bo‘lmaydi: bir necha daqiqadan bir necha kungacha bo‘lishi mumkin. Shu sababli zaxira aloqa yo‘li kerak.

## Xulosa

Sovuqqonlik bilan tekshiring, provayderni chaqiring, himoyani yoqing, mijozlarni xabardor qiling va hammasini yozib boring. Eng yaxshi vaqt — hujumgacha.

## Shu mavzuda yana

- [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/)
- [Server nima: turlari, vazifasi va biznesga qaysi biri](/blog/server-nima/)
- [Kiberxavfsizlik nima: tahdidlar va biznes uchun reja](/blog/kiberxavfsizlik-nima/)
