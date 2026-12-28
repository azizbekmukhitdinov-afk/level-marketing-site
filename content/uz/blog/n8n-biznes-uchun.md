---
title: n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM
description: n8n nima, narxi qancha (2026-yil dekabr holatiga), o‘z serveringizda bepul ishlatish va lid → CRM → Telegram jarayonining tayyor sxemasi hamda hisobi.
date: 2026-12-10
slug: n8n-biznes-uchun
type: article
tags: n8n, avtomatlashtirish, lid, CRM, AI agent
key: n8n-biznes-uchun
rubric: biznes
---

n8n — bu kodsiz (no-code) avtomatlashtirish platformasi: siz bloklarni chizib, bir ilovadan boshqasiga ma’lumot o‘tkazadigan «workflow» (jarayon) yig‘asiz. Masalan, reklamadan kelgan lid avtomatik CRM’ga tushadi va menejerga Telegram’da xabar boradi. n8n’ni o‘z serveringizda bepul o‘rnatish mumkin, bulutli versiyasi esa pullik.

## n8n nima va u nimani avtomatlashtiradi

Har bir jarayon bir «trigger»dan (hodisa) boshlanadi: forma to‘ldirildi, xabar keldi, soat 9:00 bo‘ldi. Keyin «node»lar zanjiri ishlaydi: ma’lumotni olish, shartni tekshirish, boshqa ilovaga yozish. Biznes uchun odatiy misollar:

- reklama lid formasi → CRM → menejerga Telegram xabari;
- yangi mijoz → Google Sheets qatori → ish jadvalidagi topshiriq;
- kunlik hisobot: reklama xarajati va lidlar soni Telegram guruhiga;
- sotuvdan keyin 3 kunda eslatma xabari.

n8n AI bloklarini ham beradi: agentlar, MCP va AI node’lari. Ya’ni jarayon ichida «bu lidni tasnifla» yoki «javob matnini yoz» degan qadam qo‘shish mumkin. Bu haqda [AI agent yaratish](/blog/ai-agent-yaratish/) maqolasida qadamlar bor.

## n8n narxi: 2026-yil dekabr holatiga

Narx tarifga va «execution» (jarayonning bir marta ishga tushishi) soniga bog‘liq. Rasmiy sahifa ([n8n.io/pricing](https://n8n.io/pricing/)) bo‘yicha, yillik to‘lovda oyiga:

| Tarif | Narx | Execution / oy | Qayerda ishlaydi |
|---|---|---|---|
| Starter | €20 | 2 500 | n8n Cloud |
| Pro | €50 | 10 000 | n8n Cloud |
| Business | €667 | 40 000 | faqat o‘z serveringizda |
| Enterprise | kelishuv | kelishiladi | bulut yoki o‘z serveri |

Hamma tarifda workflow soni cheklanmagan: to‘lov jarayonlar sonidan emas, ishga tushishlar sonidan hisoblanadi. Sahifada oylik to‘lov narxlari ko‘rsatilmagan, faqat yillik; 20 kishidan kam kompaniyalar uchun Business’da 50% chegirma yozilgan. Starter’da AI yordamchi uchun oyiga 1 600 kredit, Pro’da 9 600 kredit beriladi. Sharoitlar o‘zgaradi, to‘lashdan oldin sahifani tekshiring.

### n8n bepulmi

Ha, o‘z serveringizda: GitHub’dagi «Community» versiyasini litsenziya kalitisiz o‘rnatsangiz, u bepul Community nashri sifatida ishlaydi ([docs.n8n.io/hosting](https://docs.n8n.io/hosting/)). Lekin «bepul» faqat dasturga tegishli: server, zaxira nusxa va xavfsizlik uchun siz o‘zingiz javobgarsiz. Litsenziya shartlarini (tijorat foydalanish) o‘rnatishdan oldin rasmiy hujjatda o‘qing.

### Bulut yoki o‘z serveri: qaror jadvali

| Savol | Bulut | O‘z serveri |
|---|---|---|
| Texnik mutaxassis bormi | shart emas | kerak (Docker) |
| Ma’lumotlar qayerda | n8n bulutida | sizning serveringizda |
| Xarajat | oylik tarif | server + sizning vaqtingiz |
| Zaxira/yangilash | n8n qiladi | siz qilasiz |

O‘z serveri uchun yo‘riqnoma bo‘yicha bir qatorli o‘rnatish skripti, Docker Compose, shuningdek AWS, Azure, Google Cloud, DigitalOcean, Hetzner kabi provayderlar ko‘rsatilgan. npm orqali o‘rnatish faqat sinov uchun va n8n 3.0’dan boshlab eskirgan deb belgilangan.

## n8n workflows: lid → CRM → Telegram (tayyor sxema)

Bu jarayon ko‘pchilik uchun eng foydali. Reklamadan [lid](/blog/lid-nima/) kelganda menejer buni bir necha daqiqada bilishi kerak: kechikkan javob mijozni raqobatchiga yo‘qotishi mumkin.

Sxema:

1. **Trigger:** webhook yoki forma — yangi lid keldi (ism, telefon, xizmat).
2. **Tekshiruv:** telefon raqami formatda bo‘lsa davom et; bo‘lmasa «xato» ro‘yxatiga yoz.
3. **Dubl tekshiruvi:** shu telefon CRM’da bormi? Bo‘lsa — yangi karta ochma, mavjud kartaga izoh qo‘sh ([CRM’da dubllar](/blog/crmda-dubllar/)).
4. **CRM’ga yozish:** yangi bitim, manba «Meta lid formasi».
5. **Telegram:** mas’ul menejerga xabar: «Yangi lid: Ali, +998…, xizmat: …, 5 daqiqada qo‘ng‘iroq qiling».
6. **Eslatma:** 15 daqiqada CRM’da «qo‘ng‘iroq qilindi» belgisi bo‘lmasa, rahbarga xabar.

Formani CRM’ga ulashning boshqa usullari va tekshiruv ro‘yxati — [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/) maqolasida; Telegram tomoni uchun [Telegram va CRM integratsiyasi](/blog/telegram-crm-integratsiya/).

### Hisob: execution yetadimi (shartli misol)

Oyiga 600 lid, har biri 1 ta asosiy jarayon + 1 ta eslatma tekshiruvi bo‘lsa — 1 200 ta ishga tushish. Starter (2 500) yetadi. Agar qo‘shimcha ravishda kuniga bitta hisobot (30) va har lidga 2 ta tekshiruv (1 200) qo‘shilsa, jami taxminan 2 430 — Starter chegarasiga yaqin. Qoida: execution’ni «lid soni × jarayondagi alohida ishga tushishlar» deb hisoblang va 30% zaxira qoldiring. Raqamlar shartli; o‘z jarayoningizni sanab ko‘ring.

## Level Marketing tajribasi: lidni tez qayta ishlash va AI

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25+ mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjet. Avtomatlashtirish haqida bizning amaliy qoidalarimiz.

Birinchi: reklama raqami lid sotuvga aylangan degani emas. Bizning kabinetlarimiz bo‘yicha o‘rtacha lid narxi nishaga qarab farq qiladi: masalan ta’limda ≈ $1,59, tibbiyotda ≈ $0,49, mebel va interer sohasida ≈ $4,39 (lid formali Meta reklamalari, 2026-yil noyabrgacha). Lid qimmat bo‘lsa, har bir yo‘qotilgan lid qimmat turadi; shuning uchun lidni «tushdi» deb qoldirmaslik kerak — avtomatik xabar va eslatma aynan shu uchun.

Ikkinchi: biz lidga 30 daqiqa ichida javob berishni qoida qilganmiz, bizning CRM’imizdagi AI yordamchi esa sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlar haqida jamoaga eslatadi. Ya’ni avtomatlashtirish menejerni almashtirmaydi: u kechikishni ko‘rsatadi.

Uchinchi: jarayonimiz 6 qadamdan iborat (brif, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot). Avtomatlashtirishni biz optimallashtirish va hisobot qadamlariga qo‘yamiz, strategiya va mijoz bilan suhbatni esa odamda qoldiramiz.

| Soha | O‘rtacha lid narxi (bizning kabinetlar) |
|---|---|
| Ta’lim | ≈ $1,59 |
| Klinikalar va tibbiyot | ≈ $0,49 |
| Mebel va interer | ≈ $4,39 |

Bu reklama ko‘rsatkichlari, sotuv emas. Lid → CRM jarayoningizni birga tekshirmoqchimisiz? [Bepul audit uchun ariza qoldiring](/ariza/).

## n8n O‘zbekistondan ishlaydimi

O‘zbekistondan to‘lov qilish va kirish bo‘yicha rasmiy tasdiq topmadik. Bulutli tarif uchun xalqaro karta kerak bo‘lishi mumkin. O‘z serveri varianti to‘lovga bog‘liq emas, lekin litsenziya va xavfsizlikni o‘zingiz nazorat qilasiz. n8n interfeysi o‘zbek tilida ekani haqida ma’lumot yo‘q — ishlash inglizcha interfeysda bo‘ladi; AI yordamchisi esa o‘zbekcha so‘rovga javob berishi mumkin, lekin sifatini sinab ko‘ring.

## n8n AI agent va maxfiylik

AI qadamini jarayonga qo‘shsangiz, mijoz ismi va telefoni tashqi modelga ketadi. Qoida: avtomatik jarayonda shaxsiy ma’lumotni AI’ga bermaslikka harakat qiling — masalan, faqat xabar matnini tasniflang. O‘z modelingizni o‘z serveringizda ishlatish haqida — [lokal AI modellar](/blog/lokal-ai-modellar/). Bundan tashqari, avtomat yuborilgan matnni odam tekshirmasa, [AI xatosi](/blog/ai-gallyutsinatsiyalari/) mijozga yetib boradi.

Eng keng tarqalgan xatolar: (1) xatoga qarshi chora yo‘q — jarayon «jim» to‘xtaydi; (2) bitta telefonning ikki marta yozilishi; (3) kalitlar va parollar jarayon ichida ochiq saqlanishi; (4) zaxira nusxa yo‘qligi.

## Birinchi haftada nima qilish kerak

1-kun: lid yo‘lini qog‘ozga chizing — lid qayerdan keladi, kim ko‘radi, qayerda saqlanadi. 2-kun: bulutli sinov yoki o‘z serveridagi o‘rnatishda bitta trigger va bitta Telegram xabarini yig‘ing. 3-kun: haqiqiy lid bilan sinab, xabar menejerga kelishini tekshiring. 4-kun: dubl tekshiruvi va xato holatini qo‘shing. 5-kun: bir hafta davomida nechta ishga tushish bo‘lganini hisoblang va oyiga ko‘paytirib, tarifni tanlang. Shunday tartibda siz to‘lovni taxminga emas, raqamga tayanib belgilaysiz.

Yana bir maslahat: har bir jarayonga nom va qisqa tavsif bering («Lid → CRM → Telegram, v1»). Olti oydan keyin kim va nima uchun yig‘gani esdan chiqadi, nomsiz 15 ta jarayon esa jamoaga yuk bo‘ladi. Jarayon o‘zgarganda eski versiyani o‘chirmay, nusxa oling va faqat sinovdan keyin almashtiring.

Lid xabarida mijoz so‘ragan xizmat, reklama manbai va kelgan vaqt ham bo‘lsin: shunda menejer qo‘ng‘iroqdan oldin kontekstni biladi, rahbar esa keyinroq qaysi reklama sifatli lid keltirganini ko‘ra oladi.

## Kimga kerak

Kerak: oyiga 100 va undan ko‘p lid oladigan, 3+ ilovani (reklama, CRM, Telegram) bog‘laydigan, texnik mutaxassisi yoki kichik yordamchisi bor biznes. Kerak emas: kuniga 2–3 ta murojaat oladigan, bitta ilovada ishlaydigan biznes — unga CRM’ning o‘z avtomatik qoidalari yetadi ([marketing avtomatlashtirish](/blog/marketing-avtomatlashtirish/)).

## Xulosa

n8n kodsiz, lekin o‘ylanmagan jarayon xato qiladi. Avval qog‘ozda lid yo‘lini chizing, so‘ng bitta jarayon yig‘ing, execution’larni sanang. Reklama va lid yo‘lini tekshirish kerak bo‘lsa, Level Marketing’ning bepul auditidan foydalaning.

## Savol-javob

### n8n nima uchun kerak?

Ilovalarni bir-biriga ulash va takroriy ishni avtomatlashtirish uchun: lidni CRM’ga yozish, Telegram’ga xabar, hisobotlar.

### n8n bepulmi?

O‘z serveringizda Community nashri bepul; bulutli versiya pullik: Starter oyiga €20 (yillik to‘lovda), 2 500 execution (2026-yil dekabr holatiga).

### n8n AI agent nima?

Jarayon ichidagi AI node’lari va agentlar: ular matnni tasniflaydi, javob yozadi yoki asbob chaqiradi. Bu rasmiy tarif sahifasida Starter’dan boshlab ko‘rsatilgan.

### n8n’ni o‘rnatish qiyinmi?

Bulutda ro‘yxatdan o‘tish yetadi. O‘z serveri uchun Docker kerak; yo‘riqnomada bir qatorli skript va Docker Compose bor.

## Shu mavzuda yana

- [AI agent yaratish: biznes uchun kodsiz birinchi agent](/blog/ai-agent-yaratish/)
- [Lid formani CRM’ga ulash: 4 usul va tekshiruv ro‘yxati](/blog/lid-formani-crmga-ulash/)
- [Marketing avtomatlashtirish: nimani robotga berish kerak](/blog/marketing-avtomatlashtirish/)
