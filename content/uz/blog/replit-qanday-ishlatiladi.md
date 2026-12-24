---
title: Replit qanday ishlatiladi: birinchi ilovadan chop etishgacha
description: Replit qanday ishlatiladi: hisob ochish, so‘rov yozish, sinash, kodni ishga tushirish, chop etish va yuklab olish. Tayyor so‘rov shabloni va so‘mda xarajat.
date: 2026-12-24
slug: replit-qanday-ishlatiladi
type: article
tags: Replit, Replit Agent, ilova yaratish, AI dasturlash, qo‘llanma
key: replit-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Replit’ni ishlatish uchun [replit.com](https://replit.com) da hisob ochasiz, so‘rov maydoniga kerakli ilovani oddiy tilda yozasiz, Replit Agent kodni tuzadi, siz natijani Preview oynasida sinaysiz va **Publish** tugmasi bilan internetga chiqarasiz. Kod bilish shart emas, lekin natijani tekshirish sizning vazifangiz.

Muhim: 2026-yil noyabridan bepul Starter rejasi yangi foydalanuvchilarga yopilgan ([rasmiy hujjat](https://docs.replit.com/billing/plans/starter-plan)). Shartga mos kelsangiz, ro‘yxatdan o‘tgach Core’ning 3 kunlik sinovini olasiz. Sinov va limitlar tafsiloti [Replit bepulmi](/blog/replit-bepul/) maqolasida.

## Boshlashdan oldin nima tayyorlash kerak

Replit bilan eng ko‘p vaqt noaniq vazifaga ketadi. Kompyuterni ochishdan oldin bir varaqqa yozing:

- ilovani kim ishlatadi: xodimmi yoki mijozmi;
- qanday ma’lumot kiritiladi (masalan, ism, telefon, xizmat, sana);
- foydalanuvchi ishni tugatganda nima ko‘radi;
- ilova nimani qilmasligi kerak (masalan, to‘lov qabul qilmasin);
- kim xatoni topsa, kimga aytadi.

Bu ro‘yxat keyingi qadamlardagi so‘rovning o‘zagi bo‘ladi.

## Replit’da loyiha yaratish: qadam-baqadam

1. **Hisob oching.** replit.com’ga kiring va ro‘yxatdan o‘ting. Keyinchalik Google, GitHub yoki Apple tugmasi bilan kirsangiz, o‘sha usulni eslab qoling: boshqa usul bilan kirsangiz, ikkinchi hisob ochilib qolishi mumkin ([hisob yordami](https://docs.replit.com/help/account-and-access)).
2. **So‘rov maydonini toping.** Bosh ekranda «nima qurmoqchisiz» degan maydon bor. Loyiha turini (veb-ilova, mobil ilova, slayd va hokazo) tanlasangiz bo‘ladi yoki shunchaki yozib yuborasiz, Replit turini o‘zi aniqlaydi ([Project Editor hujjati](https://docs.replit.com/learn/projects-and-artifacts/project-editor)).
3. **So‘rovni yuboring.** Quyidagi shablonni ishlating.
4. **Rejani ko‘ring.** Agent ko‘pincha avval vazifalar ro‘yxatini taklif qiladi. Tasdiqlashdan oldin o‘qing va keraksiz qismni olib tashlashni so‘rang.
5. **Natijani kuting va sinang.** Ish tugagach, Preview oynasi ochiladi.

Faqat reja kerak bo‘lsa, so‘rov oxiriga «hali hech narsa o‘zgartirma» deb yozing. Buning uchun `/plan` qisqa buyrug‘i ham bor ([reja hujjati](https://docs.replit.com/features/agent/plan-mode)). Ilgarigi alohida **Plan** tugmasi endi ishlatilmaydi.

## Birinchi so‘rov uchun tayyor shablon

Quyidagini nusxalab, qavs ichini o‘zgartiring:

```
Men [o‘quv markazi] egasiman. Xodimlar uchun kichik veb-ilova kerak.
Kim ishlatadi: [2 ta administrator].
Forma maydonlari: ism, telefon (+998), [kurs nomi], manba (Instagram, Telegram, tanish), izoh.
Ro‘yxat: holat ustuni (yangi, qo‘ng‘iroq qilindi, sinov darsi, to‘ladi, rad).
Har bir holat bo‘yicha filtr va sana bo‘yicha saralash bo‘lsin.
Ilovaga faqat parol bilan kirilsin.
Interfeys o‘zbek tilida (lotin) bo‘lsin.
Hozircha to‘lov, SMS va tashqi integratsiya qo‘shma.
Avval rejani yoz, tasdiqlaganimdan keyin qur.
```

So‘rovda uch narsa bor: kim, qanday ma’lumot va natija. Shulardan biri yozilmasa, Agent o‘zi taxmin qiladi va siz keyin tuzatishga kredit sarflaysiz. O‘zbek tilidagi so‘rovni Agent qanchalik yaxshi tushunishi rasmiy hujjatda yozilmagan: natija g‘alati chiqsa, shu so‘rovni rus yoki ingliz tilida qayta yozib ko‘ring.

## Replit ekranida nima qayerda

Loyiha ochilgach, ekran bir nechta panellardan iborat ([asboblar hujjati](https://docs.replit.com/features/editor/editor-and-tools)):

| Panel | Nima uchun | Qachon ochasiz |
|---|---|---|
| Agent (chat) | so‘rov va o‘zgarishlar | doim |
| Preview | ilovaning ishlayotgan ko‘rinishi | har o‘zgarishdan keyin |
| File tree (fayllar) | loyiha fayllari, yuklab olish | zaxira nusxa kerak bo‘lganda |
| Console | ishga tushirish natijasi va xatolar | ilova ochilmasa |
| Shell | terminal buyruqlari | dasturchi bilan ishlaganda |
| Secrets (Tools ichida) | parol va API kalitlari | tashqi xizmat ulaganda |
| Publishing | internetga chiqarish va sozlamalar | tayyor bo‘lganda |

Console yoki Shell ko‘rinmasa, muharrir tepasidagi **+** tugmasidan **Tools & files** ro‘yxatini oching va nomini yozing.

## Natijani sinash: 10 daqiqalik tekshiruv

Agent «tayyor» deganidan keyin ham ilova tayyor bo‘lmasligi mumkin. Preview’da o‘zingiz bosib chiqing:

1. Bo‘sh formani yuboring: xato xabari chiqadimi?
2. Telefonga harf yozing: qabul qilmasligi kerak.
3. 3–5 ta soxta yozuv kiriting. Haqiqiy mijoz raqamlarini sinovda ishlatmang.
4. Holatni o‘zgartiring va filtrni bosing.
5. Sahifani yangilang: yozuvlar yo‘qolmadimi?
6. **Screen size** bilan telefon ekranida ko‘ring.
7. Parolsiz kirishga urinib ko‘ring.

Topilgan xatoni bitta-bittadan yozing: «Telefon maydoni harf qabul qilyapti, faqat raqam va + belgisini qoldir». «Hammasi ishlamayapti» degan so‘rov Agent’ga ham, sizga ham yordam bermaydi.

## Kodni ishga tushirish: Replit’da «run» qanday ishlaydi

Veb-ilova ishga tushganda Preview o‘zi ochiladi. Kod bilan ishlayotganlar uchun **Run** tugmasi bor: u sozlangan buyruqni (masalan, `python main.py`) bajaradi, natija va xatolar Console’ga tushadi ([Console hujjati](https://docs.replit.com/features/workspace-tools/console)). Buyruqlarni o‘zingiz o‘zgartirish uchun **Workflows** vositasi ishlatiladi ([Workflows](https://docs.replit.com/features/workspace-tools/workflows)).

Ilova ochilmasa, Console’dagi xato matnini nusxalab Agent’ga bering va «sababini tushuntir, keyin tuzat» deb so‘rang. Console yozuvidagi **Ask AI** tugmasi ham shu vazifani bajaradi.

## Level Marketing tajribasi: ilovadan oldin ariza yo‘lini chizing

Biz Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz: jamoada 25 dan ortiq mutaxassis, 50 dan ortiq loyiha va Meta kabinetlarida $600 000 dan ortiq reklama byudjeti. Ta’lim sohasidagi reklama kabinetlarimiz bo‘yicha lid-forma arizasining o‘rtacha narxi $1,59 (Toshkentda $1,27, viloyatlarda $2,13). Bu reklama raqami, sotuv emas, lekin ichki ilovaning nima uchun kerakligini ko‘rsatadi: har bir arizaga pul to‘langan, yo‘qolgan yozuv esa shunchaki chiqim.

Shuning uchun Replit’da jadval yasashdan oldin maslahatimiz: ariza yo‘lini qog‘ozda chizing.

- Ariza qayerdan keladi: forma, Direct, qo‘ng‘iroq?
- Kim birinchi qo‘ng‘iroq qiladi va necha daqiqada? Bizda mijozga 30 daqiqa ichida javob berish qoidasi bor.
- Qo‘ng‘iroq qilinmagan ariza qayerda ko‘rinadi?

Oxirgi savol eng foydalisi. O‘z CRM’imizdagi AI yordamchi aynan shu ishni qiladi: qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Replit’dagi ilovangizga ham «30 daqiqadan oshgan va qo‘ng‘iroq qilinmagan arizalar qizil bo‘lsin» degan talabni qo‘shing. Bitta shunday filtr chiroyli dizayndan foydaliroq. Ishlatib ko‘rgach, birinchi qo‘ng‘iroqqacha o‘tgan vaqtni bir hafta davomida yozib boring: o‘sish ko‘rinmasa, muammo dasturda emas, navbatchilikda.

Ikkinchi qoida: ishda yo‘q narsani ilovaga ko‘chirmang. Administrator bugun qo‘ng‘iroq natijasini daftarga yozmasa, yangi holat ustuni o‘z-o‘zidan buni tuzatmaydi. Ro‘yxatni kim va qachon ko‘rishini kelishib oling va kun oxirida rahbar bilan tekshiring. Shunda uchta sonni reklama xarajati bilan solishtirsa bo‘ladi: nechta ariza keldi, nechtasiga qo‘ng‘iroq yetib bordi, nechtasi uchrashuvga keldi.

Ariza yo‘lining qayerida yo‘qotayotganingizni birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

## Chop etish: ilovani internetga chiqarish

1. Muharrirning o‘ng yuqori qismidagi **Publish** tugmasini bosing yoki **Tools → Replit Cloud → Publishing** ni oching ([chop etish hujjati](https://docs.replit.com/features/publishing/overview)).
2. Manzilni tekshiring. Replit `.replit.app` bilan tugaydigan nom taklif qiladi, uni o‘zgartirish mumkin.
3. Kim kira olishini tanlang: **Public**, **Password protected**, **Workspace only** yoki **Invite only**. Ichki jadval uchun parolli yoki faqat taklif qilinganlar variantini oling.
4. Ma’lumotlar bazasi, xavfsizlik va maxfiy kalitlar bo‘limlarini ko‘rib chiqing.
5. **Publish** ni bosing va jarayon tugashini kuting.

Serverning quvvati va narxi **Machine configuration** bo‘limida ko‘rsatiladi. Ishlab turgan ilova uchun foydalanishga qarab to‘lov bo‘lishi mumkin, shuning uchun birinchi hafta **Settings → Usage** ni har kuni ko‘ring. O‘z domeningizni **Tools → Domains** orqali ulasa bo‘ladi: [hujjatga](https://docs.replit.com/features/publishing/custom-domains) ko‘ra DNS yangilanishi 48 soatgacha cho‘zilishi mumkin.

## Loyihani saqlash va orqaga qaytarish

- **Checkpoint.** Agent muhim bosqichlarda loyihaning to‘liq nusxasini o‘zi saqlaydi: fayllar, sozlamalar, suhbat va ma’lumotlar bazasi. Buzilsa, oldingi holatga qaytasiz ([hujjat](https://docs.replit.com/features/version-control/checkpoints-and-rollbacks)). Qaytarishdan oldin o‘sha paytdan keyin kiritilgan yozuvlar ham o‘zgarishi mumkinligini hisobga oling.
- **Loyihani yuklab olish.** Fayllar ro‘yxati tepasidagi uch nuqta menyusidan **Download as zip**. Katta loyihada Shell’da `zip -r project.zip .` yozing. Telefon va kompyuter dasturlari haqida [Replit yuklab olish](/blog/replit-yuklab-olish/) sahifasida.
- **O‘chirilgan loyiha.** Rasmiy javobga ko‘ra, cheklangan muddatda Shell’dagi `trash view` va `trash restore` buyruqlari bilan tiklash mumkin.

## Parol va mijoz ma’lumoti

API kalit, baza paroli yoki bot tokenini kod ichiga yozmang: **Secrets** vositasiga kiriting, ular shifrlab saqlanadi va kodga muhit o‘zgaruvchisi sifatida beriladi ([Secrets](https://docs.replit.com/core-concepts/project-editor/app-setup/secrets)). Kodni boshqaga yuborishdan oldin arxivni tekshiring. Mijoz telefoni bazasi uchinchi tomon xizmatida turishini ham hisobga oling: umumiy qoida [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasida.

## To‘lov: so‘mda qancha chiqadi

2026-yil dekabr holatiga [pricing sahifasida](https://replit.com/pricing) Core oyiga $20 (yillik to‘lovda oyiga $18), Pro $100 (yillikda $90); soliq qo‘shilishi mumkin. Markaziy bankning 24.12.2026 kursida (1 AQSh dollari 12 064,88 so‘m):

| Variant | Hisob | So‘mda taxminan |
|---|---|---|
| Core, oylik | $20 × 12 064,88 | 241 000 |
| Core, yillik to‘lov | $18 × 12 = $216 | 2 606 000 yiliga |
| Core, yil davomida oylik | $20 × 12 = $240 | 2 896 000 yiliga |

Yillik to‘lov bilan farq $24 (taxminan 290 000 so‘m), lekin loyihani bir-ikki oy sinab ko‘rmasdan yillikka o‘tmang. To‘lov O‘zbekiston kartalaridan o‘tishi haqida rasmiy ma’lumot topmadik: to‘lov oynasida kartangiz qabul qilinishini o‘zingiz tekshirasiz. Boshqa odamning hisobini yoki «arzon obuna» sotuvchilarni ishlatmang.

## Obunani bekor qilish va hisobni o‘chirish

**Obuna:** [Settings → Billing](https://replit.com/settings/billing) da bekor qilish variantini tanlang. Imkoniyatlar to‘langan davr oxirigacha qoladi, keyin hisob Starter’ga o‘tadi; chop etilgan ilovalar o‘chib qolishi va shaxsiy domen uzilishi mumkin ([obuna yordami](https://docs.replit.com/help/subscriptions)). Avval loyihani ZIP qilib oling.

**Hisobni o‘chirish:** faol obunani bekor qiling, keyin veb-da **Settings** ichidagi hisobni o‘chirish bo‘limidan so‘rov yuboring; mobil ilovada **Account → More → Delete account** ([hujjat](https://docs.replit.com/legal-and-security-info/deleting-your-data)). O‘chirilgan ilovalar va ma’lumotlar qaytmaydi.

## Qaysi vazifani Replit’ga berish kerak

| Vazifa | Qaror | Sababi |
|---|---|---|
| Ariza jadvali, ichki ro‘yxat | ha | oddiy, xato arzon tushadi |
| Narx kalkulyatori | ha | formulani o‘zingiz tekshirasiz |
| Bitta sahifali landing | ehtimol | konstruktor tezroq bo‘lishi mumkin: [sayt yasash](/blog/sayt-yasash/) |
| To‘lov qabul qilish | dasturchi bilan | pul va shaxsiy ma’lumot |
| Buxgalteriya yoki tibbiy baza | yo‘q | qonun talablari va xavfsizlik tekshiruvi kerak |

Promptdan ilova yasashning imkoniyatlari va cheklovlari [Replit AI](/blog/replit-ai-biznes-uchun/) maqolasida batafsil.

## Ko‘p uchraydigan xatolar

- Bitta so‘rovda «to‘liq CRM yasang» deyish. Avval forma, keyin ro‘yxat, keyin filtr.
- Sinamasdan chop etish.
- Haqiqiy mijoz bazasini sinov paytida kiritish.
- Loyiha nusxasini saqlamaslik va faqat bitta xodim akkauntida ushlab turish.
- Pullik rejim so‘ralganda o‘qimasdan rozi bo‘lish: Agent bunday holatda ruxsat so‘raydi, javobni o‘zingiz berasiz.

## Savol-javob

### Replit qanday ishlaydi?
Siz vazifani oddiy tilda yozasiz, Agent kodni yozadi, ishga tushiradi va natijani Preview’da ko‘rsatadi. O‘zgartirishni shu suhbatda so‘raysiz, keyin Publish bilan chop etasiz.

### Replit’ni bepul ishlatsa bo‘ladimi?
Yangi foydalanuvchi uchun doimiy bepul reja yo‘q: shartga mos bo‘lsa, 3 kunlik Core sinovi bor. Eski Starter egalarida cheklangan reja qolgan.

### Replit’dan loyihani qanday yuklab olaman?
Fayllar ro‘yxatining uch nuqta menyusidan **Download as zip** ni tanlang.

### Replit hisobini qanday o‘chiraman?
Avval obunani bekor qiling, loyihalarni saqlab oling, so‘ng Settings’da hisobni o‘chirishni so‘rang.

## Xulosa

Replit’dan foyda olish tartibi oddiy: vazifani bir varaqda yozing, shablon bilan so‘rov bering, har qadamdan keyin o‘zingiz sinang, keyin chop eting va nusxa saqlang. Birinchi loyihani bitta aniq ichki vazifadan boshlang. Reklamadan kelgan arizalar qanday ishlanayotganini ko‘rmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yozing.

## Shu mavzuda yana

- [Replit bepulmi: Starter yopildi, 3 kunlik sinov va limitlar](/blog/replit-bepul/)
- [Replit yuklab olish: telefon, kompyuter va loyiha fayli](/blog/replit-yuklab-olish/)
- [Replit AI nima: promptdan ilova yaratish, narx, chegaralar](/blog/replit-ai-biznes-uchun/)
