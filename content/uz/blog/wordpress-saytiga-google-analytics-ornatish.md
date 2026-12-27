---
title: WordPress saytiga Google Analytics o‘rnatish: Site Kit
description: WordPress saytiga Google Analytics o‘rnatish: Site Kit plagini bilan qadamlar, G- identifikatori, tekshirish, ikki marta sanash xavfi va maxfiylik.
date: 2026-12-27
slug: wordpress-saytiga-google-analytics-ornatish
type: article
tags: wordpress, google analytics, site kit, sayt analitikasi
key: wordpress-saytiga-google-analytics-ornatish
rubric: sotuv
cohort: biz3
---

WordPress saytiga Google Analytics o‘rnatish uchun eng sodda rasmiy yo‘l — Google’ning Site Kit plagini: o‘rnatasiz, faollashtirasiz, Google hisobi bilan kirasiz va mavjud Analytics resursini tanlaysiz. Sayt ochiq bo‘lishi kerak: ta’mirlash rejimi yoki parol ortida turgan sayt ulanmaydi.

## Boshlashdan oldin nima kerak

- WordPress administrator huquqi va plagin o‘rnatish imkoni.
- Google hisobi — yaxshisi kompaniyaniki.
- Google Analytics resursi (bo‘lmasa, avval yarating: [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)).
- Saytning ochiq ishlayotgani.

[Site Kit sahifasi](https://wordpress.org/plugins/google-site-kit/) plaginni Google’ning rasmiy WordPress plagini va bepul deb tavsiflaydi; talablar sifatida WordPress 5.2+ va PHP 7.4+, shuningdek REST API ochiqligini sanaydi (2026-yil dekabr holatiga).

## Qadamlar

[Google yordam maqolasiga](https://support.google.com/analytics/answer/11898619) ko‘ra:

1. WordPress boshqaruv panelida Plugins → Add New oching.
2. «Site Kit by Google» ni qidiring va Install Now bosing.
3. Activate tugmasi bilan faollashtiring.
4. Site Kit bo‘limini oching va «Connect Google Analytics as part of your setup» belgisini qo‘ying.
5. Sign in with Google bosib, Analytics resursi bor hisobni tanlang.
6. Ruxsat bering, saytni tasdiqlang va Search Console’ga qo‘shishni yakunlang.
7. Set up Google Analytics bosing, mavjud resursni tanlang va Complete Setup bilan tugating.

Menyu nomlari WordPress va plagin versiyasiga qarab farq qilishi mumkin. Bir nechta administrator bo‘lsa, har biri o‘z Google hisobini alohida ulaydi.

## Boshqa usullar

| Usul | Kimga mos | Eslatma |
|---|---|---|
| Site Kit | Ko‘pchilikka | Kodga tegmasdan |
| Google Tag Manager | Ko‘p teg ishlatuvchiga | [Google Tag Manager: teglar, triggerlar va xatolarsiz o‘rnatish](/blog/google-tag-manager/) |
| Kodni qo‘lda qo‘shish | Dasturchi bor bo‘lsa | Shablon yangilanganda yo‘qolishi mumkin |

Faqat bittasini tanlang: ikki usul birga bo‘lsa, ko‘rishlar ikki marta sanaladi.

## Level Marketing tajribasi: sozlash hisobot uchun

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi. Ishimiz olti bosqichli jarayonga tayanadi: brif, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. Hisobot bosqichida rejani haqiqat bilan solishtiramiz.

Shu nuqtai nazardan maslahatimiz: plagin o‘rnatishdan oldin saytdan nimani bilmoqchi ekaningizni yozing. Masalan, «qaysi manbadan ariza keladi» yoki «odam narx sahifasiga yetib boryaptimi». Keyin shu savollarga mos amallarni (forma yuborish, tugma bosish) asosiy hodisa qilib belgilang. Aks holda panelda ko‘p raqam bo‘ladi, lekin qaror uchun javob bo‘lmaydi. O‘lchovni to‘g‘ri sozlashni birga ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

Hisobotda birinchi oy raqamlarini boshlang‘ich nuqta sifatida yozib qo‘ying: keyingi o‘zgarishlar shunga nisbatan baholanadi. O‘rnatilgan sanani ham qayd eting, aks holda undan oldingi davrda ma’lumot yo‘qligi savol tug‘diradi.

## O‘rnatilganini tekshirish

1. Saytni boshqa qurilmadan yoki inkognito oynada oching.
2. Analytics’da real vaqt hisobotida o‘zingizni ko‘ring.
3. Ma’lumot darhol ko‘rinmasa, kuting: plagin sahifasida yangi ulangan xizmatda ma’lumot chiqishi bir necha kun olishi mumkinligi yozilgan.
4. Sahifa manbasida yoki teg yordamchisi bilan bitta G- kodi borligini tekshiring.

Keyin o‘z tashrifingizni chiqarib tashlang: [Google Analytics 4 da o‘z tashrifingizni chiqarib tashlash](/blog/google-analytics-4-da-oz-tashrifingizni-chiqarib-tashlash/).

## Arizalarni o‘lchash

Ko‘rishlar soni o‘z-o‘zidan foydali emas. Aloqa formasi, telefon tugmasi yoki Telegram havolasi bosilishini alohida hodisa sifatida yig‘ing va reklama havolalariga UTM qo‘ying: [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/). Shartli misol: 1 000 ta tashrifdan 12 ta ariza — konversiya 1,2%. Reklama manbasi bo‘yicha ajratilsa, qaysi biriga pul sarflash kerakligi ko‘rinadi.

## Ko‘p uchraydigan xatolar

- Shablon va plagin ikkalasida ham teg bor.
- Ta’mirlash rejimi yoqiq qolgan.
- Kesh plagini eski sahifani ko‘rsatyapti — keshni tozalang.
- Resurs xodimning shaxsiy hisobida.
- Maxfiylik siyosatida analitika haqida yozilmagan.

## O‘rnatishdan oldingi qaror: resurs kimniki

Analytics resursi kompaniyaning Google hisobida yaratilsin. Pudratchi o‘z hisobida ochib bersa, hamkorlik tugaganda tarix unda qolishi mumkin. Quyidagi varaqni to‘ldiring:

| Savol | Javob (shartli misol) |
|---|---|
| Resurs qaysi hisobda | info@kompaniya |
| Kim administrator | Rahbar va marketolog |
| Pudratchiga qanday rol | Tahrirlovchi, muddati bilan |
| Saytga plagin kim o‘rnatadi | Dasturchi |
| Sana | 2027-yil 10-yanvar |

## Ma’lumot chiqmasa: tekshirish tartibi

1. Sayt tashqaridan ochilyaptimi, parol yoki ta’mirlash sahifasi yo‘qmi.
2. Plagin faolmi va Google hisobi ulanganmi.
3. Tanlangan resurs to‘g‘rimi — bir nechta resursi bor hisoblarda adashish oson.
4. Kesh tozalanganmi.
5. Cookie oynasi rozilik bermaguncha tegni to‘sib turmaganmi.
6. Brauzerdagi reklama blokirovkasi o‘chirilgan holda sinadingizmi.
7. Site Health sahifasida REST API xatosi yo‘qmi.

## Birinchi oyda nimaga qarash

Panelni har kuni titkilash shart emas. Haftada bir marta to‘rtta savolga javob yozing: qaysi manbadan ko‘p tashrif keldi, qaysi sahifa ko‘p ochildi, odamlar qayerda ketib qoldi va nechta ariza tushdi. Shartli misol: tashrif ko‘p, lekin narx sahifasidan keyin ariza yo‘q — formani qisqartirish yoki narxni tushunarliroq yozishni sinang. Bir vaqtda bitta o‘zgarish qiling va sanasini belgilang.

## Maxfiylik

Sayt foydalanuvchi ma’lumotini yig‘sa, maxfiylik siyosatida buni yozing va cookie haqida ogohlantiring. Analytics hisobotlariga ism, telefon yoki pochta kabi shaxsiy ma’lumot yubormang: ularni CRM’da saqlang. Huquqiy talablar bo‘yicha aniq savol bo‘lsa, yurist bilan maslahatlashing.

## Plagin yangilanishi va zaxira

Plagin, shablon va WordPress’ni yangilashdan oldin saytning zaxira nusxasini oling. Yangilanishdan keyin bosh sahifa va ariza formasini ochib, Analytics real vaqt hisobotida tashrif ko‘rinayotganini tekshiring. Saytni yangi shablonga o‘tkazgan dasturchiga analitika tegi qayerdan ulanganini oldindan ayting: aks holda eski kod yo‘qolishi yoki ikkinchi nusxa qo‘shilishi mumkin. Mas’ul shaxs sifatida bitta odamni belgilang va u oyda bir marta ma’lumot kelayotganini ko‘rib qo‘ysin.

## Savol-javob

### Site Kit pullikmi?

Plagin bepul; Google xizmatlarining o‘z shartlari va ayrimlarining to‘lovi bo‘lishi mumkin.

### Ma’lumot nega kechikadi?

Hisobotlar qayta ishlashni talab qiladi; real vaqt hisoboti orqali o‘rnatishni tekshiring.

### Do‘kon sayti uchun yetadimi?

Asosiy o‘lchov uchun ha, buyurtma va daromad hodisalari alohida sozlanadi.

## Xulosa

Site Kit’ni bitta usul sifatida o‘rnating, teg ikkilanmasligini tekshiring va arizalarni hodisa sifatida yig‘ing. Yordam kerak bo‘lsa, [bepul audit](/ariza/) mavjud.

## Shu mavzuda yana

- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [Google Tag Manager: teglar, triggerlar va xatolarsiz o‘rnatish](/blog/google-tag-manager/)
- [Google Analytics 4 da o‘z tashrifingizni chiqarib tashlash](/blog/google-analytics-4-da-oz-tashrifingizni-chiqarib-tashlash/)
