---
title: Passkey nima: parolsiz kirish qanday ishlaydi
description: Passkey nima: parolsiz kirish qanday ishlaydi, paroldan farqi, Google, Apple, Microsoft va Telegramda yoqish hamda telefon yo‘qolsa nima qilish.
date: 2026-12-27
slug: passkey-nima
type: article
tags: passkey, parolsiz kirish, xavfsizlik, akkaunt
key: passkey-nima
rubric: biznes
cohort: biz3
---

Passkey — bu parol o‘rniga qurilmaning o‘zi bilan kirish usuli: siz barmoq izi, yuz yoki ekran qulfi kodi bilan tasdiqlaysiz, sayt esa kriptografik kalit juftligi orqali sizni taniydi. Parol yozilmaydi, shuning uchun uni o‘g‘irlash yoki soxta saytga kiritib yuborish qiyin.

## Passkey qanday ishlaydi

Ro‘yxatdan o‘tganda qurilma shu sayt uchun ikkita kalit yaratadi: ochiq kalit serverda saqlanadi, yopiq kalit qurilmada qoladi. [Apple tushuntirishiga](https://support.apple.com/en-us/102195) ko‘ra server yopiq kalitni hech qachon bilmaydi, barmoq izi va yuz ma’lumoti ham saytga yuborilmaydi. Kirishda sayt so‘rov yuboradi, qurilma uni yopiq kalit bilan imzolaydi.

Passkey [FIDO Alliance](https://fidoalliance.org/passkeys/) standartlariga asoslanadi va aniq sayt manziliga bog‘lanadi. Shu sababli o‘xshash nomdagi soxta sahifada u ishga tushmaydi.

## Passkey paroldan nimasi bilan farq qiladi

Asosiy farq: parolni odam biladi va boshqaga aytishi mumkin, passkey’ni esa aytib bo‘lmaydi.

| Mezon | Parol | Parol + SMS kod | Passkey |
|---|---|---|---|
| Soxta saytga kiritib yuborish | mumkin | mumkin | juda qiyin |
| Eslab qolish | kerak | kerak | shart emas |
| Sayt bazasi o‘g‘irlansa | xavfli | qisman xavfli | yopiq kalit u yerda yo‘q |
| SMS kelmasa | ta’sir qilmaydi | kirib bo‘lmaydi | ta’sir qilmaydi |
| Telefon yo‘qolsa | parol qoladi | raqam kerak | zaxira yo‘l kerak |

SMS va ilova kodlari haqida: [ikki bosqichli autentifikatsiya](/blog/ikki-bosqichli-autentifikatsiya-nima/).

## Passkey qanday yoqiladi

Har bir xizmatda xavfsizlik sozlamalari orqali yaratiladi; avval telefonda ekran qulfi yoqilgan bo‘lsin.

- **Google:** akkaunt xavfsizligida passkey yarating. [Rasmiy yordamda](https://support.google.com/accounts/answer/13548313?hl=en) kamida Windows 10, macOS Ventura yoki ChromeOS 109 kompyuter, Android 9 yoki iOS 16 telefon talab qilinishi yozilgan.
- **Microsoft:** shaxsiy hisobning kengaytirilgan xavfsizlik bo‘limidan passkey qo‘shiladi ([yordam sahifasi](https://support.microsoft.com/en-us/windows/signing-in-with-a-passkey-09a49a86-ca47-406c-8acc-ed0e3c852c6d)).
- **Telegram:** Sozlamalar > Maxfiylik va xavfsizlik > Passkeys ([Telegram e’loni](https://telegram.org/blog/passkeys-and-gift-offers)).
- **Apple qurilmalari:** passkey’lar iCloud Keychain orqali qurilmalar orasida sinxronlanadi.

Telegram passkey yoqilgandan keyin ham akkaunt o‘zingiz boshqaradigan faol raqamga bog‘liq bo‘lishini tavsiya qiladi.

## Level Marketing tajribasi: kim kira olishini tartibga solish

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Marketing ishida bir nechta odam reklama kabineti, sahifa va jadvallarga kiradi, shuning uchun «parolni chatga tashlab yuborish» eng xavfli odat.

Maslahatimiz: avval ro‘yxat tuzing — Google, Telegram, reklama sahifasi egasi kim. Umumiy parol o‘rniga har xodimga o‘z akkaunti va roli berilsin, egalar akkauntida passkey yoqilsin. Xodim ketsa, rolini shu kuni oling. Kabinetingizdagi tartibni birga ko‘rib chiqishni istasangiz, [bepul auditga yoziling](/ariza/).

Akkaunt egaligi haqida ham o‘ylang: reklama sahifasi xodimning shaxsiy profiliga bog‘lanib qolgan bo‘lsa, passkey himoya qiladi-yu, xodim ketganda kirish u bilan ketadi. Egalik korxona rahbarida bo‘lsin.

Passkey yoqilgan sanani va egasining ismini bitta jadvalda saqlab qo‘ying.

## Telefon yo‘qolsa nima bo‘ladi

Sinxronlanadigan passkey yangi qurilmada akkaunt tiklangach qaytadi; qurilmada qolgan passkey uchun boshqa kirish yo‘li kerak. Google passkey qo‘shish mavjud tiklash usullarini o‘chirmasligini yozadi.

Shuning uchun uchta narsani tekshiring: tiklash telefoni va pochtasi yangi ekani, zaxira kodlar qog‘ozda saqlangani, muhim akkauntda ikkinchi qurilmada ham passkey borligi. Yo‘qolgan telefonning passkey’ini akkaunt sozlamasidan o‘chiring.

## Biznes uchun qayerdan boshlash

Birinchi bo‘lib pul va mijoz turadigan akkauntlar: egasining pochtasi, reklama kabineti egasi, Telegram administratori. Umumiy yoki birovning kompyuterida passkey yaratmang.

Jamoaga o‘tish rejasi (shartli): 1-hafta egalar, 2-hafta administratorlar, 3-hafta qolgan xodimlar va tiklash usullarini tekshirish.

## Passkey yoqishdan oldingi tekshiruv ro‘yxati

Yoqishga 10 daqiqa ketadi, tiklash yo‘lini tekshirmaslik esa akkauntdan butunlay ayrilishga olib kelishi mumkin. Avval quyidagilarni ko‘ring.

| Tekshiruv | Nega kerak | Holat |
|---|---|---|
| Telefonda ekran qulfi bor | passkey shu qulf bilan tasdiqlanadi | [ ] |
| Tiklash pochtasi va raqami yangi | qurilma yo‘qolsa kirish uchun | [ ] |
| Zaxira kodlar saqlangan | telefon yo‘q paytda | [ ] |
| Qurilma faqat sizniki | boshqa odam ocha oladigan qurilma xavfli | [ ] |
| Dastur va tizim yangilangan | eski versiya passkey’ni qo‘llamasligi mumkin | [ ] |

## Misol: uch kishilik do‘kon

Shartli misol: Chilonzordagi do‘konda egasi, sotuvchi va SMM mutaxassisi bor. Uchalasi bitta Google parolidan foydalanadi. Yangi tartibda egasi akkauntni o‘zida qoldiradi va passkey yoqadi, sotuvchiga jadvalga alohida ruxsat beradi, SMM mutaxassisiga reklama sahifasida rol ochadi. Endi parolni hech kimga yuborish shart emas, ketgan odamning ruxsati bir bosishda olinadi.

Passkey ishlamayotgan xizmat uchun parol menejeri va ikkinchi tasdiqni qoldiring. Har bir akkauntda qaysi usul yoqilganini jadvalga yozib boring — tiklash kerak bo‘lganda shu ro‘yxat vaqtni tejaydi.

## Passkey nimani hal qilmaydi

Passkey kirishni himoya qiladi, lekin akkaunt ichidagi xatolarni emas. Xodimga ortiqcha huquq berilgan bo‘lsa, u baribir ma’lumotni yuklab olishi mumkin. Zararli dastur o‘rnatilgan qurilmada ochiq turgan sessiya ham xavf ostida. Shu sababli ruxsatlarni cheklash, dasturlarni yangilash va faol sessiyalar ro‘yxatini vaqti-vaqti bilan ko‘rish kerak bo‘ladi. Firibgar telefonda kod yoki pul so‘rasa, passkey bunga aralasholmaydi.

## Kirishdagi farq: ikkita holat

Shartli holat: menejer xatdagi havolani ochadi va tanish shaklni ko‘radi. Parol va SMS kodi bilan u ikkalasini ham soxta sahifaga kiritishi mumkin. Passkey bilan esa bunday sahifada kalit topilmaydi va telefon kirishni taklif qilmaydi. Agar sahifa «passkey ishlamadi, parol kiriting» desa, to‘xtab manzilni tekshiring. Kundalik ishda esa farq tezlikda ham seziladi: kod kutish va unutilgan parolni tiklash o‘rniga telefon qulfini ochish kifoya.

## Savol-javob

### Passkey bepulmi?

Ha, bu qurilma va xizmatga o‘rnatilgan funksiya; alohida obuna talab qilinmaydi.

### Barmoq izim saytga yuboriladimi?

Yo‘q, biometrik ma’lumot qurilmada qoladi; sayt faqat imzoni oladi.

### Parolni butunlay o‘chirsa bo‘ladimi?

Xizmatga bog‘liq. Ko‘p joyda parol zaxira usul sifatida qoladi, uni ham kuchli qiling.

### Fishingdan to‘liq himoyalaydimi?

Passkey soxta saytga ishlamaydi, ammo firibgar boshqa usul bilan, masalan kodni so‘rab aldashi mumkin ([ijtimoiy injiniring](/blog/ijtimoiy-injiniring-nima/)).

## Xulosa

Passkey tez va fishingga chidamli kirish usuli. Avval eng muhim akkauntda yoqing, tiklash yo‘lini tekshiring va keyin jamoaga o‘ting.

## Shu mavzuda yana

- [Ikki bosqichli autentifikatsiya nima va qanday yoqiladi](/blog/ikki-bosqichli-autentifikatsiya-nima/)
- [Biznes akkaunt xavfsizligi: Instagram va Telegram himoyasi](/blog/biznes-akkaunt-xavfsizligi/)
- [Fishing nima: turlari, belgilari va himoyalanish yo‘llari](/blog/fishing-nima/)
