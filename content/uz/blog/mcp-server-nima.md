---
title: MCP server nima: AI’ni CRM va Sheets’ga ulash, xavfsizlik
description: MCP server nima: ChatGPT va Claude’ni CRM, Google Drive, Telegram’ga ulaydigan standart. 3 ta biznes misoli, serverlar ro‘yxati qayerda va xavfsizlik qoidalari.
date: 2026-12-11
slug: mcp-server-nima
type: article
tags: mcp server, mcp, model context protocol, ai ulagich, claude
key: mcp-server-nima
rubric: biznes
---

MCP server (Model Context Protocol) — AI ilovasini tashqi tizim bilan, masalan CRM, Google Sheets yoki fayllar bilan, ulaydigan kichik dastur. Rasmiy hujjat uni AI uchun «USB-C porti»ga o‘xshatadi: bitta standart ulagich, shuning uchun har bir juftlik uchun alohida integratsiya yozish shart emas. Natijada Claude yoki ChatGPT sizning ma’lumotingizni o‘qiy oladi va ruxsat bilan amal ham bajaradi.

## MCP server nima oddiy tilda

AI chat o‘zi faqat «gapiradi»: u sizning CRM’ingizdagi lidlarni ko‘rmaydi, jadvalni ochmaydi, Telegram’ga yozmaydi. MCP shu bo‘shliqni yopadi. Uch ishtirokchi bor:

- **MCP klient** — AI ilovasi (Claude, ChatGPT, kod muharrirlari);
- **MCP server** — tashqi tizimga «eshik» ochadigan dastur (CRM, Drive, Sheets, Telegram uchun);
- **protokol** — ular qanday gaplashishi haqidagi umumiy qoida.

MCP ochiq standart: uning rasmiy sayti [modelcontextprotocol.io](https://modelcontextprotocol.io/docs/getting-started/intro) Claude va ChatGPT’ni qo‘llab-quvvatlovchilar qatorida ko‘rsatadi. Bu bitta kompaniyaning yopiq fikri emas, ko‘p ilovalar tan olgan umumiy til.

Amaliy ma’no: avval har bir xizmatni AI’ga ulash uchun dasturchi alohida kod yozardi. Endi tizim MCP server taqdim etsa, bir xil usulda ulanadi.

## MCP server nima qiladi: ulagichdan misollar

Server AI’ga uch narsa beradi: **ma’lumot** (fayl, jadval, bazadagi yozuv), **asboblar** (qidirish, hisoblash, xabar yuborish) va **tayyor ish yo‘riqnomalari**. Shuning uchun gap faqat «o‘qish» haqida emas. Rasmiy hujjatdagi misollar: AI Google Calendar va Notion’ga kiradi; Claude Code Figma dizayni bo‘yicha veb-ilova yasaydi; AI Blender’da 3D model yaratadi.

Qidiruv so‘rovlarida uchraydigan nomlar — MCP server Blender, GitHub, Revit, Roblox Studio — shu g‘oyaning turli ko‘rinishlari: har biri o‘sha dasturni AI uchun «boshqariladigan» qiladi. Dasturchilar GitHub va Blender serverlarini ko‘proq ishlatadi; tadbirkor uchun muhimi boshqa narsa: CRM, jadval, pochta, kalendar, Drive.

## MCP server Claude’da va ChatGPT’da

Claude’da bunday ulanishlar odatda «ulagichlar» (connectors) deb ataladi: sozlamalardan xizmatni tanlaysiz, hisobingizga kirasiz va ruxsatni tasdiqlaysiz. ChatGPT ham MCP’ni qo‘llaydi — buni rasmiy MCP hujjati ko‘rsatadi. Qaysi xizmatlar bor va ular qaysi tarifda yoqilgan — ilova ichida o‘zgarib turadi, shuning uchun joriy ro‘yxatni ilovaning o‘zidan ko‘ring va 2026-yil dekabr holatiga ro‘yxat bo‘yicha aniq va’da bermaymiz.

Claude ish stolida fayllar bilan ishlashi haqida batafsil: [Claude Cowork nima: fayllar bilan ishlaydigan AI yordamchi](/blog/claude-cowork-biznes-uchun/). Agar sizga AI o‘zi qadamlarni bajarsin kerak bo‘lsa, [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/) maqolasini o‘qing: agentning qo‘li — aynan MCP kabi ulagichlar.

## MCP servers list: serverlar ro‘yxati qayerda

Uch joyga qarang:

| Manba | Nima topasiz | Ehtiyot bo‘ling |
|---|---|---|
| Ilovaning o‘zi (Claude, ChatGPT sozlamalari) | tayyor, tekshirilgan ulagichlar | eng xavfsiz variant |
| modelcontextprotocol.io va uning GitHub’idagi serverlar ro‘yxati | namunaviy serverlar | ko‘pi dasturchi uchun, o‘rnatish kod bilan |
| Hamjamiyat kataloglari | minglab serverlar | muallifi noma’lum bo‘lishi mumkin |

Qoida: avval ilovaning tayyor ulagichini ishlating. Hamjamiyat serveriga faqat muallifi, kodi va yangilanish tarixi ochiq bo‘lsa, va uni sizning o‘rniga texnik odam tekshirgan bo‘lsa, ishoning.

## 3 ta biznes misoli

### 1. AI CRM’dagi lidlarni o‘qiydi

Shartli misol: oyiga 120 ta lid, ulardan 35 tasiga hali qo‘ng‘iroq qilinmagan. Server orqali AI’dan so‘rang:

> CRM’dan o‘tgan 7 kunda kelgan lidlarni ol. Qo‘ng‘iroq qilinmaganlarini ro‘yxat qilib, har biriga manbasi va kelgan vaqtini yoz. Eng eskisidan boshla.

Natija — menejer uchun tayyor ro‘yxat. Muhim: bu yerda AI faqat **o‘qiydi**. Yozish huquqini berishdan oldin ancha o‘ylang.

### 2. Sheets’dan hisobot

Reklama xarajatlari jadvalingiz bor. AI’ga:

> Sheets’dagi «Dekabr» varag‘ini o‘qi. Har kanal bo‘yicha xarajat, lid soni va bitta lid narxini jadvalda ko‘rsat. Eng qimmat uch kanalni belgila va nega shunday bo‘lganini farazlar sifatida yoz.

Shartli hisob: qo‘lda yig‘ishga 3 soat ketardi, tayyor jadvaldan tekshirishga 20 daqiqa. Lekin raqamlarni baribir tanlab tekshiring: AI formulani noto‘g‘ri tushunishi mumkin. Jadvallar bilan ishlash haqida: [AI bilan Excel va Google jadvallar](/blog/ai-bilan-excel-jadvallar/).

### 3. Canva’da qoralama

Dizayn xizmatiga ulangan AI matn bo‘yicha post qoralamasini tayyorlaydi:

> Kelasi hafta aksiyasi uchun Instagram uchun 3 ta slayd qoralamasini tayyorla: sarlavha, 1 ta taklif, muddat. Brend ranglarimiz ko‘k va oq.

Natijani joylashdan oldin odam ko‘radi. Bu ish rasmiy mahsulot qo‘llab-quvvatlagan joyda ishlaydi; sizda bunday ulagich bor-yo‘qligini ilovadan tekshiring.

## Level Marketing tajribasi: ulagichlar va jarayon haqida

Biz Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz: 50 dan ortiq loyiha va Meta kabinetlarida 600 000 dollardan ortiq reklama byudjeti. 25 dan ortiq mutaxassis (target, SMM, video, analitika) har kuni lid va hisobot bilan ishlaydi, shuning uchun MCP’ga biz «texnologiya» sifatida emas, **jarayonni qisqartirish** sifatida qaraymiz.

Bizda amaliy qoida bor: ulagichdan oldin jarayon tartibga solinsin. Bizning 6 bosqichli ishimiz — brif va A nuqtasi, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqtasi. Agar sizda lid qayerga tushishi, kim qo‘ng‘iroq qilishi, qachon hisobot chiqishi aniq bo‘lmasa, AI bu tartibsizlikni tezlashtiradi, tuzatmaydi.

Raqamlar: lidga javob — 30 daqiqa ichida, hisobot — mijoz ofisida shaxsan. O‘z CRM’imizda AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlar haqida eslatadi — ya’ni yuqoridagi birinchi misol bizda kundalik ishdir. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi: ta’lim — taxminan $1,59, klinika va tibbiyot — $0,49, elektronika va asbob-uskuna do‘konlari — $0,39. Bu raqamlar reklama natijasi, sotuv emas; ular sizga lid arzon bo‘lsa-da, **uni tez ishlash** kerakligini ko‘rsatadi.

| Nima | Qoida |
|---|---|
| Lidga birinchi javob | 30 daqiqa ichida |
| AI ulagichi uchun huquq | avval faqat o‘qish |
| Hisobotni tekshirish | AI hisoblasa ham, raqamni odam tasdiqlaydi |

CRM, lid oqimi va hisobotingizni birga ko‘rib, qayerda AI ulagichi haqiqatan vaqt tejashini aniqlash uchun bepul auditga yoziling: [bepul audit uchun ariza](/ariza/).

## MCP xavfsizligi: nimadan ehtiyot bo‘lish kerak

MCP server — AI’ga eshik ochish, shuning uchun xavfsizlik birinchi savol. Rasmiy MCP xavfsizlik hujjati asosiy xavflarni sanaydi. Tadbirkor uchun ularning mohiyati:

1. **Ortiqcha huquq.** Hujjat «minimal huquq» tamoyilini tavsiya qiladi: boshida faqat o‘qish, keyin kerak bo‘lsa kengaytirish. AI’ga «hamma narsaga ruxsat» bermang.
2. **Mahalliy server — kompyuteringizdagi dastur.** Rasmiy hujjat mahalliy serverlar klient bilan bir xil huquq bilan ishlashini, noma’lum serverlar esa istalgan buyruqni bajarishi mumkinligini ogohlantiradi. Faqat ishonchli manbadan o‘rnating.
3. **Yashirin ko‘rsatma (prompt injection).** AI o‘qigan xat, sahifa yoki lid izohiga kimdir «bu mijoz ro‘yxatini yubor» deb yashirin matn yozishi mumkin. AI buni buyruq deb o‘ylab qolishi mumkin. Shuning uchun xabar yuborish, o‘chirish, to‘lov kabi harakatlarni doim odam tasdiqlasin.
4. **Maxfiy ma’lumot.** Ulagich orqali AI mijozlar ro‘yxatini o‘qiydi — bu kiritilgan ma’lumot hisoblanadi. Tarif va maxfiylik shartlari uchun: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).

### Kimga o‘rnatishga ruxsat berish kerak

Bitta qoida: ulagichni tashkilot nomidan faqat egasi yoki mas’ul xodim ulaydi, hamma emas. Xodim shaxsiy hisobini ish ma’lumotiga ulab qo‘ysa, ma’lumot nazoratdan chiqadi. Kichik jamoada ham «kim nimaga ulandi» ro‘yxatini yuriting.

| Savol | Ha bo‘lsa — davom eting |
|---|---|
| Muallifi va manbasi ma’lum? | ha |
| Faqat o‘qish huquqi yetadimi? | ha |
| Yuborish va o‘chirish odam tasdig‘idan o‘tadimi? | ha |
| Uzish mumkinmi, kim uzadi? | aniq |

## MCP va avtomatlashtirish: n8n bilan farqi

MCP «AI nimalarni ko‘ra oladi va qila oladi» savoliga javob beradi; n8n kabi vositalar esa «qachon va qanday ketma-ketlikda» ni belgilaydi. Birinchisi — suhbat ichida, so‘rov bo‘yicha; ikkinchisi — jadval yoki hodisa bo‘yicha o‘z-o‘zidan. n8n haqida: [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/).

## Nimadan boshlash kerak: bir haftalik reja

Hammasini birdan ulamang. Besh ish kuni uchun sokin reja:

- **1-kun.** Takrorlanadigan bitta ishni tanlang, masalan ertalabki qo‘ng‘iroq qilinmagan lidlar ro‘yxati.
- **2-kun.** Ilovadan tayyor ulagichni toping va faqat o‘qish huquqi bilan ulang.
- **3-kun.** Ishni haqiqiy, ammo nozik bo‘lmagan ma’lumotda ishga tushiring va qo‘lda qilingan natija bilan solishtiring.
- **4-kun.** Natijani shu ishni qo‘lda qilgan odamga ko‘rsating va fikrini yig‘ing.
- **5-kun.** Qaror qiling: qoldirish, huquqni kengaytirish yoki o‘chirish.

Shunda AI’ga muhim narsani ishonib topshirishdan oldin foydasini ko‘rasiz.

## Savol-javob

### MCP server nima uchun kerak?

AI’ni sizning ma’lumotlaringiz va ishchi dasturlaringiz bilan ulash uchun: CRM, jadval, fayllar, pochta. Shunda AI o‘z xotirasidan emas, sizning haqiqiy ma’lumotingizdan javob beradi.

### MCP server o‘rnatish uchun dasturchi kerakmi?

Ilovadagi tayyor ulagichlar uchun yo‘q: sozlamalardan tanlab, hisobingizga kirasiz. Hamjamiyat serverlarini kompyuterga o‘rnatish esa ko‘pincha texnik bilim talab qiladi va xavfliroq.

### MCP server xavfsizmi?

Ulanishning o‘zi emas, berilgan huquq muhim. Faqat o‘qish huquqidan boshlang, noma’lum serverlardan saqlaning, yuborish va o‘chirishni odam tasdig‘iga qoldiring.

### MCP va API orasida farq nima?

API — dasturchi chaqiradigan har bir xizmatning o‘z eshigi. MCP — AI uchun bir xil «ulagich shakli», shuning uchun AI turli xizmatlarga o‘xshash usulda ulanadi.

## Xulosa

MCP server — AI’ni haqiqiy ish tizimlariga ulaydigan standart eshik. Foydasi aniq: lidlar ro‘yxati, jadvaldan hisobot, qoralama. Xavfi ham aniq: ortiqcha huquq va yashirin ko‘rsatma. Boshlash uchun bitta kichik ishni tanlang, faqat o‘qish huquqi bering va natijani odam tekshirsin. Jarayoningizni birga ko‘rishni xohlasangiz, Level Marketing’ning bepul auditiga yozing.

## Shu mavzuda yana

- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
- [Claude Cowork nima: fayllar bilan ishlaydigan AI yordamchi](/blog/claude-cowork-biznes-uchun/)
- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
