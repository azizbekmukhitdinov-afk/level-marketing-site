---
title: n8n qanday ishlatiladi: birinchi workflow qadamma-qadam
description: n8n qanday ishlatiladi: ariza formasidan Telegramga xabar yuboradigan birinchi jarayon, tayyor ifodalar, xatolarni topish va narx hisobi so‘mda (2026).
date: 2026-12-25
slug: n8n-qanday-ishlatiladi
type: article
tags: n8n, n8n qo‘llanma, avtomatlashtirish, Telegram bot, ariza
key: n8n-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

n8n’da ish shunday boradi: bo‘sh maydonga hodisani kutadigan trigger qo‘yasiz, unga amal bloklarini (node) ulaysiz, sinov ma’lumotida ishga tushirib tekshirasiz va **Publish** tugmasini bosasiz. Quyida ariza formasidan menejerga Telegram xabari boradigan birinchi jarayonni noldan yig‘amiz, ifodalar va tekshiruv ro‘yxati bilan.

Bu mustaqil qo‘llanma, n8n kompaniyasining sahifasi emas. Tugma nomlari [rasmiy hujjat](https://docs.n8n.io/build/understand-workflows/create-and-run-workflows) bo‘yicha, inglizcha; versiyangizda joylashuvi biroz boshqacha bo‘lishi mumkin.

## Boshlashdan oldin nima kerak

Avval n8n ochiladigan joy kerak: [n8n Cloud](https://n8n.io/pricing/) (sinov, brauzerda) yoki o‘z serveringiz. O‘rnatish bu maqolada takrorlanmaydi, u [n8n yuklab olish](/blog/n8n-yuklab-olish/) sahifasida; bulut va server narxi [n8n bepulmi](/blog/n8n-bepul/)da. O‘rganish uchun bulut sinovi qulayroq: server sozlamasiga vaqt ketmaydi.

Yana ikkita narsa tayyorlang: Telegram akkaunti va sinov uchun kichik guruh (unda faqat o‘zingiz va menejer). Haqiqiy mijoz ma’lumotini sinovda ishlatmang, o‘ylab topilgan ism va raqam yetadi.

## n8n’dagi 6 ta tushuncha

| Atama | Ma’nosi | Misol |
|---|---|---|
| Workflow | jarayonning butun chizmasi | «Ariza → Telegram» |
| Node | bitta qadam | Form, If, Telegram |
| Trigger | jarayonni boshlaydigan birinchi node | forma yuborildi |
| Execution | jarayonning bir marta ishlashi | bitta ariza |
| Credential | xizmatga kirish kaliti | bot tokeni |
| Expression | oldingi node’dan ma’lumot oladigan yozuv | `{{ $json.ism }}` |

Ko‘p chalkashlik shu yerda boshlanadi: node qancha bo‘lishidan qat’i nazar, bitta ariza bitta execution. Tarif hisobi ham shundan.

## Birinchi workflow: ariza formasidan Telegramgacha

### 1. Yangi workflow va forma

1. Chap menyudagi yaratish tugmasidan **Workflow** ni tanlang (loyihalar bo‘lsa, shaxsiy bo‘limni).
2. **Add first step** ni bosib, **n8n Form Trigger** (ro‘yxatda «n8n Form») node’ini tanlang.
3. Forma sarlavhasini yozing: «Ariza qoldirish».
4. **Add Form Element** orqali uchta maydon qo‘shing: ism (Text), telefon (Text), xizmat (Dropdown). Har birida **Field Name**ni lotincha va probelsiz yozing: `ism`, `telefon`, `xizmat`. Keyingi node’lar ma’lumotni aynan shu nom bilan oladi.
5. Uchalasida **Required Field**ni yoqing.

Node tepasida **Test URL** va **Production URL** bor. Hozircha test manzili kerak: **Execute step** ni bosing, forma ochiladi, sinov ma’lumotini yuboring. Node natijasida uch maydon ko‘rinadi.

### 2. Sinov ma’lumotini «mahkamlash»

Natija panelida **Pin data** belgisini bosing. Endi har sinovda formani qayta to‘ldirish shart emas: n8n saqlangan natijani ishlatadi. Bu faqat ishlab chiqish uchun; ishga tushgan jarayonda pin qilingan ma’lumot hisobga olinmaydi.

### 3. Telefon raqamini bir xil ko‘rinishga keltirish

**Edit Fields (Set)** node’ini ulang va uchta maydon yarating:

- `ism` → `{{ $json.ism.trim() }}`
- `xizmat` → `{{ $json.xizmat }}`
- `telefon` → `{{ '+998' + $json.telefon.replace(/\D/g, '').slice(-9) }}`

Uchinchi ifoda bo‘shliq, qavs va tirelarni olib tashlab, oxirgi 9 ta raqamga +998 qo‘shadi. Shunda «90 123 45 67» va «+998 (90) 123-45-67» bir xil bo‘ladi. Chet el raqamli mijozlar bo‘lsa, bu qoidani ishlatmang.

### 4. Shart: raqam to‘g‘rimi

**If** node’ini ulang: chap tomonda `{{ $json.telefon }}`, turi **String**, amal **matches regex**, qiymat `^\+998\d{9}$`. **true** yo‘li Telegramga, **false** yo‘li «tekshirish kerak» degan alohida xabarga boradi. Noto‘g‘ri arizani o‘chirib yubormang: mijoz bitta raqamni adashtirgan bo‘lishi mumkin.

### 5. Telegram bot va chat ID

1. Telegram’da [BotFather](https://docs.n8n.io/integrations/builtin/credentials/telegram) bilan `/newbot` buyrug‘i orqali bot yarating (batafsil: [Telegram bot yaratish](/blog/telegram-bot-yaratish/)).
2. n8n’da **Telegram** node’ini **true** yo‘liga ulang, **Credential to connect with** ichida yangi kalit yarating va tokenni faqat shu maydonga qo‘ying.
3. Botni sinov guruhiga qo‘shing.
4. Guruhning Chat ID raqamini oling. [Rasmiy yo‘riqnoma](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.telegram/common-issues) bo‘yicha eng ishonchli usul — alohida workflow’da **Telegram Trigger** bilan guruhdan kelgan xabarni ushlash (guruhga `/start@botingiz` yozing). Guruh ID’si odatda minus bilan boshlanadi.

Node’da: **Resource** — Message, **Operation** — Send Message, **Chat ID** — guruh raqami. Matn uchun tayyor shablon:

> Yangi ariza
> Ism: {{ $json.ism }}
> Telefon: {{ $json.telefon }}
> Xizmat: {{ $json.xizmat }}
> Vaqt: {{ $now.setZone('Asia/Tashkent').toFormat('dd.LL HH:mm') }}
> 30 daqiqada qo‘ng‘iroq qiling

**Additional Fields** ichida **Append n8n Attribution**ni o‘chirmasangiz, xabar oxiriga n8n havolasi qo‘shiladi.

### 6. Arizani jadvalda saqlash

Loyihadagi **Data tables** bo‘limida `arizalar` jadvalini yarating (ustunlar: ism, telefon, xizmat). So‘ng **Data Table** node’i, **Row → Insert** amali bilan ustunlarni bog‘lang. Jadval [o‘rta hajmdagi ma’lumot uchun](https://docs.n8n.io/build/work-with-data/data-tables): sukut bo‘yicha barcha jadvallarga jami 200 MiB. To‘liq mijozlar bazasi uchun CRM kerak, sxemasi [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/)da.

**Muhim tartib:** Telegram node’i o‘z natijasini beradi, shuning uchun jadvalni Telegramdan keyin emas, **If**ning true chiqishidan parallel ulang. Aks holda ustunlarda ism o‘rniga Telegram javobi chiqadi.

### 7. Publish

1. Pin qilingan ma’lumot bilan **Execute workflow** ni bosing va uchala joyni tekshiring: xabar, jadval, false yo‘li.
2. Tepadagi **Publish** tugmasini bosing.
3. Endi **Production URL**ni oling va faqat shu havolani reklama yoki profilga qo‘ying. Test manzili mijozlarga berilmaydi.

n8n qoralamani avtomatik saqlaydi, ammo [ishga tushgan versiya faqat Publish bilan yangilanadi](https://docs.n8n.io/build/understand-workflows/save-and-publish-workflows). Node’ni tuzatib, «hammasi joyida» deb ketsangiz, eski variant ishlayveradi.

## Level Marketing tajribasi: avtomatlashtirish qayerda pul tejaydi

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25+ mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjet. Arizaga 30 daqiqa ichida javob berishni o‘zimiz uchun qoida qilganmiz, CRM’imizdagi AI yordamchi esa qo‘ng‘iroq sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Shu ikki qoida ko‘rsatadi: yuqoridagi jarayonning asosiy foydasi chiroyli sxema emas, menejer arizani darhol ko‘rishi.

Lid qanchalik qimmat bo‘lsa, yo‘qolgan bittasi shuncha qimmat. Bizning reklama kabinetlarimiz bo‘yicha o‘rtacha lid-forma narxi (2026-yil noyabrgacha):

| Soha | O‘rtacha lid narxi | Jarayonda nimaga e’tibor |
|---|---|---|
| Mebel va interyer | $4,39 | har ariza jadvalda qolsin |
| Ko‘chmas mulk va qurilish | $2,02 | qaysi loyiha so‘ralgani xabarda bo‘lsin |
| B2B va ishlab chiqarish | $1,89 | ko‘pincha qo‘ng‘iroq tugmasi formadan yaxshi ishlaydi |
| Klinikalar va tibbiyot | $0,49 | ariza ko‘p: xabarlar ko‘milib ketmasin |

Bu reklama raqamlari, sotuv emas. Shuning uchun maslahatimiz: avtomatlashtirishni yoqqandan keyin birinchi hafta har kuni jadvaldagi arizalar sonini reklama kabinetidagi lid soni bilan solishtiring. Farq chiqsa, muammo avtomatda, menejerda emas. Ikkinchi maslahat: bitta mas’ul odam belgilang — jarayon to‘xtasa, kim sezadi va kim tuzatadi. Uchinchisi: avtomatlashtirishni 6 bosqichli ishimizning optimallashtirish qismiga o‘xshatib yuriting. Bir vaqtda bitta narsani o‘zgartiring, masalan avval xabar matnini, keyin shartni. Shunda nima buzilganini darhol topasiz. Soha bo‘yicha jadvaldagi raqamlarni o‘z natijangiz bilan solishtiring, lekin ularni va’da deb qabul qilmang: taklif, hudud va forma savollari narxni o‘zgartiradi.

Arizalaringiz qayerda yo‘qolayotganini birga ko‘rmoqchi bo‘lsangiz, [bepul auditga ariza qoldiring](/ariza/).

## Ifodalar: nusxa olib ishlatiladigan shablonlar

n8n’da ifoda `{{ }}` ichida yoziladi va oldingi node natijasiga `$json` orqali murojaat qiladi. Maydonni qo‘lda yozish o‘rniga chapdagi **INPUT** panelidan sudrab olish ham mumkin.

| Vazifa | Ifoda |
|---|---|
| Matndan ortiqcha bo‘shliqni olish | `{{ $json.ism.trim() }}` |
| Bo‘sh bo‘lsa, zaxira matn | `{{ $json.xizmat ? $json.xizmat : 'ko‘rsatilmagan' }}` |
| Toshkent vaqti | `{{ $now.setZone('Asia/Tashkent').toFormat('dd.LL.yyyy HH:mm') }}` |
| Ertangi sana | `{{ $now.plus({days: 1}).toFormat('dd.LL') }}` |
| Faqat raqamlar | `{{ $json.telefon.replace(/\D/g, '') }}` |
| Ikki maydonni birlashtirish | `{{ $json.ism + ', ' + $json.xizmat }}` |

Ifoda qizil bo‘lsa, avval oldingi node bajarilgan-bajarilmaganini tekshiring: natija yo‘q bo‘lsa, `$json` ham bo‘sh.

## Qaysi trigger qachon

| Trigger | Qachon ishlatiladi | Ehtiyot |
|---|---|---|
| Form | o‘z formangiz bor | havola ochiq, spamdan himoya qiling |
| [Webhook](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook) | sayt yoki boshqa xizmat ma’lumot yuboradi | test va production manzili farq qiladi |
| [Schedule](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger) | har kuni 9:00 hisobot | vaqt mintaqasi: Asia/Tashkent |
| Xizmat trigger’i (masalan Telegram) | ilovadagi hodisa | o‘sha xizmatning kaliti kerak |

Schedule bilan bitta tuzoq bor: o‘z serveringizda standart vaqt mintaqasi America/New_York. Workflow sozlamalarida Asia/Tashkent qo‘ying, aks holda «ertalabki» hisobot boshqa soatda keladi. Schedule ham faqat Publish qilingach ishlaydi.

## Xato topish: executions va ogohlantirish

**Executions** bo‘limida har bir ishga tushish ko‘rinadi. Qizilini oching, qaysi node to‘xtaganini va unga qanday ma’lumot kelganini ko‘ring. O‘tgan ishga tushish ma’lumotini muharrirga qaytarib, tuzatishni o‘sha misolda sinash mumkin.

Jarayon jim to‘xtamasligi uchun [error workflow](https://docs.n8n.io/build/flow-logic/handle-errors-gracefully) tuzing: birinchi node **Error Trigger**, ikkinchisi Telegram xabari. Keyin asosiy workflow sozlamalarida **Error workflow** sifatida uni tanlang. Oyda bir marta ataylab sinov xatosi yasab, xabar kelishini tekshiring.

| Belgi | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Forma yuborildi, hech narsa bo‘lmadi | Publish qilinmagan yoki test havola berilgan | Publish qiling, Production URL qo‘ying |
| Telegram «chat not found» | chat ID noto‘g‘ri yoki bot guruhda yo‘q | ID’ni qayta oling, botni qo‘shing |
| Xabarda bo‘sh joylar | maydon nomi mos emas | Field Name va ifodani solishtiring |
| Vaqt 9 soatga adashgan | vaqt mintaqasi | Asia/Tashkent qo‘ying |
| Bir ariza ikki marta | forma ikki marta yuborilgan | [CRM’da dubllar](/blog/crmda-dubllar/) usulida telefon bo‘yicha tekshiring |

## Qancha turadi va qancha tejaydi

2026-yil dekabr holatiga bulutda Starter yillik to‘lovda oyiga €20 (2 500 execution), Pro €50 (10 000) ([rasmiy narx](https://n8n.io/pricing/)). 24.12.2026 [Markaziy bank kursida](https://cbu.uz/uz/arkhiv-kursov-valyut/) bu taxminan 258 000 va 644 000 so‘m.

Shartli misol: oyiga 300 ariza. Menejer har birini qo‘lda jadvalga ko‘chirib, rahbarga yozishiga 3 daqiqa ketadi, jami 15 soat. Bir soat ish 30 000 so‘mdan bo‘lsa, bu 450 000 so‘m. Jarayonda esa 300 ta execution, Starter chegarasidan ancha past. Demak, shu hajmda obuna o‘zini vaqt hisobidan ham oqlaydi; arizangiz 40 ta bo‘lsa, shoshilmang — oddiy jadval va eslatma yetishi mumkin.

O‘zbekistondan karta bilan to‘lov va kirish bo‘yicha rasmiy tasdiq topmadik, avval sinovda tekshiring.

## n8n Assistant bilan tezroq yo‘l

Hujjatdagi birinchi qo‘llanma [n8n Assistant](https://docs.n8n.io/build-your-first-workflow) bilan boshlanadi: chap menyuda **New chat** ni ochib, vazifani matnda yozasiz, u node’larni yig‘adi va ruxsat so‘raydi. Sinab ko‘rish uchun so‘rov:

> Create a workflow: n8n form with fields name, phone, service. Normalize the phone to +998 format. Send the data to my Telegram group and save it to a data table.

Yordamchi yasagan sxemani ko‘r-ko‘rona Publish qilmang: har node’dagi Chat ID, ifodalar va kalitlarni o‘zingiz tekshiring. AI agent bosqichlari bilan davom etmoqchi bo‘lsangiz, [AI agent yaratish](/blog/ai-agent-yaratish/) maqolasi keyingi qadam.

## Ishga tushirishdan oldin tekshiruv

- [ ] Sinov arizasi test va production havoladan o‘tdi.
- [ ] Error workflow yoqilgan.
- [ ] Kalitlar faqat credential ichida, matnda yo‘q.
- [ ] Vaqt mintaqasi Asia/Tashkent.
- [ ] Workflow nomi tushunarli: «Forma → Telegram + jadval, v1».
- [ ] Mas’ul odam va zaxira nusxa (**Export JSON**) bor.

n8n cheklovlari: ichki biznes vazifasi uchun litsenziya [fair-code](https://docs.n8n.io/n8n-community-license/community-license), ochiq kodli emas; bulutda execution limiti, o‘z serverida esa yangilash va xavfsizlik sizning zimmangizda.

## Savol-javob

### n8n’dan qanday foydalanishni boshlash kerak?

Bulut sinovida bitta trigger va bitta xabar bilan. Yuqoridagi forma → Telegram sxemasi shunday birinchi qadam.

### n8n’dan bepul foydalansa bo‘ladimi?

O‘z serveringizdagi Community versiyasi bepul; bulut sinovi 14 kun. Tafsiloti [n8n bepulmi](/blog/n8n-bepul/) sahifasida.

### n8n Rossiyada ishlaydimi?

Rossiyadan kirish yoki to‘lov bo‘yicha rasmiy tasdiq topmadik. Cheklovlarni aylanib o‘tish usullarini tavsiya qilmaymiz; xizmat shartlarini tekshiring.

### Kod bilmasdan n8n ishlata olamanmi?

Ha, forma, shart va xabar uchun yetadi. Ifodalarda bir necha qatorli JavaScript uchraydi, shablonlarni nusxalash mumkin.

## Xulosa

Birinchi workflow’ni kichik qiling: forma, raqamni tozalash, Telegram, jadval. Publish’dan keyin bir hafta har kuni tekshiring, so‘ng eslatma yoki CRM bosqichini qo‘shing. Reklama va ariza yo‘lingizni tashqaridan ko‘rib chiqish kerak bo‘lsa, Level Marketing’dan bepul audit so‘rang.

## Shu mavzuda yana

- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [n8n yuklab olish: Windows, Mac, Docker va telefon](/blog/n8n-yuklab-olish/)
- [Lid formani CRM’ga ulash: 4 usul va tekshiruv ro‘yxati](/blog/lid-formani-crmga-ulash/)
