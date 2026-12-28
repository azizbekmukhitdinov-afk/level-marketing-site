---
title: Mail.ru pochta biznes uchun: bepul quti va domen pochtasi
description: Mail.ru pochtasi biznes uchun yaroqlimi: bepul quti, VK WorkSpace’da o‘z domeni pochtasi, ilova paroli, SPF/DKIM va Gmail, Yandex 360 bilan jadval.
date: 2026-12-13
slug: mail-ru-biznes-uchun
type: article
tags: mail.ru, korporativ pochta, VK WorkSpace, SPF DKIM, domen pochtasi
key: mail-ru-biznes-uchun
rubric: biznes
---

Mail.ru — Rossiyaning VK kompaniyasiga tegishli elektron pochta xizmati: oddiy bepul quti (name@mail.ru) va biznes uchun alohida mahsulot, VK WorkSpace ichidagi o‘z domeningizdagi pochta. Bepul quti yozishmalar uchun yetadi, lekin mijozlarga ketadigan xatlar uchun name@kompaniya.uz ko‘rinishidagi manzil ishonchliroq. Quyida ikkalasining farqi, sozlash va tanlash qoidasi.

## Mail.ru bepul pochta biznes uchun yaroqlimi

Bepul quti yakka tadbirkor yoki yangi boshlagan jamoa uchun ishlaydi: ro‘yxatdan o‘tish tez, qo‘shimcha to‘lov yo‘q. Muammo boshqa joyda: manzil kompaniyaga emas, odamga bog‘langan. Xodim ketsa, yozishmalar, ta’minotchilar bilan kelishuvlar va hisoblar uning shaxsiy qutisida qoladi.

Bepul qutini biznes uchun ishlatganda uchta xavf bor:

- manzil brendni ko‘rsatmaydi, ba’zi mijozlar va ta’minotchilar uni jiddiy qabul qilmaydi;
- kirishni jamoa bo‘ylab boshqarib bo‘lmaydi (kim nimani o‘qiydi, kim ketdi);
- reklama kabinetlari, bank va soliq xizmatlari ro‘yxatdan o‘tgan pochta yo‘qolsa, kirishni tiklash qiyinlashadi.

Shu sabab qoida oddiy: kompaniya nomidan yuboriladigan va ro‘yxatdan o‘tish uchun ishlatiladigan har qanday manzil o‘z domeningizda bo‘lsin. Domen nima va uni qayerdan olish haqida alohida yozganmiz: [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/).

## Mail.ru for business: VK WorkSpace nima

Mail.ru biznes mahsuloti hozir VK WorkSpace nomi bilan ishlaydi: biz.mail.ru manzili rasmiy saytda workspace.vk.ru ga yo‘naltiriladi. Sahifada "domendagi korporativ pochta" alohida ta’kidlangan: domenni tasdiqlash HTML-fayl, meta-teg yoki DNS yozuvi orqali bajariladi, buning uchun sayt bo‘lishi shart emas ([workspace.vk.ru](https://workspace.vk.ru/)).

2026-yil dekabr holatiga rasmiy sahifadagi tariflar (rublda, bir foydalanuvchi uchun oyiga):

| Tarif | Narx | Nimalar kiradi |
|---|---|---|
| Bazoviy | 309 ₽ | reklamasiz pochta, 150 GB disk, 300 kishigacha qo‘ng‘iroq, hujjatlar tahriri |
| Kengaytirilgan | 499 ₽ | 1 TB disk, 500 kishigacha qo‘ng‘iroq, o‘rnatilgan AI-yordamchi, SSO, audit jurnali |
| Individual | so‘rov bo‘yicha | yirik kompaniyalar, kamida 3 TB, alohida qo‘llab-quvvatlash |

Rasmiy sahifada bepul tarif ko‘rsatilmagan; o‘rniga sinov taklif qilinadi: 14 kun 1 ₽ ga. Sahifada mintaqalar ro‘yxati va O‘zbekistondan to‘lov shartlari yozilmagan, shuning uchun to‘lov ishlashiga kafolat berib bo‘lmaydi: to‘lashdan oldin sotuv bo‘limidan so‘rang. Narxlar o‘zgarishi mumkin, joriy summani saytdan tekshiring.

## Mail.ru Agent nima bo‘ldi

"mail ru agent" deb qidirishadi, lekin xizmat yopilgan: "Mail.ru Agent" messenjeri 2024-yil 20-avgustda ishini tugatgan, VK foydalanuvchilarga shaxsiy yozishmalar uchun VK Messenjer, ish uchun VK WorkSpace’ni tavsiya qilgan ([hi-tech.mail.ru](https://hi-tech.mail.ru/news/113756-messendzher-mailru-agent-oficialno-zavershil-rabotu/)). Agar jamoangiz hali Agent’da yozishgan bo‘lsa, ish suhbatlarini Telegram yoki o‘zingiz tanlagan korporativ messenjerga ko‘chiring.

## Xavfsizlik: ilova paroli va ikki bosqichli himoya

Pochtani Outlook, Thunderbird yoki telefon ilovasiga ulaganda asosiy parol o‘rniga ilova paroli ishlatiladi. Mail.ru yordam sahifasiga ko‘ra uni yaratish uchun qutiga telefon raqami biriktirilgan bo‘lishi kerak ([help.mail.ru](https://help.mail.ru/mail/security/protection/external)).

Qadamlar:

1. Pochtada Sozlamalar, so‘ng Barcha sozlamalar, so‘ng Xavfsizlik bo‘limiga kiring.
2. «Tashqi ilovalar uchun parollar» bo‘limida «Yaratish» tugmasini bosing (interfeys tili rus bo‘lsa, bo‘lim «tashqi ilovalar paroli» ma’nosini beradi).
3. Parolga nom bering, masalan, "telefon-menejer", shunda keyin qaysi ilovaga tegishli ekani ko‘rinadi.
4. Oddiy pochta dasturi uchun to‘liq pochta kirishini tanlang va parolni nusxalang: keyin uni ko‘rib bo‘lmaydi.

Server sozlamalari: IMAP imap.mail.ru (993, SSL/TLS), POP3 pop.mail.ru (995), SMTP smtp.mail.ru (465, SSL/TLS). Xodim ketganda uning ilova parolini o‘chiring: shu paytning o‘zida dastur tizimdan chiqadi.

Asosiy parolni xuddi shu kabi boshqa saytlarda ishlatmang; jamoa uchun parol menejeri qulay: [1Password nima: jamoa uchun parol menejeri, narx va ruxsatlar](/blog/1password-biznes-uchun/).

## SPF va DKIM: xatlar spamga tushmasligi uchun

O‘z domeningizdan xat yuborsangiz, qabul qiluvchi server "bu xatni haqiqatan shu domen egasi yubordimi" deb tekshiradi. Buning uchun DNS’da uch yozuv bo‘ladi:

| Yozuv | Vazifasi | Qayerdan olinadi |
|---|---|---|
| SPF | domen nomidan qaysi serverlar xat yubora olishini ko‘rsatadi | pochta xizmatining sozlash yo‘riqnomasi |
| DKIM | xatga raqamli imzo qo‘yadi | xizmatning domen sozlamalari |
| DMARC | tekshiruvdan o‘tmagan xat bilan nima qilishni aytadi | domen egasi o‘zi qo‘shadi |

Aniq qiymatlarni o‘zingiz o‘ylab topmang: xizmat ularni domen sozlamalarida tayyor beradi, siz DNS-panelga ko‘chirasiz. Bitta domen uchun SPF yozuvi faqat bitta bo‘ladi: ikkinchi xizmat (masalan, newsletter) qo‘shilsa, mavjud yozuvni kengaytiring, yangisini yaratmang. DNS o‘zgarishi tarqalishi uchun bir necha soatdan bir necha kungacha vaqt ketadi. Ommaviy xat yuborish rejangiz bo‘lsa, avval [Email marketing: O‘zbekistonda kimga kerak va qanday boshlash](/blog/email-marketing/) maqolasini o‘qing.

## Mail.ru, Gmail, Yandex 360: neytral taqqoslash

Narxlarni solishtirishdan oldin mezonlarni belgilang. Quyidagi jadvalda bahosiz, faqat savollar bor; javoblarni har xizmatning rasmiy sahifasidan oling.

| Mezon | Mail.ru bepul quti | VK WorkSpace | Google Workspace | Yandex 360 |
|---|---|---|---|---|
| O‘z domeni | yo‘q | ha | tekshiring | tekshiring |
| Bepul variant | ha | rasmiy sahifada ko‘rsatilmagan | tekshiring | tekshiring |
| Interfeys tili | rasmiy sahifada tekshiring | rus | rasmiy sahifada tekshiring | rus |
| Admin-panel | yo‘q | ha | tekshiring | tekshiring |
| O‘zbekistondan to‘lov | kerak emas | rasmiy sahifada yozilmagan | tekshiring | tekshiring |

Boshqa variantlar haqida batafsil: [Gmail nima: o‘z domeni pochtasi, 5 kishilik jamoa sozlamasi](/blog/gmail-biznes-uchun/), [Google Workspace nima: tariflar, 8 xodim narxi va admin](/blog/google-workspace-biznes-uchun/) va [Yandex 360 nima: biznes uchun pochta, Disk, Telemost va narx](/blog/yandex-360-biznes-uchun/). Shifrlash muhim bo‘lsa: [Proton Mail nima: shifrlangan pochta, tariflar va kimga kerak](/blog/proton-mail-biznes-uchun/).

## Level Marketing tajribasi: pochta reklama arizasini yo‘qotmasligi uchun

Level Marketing — Toshkentdagi marketing agentligi: bizga 3 yil, jamoamizda 25+ mutaxassis, 200+ loyiha va 30+ brend ishonchi. Reklama ariza olib keladi, har bir ariza haqidagi xabar esa kerakli odamlarga yetib borishi shart. Shu sababli pochta haqida amaliy maslahatlar.

Birinchisi: lid-forma bildirishnomalari va CRM’dan xabarlar kompaniyaning umumiy manzilida (masalan, info@) emas, bir kishining shaxsiy qutisida yig‘ilmasin. Ariza kelganda javob 30 daqiqa ichida berilishi kerak, ya’ni xabar kamida ikki odamga bir vaqtda yetsin. Ikkinchisi: reklama kabineti, Instagram va domen hisoblari o‘z domeningizdagi manzilga bog‘lansin, bir xodimning shaxsiy Mail.ru qutisiga emas, chunki xodim ketsa, kirish ham ketadi.

Uchinchisi: oylik hisobotni mijoz ofisida shaxsan taqdim etamiz. Siz esa pudratchilar bilan kelishuvlarni yozma ravishda, kompaniya manzillarida yuriting va ish yozishmalarini xodimlarning shaxsiy qutilarida emas, korporativ domendagi qutida saqlang. Bu o‘zingiz uchun ham foydali: ixtiloflarda yozma iz qoladi.

| Vazifa | Qayerda bo‘lishi kerak |
|---|---|
| Lid bildirishnomalari | umumiy manzil, kamida 2 qabul qiluvchi |
| Reklama va ijtimoiy tarmoq hisoblari | domen pochtasi |
| Mijozga ketadigan xatlar | name@kompaniya.uz |
| Shaxsiy yozishmalar | shaxsiy quti |

Pochta va reklamani bir tizimga ulashni xohlasangiz, [bepul auditga ariza qoldiring](/ariza/): reklamangiz ariza qayerga tushayotganini birga ko‘rib chiqamiz. Arizaga tezkor javobning sotuvga ta’siri haqida: [Arizaga javob berish tezligi sotuvga qanday ta'sir qiladi](/blog/arizaga-javob-tezligi/).

## Shartli misol: 6 kishilik jamoa uchun narx

Quyidagi hisob shartli, haqiqiy kurs emas. Faraz qiling: 6 xodim, VK WorkSpace Bazoviy tarifi, 309 ₽ x 6 = 1 854 ₽ oyiga. 1 ₽ = 150 so‘m deb shartli olsak, bu 278 100 so‘m oyiga yoki yiliga taxminan 3,3 mln so‘m. Bunga domen (.uz yoki .com) narxi qo‘shiladi. To‘lov va kurs bo‘yicha aniq summani to‘lov paytidagi shartlarga qarab hisoblang: rubl kursi va bank komissiyasi natijani o‘zgartiradi.

## AI Mail.ru bilan: nima tasdiqlangan, nima yo‘q

VK WorkSpace Kengaytirilgan tarifida rasmiy sahifada o‘rnatilgan AI-yordamchi ko‘rsatilgan; Bazoviy tarif va bepul qutiga nisbatan rasmiy sahifada AI funksiyalari yozilmagan. Shuning uchun pochta yonida tashqi AI (ChatGPT, Claude, Gemini) ishlatish mumkin. Misol uchun so‘rov:

> Quyidagi mijoz xatiga o‘zbek tilida rasmiy-iliq javob yoz. Maqsad: narxni aniqlashtirish va ertaga qo‘ng‘iroq vaqtini kelishish. 5 gapdan oshmasin. Xat: [matn]

Maxfiy ma’lumotni (shartnoma summalari, pasport, karta raqami) AI’ga yuklamang; ishlatish uchun shaxsiy ma’lumotlarni olib tashlang.

## Domen pochtasiga o‘tish: bir haftalik chek-list

O‘tishni quti buzilgan yoki xodim ketib bo‘lgan paytga qoldirmang. Bir haftalik reja:

1. 1-kun. Shaxsiy qutilarga ro‘yxatdan o‘tgan barcha xizmatlarni yozib chiqing: reklama kabinetlari, bank, soliq xizmatlari, hosting, ijtimoiy tarmoqlar.
2. 2-kun. Domen sotib oling yoki tekshiring, pochta xizmatini tanlang va domenni tasdiqlang.
3. 3-kun. MX, SPF va DKIM qo‘shing, shaxsiy qutingizga sinov xati yuboring va u spamga emas, "Kiruvchi" papkaga tushganini tekshiring.
4. 4–5-kun. Xodimlar qutilari va arizalar uchun umumiy manzil yarating; telefonlarni ilova parollari orqali ulang.
5. 6-kun. Xizmatlarni shaxsiy qutilardan korporativ qutiga o‘tkazing, reklama kabinetlari va bankdan boshlab.
6. 7-kun. Eski qutida yangi manzilga havolali avtojavob yoqing va mijozlarga manzil o‘zgargani haqida xabar bering.

Eski qutini o‘chirmang: unutib qo‘ygan xizmatlardan xatlar yana bir necha oy kelishi mumkin.

## Kimga kerak

- **Bepul quti**: faqat shaxsiy yozishma yoki yangi g‘oya testi uchun.
- **VK WorkSpace**: rus tilida ishlaydigan, Rossiya bilan aloqasi bor jamoa; to‘lov shartlarini oldindan aniqlang.
- **Google Workspace yoki Yandex 360**: boshqa mezonlar bo‘yicha qulayroq bo‘lishi mumkin: o‘zbekcha interfeys, to‘lov, jamoaning odatlari.

Ixtiyoriy variantda ham asosiy tamoyil bitta: manzil kompaniyaga tegishli bo‘lsin, odamga emas.

## Savol-javob

### Mail.ru O‘zbekistonda ishlaydimi?

Bepul quti odatda brauzerda ochiladi, lekin hozirgi holatni siz o‘zingiz tekshirasiz, chunki xizmat mintaqaviy cheklovlarga uchrashi mumkin. VK WorkSpace sahifasida mintaqalar ro‘yxati berilmagan.

### Mail.ru’da o‘z domenim bo‘lgan pochta ochsa bo‘ladimi?

Ha, bu VK WorkSpace orqali amalga oshadi: domenni tasdiqlab, MX, SPF va DKIM yozuvlarini qo‘shasiz. Oddiy bepul quti buni qo‘llamaydi.

### Ilova paroli nima uchun kerak?

Pochta dasturiga asosiy parol o‘rniga alohida parol beriladi. Dastur yo‘qolsa yoki xodim ketsa, faqat shu parolni o‘chirasiz, hisob himoyalangan qoladi.

### Mail.ru Agent hali ishlaydimi?

Yo‘q: xizmat 2024-yil 20-avgustda yopilgan.

## Xulosa

Bepul Mail.ru qutisi shaxsiy foydalanish uchun, kompaniya uchun esa o‘z domeningizdagi pochta kerak: VK WorkSpace — variantlardan biri, Google Workspace va Yandex 360 — boshqalari. Qaysi tarif mos kelishini hisoblab, arizalar yo‘qolmaydigan tizim qurmoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Gmail nima: o‘z domeni pochtasi, 5 kishilik jamoa sozlamasi](/blog/gmail-biznes-uchun/)
- [Yandex 360 nima: biznes uchun pochta, Disk, Telemost va narx](/blog/yandex-360-biznes-uchun/)
- [Google Workspace nima: tariflar, 8 xodim narxi va admin](/blog/google-workspace-biznes-uchun/)
