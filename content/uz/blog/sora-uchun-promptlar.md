---
title: Sora uchun promptlar: 18 ta shablon va Sora yopilgani
description: Sora uchun promptlar formulasi va 18 ta shablon. Sora 2026-yil aprelda yopilgan: bu promptlar Kling va Gemini Omni’da ishlaydi. Xatolar va tekshiruv ro‘yxati.
date: 2026-12-11
slug: sora-uchun-promptlar
type: article
tags: sora, promptlar, AI video, Kling AI, Gemini Omni
key: sora-uchun-promptlar
rubric: video
---

Sora uchun promptlar — OpenAI’ning video modeliga yozilgan sahna tavsifi: kim, nima qiladi, kamera qayerda, yorug‘lik qanday. Lekin avval muhim fakt: OpenAI yordam sahifasiga ko‘ra Sora veb va ilovasi 2026-yil 26-aprelda, API esa 24-sentabrda to‘xtatilgan. Shuning uchun quyidagi 18 prompt «Sora uslubi»da yozilgan va boshqa video modellarda ishlatiladi.

## Sora hozir ishlaydimi va O‘zbekistonda mavjudmi

Yo‘q, Sora hozir ishlamaydi. OpenAI’ning rasmiy sahifasida yozilishicha, «Sora web and app experiences were discontinued on April 26, 2026. The Sora API was discontinued on September 24, 2026» ([OpenAI Help: Sora discontinuation](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation)). Mahsulot yopilgani uchun O‘zbekistonda mavjudligi haqidagi savol ham ma’nosiz: hech joyda yangi video yasab bo‘lmaydi.

«Sora 2 bepul», «Sora AI» va «Sora 2 ruscha» deb va’da beruvchi saytlar OpenAI’ning rasmiy xizmati emas. Ularga karta, parol va odamlar suratini kiritmang. Sora o‘rniga nima tanlanishi haqida: [Sora yopildi: biznes uchun o‘rniga nima bor](/blog/sora-biznes-uchun/). Eski videolarni eksport qilish rasmiy sahifada sora.chatgpt.com/sunset orqali yozilgan.

Promptlarni nega baribir o‘rganish kerak? Sora uslubidagi tavsif — sahna tili: u [Kling AI](/blog/kling-ai-biznes-uchun/) va [Gemini Omni (Veo)](/blog/veo-biznes-uchun/) kabi vositalarda ham ishlaydi. Har bir vositaning aniq xususiyatlari (davomiylik, tovush, tarif) o‘zgaradi, ularni rasmiy sahifasidan tekshiring.

## Video prompt formulasi: 6 qism

Yaxshi video prompt uzun roman emas, balki oltita qismdan iborat sahna kartochkasi.

| Qism | Nima yoziladi | Misol |
|---|---|---|
| Obyekt | kim yoki nima | «ko‘k ko‘ylakdagi novvoy ayol» |
| Harakat | bitta aniq harakat | «issiq non solingan patnisni ko‘taradi» |
| Kamera | kadr va harakat | «o‘rta plan, sekin yaqinlashish» |
| Yorug‘lik | vaqt va manba | «ertalabki yumshoq yorug‘lik, oynadan» |
| Uslub | ko‘rinish | «hujjatli, issiq ranglar» |
| Davomiylik va format | soniya va nisbat | «6 soniya, 9:16» |

Qoida: bitta klip — bitta harakat. Kamera ham bitta harakat qilsin. Bir klipga «yuguradi, sakraydi, burilib kuladi» yozsangiz, model tushunmaydi. Soniyalarga bo‘lingan sahna (0–2 s, 2–4 s) ham yaxshi ishlaydi. Umumiy prompt tamoyillari: [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/).

## Mahsulot va reklama uchun Sora uslubidagi promptlar

Barcha promptlarda [qavs] — o‘zgaruvchi. Natijani tekshirish shartlari har prompt yonida.

- **1. Mahsulotning aylanishi.** «[Mahsulot] oq fonda sekin aylanadi, kamera qimirlamaydi, yumshoq studiya yorug‘ligi, 6 soniya, 1:1.» *Tekshiruv: yozuv va logotip aylanish paytida buzilmaganmi.*
- **2. Stol ustidagi sahna.** «[Mahsulot] yog‘och stolda, yonida [choy piyolasi]. Kamera o‘rta plandan yaqin planga sekin siljiydi. Ertalabki yorug‘lik, 8 soniya, 9:16.» *Tekshiruv: o‘lcham nisbati.*
- **3. Ochilish (unboxing).** «Qo‘l [mahsulot] qutisini ochadi, ichidan [mahsulot] chiqadi. Yuqoridan kadr, yorug‘ stol, 6 soniya, 9:16.» *Tekshiruv: haqiqiy qadoqlash bilan mosligi.*
- **4. Oldin–keyin.** «Chapda [eskirgan xona], o‘ngda [yangilangan xona], kamera chapdan o‘ngga siljiydi, 6 soniya.» *Tekshiruv: bu xayoliy ko‘rinish; haqiqiy ish deb ko‘rsatmang.*
- **5. Ovqat va ichimlik.** «[Taom] dumli issiq bug‘ bilan stolga qo‘yiladi. Yaqin plan, issiq yorug‘lik, 5 soniya.» *Tekshiruv: taom haqiqiy menyudagidek ko‘rinishi.*
- **6. Reklama fon videosi.** «Mavhum [ko‘k va to‘q sariq] gradient, sekin suzayotgan shakllar, matn uchun bo‘sh joy, 8 soniya, 16:9.» *Tekshiruv: ustiga matnni o‘zingiz qo‘ying, modeldan so‘ramang.*

Eng muhim axloq: reklama klipi haqiqiy mahsulotdan farq qilsa, mijozni chalg‘itadi. AI klipni «material» deb oling. Reklama video formati: [AI bilan reklama videosi yasash](/blog/ai-bilan-reklama-videosi/).

## Odamlar, kameo va o‘xshashlik qoidalari

Sora ilovasida «kameo» — odamning o‘z o‘xshashini videolarda ishlatishga ruxsati degan g‘oya bor edi, ammo mahsulot yopilgani uchun uning shartlariga tayanmaymiz. Qoida har bir video vositasi uchun bir xil: odamning yuzi yoki ovozini faqat o‘sha odamning yozma roziligi bilan ishlating.

- **7. Umumiy shaxs.** «[Do‘kon sotuvchisi, 30 yoshlar] peshtaxta orqasida mijozga [mahsulot]ni ko‘rsatadi. O‘rta plan, tabiiy yorug‘lik, 6 soniya.» *Tekshiruv: yuz, qo‘l va imo-ishora tabiiymi.*
- **8. Mijoz tilidan ssenariy.** «Ayol [oshxonada] telefonga qaraydi va jilmayadi. Kamera yelka orqasidan, 5 soniya.» *Tekshiruv: tasdiqlovchi so‘z yo‘q, shuning uchun u «sharh» emas.*
- **9. Jamoa kadri.** «[Ofis] da uch xodim stol atrofida suhbatlashadi. Kamera sekin aylanadi, 8 soniya.» *Tekshiruv: haqiqiy xodimlarni ko‘rsatgandek taqdim etmang.*
- **10. Ekspert kadri.** «[Shifokor kiyimidagi odam] stol ortida gapiradi, o‘rta plan, 6 soniya.» *Tekshiruv: tibbiy yoki yuridik tavsiyani AI yasagan «ekspert» tilidan bermang.*

Haqiqiy odamni (mijoz, xodim, taniqli shaxs) AI videoga solish uchun yozma rozilik oling; taniqli odam o‘xshashini ishlatmang. Qonuniy qoidalar: [AI va qonun](/blog/ai-va-qonun/).

## Level Marketing tajribasi: video qarori vositaga emas, ko‘rsatkichga bog‘liq

Level Marketing — Toshkentdagi 3 yoshli marketing agentligi: 25+ mutaxassis (targetolog, SMM, video, analitika), 30+ brend, 200 dan ortiq loyiha va Meta kabinetlarida $700 000 dan ortiq byudjet boshqarilgan. Reels’ni 48 soatda tayyorlaymiz.

Biz o‘zimizning 3 000 ga yaqin reklama videomizni matnga o‘girib, har birining hook rate, hold rate va lid narxini solishtirganmiz. Hook va video uzunligi bo‘yicha qoidalarimiz shundan chiqqan. Shu sababli video nimada yasalgan bo‘lmasin (Sora, Kling, Gemini yoki telefon), unga bir xil savol berishni maslahat beramiz: birinchi soniyalarda odam to‘xtadimi va ariza qoldirdimi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lid-forma, 2026-yil noyabrgacha):

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| Elektronika va asboblar do‘konlari | $0,39 |
| Mebel va interyer | $4,39 |

Bu reklama raqamlari, sotuv emas. Mijozga javob berish tezligi ham muhim: lidga 30 daqiqa ichida javob beramiz, ko‘rsatkichlar bo‘yicha oylik hisobotni esa mijozning ofisida shaxsan taqdim qilamiz. Xulosa: video har xil sohada har xil narx keltiradi, shuning uchun AI klipni 3–5 variantda yasab, kichik byudjetda sinab ko‘ring. Variantlarni bittadan element bo‘yicha o‘zgartiring (birinchi kadr, ekrandagi matn yoki chaqiriq), aks holda aynan nima ishlaganini bilmaysiz. Jamoaga ko‘proq yoqqanini emas, arizasi arzonroq chiqqanini qoldiring va har bir sinov natijasini bitta jadvalga yozib boring. Videoning organik natijasi bo‘yicha ochiq keysimiz: [iTOPS keysi: 3 oyda 6 million organik ko‘rish](/blog/keys-itops/). O‘z videongiz uchun tahlil kerak bo‘lsa, [bepul audit uchun ariza qoldiring](/ariza/).

## Harakat, kamera va hikoya promptlari

- **11. Kamera harakati: dolli.** «Kamera [sotuv zali] bo‘ylab sekin oldinga siljiydi. Peshtaxta fokusda, orqa fon xira. 8 soniya.» *Tekshiruv: jihozlar yo‘q bo‘lib qolmaganmi.*
- **12. Dron kadr.** «Yuqoridan [qurilish maydoni] ustida sekin uchish, tong, 10 soniya, 16:9.» *Tekshiruv: bu real obyektning videosi emas; ko‘chmas mulkda «loyiha ko‘rinishi» deb yozing.*
- **13. Ikki bosqichli sahna.** «0–3 soniya: bola [o‘yinchoqqa] qaraydi. 3–6 soniya: o‘yinchoqni qo‘liga oladi va kuladi.» *Tekshiruv: sahna almashuvi silliqmi.*
- **14. Sekin harakat.** «[Suv tomchisi] [gul bargiga] tushadi, super sekin harakat, yaqin plan, 5 soniya.» *Tekshiruv: bunday kadr real emas, bezak sifatida ishlating.*
- **15. Voqea kadri.** «Ofis eshigi ochiladi, [mijoz] kirib, qo‘l uzatadi. Ikkinchi kadr: qo‘l siqish. 6 soniya.» *Tekshiruv: kirish va qo‘l shakllari.*
- **16. Hook kadri.** «Birinchi soniyada [mahsulot] kutilmaganda stol ustiga tushadi, kamera sal titraydi. 3 soniya, 9:16.» *Tekshiruv: tashlab yuborish effekti birinchi 3 soniyaga mos.*
- **17. Yopilish kadri.** «Sekin uzoqlashuvchi kamera, [mahsulot] o‘rtada, pastda matn uchun bo‘sh joy, 4 soniya.» *Tekshiruv: matn va telefon raqamini montajda qo‘shing.*
- **18. Takrorlanuvchi fon.** «[Choy bug‘i] ko‘tariladi, kamera qimirlamaydi, 6 soniya, silliq takrorlansin.» *Tekshiruv: oxiri boshiga ulanadimi.*

Hook va montaj bo‘yicha tayyor qoidalar: [Reels uchun 10 ta hook](/blog/reels-uchun-hooklar/).

## Video promptlaridagi odatiy xatolar

| Xato | Sababi | Nima qilish |
|---|---|---|
| Matn va logotip buziladi | model harf chizadi | matnni montajda qo‘shing |
| Qo‘l va yuz g‘alati | murakkab harakat | harakatni soddalashtiring |
| Mahsulot shakli o‘zgaradi | tavsif noaniq | asl rasmdan boshlang |
| Kamera sakraydi | bir nechta harakat | bitta kamera harakati yozing |
| Tovush mos kelmaydi | vosita farqi | tovushni alohida qo‘shing |
| Klip real emas | o‘ta mukammal kadr | reklamada «illyustratsiya» deb belgilang |

## Shartli misol: 6 ta klip xarajati

Shartli misol (raqamlar o‘ylab topilgan): reklama uchun 6 ta qisqa klip kerak, har klipga 4 urinish va har urinish uchun 60 kredit ketadi. Jami 6 × 4 × 60 = 1 440 kredit. Agar 100 kredit $0,87 tursa, bu taxminan $12,5, yaʼni 1 dollar = 12 500 so‘m deb olinsa, 156 000 so‘m atrofida. Pul arzon, lekin sizning vaqtingiz qimmat: har urinishni ko‘rib chiqish va promptni tuzatish 10 daqiqa bo‘lsa, 24 urinish = 4 soat. Aniq narx va kreditni tanlagan vositaning rasmiy sahifasidan oling.

## Nimani video modelga topshirmaslik kerak

Xizmat narxi, aksiya muddati, kafolat va mijoz sharhini AI klipga «aytdirmang». Dori, davolash va moliyaviy va’dalarni AI yasagan «odam» tilidan aytdirmang. Real odamning o‘xshashini roziligisiz ishlatmang. AI klipda belgilash qoidalari platformada o‘zgaradi, ularni joylashdan oldin tekshiring. Umumiy ro‘yxat: [AI’ga nima topshirilmaydi](/blog/ai-ga-topshirmaslik-kerak/); tayyor video shablonlari: [Video uchun promptlar](/blog/video-uchun-promptlar/).

## Savol-javob

### Sora uchun promptlar hali kerakmi?

Sora yopilgan, lekin uning uslubidagi sahna tavsifi boshqa video modellarda ham ishlaydi. Shuning uchun formulani saqlang, vositani esa yangidan tanlang.

### Sora 2 ruscha promptlarni tushunadimi?

Savol endi dolzarb emas: Sora 2026-yil aprelda yopilgan. Boshqa vositalarda rus yoki o‘zbek tilini qo‘llab-quvvatlashi har xil, uni rasmiy sahifasidan tekshiring; ko‘pincha inglizcha prompt aniqroq natija beradi.

### Sora suv belgisi bor edimi?

Rasmiy yordam sahifasida bu haqida aniq qoida topa olmadik, shuning uchun taxmin qilmaymiz. Eski eksport qilingan klipni reklamada ishlatishdan oldin OpenAI shartlarini o‘qing.

### Sora o‘rniga qaysi vositani sinab ko‘rish kerak?

Bitta «eng yaxshisi» yo‘q. Mahsulot rasmini harakatga keltirish uchun Kling AI, tovushli klip va tahrir uchun Gemini Omni mos kelishi mumkin. Har birini 6 soniyali bitta klipda sinab ko‘ring.

## Xulosa

Sora yopilgan, lekin video prompt formulasi — obyekt, harakat, kamera, yorug‘lik, uslub, davomiylik — har qanday modelda ishlaydi. Bitta klip — bitta harakat, matnni montajda qo‘shing va natijani haqiqiy mahsulot bilan solishtiring. Videongiz reklamada qanday ishlashini birga baholash uchun Level Marketing’dan bepul audit so‘rang.

## Shu mavzuda yana

- [Sora yopildi: biznes uchun o‘rniga nima bor](/blog/sora-biznes-uchun/)
- [Kling AI: narxlar, kreditlar va biznes uchun video](/blog/kling-ai-biznes-uchun/)
- [Video uchun promptlar: Veo, Kling va Gemini uchun 20 shablon](/blog/video-uchun-promptlar/)
