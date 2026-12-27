---
title: Firewall nima va ofisga kerakmi: turlari va sozlash
description: Firewall nima va ofisga kerakmi: tarmoq devori qanday ishlaydi, turlari, router va Windows devori, ofis uchun qoida namunasi va tekshiruv ro‘yxati.
date: 2026-12-27
slug: firewall-nima-va-ofisga-kerakmi
type: article
tags: firewall, tarmoq devori, router, ofis tarmog‘i, xavfsizlik
key: firewall-nima-va-ofisga-kerakmi
rubric: biznes
cohort: biz3
---

Firewall (tarmoq devori) — tarmoqlar orasidagi trafikni qoidalar bo‘yicha o‘tkazadigan yoki to‘sadigan qurilma yoki dastur. Ofisga u kerak, lekin ko‘pincha allaqachon bor: router va Windows’ning o‘z devori. Muhimi ularning yoqilgan, yangilangan va to‘g‘ri sozlangan bo‘lishi; alohida qimmat qurilma har doim ham shart emas.

NIST [SP 800-41 nashrida](https://csrc.nist.gov/pubs/sp/800/41/r1/final) firewall’ni turli xavfsizlik darajasidagi tarmoqlar yoki kompyuterlar orasidagi trafik oqimini boshqaradigan qurilma yoki dastur deb ta’riflaydi.

## Firewall qanday ishlaydi

Har bir ulanishda manba, manzil, port va protokol bor. Devor ularni qoidalar bilan solishtiradi: ruxsat berilgani o‘tadi, qolgani to‘siladi. Masalan, ofisdan saytga chiqish ruxsat etiladi, internetdan ofis kompyuteriga o‘z-o‘zidan kirish to‘siladi. Devor xat ichidagi aldovni ko‘rmaydi: xodim o‘zi parolni soxta sahifaga kiritsa, u ko‘pincha yordam bermaydi.

## Turlari

[CISA tushuntirishida](https://www.cisa.gov/news-events/news/understanding-firewalls-home-and-small-office-use) ikki asosiy toifa: apparat va dastur.

| Tur | Qayerda | Nimani himoya qiladi |
|---|---|---|
| Router ichidagi devor | tarmoq kirishida | butun ofisni tashqaridan |
| Apparat devori (alohida) | tarmoq kirishida | ko‘proq nazorat, filial, VPN |
| Qurilma devori (dastur) | har kompyuterda | o‘sha kompyuterni, ofisdan tashqarida ham |
| Veb-ilova devori (WAF) | sayt oldida | saytni zararli so‘rovlardan |

Windows devori [rasmiy hujjatga ko‘ra](https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/) qurilmaga kirayotgan va chiqayotgan trafikni ikki tomonlama filtrlaydi va tizim tarkibida keladi.

## Ofisga kerakmi: holatlar jadvali

| Holat | Yetarli yechim |
|---|---|
| 3–5 noutbuk, hamma narsa bulutda | router devori + qurilma devorlari |
| Ofisda server yoki fayl ombori | router sozlamasi + ko‘rib chiqilgan qoidalar |
| Kamera, printer, mehmon Wi-Fi ko‘p | tarmoqni bo‘lish, alohida segment |
| Filiallar, masofaviy kirish | boshqariladigan apparat devori, mutaxassis |
| Sayt va to‘lov | hosting yoki CDN himoyasi |

## Router va Windows devorida nima tekshiriladi

1. Router administrator paroli zavod holatida emas.
2. Router dasturi yangilangan.
3. Masofadan boshqarish (internetdan) o‘chirilgan, agar kerak bo‘lmasa.
4. Portni yo‘naltirish qoidalari ro‘yxati ko‘rib chiqilgan.
5. UPnP zarur bo‘lmasa o‘chirilgan.
6. Mehmon Wi-Fi ish tarmog‘idan ajratilgan.
7. Windows’da devor barcha profillarda yoqilgan.
8. «Vaqtincha o‘chirib turaman» degan holat qaytarilgan.

## Ofis uchun qoida namunasi

> Ishchi kompyuterlarda devor o‘chirilmaydi. Yangi dastur ruxsat so‘rasa, mas’ul xodim tekshiradi. Router sozlamasi faqat bitta odam va uning o‘rinbosari tomonidan o‘zgartiriladi, har o‘zgarish sana bilan yoziladi. Mehmonlar alohida Wi-Fi’ga ulanadi. Uzoqdan kirish faqat kelishilgan vosita orqali.

## Level Marketing tajribasi: ofis tarmog‘i va reklama

Level Marketing — 25 dan ortiq mutaxassisli, Toshkentdagi marketing agentligi; bizga 30 dan ortiq brend ishonadi. Lid formali reklamada arizalar doim bir joyga tushadi: CRM, jadval yoki Telegram. O‘z CRM tizimimizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz lidlarni eslatadi.

Maslahatimiz: xavfsizlik rejasini mijoz ma’lumoti qayerda ekanidan boshlang. Agar baza ofisdagi kompyuterda tursa, tarmoq devori va zaxira muhimroq; bulutda bo‘lsa, kirish akkauntlari va ikkinchi omil birinchi o‘rinda. Devor ikkalasida ham kerak, ammo u yagona chora emas.

Qog‘ozda oddiy chizma ham foydali: ariza reklamadan boshlab qaysi xizmat va qurilmalardan o‘tadi, kim ko‘radi, qayerda nusxasi qoladi. Chizmada egasi yo‘q qurilma yoki umumiy parol ko‘rinsa, birinchi ish shu.

Arizalar yo‘li va kirishlar tartibini birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

## Ofis tarmog‘ini bo‘lish namunasi

Kichik ofisda eng foydali qadam ko‘pincha yangi qurilma emas, tarmoqni ajratishdir:

| Tarmoq | Kim ulanadi | Nimaga kira oladi |
|---|---|---|
| Ish tarmog‘i | xodim noutbuklari | internet, printer, fayl ombori |
| Mehmon Wi-Fi | mijozlar, shaxsiy telefonlar | faqat internet |
| Qurilmalar | kamera, televizor, aqlli uskunalar | faqat o‘z xizmati |

Ko‘p routerlarda mehmon tarmog‘i tayyor funksiya sifatida bor; uchinchi segment uchun qurilma imkoniyati yetishini tekshiring. Maqsad oddiy: arzon kamera yoki begona telefon buzilsa, hujumchi buxgalter kompyuteriga yetib bora olmasin.

## O‘zgarishlar jurnali namunasi

| Sana | Nima o‘zgardi | Nega | Kim |
|---|---|---|---|
| ____ | mehmon Wi-Fi yoqildi | mijozlar ish tarmog‘iga ulanayotgan edi | ____ |
| ____ | port yo‘naltirish o‘chirildi | ishlatilmayapti | ____ |

Jurnal bo‘lsa, nosozlik paytida oxirgi o‘zgarishni darhol topasiz va uni qaytarasiz. O‘zgartirishdan oldin router sozlamasining zaxira nusxasini saqlang, agar qurilmada bunday imkoniyat bo‘lsa. Ishni ish vaqtidan keyin qiling: xato qilsangiz, ofis internetsiz qolmaydi.

## Firewall nimadan himoya qilmaydi

Fishing xati, o‘g‘irlangan parol, ruxsat berilgan dasturdagi zaiflik, ichki xodim va flesh-diskdagi zararli fayl. Shu sababli [antivirus](/blog/ish-kompyuteriga-antivirus-kerakmi-va-qanday-tanlanadi/), yangilanish va [ikki bosqichli kirish](/blog/ikki-bosqichli-autentifikatsiya-nima/) bilan birga ishlatiladi.

## Sotib olishdan oldin savollar

Qurilma sotib olayotganda so‘rang: necha foydalanuvchi va tezlikka mo‘ljallangan, litsenziya yillikmi, kim sozlaydi, buzilsa kim almashtiradi, loglar qancha saqlanadi. Sozlanmagan qimmat qurilma oddiy routerdan yaxshi bo‘lmasligi mumkin.

## Nosozlik bo‘lsa

Printer yoki kassa dasturi ulanmasa, devorni butunlay o‘chirmang. Qaysi dastur va port to‘silganini aniqlang, faqat ichki tarmoq uchun tor qoida qo‘shing va sanasini yozing.

## Mutaxassisga qachon murojaat qilish

Server internetga ochiq bo‘lishi kerak bo‘lsa, filiallar birlashtirilsa yoki loglarda tushunarsiz urinishlar ko‘rinsa, o‘zingiz taxmin qilmang. Mutaxassisga tarmoq chizmasi, qurilmalar ro‘yxati va router modelini bering: shunda ish vaqti va narxi aniqroq bo‘ladi.

## Savol-javob

### Router bo‘lsa, Windows devori kerakmi?

Ha. Noutbuk boshqa tarmoqqa ulansa, router uni himoya qilmaydi.

### VPN firewall o‘rnini bosadimi?

Yo‘q, ular boshqa vazifani bajaradi: biri yo‘lni shifrlaydi, ikkinchisi trafikni filtrlaydi.

### Bepul devor yetadimi?

Kichik ofisda ichki devorlar ko‘pincha yetarli, to‘g‘ri sozlansa.

### Qanchalik tez-tez tekshirish kerak?

Har o‘zgarishdan keyin va kamida olti oyda bir marta qoidalarni ko‘rib chiqing.

## Tekshiruv natijasini saqlang

Tekshirgan sanangiz, router modeli va topilgan kamchiliklarni yozing. Keyingi safar faqat o‘zgarishlarni ko‘rasiz, ish esa ancha tez va oson bitadi.

## Xulosa

Avval borini tekshiring: router, Windows devori, mehmon tarmog‘i. Murakkablik paydo bo‘lsa, mutaxassis bilan boshqariladigan yechimni ko‘ring.

## Shu mavzuda yana

- [Kiberxavfsizlik nima: tahdidlar va biznes uchun reja](/blog/kiberxavfsizlik-nima/)
- [Server nima: turlari, vazifasi va biznesga qaysi biri](/blog/server-nima/)
- [Ikki bosqichli autentifikatsiya nima va qanday yoqiladi](/blog/ikki-bosqichli-autentifikatsiya-nima/)
