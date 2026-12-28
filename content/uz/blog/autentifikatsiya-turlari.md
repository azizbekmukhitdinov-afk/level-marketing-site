---
title: Autentifikatsiya turlari: parol, SMS, ilova, passkey
description: Autentifikatsiya turlari: parol, SMS kod, ilova kodi, push, passkey, biometriya va E-imzo. Xavfsizlik jadvali, jamoa uchun tanlash va sozlash tartibi.
date: 2026-12-27
slug: autentifikatsiya-turlari
type: article
tags: autentifikatsiya, parol, passkey, ikki bosqichli kirish, xavfsizlik
key: autentifikatsiya-turlari
rubric: biznes
cohort: biz3
---

Autentifikatsiya turlari uch omilga tayanadi: bilgan narsangiz (parol, PIN), sizdagi narsa (telefon, kalit) va o‘zingiz (barmoq izi, yuz). Amalda ko‘p uchraydigan shakllari — parol, SMS yoki email kod, ilova kodi, push tasdiq, passkey, apparat kaliti, biometriya va elektron imzo. Ikki omil birga qo‘llansa, himoya sezilarli kuchayadi.

Autentifikatsiya «siz kimsiz?» degan savolga javob beradi. Undan keyingi «nimaga ruxsat bor?» savoli avtorizatsiya deb ataladi.

## Uch omil va bir nechta omilli kirish

| Omil | Misol | Zaif joyi |
|---|---|---|
| Bilgan narsa | parol, PIN | taxmin qilish, o‘g‘irlash, aldab so‘rash |
| Egalik qilinadigan narsa | telefon, apparat kaliti | yo‘qotish, SIM almashtirish |
| Biometriya | barmoq izi, yuz | almashtirib bo‘lmaydi, qurilmaga bog‘liq |

Ikki yoki undan ko‘p **turli** omil qo‘llansa, bu ko‘p omilli autentifikatsiya. Parol va ikkinchi parol bir omilning ikki marta takrorlanishi, xolos.

## Turlar bo‘yicha taqqoslash

| Usul | Fishingga chidamlilik | Qulaylik | Qayerda o‘rinli |
|---|---|---|---|
| Faqat parol | past | o‘rtacha | muhim bo‘lmagan xizmatlar |
| Parol + SMS | o‘rtacha-past | yuqori | boshqa usul yo‘q bo‘lsa |
| Parol + ilova kodi | o‘rtacha | o‘rtacha | ish pochtasi, CRM, reklama kabineti |
| Push tasdiq | o‘rtacha | yuqori | korporativ tizimlar |
| Passkey | yuqori | yuqori | qo‘llab-quvvatlaydigan xizmatlar |
| Apparat kaliti | yuqori | o‘rtacha | administratorlar, moliya |

«Fishingga chidamlilik» — soxta sahifa kod yoki parolni olib ketishi qanchalik qiyinligi. Bahoni nisbiy deb o‘qing.

## Parol: hali ham asosiy usul

AQSh standartlar institutining [NIST SP 800-63B qo‘llanmasi](https://pages.nist.gov/800-63-4/sp800-63b.html) yangi tahririda yagona omil sifatidagi parol kamida 15 belgi bo‘lishi, ko‘p omilli kirish qismida esa kamida 8 belgi bo‘lishi talab qilinadi. Shu hujjat parolni muddat bo‘yicha majburan almashtirishni talab qilmaslikni va faqat buzilish belgisi bo‘lsa almashtirishni aytadi. Ya’ni «har oy yangi parol» qoidasidan ko‘ra uzun va noyob parol foydaliroq.

## SMS, ilova kodi va push

SMS qulay, ammo SIM kartani almashtirib olish yoki kodni telefon orqali aldab so‘rash xavfi bor. NIST bu kanalni cheklangan usul deb hisoblaydi va email’ni alohida kanal sifatida ishlatmaslikni aytadi. Ilova kodi (masalan, [Google Authenticator](/blog/google-authenticator-biznes-uchun/)) internetsiz ham ishlaydi, lekin kodni soxta sahifaga kiritib yuborish mumkin. Push tasdiqda esa odam o‘ylamay «ha» bosib yuborishi xavfi bor.

## Passkey va apparat kaliti

Passkey — parol o‘rniga qurilmada saqlanadigan kriptografik kalit: barmoq izi yoki PIN bilan tasdiqlaysiz. [FIDO Alliance](https://fidoalliance.org/passkeys/) uni fishingga chidamli usul sifatida targ‘ib qiladi, chunki kalit aniq sayt manziliga bog‘lanadi. Apparat kaliti alohida kichik qurilma; u yo‘qolganda kirish uchun zaxira kalit kerak bo‘ladi.

## O‘zbekistonda elektron imzo va OneID

Davlat xizmatlarida ko‘pincha [OneID yagona identifikatsiya tizimi](https://id.egov.uz/) va [E-imzo](https://e-imzo.uz/) (elektron raqamli imzo) ishlatiladi. E-imzo faylingizni va parolingizni buxgalter yoki tanishingizga berib qo‘ymang: u sizning nomingizdan hujjat imzolaydi. Qaysi xizmatda qaysi usul qabul qilinishini shu xizmatning rasmiy sahifasidan tekshiring.

## Level Marketing tajribasi: kirishlar ro‘yxati muhim

Level Marketing — 25 dan ortiq mutaxassisga ega Toshkent marketing agentligi; biz 200 dan ortiq loyiha bilan ishlaganmiz va Meta kabinetlarida 700 000 dollardan ortiq reklama budjeti boshqarganmiz. Shuning uchun biznes egalariga kirish huquqini marketingning bir qismi deb qarashni maslahat beramiz.

Amaliy tavsiya: reklama kabineti, sahifa va CRM uchun har kim o‘z akkaunti bilan kirsin, umumiy login bo‘lmasin. Ikkinchi omilni yoqing va tiklash kodlarini rahbar saqlaydigan joyga yozib qo‘ying. Xodim yoki pudratchi ishini tugatsa, ruxsatni o‘sha kuni oling. Yangi odamga esa faqat vazifasiga yetarli huquq bering: kontent yozuvchiga to‘lov sozlamalari kerak emas.

Oyiga bir marta foydalanuvchilar ro‘yxatini ochib, har bir ismning yonida kim ekanini va qanday huquqi borligini yozib chiqing. Notanish yozuv topilsa, avval ruxsatni to‘xtating, keyin surishtiring.

Reklama tizimingizdagi tartibni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

## Jamoa uchun qaysi usulni tanlash

| Kim | Tavsiya |
|---|---|
| Rahbar va moliya | passkey yoki apparat kaliti, zaxira kalit |
| Marketolog va sotuvchi | parol menejeri + ilova kodi |
| Vaqtinchalik pudratchi | alohida akkaunt, muddati cheklangan |
| Mijoz (sayt kabineti) | oddiy usul + zaxira tiklash yo‘li |

Parollarni jamoada almashish uchun xabar emas, [parol menejeri](/blog/1password-biznes-uchun/) ishlating.

## Yoqish tartibi

1. Eng muhim akkauntdan boshlang: asosiy pochta. U qo‘ldan ketsa, parolni tiklash orqali boshqa akkauntlar ham qo‘ldan ketishi mumkin.
2. Xavfsizlik sozlamasida mavjud usullarni ko‘ring, passkey yoki ilova kodini tanlang.
3. Zaxira kodlarni chop eting yoki alohida saqlang.
4. Ikkinchi qurilma yoki zaxira kalit qo‘shing.
5. Telefon raqami o‘zgarsa, eskisini o‘chirishdan oldin yangisini kiriting.

Batafsil qadamlar [ikki bosqichli autentifikatsiya](/blog/ikki-bosqichli-autentifikatsiya-nima/) maqolasida.

## Kirishni tiklash: eng ko‘p unutiladigan qism

Kuchli kirish usuli yomon tiklash yo‘li bilan birga kelsa, foydasi kamayadi. Har bir muhim akkaunt uchun quyidagi qaydni to‘ldiring:

| Akkaunt | Asosiy usul | Zaxira usul | Tiklash raqami kimniki | Mas’ul |
|---|---|---|---|---|
| Ish pochtasi | passkey | zaxira kodlar | kompaniya | rahbar |
| Reklama kabineti | ilova kodi | ikkinchi administrator | har adminning o‘zi | marketolog |
| CRM | parol + kod | administrator tiklaydi | xodim | sotuv rahbari |

Jadval shartli misol. Asosiy xavf — tiklash raqami ketgan xodimning shaxsiy telefonida qolishi. Shuning uchun ishdan ketish tartibiga «tiklash ma’lumotlarini almashtirish» bandini qo‘shing.

## Mijozlar uchun kirishni loyihalashda

Saytingizda mijoz kabineti bo‘lsa, eng qattiq usulni majburlash ro‘yxatdan o‘tishni kamaytirishi mumkin. Xavfga qarab qadam qo‘ying: katalogni ko‘rish uchun kirish shart emas, buyurtma uchun telefon kodi yetadi, to‘lov rekvizitini o‘zgartirishda esa qo‘shimcha tasdiq so‘raladi. Parolni o‘zingiz ochiq matnda saqlamang va xodimga mijoz kodini aytishni so‘rashni taqiqlang: haqiqiy xizmat hech qachon kodni telefon orqali so‘ramaydi degan qoidani mijozlarga ham eslatib qo‘ying.

## Savol-javob

### Biometriya parol o‘rnini to‘liq bosadimi?

Ko‘pincha u qurilmadagi kalitni ochadi, o‘zi serverga yuborilmaydi. Qurilma ishlamasa, zaxira usul kerak bo‘ladi.

### Qaysi usul eng xavfsiz?

Fishingga chidamli usullar — passkey va apparat kaliti. Baribir tiklash yo‘li zaif bo‘lsa, butun himoya zaiflashadi.

### SMS’ni o‘chirish kerakmi?

Boshqa usul bo‘lsa, unga o‘ting. Hech narsa bo‘lmagandan SMS ancha yaxshi.

### Autentifikatsiya va avtorizatsiya farqi?

Birinchisi shaxsni tasdiqlaydi, ikkinchisi nima qilishga ruxsat borligini belgilaydi.

## Xulosa

Eng katta foyda uch qadamdan keladi: noyob uzun parol, muhim joylarda ikkinchi omil yoki passkey va oldindan tayyorlangan tiklash yo‘li.

## Shu mavzuda yana

- [Ikki bosqichli autentifikatsiya nima va qanday yoqiladi](/blog/ikki-bosqichli-autentifikatsiya-nima/)
- [Google Authenticator nima: kodlar, ko‘chirish va jamoa qoidasi](/blog/google-authenticator-biznes-uchun/)
- [1Password nima: jamoa uchun parol menejeri, narx va ruxsatlar](/blog/1password-biznes-uchun/)
