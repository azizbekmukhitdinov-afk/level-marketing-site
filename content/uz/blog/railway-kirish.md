---
title: Railway kirish: GitHub, email va telefon orqali
description: Railway kirish: railway.com akkauntiga GitHub yoki email havolasi bilan, telefon ilovasi va CLI orqali kirish, ro‘yxatdan o‘tish, xatolar va soxta sayt.
date: 2026-12-24
slug: railway-kirish
type: article
tags: Railway, Railway kirish, deploy, bulut xosting
key: railway-kirish
rubric: biznes
cohort: reach
---

Railway (sayt va botlarni joylaydigan bulut platformasi) akkauntiga [railway.com](https://railway.com/) orqali kirasiz: **Login** tugmasini bosing va ro‘yxatdan o‘tganda ishlatgan usulni tanlang: GitHub, Google yoki email. Email bilan parol yo‘q, pochtaga bir martalik kirish havolasi keladi.

Bu mustaqil qo‘llanma, Railway sahifasi emas. Login ma’lumotlarini bizga yozmang. Ekran ko‘rinishi farq qilishi mumkin.

## Avval: qaysi «Railway» kerak

| Izlayotganingiz | Manzil |
|---|---|
| Kod, sayt, bot joylash | railway.com (shu maqola) |
| O‘zbekistonda poyezd chiptasi | [eticket.railway.uz](https://eticket.railway.uz) |
| Qirg‘izistonda poyezd chiptasi (railway.kg) | [ticket.railway.kg](https://ticket.railway.kg) |

Chipta saytlaridagi akkaunt bulut platformasidagi akkauntga aloqasi yo‘q.

## Kompyuterda kirish

1. railway.com manzilini o‘zingiz yozing.
2. **Login** ni bosing.
3. GitHub yoki Google’ni tanlasangiz, shu akkauntda ruxsat bering.
4. Email bilan kirsangiz, manzilni yozing va pochtadagi havolani oching. Havola bir marta ishlaydi va muddati tugaydi: kelmasa, «Spam» papkasini tekshirib, yangisini so‘rang.
5. Ikki bosqichli tekshiruv yoqilgan bo‘lsa, autentifikator kodini kiriting yoki passkey’dan foydalaning.

Eng muhim qoida: [Railway kirish bo‘yicha izohida](https://blog.railway.com/p/security-disclosure-recommendation-recover-account-access) yozilishicha, birinchi marta ro‘yxatdan o‘tgan GitHub yoki email bilan kiring. Boshqasini tanlasangiz, loyihasiz yangi bo‘sh akkaunt ochiladi.

## Ro‘yxatdan o‘tish

Alohida shakl shart emas: railway.com’da GitHub yoki email bilan birinchi marta kirganingizda akkaunt yaratiladi. [Qoidaga ko‘ra](https://docs.railway.com/access/accounts) bir odamga bitta akkaunt, bu email, GitHub va to‘lov usuli tekshiruvi bilan nazorat qilinadi. Bepul reja haqida [Railway yuklab olish](/blog/railway-yuklab-olish/) maqolasida yozilgan.

## Telefondan kirish

iPhone’da rasmiy ilova uch yo‘l beradi ([hujjat](https://docs.railway.com/platform/mobile-app)): **Sign in with Apple**, **Login with Browser** va **Scan QR Code**. QR uchun kompyuterda akkauntga kirgan holda railway.com/mobile/login sahifasini oching va ilovada skanerlang. Android ilovasi Google Play’da bor, uning kirish ekrani farq qilishi mumkin. Ilovalarni qayerdan olish [shu yerda](/blog/railway-yuklab-olish/).

## Terminaldan (CLI) kirish

1. `railway login` buyrug‘ini ishga tushiring: brauzer ochiladi.
2. Brauzersiz server yoki SSH’da `railway login --browserless` yozing: kod va manzil chiqadi, kodni istalgan qurilmada kiriting ([CLI hujjati](https://docs.railway.com/cli/login)).
3. Kim sifatida kirganingizni `railway whoami` bilan tekshiring.

CI tizimida `RAILWAY_TOKEN` o‘rnatilgan bo‘lsa, CLI interaktiv kirishni o‘tkazib yuboradi: kutilmagan «Unauthorized» chiqsa, shu o‘zgaruvchini ham tekshiring.

## Kirgandan keyin tekshiring

Akkaunt sozlamalari o‘ng yuqoridagi profil rasmi orqali **Account Settings** bo‘limida ochiladi ([hujjat](https://docs.railway.com/access/accounts)).

1. Ikki bosqichli tekshiruvni yoqing: autentifikator ilovasi yoki passkey ([MFA hujjati](https://docs.railway.com/access/multi-factor-authentication)).
2. Tiklash kodlarini saqlang. Har bir kod bir marta ishlaydi, tugab qolsa, yangisini yarating.
3. Xavfsizlik sahifasidagi faol brauzer va CLI sessiyalarini ko‘ring, notanishini bekor qiling.
4. Akkaunt emaili hali ham o‘zingizda ekanini tekshiring.
5. To‘lov bo‘limida qaysi karta turganini va joriy sarfni ko‘ring.

Akkauntni o‘chirishga shoshilmang: hujjatga ko‘ra barcha loyiha va ma’lumotlar o‘chadi, ishlatilgan resurslar uchun yakuniy hisob esa baribir yechiladi.

## Level Marketing tajribasi: kirish huquqini kompaniyada saqlang

Level Marketing — Toshkentdagi marketing agentligi, 200 dan ortiq loyihada ishlaganmiz. O‘z CRM’imizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va javobsiz qolgan lidni eslatadi, shuning uchun serverdagi xizmat to‘xtasa, ariza ishlov ham to‘xtashini yaxshi tushunamiz.

Biznesga maslahatimiz: bot yoki CRM Railway’da ishlasa, akkauntni ketib qolishi mumkin bo‘lgan bitta dasturchining shaxsiy pochtasiga ochmang. Kompaniya pochtasi yoki GitHub tashkiloti bilan ishlang, ikki bosqichli tekshiruvni yoqing va tiklash kodlarini rahbar ham biladigan xavfsiz joyda saqlang. Kim kira olishi va to‘lov kimning kartasidan ketishini bir varaqqa yozib qo‘ying.

Arizalar qayerda yo‘qolayotganini birga tekshirish uchun [bepul auditga yoziling](/ariza/).

## Kirmayapti: sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Panel bo‘sh, loyihalar yo‘q | boshqa email yoki GitHub bilan kirilgan | chiqib, asl usul bilan kiring |
| Havola kelmayapti | spam, eski havola | yangisini so‘rang |
| GitHub aylanib qoladi | eski ruxsat | GitHub ilovalar ro‘yxatidan Railway’ni olib tashlab, qayta kiring |
| Sahifa xato beradi | cookie yoki kengaytma | shaxsiy oynada sinang |
| 2FA telefoni yo‘q | qurilma almashgan | tiklash kodini ishlating |
| CLI kirmayapti | eski sessiya | `railway logout`, keyin `railway login` |

Hech biri yordam bermasa, [status.railway.com](https://status.railway.com/) ni tekshiring va support@railway.com ga yozing. Email va GitHub foydalanuvchi nomingizni ko‘rsating. 2026-yil 21-oktyabrdagi xavfsizlik hodisasida Railway barcha sessiyalarni bekor qilgan, shuning uchun eski kirish yoki token ishlamay qolgan bo‘lsa, qayta kiring va yangi token yarating.

## Soxta saytni tanish

- Manzil aynan railway.com bo‘lsin.
- Kirish havolasini faqat o‘zingiz so‘rasangiz oching.
- Token, tiklash kodi va passkey’ni hech kimga bermang.
- «Cheksiz kredit» beraman degan botlarga ishonmang.
- `RAILWAY_TOKEN`’ni ochiq repozitoriyga qo‘ymang.

## Savol-javob

### Railway kirish manzili qaysi?

railway.com, **Login** tugmasi.

### Railway ro‘yxatdan o‘tish qanday?

GitHub, Google yoki email bilan birinchi kirishda akkaunt ochiladi.

### Railway parolini qanday tiklayman?

Email bilan kirishda parol yo‘q: yangi havola so‘rang.

### railway.kg ga qanday ro‘yxatdan o‘taman?

Bu Qirg‘iziston temir yo‘l chiptalari, bulut xizmati emas. Qadamlarini shu saytdagi ko‘rsatmadan ko‘ring.

## Shu mavzuda yana

- [Railway yuklab olish: telefon ilovasi va CLI o‘rnatish](/blog/railway-yuklab-olish/)
- [GitHub ro‘yxatdan o‘tish: akkaunt ochish qadamlari](/blog/github-royxatdan-otish/)
- [Netlify nima: AI landingni 10 daqiqada onlayn qilish](/blog/netlify-biznes-uchun/)
