---
title: Figma kirish: brauzer, kompyuter ilovasi va telefonda
description: Figma kirish uchun figma.com/login: pochta, Google yoki SAML SSO bilan qadamlar, parolni tiklash, interfeys tili va eng ko‘p uchraydigan muammolar jadvali.
date: 2026-12-23
slug: figma-kirish
type: article
tags: Figma, Figma kirish, dizayn, akkaunt
key: figma-kirish
rubric: biznes
cohort: reach
---

Figma kirish uchun rasmiy [figma.com/login](https://www.figma.com/login) sahifasini yoki rasmiy kompyuter ilovasini oching, **Log in** tugmasini bosing va akkaunt ochgan usulingizni tanlang: pochta va parol, Google yoki kompaniyaning SAML SSO tizimi. Kirgach, fayllar ro‘yxati (shaxsiy kabinet) ochiladi.

Bu Figma’ning o‘z sahifasi emas, mustaqil qo‘llanma: bu yerda login, parol yoki kod so‘ralmaydi. Qadamlar rasmiy [kirish qo‘llanmasi](https://help.figma.com/hc/en-us/articles/360041064554) bo‘yicha.

## Kompyuterda kirish: uch usul

**Pochta va parol**

1. `figma.com` ni yoki Figma ilovasini oching.
2. Yuqoridagi **Log in** tugmasini bosing.
3. Pochta va parolni kiriting.
4. **Sign in** ni bosing.

**Google bilan.** **Log in** → **Continue with Google**. Google akkaunt ochiq bo‘lsa, faqat tasdiqlaysiz. Kompyuter ilovasida brauzer oynasi ochiladi va tasdiqlagach ilovaga qaytadi.

**SAML SSO (korporativ).** **Log in** → **Login with SAML SSO** → ish pochtasi. Domen tashkilotga ulangan bo‘lsa, keyingi qadam kompaniya tizimida bajariladi. Bu usul faqat ayrim ta’lim va tashkilot tariflarida bor, administrator o‘rnatadi.

Qaysi usul bilan ro‘yxatdan o‘tgan bo‘lsangiz, shu bilan kiring: aks holda fayllar boshqa akkauntda qolib ketishi mumkin.

## Telefonda kirish

Figma’ning iOS va Android ilovalarida pochta, Google va SAML bilan kirish mumkin. iPhone yoki iPad’da kirolmasangiz, Safari cookie fayllarini bloklamasligini tekshiring: **Settings → Safari → Privacy & Security** bo‘limida **Block all cookies** o‘chiq bo‘lsin. Ilova ochilmasa, avval Safari’da kirib, keyin ilovani qayta oching.

Ilovani faqat App Store yoki Google Play’dan oling: [Figma yuklab olish](/blog/figma-yuklab-olish/). Telefonda fayl tahrirlash imkoniyati kompyuterga nisbatan cheklangan.

## Parolni unutgan bo‘lsangiz

1. **Log in** → **Reset password**.
2. Pochtangizni yozib, yana **Reset password** ni bosing.
3. Kelgan xatdagi havola orqali yangi parol kiriting.

Google bilan kirsangiz, parol Google akkauntida o‘zgaradi. SAML SSO bo‘lsa, kompaniya IT bo‘limiga murojaat qiling. Eski pochtaga kira olmasangiz, [Figma yordam xizmatiga](https://help.figma.com/hc/en-us/articles/4418812476695) yozing.

## Muammo → sabab → yechim

| Muammo | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Parol noto‘g‘ri | Akkaunt Google bilan ochilgan | **Continue with Google** ni bosing |
| Fayllar yo‘q | Boshqa pochta bilan kirilgan | Avatar → **Add account**, to‘g‘ri pochtani tanlang |
| Xat kelmayapti | Spam yoki filtr | Spam papkasini tekshiring, `figma.com` domeniga ruxsat bering |
| Sahifa qayta-qayta login so‘raydi | Kesh yoki eski brauzer | Brauzerni yangilang yoki boshqa brauzerda urining |
| Ilova qotib qoldi | Ilova keshi | **Help → Troubleshooting → Reset Figma and Restart** |
| Sayt ochilmayapti | Brauzer juda eski | Chrome 122+, Firefox 128+, Safari 17.4+, Edge 122+ kerak |

Tizim talablari [rasmiy sahifada](https://help.figma.com/hc/en-us/articles/360039827194). Kompyuter ilovasi uchun macOS 13 yoki Windows 10 (64-bit) va yuqorisi zarur ([manba](https://help.figma.com/hc/en-us/articles/5601429983767)).

## Figma o‘zbek yoki rus tilida bormi

Rasmiy ro‘yxatda interfeys tillari: ingliz, yapon, koreys, fransuz, nemis, ispan va portugal (Braziliya). Rus va o‘zbek tili yo‘q ([manba](https://help.figma.com/hc/en-us/articles/6956360971415)). Tilni fayl yoki fayllar oynasining pastki o‘ng burchagidagi yordam tugmasi orqali yoki sozlamalarda almashtirasiz. Brauzer tarjimoni ham ishlaydi, lekin tugma nomlari chalkashishi mumkin.

## Level Marketing tajribasi: dizayn fayllarini yo‘qotmaslik

Level Marketing — Toshkentdagi marketing agentligi, jamoada target, SMM, video va analitika bo‘yicha 25 dan ortiq mutaxassis bor. Kontent va reklama materiallari bir necha kishidan o‘tganda, kimning akkauntida nima turgani muhim bo‘ladi.

Maslahatimiz: brend fayllarini xodimning shaxsiy Gmail’iga emas, kompaniya pochtasi bilan ochilgan akkauntga joylang. Yangi dizayner kelganda unga parol bermang, o‘z akkauntidan taklif qiling. Xodim ketganda ruxsatini shu kuni bekor qiling. Ikki bosqichli himoyani pochta va parol bilan kiradiganlar uchun yoqing; Google yoki SSO ishlatilsa, himoya o‘sha xizmatda sozlanadi ([manba](https://help.figma.com/hc/en-us/articles/360039817634)). Reklama kreativlaringiz qayerda turganini va ular natija berayotganini tekshirishni [bepul auditdan](/ariza/) boshlash mumkin.

## Soxta sayt va xatlardan saqlaning

Manzil `figma.com` bo‘lsin. Figma xatlari `@figma.com` yoki `@ext.figma.com` dan keladi va parol yoki 2FA kodini hech qachon so‘ramaydi ([rasmiy eslatma](https://help.figma.com/hc/en-us/articles/32242981110679)). «Faylingiz o‘chiriladi, hozir kiring» kabi shoshiltiruvchi xatlarga ishonmang: manzilni qo‘lda yozib kiring.

## Akkaunt yo‘q bo‘lsa va akkauntdan chiqish

Yangi akkaunt [figma.com/signup](https://www.figma.com/signup) da ochiladi; bepul Starter tarifida hamkorlik cheklangan ([manba](https://help.figma.com/hc/en-us/articles/360039811114)). Chiqish uchun fayllar oynasida avatar va ismni bosib, **Log out** ni tanlang. Umumiy kompyuterda albatta chiqing. Bir vaqtda 10 tagacha akkaunt bilan kirish mumkin.

## Savol-javob

### Figma’ga Google’siz kirsa bo‘ladimi?

Ha, pochta va parol bilan. Google bilan ochgan bo‘lsangiz, avval **Reset password** orqali parol yaratib, keyin u bilan kirishingiz mumkin.

### Figma shaxsiy kabineti qayerda?

Kirgandan keyin fayllar ro‘yxati ochiladi; sozlamalar avatar menyusidagi **Settings** bo‘limida.

### Talaba va o‘qituvchi alohida kiradimi?

Alohida manzil yo‘q. Ta’lim tarifini olish uchun o‘quv pochtasi bilan tasdiqlanasiz ([shartlar](https://help.figma.com/hc/en-us/articles/360041061214)); u hamma mintaqada mavjud emas.

### Figma ruscha versiyada kirsa bo‘ladimi?

Rasmiy rus interfeysi yo‘q. Ingliz tilida ishlang yoki brauzer tarjimonidan foydalaning.

## Shu mavzuda yana

- [Figma AI nima: Figma Make, kreditlar va landing prototipi](/blog/figma-ai-biznes-uchun/)
- [Google Stitch nima: AI dizayn, Figma’ga eksport va 3 ta misol](/blog/google-stitch-biznes-uchun/)
- [Bitwarden nima: jamoa uchun parol menejeri, narx va qoidalar](/blog/bitwarden-biznes-uchun/)
