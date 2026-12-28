---
title: Hotjar nima: Contentsquare’ga o‘tish, bepul tarif va heatmap
description: Hotjar nima, nega endi Contentsquare nomi ostida, bepul tarif limiti, 30 ta sessiya yozuvini ko‘rishning 1 haftalik rejasi va Clarity bilan neytral taqqoslash.
date: 2026-12-12
slug: hotjar-biznes-uchun
type: article
tags: hotjar, contentsquare, heatmap, sessiya yozuvi, konversiya
key: hotjar-biznes-uchun
rubric: biznes
---

Hotjar — saytdagi tashrifchi xatti-harakatini ko‘rsatadigan xizmat: bosish xaritasi (heatmap), ekran yozuvlari (session recording) va sahifadagi so‘rovnomalar. 2026-yil dekabr holatiga Hotjar Contentsquare bilan birlashgan: yangi hisob endi Contentsquare’da ochiladi, eski foydalanuvchilar o‘sha login bilan kiradi. Quyida nima o‘zgargani, bepul tarif limitlari va ishni qanday boshlash kerakligi.

## Hotjar nima va u hali ham bormi

Hotjar — landing yoki sayt sahifasida odamlar qayerga bosishi, qayergacha skroll qilishi va qayerda ketib qolishini ko‘rsatadigan analitika xizmati. Google Analytics “nechta odam keldi” deb aytsa, Hotjar “ular sahifada nima qildi” degan savolga javob beradi.

Muhim yangilik: Contentsquare’ning rasmiy Hotjar sahifasida “Hotjar is now Contentsquare” deyilgan, ikki platforma bitta tizimga birlashtirilgani va Hotjar’da yangi hisob ochish endi mumkin emasligi yozilgan. Eski foydalanuvchilar o‘sha login-parol bilan Contentsquare kirish sahifasidan kiradi. hotjar.com/pricing manzili ham Contentsquare narxlar sahifasiga yo‘naltiriladi (2026-yil dekabr holatiga tekshirildi).

Demak, “Hotjar vakansiyalari”, “Hotjar careers” yoki “Hotjar jobs” deb qidirsangiz, bo‘sh ish o‘rinlari endi Contentsquare kompaniyasining karyera sahifasida chiqishi mumkin; aniq ma’lumotni o‘sha saytdan tekshiring.

## Hotjar narxi: bepul tarif va pullik rejalar

Rasmiy Contentsquare narxlar sahifasiga ko‘ra (2026-yil dekabr holatiga, narxlar o‘zgarishi mumkin):

| Reja | Narx | Asosiy limitlar |
|---|---|---|
| Free | $0, muddatsiz | oyiga 200 ming sessiya, 1 loyiha, ma’lumot 1 oy saqlanadi; replay faqat sessiyalarning 5 foizi (eng ko‘pi 10 ming); so‘rovnomalar: oyiga 100 javob, 3 ta vidjet yoki so‘rovnoma |
| Growth | $49/oy yoki yillik to‘lovda $39/oy | oyiga 7 mingdan 240 ming+ gacha sessiya (pog‘onaga qarab), 3 loyiha, ma’lumot 13 oy; replay 15 foiz sessiyadan |
| Pro, Enterprise | kelishuv bo‘yicha | ko‘p loyiha, 100 foizgacha sessiya yozish, A/B tahlil, qo‘shimcha xavfsizlik |

Eslatma: Yevropa uchun Growth narxlari yevroda, qolgan hududlarda dollarda yoziladi; yangi hisobga 15 kunlik Growth sinovi beriladi, karta shart emas. Narxlar bitta hudud ichidagi barcha saytlarni qamrab oladi, “har sayt uchun alohida” emas.

Taqqoslash uchun: Contentsquare sahifasiga ko‘ra eski Hotjar Free kuniga 35 sessiya va oyiga 20 ta so‘rovnoma javobi bilan cheklangan edi; yangi Free reja esa oyiga 200 ming sessiya va 100 ta javob beradi. Ya’ni bepul variant sezilarli kengaygan.

Qaysi to‘lov usuli O‘zbekistondan o‘tishini bilmaymiz: rasmiy sahifada asosiy kartalar va PayPal ko‘rsatilgan. Obuna olishdan oldin karta bilan to‘lash imkonini o‘zingiz tekshiring; bepul reja uchun to‘lov kerak emas.

## Hotjar login: qanday kiriladi

Hotjar login uchun eski hisobingiz bo‘lsa, Contentsquare kirish sahifasida avvalgi email va parolingizni kiritasiz. Yangi foydalanuvchi bo‘lsangiz, Contentsquare’da Free reja bilan ro‘yxatdan o‘tasiz. Sayt kodini o‘rnatish tartibi oddiy: loyiha yaratiladi, sizga kuzatuv skripti beriladi, uni saytning `<head>` qismiga qo‘yasiz yoki Google Tag Manager orqali ulaysiz.

## AI imkoniyatlari: nima tasdiqlangan

Contentsquare narxlar sahifasida Growth rejada Sense AI (chat, replay va heatmap bo‘yicha qisqa xulosalar) va Sense Analyst lite (beta) sanalgan. Free rejada esa MCP orqali ulanish oyiga 300 tagacha so‘rov bilan kiritilgan: ya’ni ChatGPT yoki Claude kabi yordamchini ma’lumotlarga ulash mumkin (limit ichida). Boshqa AI funksiyalarini tasdiqlay olmadik, shuning uchun ularni yozmaymiz.

Amaliy yo‘l: so‘rovnoma javoblarini CSV qilib yuklab, o‘zingiz tanlagan AI yordamchiga tahlil qildirsangiz bo‘ladi. Prompt namunasi:

> Quyida landing sahifamizdagi “Nima sizni ariza qoldirishdan to‘xtatdi?” savoliga 60 ta javob. Ularni 5 guruhga ajrating, har guruhda nechta javob borligini va 1 ta tipik iborani yozing. Telefon raqam yoki ismlarni natijaga kiritmang.

## 3 ta amaliy qo‘llanish

### 1. Landingda odamlar qayerda ketadi

Scroll-heatmap sahifaning har qismini necha foiz odam ko‘rganini ko‘rsatadi. Qoida: asosiy taklif va forma birinchi ekranda yoki unga yaqin bo‘lsa, ko‘pchilik ko‘rishi kerak. Agar narx bloki 30 foiz odamga ham yetmasa, uni yuqoriga ko‘taring yoki oldingi bloklarni qisqartiring. Bu qanday tuzilishni tanlashga [landing sahifa tuzilmasi](/blog/landing-sahifa/) maqolasi yordam beradi.

### 2. Forma maydonlarida yo‘qotish

Formada ism, telefon, shahar, manzil, izoh bo‘lsa, har qo‘shimcha maydon ariza sonini kamaytiradi. Yozuvlarda odam qaysi maydonda to‘xtab, keyin sahifani yopayotganini ko‘rasiz.

*Shartli misol:* oyiga 1 000 ta tashrif, 300 kishi formani ochdi, 120 kishi to‘ldirishni boshladi, 40 kishi yubordi (konversiya 4 foiz). 80 kishi boshlab, tugatmagan. Yozuvlarda ko‘pchiligi “Manzil” maydonida to‘xtasa, uni olib tashlang. Agar yuborish 40 dan 52 taga chiqsa, konversiya 5,2 foiz bo‘ladi. Reklama xarajati o‘zgarmagan holda bitta lid arzonlashadi. Konversiya formulasi uchun [konversiya nima](/blog/konversiya-nima/) maqolasiga qarang.

### 3. Sahifadagi so‘rovnoma: “Nima sizni to‘xtatdi?”

Chiqish niyati bilan (odam sahifani yopmoqchi bo‘lganda) bitta savol bering: “Bugun ariza qoldirishdan nima to‘xtatdi?”. Variantlar: narx noma’lum, ishonchim yetmadi, savol bor, keyinroq qarayman, boshqa. Bepul reja oyiga 100 ta javob beradi, bu 60 ta mijoz yozmasa ham bir necha naqsh topishga yetadi.

## Level Marketing tajribasi: sayt tahlilidan oldin reklama raqamlarini bilish

Biz Toshkentdagi marketing agentlikmiz: 3 yil ishlaymiz, 200 dan ortiq loyiha va 700 000 dollardan ortiq reklama byudjetini boshqarganmiz. Hotjar o‘xshash vositalar haqida amaliy qoida: avval lid narxini biling, keyin sahifani tahlil qiling. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lid-forma reklamasi, 2026-yil noyabrgacha) nishaga qarab keskin farq qiladi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asbob-uskuna do‘konlari | $0,39 |
| Tibbiyot va klinikalar | $0,49 |
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Mebel va interer | $4,39 |

Bu reklama raqamlari, sotuv emas. Xulosa: lid $0,4 turadigan sohada sahifani 10 foizga yaxshilash bir necha sentni tejaydi, mebel yoki interer kabi $4 dan yuqori sohada esa har bir qo‘shimcha lid sezilarli pul. Sahifa tahliliga vaqt sarflashning foydasi shu yerda ko‘proq.

Ikkinchi qoida: ma’lumot kam bo‘lsa (kuniga o‘nlab sessiya), natijani “qonun” deb qabul qilmang, faqat gipoteza deb qarang. 30 ta yozuvdan ko‘rilgan muammo uchun avval soddaroq tuzatish qiling (maydonni olib tashlash, tugmani ko‘tarish), keyin ikki hafta o‘tib lid sonini solishtiring.

Uchinchi: 3 000 ga yaqin o‘z reklama videomizni tahlil qilib, hook va ushlab turish ko‘rsatkichlarini lid narxi bilan solishtirdik. Sahifa uchun ham mantiq o‘xshash: birinchi soniyalar va birinchi ekran hal qiladi. Bu ishni sizning sohangiz uchun qanday qilish mumkinligini bilmoqchi bo‘lsangiz, [bepul audit](/ariza/) uchun ariza qoldiring. Savdo sohasidagi natija misoli: [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/).

## Birinchi hafta: 30 ta yozuvda nimani ko‘rish kerak

Reja: 1-kuni kodni o‘rnating va 3 ta eng muhim sahifani tanlang (asosiy landing, narx, kontakt). 3–4-kunlari 30 ta yozuvni tomosha qiling, 5–7-kunlari xulosa va 1–2 ta o‘zgartirish.

| Nimani qidirasiz | Belgi | Nima qilinadi |
|---|---|---|
| “Achchiq” bosishlar | odam bir joyni ketma-ket bosadi, hech narsa bo‘lmaydi | element havola yoki tugmaga o‘xshaydi, lekin ishlamaydi: tuzating |
| Tez ketish | 3–5 soniyada yopadi | birinchi ekranda taklif tushunarsiz yoki sayt sekin |
| Forma to‘xtashi | maydonga kirib, chiqib ketadi | maydonni olib tashlang yoki tushuntiring |
| Telefon holati | tugma kichik, matn sig‘maydi | mobil maketni tuzating |
| Kontaktga bormaslik | odam narxni ko‘rib, qaytib ketadi | narx yoki ishonch bloki yetishmaydi |

Yozuvlarning kamida yarmini telefon qurilmalarida ko‘ring: reklama trafigining katta qismi odatda telefondan keladi, ko‘p muammo shu yerda (o‘z statistikangizdan tekshiring). Sahifa sekin yuklansa, hech qanday heatmap yordam bermaydi; [sayt tezligi](/blog/sayt-tezligi/) maqolasidan boshlang.

## Maxfiylik: shaxsiy ma’lumotlar va cookie

Ekran yozuvlari tashrifchi nima yozayotganini ushlab qolishi mumkin. Shuning uchun:

- forma maydonlarida (ism, telefon, karta) matnni yashirish (masking) sozlamalarini yoqing va yozuvda real ma’lumot ko‘rinmasligini o‘zingiz tekshiring;
- saytda cookie va kuzatuv haqida ogohlantirish hamda maxfiylik siyosatini joylashtiring;
- yozuvlarni faqat zarur xodimlarga oching, ssilkani tashqariga yubormang;
- shaxsiy ma’lumotlar to‘g‘risidagi O‘zbekiston qonunchiligi talablarini lex.uz da joriy matn bo‘yicha tekshiring, yuridik masalada mutaxassisga murojaat qiling.

## Hotjar, Clarity va Vebvizor: neytral taqqoslash

Taqqoslash mezonlari: narx, limit, asosiy funksiyalar va ulanish. Microsoft Clarity bo‘yicha ma’lumot rasmiy FAQ’dan olingan [Microsoft Clarity maqolamizdan](/blog/microsoft-clarity-biznes-uchun/).

| Mezon | Hotjar / Contentsquare Free | Microsoft Clarity | Yandex Vebvizor |
|---|---|---|---|
| Narx | $0; pullik Growth $39–49/oy dan | bepul | Yandex Metrika tarkibida |
| Trafik limiti | oyiga 200 ming sessiya | rasmiy FAQ: trafik limiti yo‘q | Metrika qoidalariga qarang |
| Heatmap, yozuv | ha (replay 5 foiz sessiya) | ha | ha (Vebvizor) |
| So‘rovnomalar | ha, oyiga 100 javob | rasmiy sahifada tasdiqlamadik | rasmiy manbada tasdiqlamadik |
| Qo‘shimcha | Sense AI (pullik rejada), MCP | Copilot | Metrika maqsadlari bilan birga |

Tanlash qoidasi: faqat yozuv va heatmap kerak bo‘lsa, Clarity yetadi. Saytdagi so‘rovnomaga ehtiyoj bo‘lsa, Contentsquare Free bunga imkon beradi. Agar Yandex Metrika allaqachon sozlangan bo‘lsa, Vebvizorni [Yandex Metrika sozlash](/blog/yandex-metrika-sozlash/) qo‘llanmasi bo‘yicha yoqing.

## Kimga kerak

Hotjar (endi Contentsquare) quyidagilarga mos keladi: kuniga kamida 100–200 ta tashrifi bor landing egasiga, reklamani sayt orqali olib boradigan targetologga, formani yaxshilamoqchi bo‘lgan do‘kon yoki xizmat egasiga. Agar tashrif juda kam bo‘lsa (kuniga 20–30), avval trafikni oshiring: yozuvlar bu holda kam naqsh beradi.

## Savol-javob

### Hotjar bepulmi?

Contentsquare rasmiy sahifasiga ko‘ra Free reja muddatsiz va $0: oyiga 200 ming sessiya, 1 loyiha. Replay sessiyalarning 5 foizi bilan cheklangan.

### Hotjar nima uchun Contentsquare deb yozilmoqda?

Hotjar Contentsquare tarkibiga kirgan; rasmiy sahifa ikki platforma birlashganini va Hotjar’da yangi hisob ochib bo‘lmasligini yozadi. Mavjud foydalanuvchilar o‘sha login bilan kiradi.

### Hotjar yozuvlari qancha saqlanadi?

Free rejada ma’lumotga 1 oy, Growth rejada 13 oy kirish beriladi; replay uchun Growth’da 2 oy ko‘rsatilgan (2026-yil dekabr holatiga). Muhim yozuvlarni vaqtida ko‘rib chiqing.

### Hotjar o‘rniga nima olish mumkin?

Bepul muqobil: Microsoft Clarity yoki Yandex Vebvizor. Tanlash uchun yuqoridagi jadvalga qarang.

## Xulosa

Hotjar nomi eskirmagan, lekin mahsulot Contentsquare ostida yashayapti, bepul tarifi esa avvalgisidan ancha keng. Birinchi haftada 30 ta yozuv va bitta so‘rovnoma ham landingdagi asosiy yo‘qotishni ko‘rsatib beradi. Sahifangiz yoki reklamangiz ariza keltirmayotgan bo‘lsa, Level Marketing’ning bepul auditiga murojaat qiling: [ariza qoldirish](/ariza/).

## Shu mavzuda yana

- [Microsoft Clarity nima: bepul heatmap va sessiya yozuvlari](/blog/microsoft-clarity-biznes-uchun/)
- [Yandex Metrika sozlash: hisoblagich, maqsadlar va Vebvizor](/blog/yandex-metrika-sozlash/)
- [Landing sahifa: ariza olib keladigan tuzilma](/blog/landing-sahifa/)
