---
title: Google Veo qanday ishlatiladi: 4 kadrli video namunasi
description: Google Veo qanday ishlatiladi: Flow’da qadamlar, rejim tanlash jadvali, ko‘chirsa bo‘ladigan prompt shabloni, 4 kadrli reklama namunasi va so‘mdagi hisob.
date: 2026-12-24
slug: google-veo-qanday-ishlatiladi
type: article
tags: Google Veo, Veo 3, Google Flow, AI video, prompt
key: google-veo-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Google Veo’dan foydalanish uchun [flow.google.com](https://flow.google.com/) ga Google akkaunti bilan kiring, loyiha oching, so‘rov maydonida model nomini bosib **Video** ni tanlang, **Veo 3.1 Lite** modelini belgilang, sahnani yozing va **Generate** ni bosing. Natija 720p sifatli, 4, 6 yoki 8 soniyalik klip bo‘ladi. Obunasiz ham kunlik kredit bilan sinash mumkin.

Bu Google sahifasi emas, mustaqil qo‘llanma. Ma’lumotlar 2026-yil 24-dekabr holatiga Google’ning yordam sahifalaridan olingan; tugmalar joyi yangilanishda o‘zgarishi mumkin.

## Boshlashdan oldin: kimga ochiq va nima kerak

[Flow yordam sahifasiga](https://support.google.com/flow/answer/16353333?hl=en) ko‘ra uchta shart bor: yoshingiz 18 dan katta va tasdiqlangan, siz qo‘llab-quvvatlanadigan hududdasiz, ayrim imkoniyatlar uchun esa Google AI obunasi kerak. [Davlatlar ro‘yxatida](https://support.google.com/flow/answer/16353544?hl=en) O‘zbekiston bor, interfeys tillari orasida o‘zbek tili ham ko‘rsatilgan. Shu sahifaning o‘zida Google eng yaxshi natija uchun promptni inglizcha yozishni tavsiya qiladi.

Google kompyuterda Chrome yoki Edge kabi Chromium brauzerini tavsiya qiladi. Telefon uchun Google Flow ilovasi bor, lekin boshlang‘ich va oxirgi kadr bilan ishlash ayrim modellarda faqat veb-versiyada. Kirish bilan muammo bo‘lsa, [Veo 3 kirish](/blog/veo-3-kirish/) sahifasiga qarang.

## Google Veo 3’dan qanday foydalaniladi: 7 qadam

1. Brauzerda flow.google.com manzilini o‘zingiz yozing va Google akkauntini tanlang.
2. Yangi loyiha oching. Har bir mahsulot yoki kampaniyaga alohida loyiha qulay.
3. So‘rov maydonida model nomini bosing. Standart holatda rasm modeli tanlangan bo‘lishi mumkin, shuning uchun **Video** ga o‘ting.
4. Model ro‘yxatidan **Veo 3.1 Lite** ni tanlang. **Omni Flash** turgan bo‘lsa, klipni Veo emas, boshqa model yasaydi.
5. Format (vertikal yoki gorizontal), variantlar soni va uzunlikni belgilang. Sinovda bitta variant yetadi: har bir qo‘shimcha variant yana kredit oladi.
6. Sahnani yozing. Kerak bo‘lsa kadr yoki referens rasm qo‘shing.
7. **Generate** ni bosing. Yoqqan klip ustiga kursorni olib boring, **More → Download** orqali fayl turini tanlab yuklab oling.

Rasmiy qadamlar: [Flow’da video yaratish](https://support.google.com/flow/answer/16353334?hl=en). Narxni yuborishdan oldin so‘rov maydonidagi **Settings** da ko‘ring.

## Qaysi rejimni tanlash kerak

Ko‘p odam faqat matn yozadi va mahsuloti boshqacha chiqqanidan hafsalasi pir bo‘ladi. Rejimni vazifaga qarab tanlang ([model imkoniyatlari](https://support.google.com/flow/answer/16352836?hl=en)):

| Vazifangiz | Rejim | Veo 3.1 Lite’da | Eslatma |
|---|---|---|---|
| Umumiy sahna, fon, kayfiyat | matndan video | 4, 6, 8 soniya | mahsulot aynan sizniki bo‘lmaydi |
| Haqiqiy mahsulot suratini jonlantirish | birinchi kadr | 4, 6, 8 soniya | eng xavfsiz boshlanish |
| «Yopiq quti → ochiq quti» kabi o‘tish | birinchi va oxirgi kadr | 4, 6, 8 soniya | ikkala surat bir xil yorug‘likda bo‘lsin |
| Bitta personaj yoki buyumni bir necha klipda saqlash | ingredients (referens) | faqat 8 soniya | fon oddiy bo‘lgan suratlar yaxshiroq |
| Tayyor videoni tahrirlash yoki uzaytirish | Veo Lite’da yo‘q | yo‘q | Omni Flash kerak, uzaytirish obuna bilan |

Kadr rejimida suratni **+ Add start frame** maydoniga tashlaysiz va matnda surat bilan nima sodir bo‘lishini yozasiz. Kadrni emas, harakatni tasvirlang: suratda ko‘rinib turgan narsani qayta aytish shart emas.

## Veo uchun prompt shabloni

Google’ning [video prompt qo‘llanmasi](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide) obyekt, harakat, joy, kamera, optika, uslub va ovozni alohida ko‘rsatishni tavsiya qiladi; ovozni rasm tavsifidan alohida gap qilib yozish kerak. Shundan qisqa shablon:

```
[Subject with 2 concrete details] [one action] in [place, time of day].
Camera: [shot size], [one movement].
Light and style: [light source], [mood], realistic.
Audio: [ambient sound]. [Music or no music].
No on-screen text.
```

Qoida bitta: **bir klip, bir harakat**. «Qiz eshikdan kiradi, qahva buyurtma qiladi va kuladi» degan so‘rov 8 soniyaga sig‘maydi. Tayyor namunalar ko‘proq kerak bo‘lsa, [Veo uchun promptlar](/blog/veo-uchun-promptlar/) to‘plami bor.

## To‘ldirilgan namuna: qandolatxona uchun 4 kadr

Shartli misol: Toshkentdagi kichik qandolatxona tort buyurtmasi uchun 24 soniyalik vertikal rolik yig‘moqchi. To‘rtta 6 soniyalik klip:

| Kadr | Rejim | Prompt (inglizcha) | Nimani tekshirasiz |
|---|---|---|---|
| 1. Hook | birinchi kadr (tort surati) | A knife slowly cuts the first slice of this cake, layers appear. Close-up, slight push-in. Audio: soft cutting sound. | qatlamlar haqiqiy tortga mosmi |
| 2. Jarayon | matndan | A pastry chef's hands pipe white cream onto a sponge cake in a bright small bakery. Top view, still camera. Audio: quiet kitchen ambience. | barmoqlar buzilmaganmi |
| 3. Qadoq | birinchi va oxirgi kadr | The lid of the box closes over the cake. Smooth motion, warm light. | quti va logotip o‘zgarmaganmi |
| 4. Taklif uchun joy | matndan | An empty wooden table with soft morning light, shallow depth of field, calm music. | matn qo‘yishga joy bormi |

Narx, telefon va «buyurtma bering» yozuvini modelga yozdirmang: montajda o‘zingiz qo‘ying. 2-kadrdagi qandolatchi sizning xodimingiz emasligini ham unutmang: uni «bizning usta» deb ko‘rsatish mijozni chalg‘itadi.

## Hisob-kitob: shu rolik qancha turadi

[Kredit jadvaliga](https://support.google.com/flow/answer/16526234?hl=en) ko‘ra Veo 3.1 Lite klipi 10 kredit (Ultra obunasida 5). Har bir kadrga 3 urinish rejalashtirsak: 4 × 3 = 12 generatsiya, ya’ni **120 kredit**.

| Yo‘l | Hisob | Natija |
|---|---|---|
| Obunasiz | kuniga 50 kredit = 5 generatsiya | 12 generatsiya uchun 3 kun, 0 so‘m |
| Google AI Pro | oyiga 1 000 kredit, 239 880 so‘m | 120 kredit = obunaning 12% i, taxminan 28 786 so‘m |

Pro narxi [Google One sahifasidan](https://one.google.com/about/google-ai-plans/), tariflarning to‘liq taqqosi [Veo 3 narxi](/blog/veo-3-narxi/) maqolasida. Kunlik kredit keyingi kunga o‘tmaydi va birinchi generatsiyadan keyin yangilanadi. Obunasizlarda 14:00–17:00 UTC, ya’ni Toshkent vaqti bilan taxminan 19:00–22:00 da video yaratish yopilishi mumkin: ishni kunduzga qo‘ying.

## Level Marketing tajribasi: avval hook, keyin qolgan kadrlar

Level Marketing Toshkentdagi 3 yillik marketing agentligi: 200 dan ortiq loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjet. O‘z reklama videolarimizdan taxminan 3 000 tasini matnga o‘girib, hook rate, hold rate va lid narxini solishtirganmiz.

Shu tajribadan Veo bilan ishlaydiganlarga maslahatimiz: 12 urinishni to‘rt kadrga teng bo‘lmang. Birinchi kadrga ko‘proq urinish bering, chunki tomoshabin aynan o‘sha yerda qoladi yoki o‘tib ketadi. Ikki xil hook yasab, qolgan kadrlarni bir xil qoldiring va ikkalasini kichik byudjetda sinang: farq qaysi ochilish ishlaganini ko‘rsatadi. Qarorni «chiroyli chiqdi» degan hisga emas, ariza narxiga qarab qabul qiling.

Taqqoslash uchun mo‘ljal: reklama kabinetlarimiz bo‘yicha lid-forma reklamasida o‘rtacha ariza narxi ta’limda $1,59, mebel va interyerda $4,39, klinikalarda $0,49. Bu reklama raqamlari, sotuv emas, va AI video shunday natija beradi degani ham emas. Sohangizda bitta ariza qimmat bo‘lsa, sifatsiz klip bilan sinov byudjeti tez ketadi.

Yana bir amaliy odat: har klip yoniga model nomi, prompt va sanani yozib boring. Model almashsa, natija nega o‘zgarganini shu jadvaldan topasiz. Organik video qanday natija berishi mumkinligini [iTOPS keysida](/blog/keys-itops/) ko‘rsa bo‘ladi. Rolik rejangizni birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Google Veo’dan bepul foydalanish

Obunasiz hisobga kuniga 50 Flow krediti beriladi, bu 5 tagacha Lite klipi. Tejash uchun uchta odat:

- avval rasmda kompozitsiyani toping, keyin shu rasmni birinchi kadr qiling;
- bir so‘rovda bitta variant tanlang;
- prompt’da faqat bitta narsani o‘zgartirib qayta urining, aks holda nima yordam berganini bilmaysiz.

Qaysi Veo versiyasi qayerda bepul ekani [Google Veo bepul](/blog/google-veo-bepul/) maqolasida ajratilgan. Xato chiqib kredit yechilsa, Google’ga ko‘ra u bir soat ichida qaytariladi.

## Rossiyada Google Veo’dan foydalansa bo‘ladimi

Flow’ning qo‘llab-quvvatlanadigan davlatlar ro‘yxatida Rossiya yo‘q. Google yordam sahifasida VPN qo‘llab-quvvatlanmaydigan hududda kirishni ochmasligi yozilgan. Cheklovni aylanib o‘tishni maslahat bermaymiz. O‘zbekistondagi foydalanuvchi uchun ro‘yxat ochiq.

## Klipni qabul qilishdan oldingi tekshiruv

Yuklab olishdan oldin har klipni ikki marta ko‘ring: bir marta ovoz bilan, bir marta ovozsiz va sekin.

- Mahsulot shakli, rangi va detallari asliga mos.
- Qo‘l, yuz va harakat tabiiy; buyum o‘z-o‘zidan paydo bo‘lib yo‘qolmaydi.
- Kadrda tushunarsiz harf yoki begona logotip yo‘q.
- Birinchi soniyada nima haqidaligi ovozsiz ham tushunarli.
- Pastki va yuqori qismda yozuv qo‘yishga joy qolgan.

Bittasi ham o‘tmasa, hamma narsani qaytadan yozmang: promptda faqat xatoga sabab bo‘lgan jumlani o‘zgartiring. Qo‘l buzilsa, qo‘lni kadrdan chiqaring; mahsulot o‘zgarsa, kamera harakatini kamaytiring.

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Video o‘rniga rasm chiqdi | rasm modeli tanlangan | model nomini bosib **Video** ga o‘ting |
| Veo ro‘yxatda ko‘rinmaydi | rejim yoki imkoniyat Omni’ga tegishli | ingredients yoki uzunlik sozlamasini tekshiring |
| Mahsulot o‘zgarib ketdi | faqat matndan yaratilgan | haqiqiy suratni birinchi kadr qiling |
| So‘rov rad etildi | qoidalar: masalan, mashhur shaxslar | sahnani o‘zgartiring, ismlarni olib tashlang |
| «You’re requesting generations too quickly» | tezlik cheklovi | biroz kuting |
| Klip ro‘yxatda yo‘q | sahifa yangilanmagan | sahifani yangilang |

Flow umuman ochilmasa, [Google Flow ishlamayapti](/blog/google-flow-ishlamayapti/) sahifasidagi tekshiruvlardan o‘ting.

## Cheklovlar va xavfsizlik

- Flow’da yaratilgan natijalarga ko‘rinmas SynthID belgisi qo‘shiladi. Profil menyusida ko‘rinadigan belgi sozlamasi ham bor.
- Mijoz yoki xodim suratini roziligisiz yuklamang: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).
- Yuklangan videodagi odamning gapini o‘zgartirish yoki dublyaj qilish qo‘llab-quvvatlanmaydi.
- O‘zbekcha nutq sifati haqida rasmiy ma’lumot topmadik. Diktor ovozini alohida yozib, montajda qo‘shish ishonchliroq.
- Nomida «Veo» bor bot yoki saytga Google parolingizni bermang, APK o‘rnatmang.

## Savol-javob

### Google Veo 3’dan qanday foydalaniladi?

Flow’ga kiring, **Video** rejimida Veo 3.1 Lite ni tanlang va bitta harakatli sahnani yozing. Eski Veo 3 nomli modellar o‘rnini hozir Veo 3.1 Lite bosgan.

### Veo bilan 1 daqiqalik video qilsa bo‘ladimi?

Bitta generatsiyada emas: Lite klipi 8 soniyagacha. Bir necha klipni montajda ulaysiz. To‘liq tartib: [sun’iy intellekt orqali video yasash](/blog/suniy-intellekt-orqali-video-yasash/).

### Telefonda ishlaydimi?

Ha, Google Flow ilovasi bor. Kredit akkaunt bo‘yicha umumiy.

### Veo klipini reklamada ishlatsa bo‘ladimi?

Google’ning foydalanish qoidalari va reklama platformasining qoidalarini o‘qing. Mahsulot haqiqiysidan farq qilsa yoki mavjud bo‘lmagan natijani ko‘rsatsa, reklamaga qo‘ymang.

## Xulosa

Flow’ni oching, mahsulot suratidan boshlang, har klipga bitta harakat bering va yozuvlarni montajda qo‘shing. Birinchi kadrga ko‘proq urinish ajrating. Rolikdan ariza kelmayotgan bo‘lsa, Level Marketing’ning [bepul auditiga](/ariza/) yozing.

## Shu mavzuda yana

- [Veo uchun promptlar: formula va 20 ta tayyor reklama prompti](/blog/veo-uchun-promptlar/)
- [Veo 3 narxi: obuna, kreditlar va bitta klip so‘mda](/blog/veo-3-narxi/)
- [Google Veo bepul: qaysi versiya qayerda ishlaydi](/blog/google-veo-bepul/)
