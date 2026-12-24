---
title: Recraft qanday ishlatiladi: qadamlar va tayyor promptlar
description: Recraft qanday ishlatiladi: loyiha ochish, model tanlash, prompt shabloni, 6 ta ikonka misoli so‘mdagi hisob bilan, matn qo‘shish, eksport va xatolar.
date: 2026-12-25
slug: recraft-qanday-ishlatiladi
type: article
tags: Recraft, qanday ishlatiladi, prompt, vektor, ikonka
key: recraft-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Recraft’dan foydalanish uchun [recraft.ai](https://www.recraft.ai/) saytida hisobga kiring, loyiha oching, chapdagi **Create** bo‘limida tur (Image yoki Vector), model va format tanlang, promptni ingliz tilida yozib **Generate** ni bosing. Tayyor rasmni belgilab, **Export** orqali PNG yoki SVG qilib saqlang.

Bu mustaqil qo‘llanma, Recraft sahifasi emas. Tugmalar va narxlar 2026-yil dekabr holatiga ko‘ra, rasmiy hujjatlardan olingan; ekraningiz yangilangan bo‘lishi mumkin.

## Recraft qanday ishlatiladi: 7 qadam

1. Brauzerda recraft.ai ni oching va email, Google yoki Apple bilan kiring. Email tanlansa, parol o‘rniga bir martalik kod keladi.
2. Yangi loyiha yarating. Ichida katta ish maydoni (canvas) ochiladi.
3. Chap paneldagi **Create** bo‘limida yuqoridan turni tanlang: **Image**, **Vector**, **Video**, **Mockup** yoki **Image set**.
4. **Model** va **Style** ni tanlang, **Ratio** bandida tomonlar nisbatini belgilang.
5. Prompt maydoniga nima kerakligini yozing, natijalar sonini 1 dan 4 gacha tanlang (bepul rejada bir so‘rovga ko‘pi bilan 2 ta).
6. **Generate** ni bosing. Rasm ish maydonida paydo bo‘ladi.
7. Yoqqanini belgilang: o‘ng panelda tahrirlash, fonni olib tashlash, vektorlash va **Export** chiqadi.

Muhim tafsilot: har bir tur sozlamani alohida eslab qoladi. **Image** da 4:5 tanlab, **Vector** ga o‘tsangiz, format qaytadan tanlanadi ([rasmiy hujjat](https://www.recraft.ai/docs/recraft-studio/image-generation/how-to-generate-an-image)).

## Create va Chat: qaysi rejimda ishlash

| Belgi | Create (qo‘lda) | Chat (suhbat) |
|---|---|---|
| Boshqaruv | model, uslub, rang o‘zingizda | yordamchi o‘zi taklif qiladi |
| Xotira | har so‘rov alohida | suhbat davomida eslaydi |
| Sarf | faqat yaratish krediti | har xabar ham kredit oladi |
| Kimga qulay | nima kerakligini bilganga | g‘oya izlayotganga |

Chat’da suhbat uzaygan sari xabar qimmatlashadi. Vazifa o‘zgarsa, yangi suhbat oching; bir xil turdagi o‘nlab rasm kerak bo‘lsa, Create’da qoling.

## Qaysi modelni tanlash va necha kredit ketadi

Narx [kredit jadvalidan](https://www.recraft.ai/docs/plans-and-billing/credits), bitta natija uchun:

| Vazifa | Model | Kredit |
|---|---|---|
| Tez qoralama | V4.1 Flash V2 | 1 |
| Post, banner uchun rasm | V4.1 | 2 |
| Bosma uchun yuqori sifat | V4.1 Pro | 10 |
| Ikonka, logotip (SVG) | V4.1 Vector | 4 |
| Murakkab vektor | V4.1 Pro Vector | 12 |
| Tayyor rasmni SVG qilish | Vectorize | 1 |
| Fonni olib tashlash, kattalashtirish | tegishli tugma | 1 |

Avval Flash yoki V4.1 da kompozitsiyani toping, keyin qimmat modelda takrorlang. Saytda Nano Banana, GPT Image kabi tashqi modellar ham bor, ularning narxi boshqa.

## Prompt yozish shabloni

Recraft [prompt qo‘llanmasi](https://www.recraft.ai/docs/prompt-engineering-guide/introduction) tartibni shunday taklif qiladi: obyekt va harakat, kompozitsiya, muhit, texnika, uslub, kayfiyat, yorug‘lik va rang. Amalda qisqa qolip yetadi:

> [nima] + [qanday joylashgan] + [uslub] + [2–3 rang] + [fon] + [nima bo‘lmasin]

Ikonka uchun namuna:

> Flat vector icon of a loaf of bread, centered, thick even outline, two colors: dark brown and warm cream, white background, no text, no shadow.

Keraksiz narsalarni sozlamalardagi **Negative prompt** maydoniga yozing: “text, shadow” kabi. “No” so‘zini qo‘shmang, rasmiy hujjat bu teskari natija berishini ogohlantiradi.

Rus yoki o‘zbek tilida ham yozib ko‘rish mumkin, lekin hujjatdagi barcha namunalar inglizcha: shuning uchun inglizcha yozgan ishonchliroq.

## Misol: non do‘koni uchun 6 ta ikonka

Vazifa (shartli): menyu va Instagram highlights uchun bir uslubdagi oltita belgi.

1. **Image set** turini tanlang. U bitta umumiy uslub va palitrada oltita alohida prompt bilan oltita rasm beradi.
2. Har katakka bittadan yozing: bread, croissant, cake, cup of coffee, delivery scooter, clock.
3. Uslubni vektor ikonka uslublaridan tanlang, nisbatni 1:1 qiling.
4. **Generate** ni bosing.
5. Yoqmagan bittasining promptini o‘zgartiring: faqat o‘sha katak qayta yaratiladi, qolgani joyida qoladi.
6. Oltalasini belgilab, SVG formatida eksport qiling.

### So‘mda hisob

Basic tarif oyiga 12 dollarga 1 000 kredit beradi. Markaziy bankning 25-dekabr kursi 1 dollar = 12 106 so‘m, demak bitta kredit taxminan 145 so‘m.

| Ish | Hisob | Kredit | Taxminan |
|---|---|---|---|
| 6 ikonka, V4.1 Vector, 1 urinish | 6 × 4 | 24 | 3 500 so‘m |
| Har biriga 3 urinish (shartli) | 6 × 4 × 3 | 72 | 10 500 so‘m |
| Qoralamalar Flash’da, yakuni vektorda | 18 × 1 + 6 × 4 | 42 | 6 100 so‘m |

Bu faqat kredit qiymati: obuna oyiga bir yo‘la to‘lanadi (taxminan 145 000 so‘m), bank komissiyasi va soliq qo‘shilishi mumkin. Oxirgi qatordagi usulda Flash rastr qoralama beradi, yakuniy belgini esa vektor modelda qayta yaratasiz.

## Bir xil uslubni saqlash: o‘z stilingiz

Seriya har xil chiqsa, o‘z uslubingizni yarating: **Style** tugmasi → **Create style** → rejimni tanlang (**V4 Styles** yoki **Legacy styles**) → namuna rasmlarni yuklang → **Test it** da sinab ko‘ring → **Save style**. V4 rejimida 10 tagacha, eski rejimda 5 tagacha namuna qabul qilinadi ([qo‘llanma](https://www.recraft.ai/docs/recraft-studio/styles/custom-styles/how-to-create-a-custom-style)).

Namunaga faqat o‘zingizga tegishli yoki ishlatishga ruxsat bor rasmlarni oling: boshqa brendning dizaynini “uslub” qilib ko‘chirish huquqni buzadi.

## Level Marketing tajribasi: rasm yaratishdan oldin vazifani yozing

Biz Toshkentdagi marketing agentligimiz: jamoada 25 dan ortiq mutaxassis, 50 dan ortiq loyiha. Jarayonimiz brifdan boshlanadi va shundan keyin strategiya, kontent, ishga tushirish, optimallashtirish va hisobot keladi. Recraft kabi vosita uchinchi qadamda turadi: u vazifani o‘rniga o‘ylab bermaydi.

Shu sababli maslahatimiz: birinchi kreditdan oldin to‘rt qator yozing. Rasm kimga ko‘rinadi, qayerda turadi (lenta, stories, menyu, qadoq), bitta asosiy fikr nima, qaysi ranglar brendniki. Prompt shu qatorlardan yig‘iladi.

Ikkinchisi: reklama uchun rasmni alohida baholang. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi nishaga qarab juda farq qiladi: ta’limda 1,59 dollar, mebel va interyerda 4,39 dollar (lid-forma reklamalari, sotuv emas). Shuning uchun begona natijaga qarab “bu uslub ishlaydi” demang, o‘z auditoriyangizda ikki-uch variantni kichik byudjet bilan solishtiring.

Yana bir amaliy odat: har bir ishlatilgan rasm yoniga prompt, model va sanani yozib qo‘ying. Bir oydan keyin “o‘sha uslubda yana uchta” so‘ralsa, qidirib o‘tirmaysiz. Natijani ham qayd qiling: qaysi variantdan ariza keldi, qaysisidan faqat ko‘rish. Bizning oylik hisobotimiz mijoz ofisida og‘zaki taqdim qilinadi, va bunday jadval suhbatni “yoqdi–yoqmadi” dan raqamga olib o‘tadi.

Reklamaga qo‘yishdan oldin rasmni telefon ekranida kichik holda ko‘ring: taklif va mahsulot bir soniyada tushunilmasa, detalni kamaytiring.

Uchinchisi: AI chizgan mahsulot haqiqiy mahsulot o‘rnini bosmaydi. Mijoz nimani sotib olsa, reklamada shuni ko‘rsating. Kreativ va ariza yo‘lini birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Matn va o‘zbekcha harflar

Rasm ichida yozuv kerak bo‘lsa, so‘zni promptda qo‘shtirnoqqa oling: *bakery sign with the words "NON"*. Ammo o‘zbekcha o‘ va g‘ dagi belgi xato chiqishi mumkin: V3 modeli qo‘llaydigan belgilar [ro‘yxatida](https://www.recraft.ai/docs/recraft-studio/image-generation/working-with-text-and-prompts/adding-text-to-an-image) u yo‘q.

Ishonchli yo‘l: rasmni yozuvsiz yarating, keyin chap asboblar panelidagi matn vositasini tanlab qo‘lda yozing. Google Fonts shriftlari bor, o‘z shriftingizni (.ttf, .otf, .woff) ham yuklash mumkin. Shriftda kerakli harflar borligini tekshiring.

## Tahrirlash, mokap va eksport

Rasm belgilanganda o‘ng panelda quyidagilar chiqadi:

- **Edit image** — o‘zgarishni so‘z bilan aytasiz;
- **Remove background** — shaffof fon;
- **Erase area** — ortiqcha joyni o‘chirish;
- **Vectorize** — PNG yoki JPG dan SVG;
- **Upscale** — kattalashtirish (shaffof fonli rasm oq fon bilan qaytadi, buni hisobga oling);
- **Adjust colors** — ranglarni brend palitrasiga moslash.

Logotipni qadoq yoki futbolkada ko‘rish uchun pastdagi **Get started** belgisidan mokap to‘plamini tanlang. Eksport: rasmni belgilang → **Export** → o‘lcham va format (PNG, JPG, TIFF, PDF, SVG, Lottie) → **Export** ([rasmiy yo‘riqnoma](https://www.recraft.ai/docs/recraft-studio/exporting-and-sharing/how-to-export-an-image)). Telefondagi ilova haqida: [Recraft yuklab olish](/blog/recraft-yuklab-olish/).

## O‘z rasmingiz bilan ishlash: 3 ta amaliy yo‘l

**Eski logotipni SVG qilish.** Faylni ish maydoniga torting (JPG, PNG yoki WebP: 48 MB va 16 megapikselgacha, har tomoni 5 800 pikseldan oshmasin). Uni belgilang, **Vectorize** ni bosing, **Color Reduction** bilan ortiqcha ranglarni kamaytiring va SVG qilib eksport qiling. Keyin harflarni asl nusxa bilan birma-bir solishtiring.

**Bitta rasmdan stories formati.** Rasmni ikki marta bosing, chiqqan ramkaning chetlarini kerakli tomonga torting va **Expand** ni bosing: yetishmagan joyni model chizib beradi. Mahsulot va matn chetga tegmaganini tekshiring.

**Referens bo‘yicha tahrir.** **Create** dagi **+** orqali rasmni qo‘shing va faqat o‘zgarishni yozing: “change the background to a light wooden table, keep the cup unchanged”. Bir nechta rasm bo‘lsa, promptda **@** bilan qaysisi haqida gapirayotganingizni ko‘rsating. Qadoqdagi yozuv va mahsulot shakli buzilmaganini albatta ko‘ring.

## Natijani topshirishdan oldin tekshiruv

- kichik o‘lchamda asosiy shakl o‘qiladimi;
- ranglar brend kodlariga mosmi;
- harflar, narx va telefon raqami to‘g‘rimi;
- qo‘l, chiroq, soya kabi mayda joylarda g‘alatilik yo‘qmi;
- rasm qaysi rejada yaratilgani yozib qo‘yilganmi.

Oxirgi band huquq uchun kerak: tekin davrda yaratilgan fayl keyin obuna olganingiz bilan sizniki bo‘lib qolmaydi deb hisoblang va uni pullik rejada qaytadan yarating.

## Interfeys tilini almashtirish

**Profile** ni oching va **Language** ro‘yxatidan tanlang. [Hujjatda](https://www.recraft.ai/docs/recraft-studio/interface-language) olti til ko‘rsatilgan: ingliz, nemis, ispan, fransuz, ukrain va rus. O‘zbek tili yo‘q.

## Bepul rejada ishlatishdan oldin biling

- [Foydalanish shartlariga](https://www.recraft.ai/terms) ko‘ra bepul rejadagi rasm faqat shaxsiy foydalanish uchun, egasi Recraft, tijoratda ishlatilmaydi.
- Rasmlar ochiq galereyada ko‘rinadi.
- Yuklagan va yaratgan materialingiz model o‘qitishda ishlatilishi mumkin. O‘chirish (**Help improve Recraft**, profil sozlamalarida) [bepul rejada mavjud emas](https://www.recraft.ai/docs/trust-and-security/data-use-and-model-training).

Mijoz fotosi, shartnoma yoki chiqmagan mahsulot eskizini tekin rejaga yuklamang. Limitlar tafsiloti: [Recraft bepul](/blog/recraft-bepul/).

## Ko‘p uchraydigan xatolar

| Muammo | Sabab | Nima qilish |
|---|---|---|
| Format o‘zgarib qoldi | boshqa turga o‘tilgan | **Ratio** ni qayta tanlang |
| Kredit tez tugayapti | Pro model yoki uzun Chat | Create’da arzon modeldan boshlang |
| Ikonkalar har xil | bittalab yaratilgan | **Image set** yoki o‘z uslubingiz |
| SVG og‘ir va g‘adir-budir | foto vektorlangan | sodda, tekis rangli rasm bering |
| Rasmga bosildi, lekin namuna qo‘shilmadi | bitta bosish faqat tanlaydi | yana bir marta bosib **Add** ni oling |

## Savol-javob

### Recraft’dan bepul qanday foydalaniladi?

Hisob oching: kreditlar har kuni yangilanadi, kuniga 3 tagacha rasm yuklash mumkin. Natijani sinov va mashq uchun ishlating.

### Recraft’da logotip qanday yasaladi?

Savollarga javob berib borish uchun [recraft.ai/logo](https://www.recraft.ai/logo), to‘liq nazorat uchun canvas’da Vector turi. Tafsilot: [AI bilan logotip](/blog/ai-bilan-logotip/).

### Recraft telefonda ishlaydimi?

Ha, iOS va Android ilovasi bor, hisob va kreditlar sayt bilan umumiy.

## Xulosa

Tartib oddiy: vazifani yozing, arzon modelda qoralama qiling, uslubni mahkamlang, matnni qo‘lda qo‘shing, keyin eksport qiling. Reklamada qaysi rasm ariza olib kelishini tekshirishni istasangiz, Level Marketing’ning [bepul auditiga yoziling](/ariza/).

## Shu mavzuda yana

- [Recraft AI nima: vektor logotip, ikonka va brend uslubi](/blog/recraft-ai-biznes-uchun/)
- [Recraft bepul: tekin rejada nima bor va nimasi cheklangan](/blog/recraft-bepul/)
- [AI bilan mahsulot fotosi: studiyasiz katalog](/blog/ai-mahsulot-fotosi/)
