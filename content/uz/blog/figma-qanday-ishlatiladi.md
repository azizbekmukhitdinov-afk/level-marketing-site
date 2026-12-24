---
title: Figma qanday ishlatiladi: birinchi maket qadamma-qadam
description: Figma qanday ishlatiladi: fayl ochish, frame, matn, Auto layout, komponent va eksport qadamlari, narxli post namunasi, tugmalar jadvali va ko‘p xatolar.
date: 2026-12-24
slug: figma-qanday-ishlatiladi
type: article
tags: Figma, Figma qanday ishlatiladi, dizayn, maket, SMM
key: figma-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Figma qanday ishlatiladi: figma.com saytida (yoki ilovada) Design fayli oching, **F** bilan frame chizing, unga matn (**T**), shakl (**R**, **O**) va rasm qo‘ying, bir xil bloklarni komponentga aylantiring va o‘ng paneldagi **Export** orqali PNG yoki JPG qilib saqlang. Quyida har bir qadam va tayyor namuna.

Figma brauzerda ishlaydi, shuning uchun hech narsa o‘rnatmasdan boshlash mumkin. Akkaunt hali yo‘q bo‘lsa, avval [Figma ro‘yxatdan o‘tish](/blog/figma-royxatdan-otish/), keyin [Figma kirish](/blog/figma-kirish/) sahifasidan foydalaning. Ilova kerak bo‘lsa, [rasmiy yuklab olish yo‘li](/blog/figma-yuklab-olish/) alohida maqolada. Interfeys ingliz tilida (o‘zbekcha va ruscha yo‘q), shuning uchun tugma nomlarini shu holicha yozdik.

## Figma ekrani: nima qayerda

| Qism | Nima uchun |
|---|---|
| Chap panel | Sahifalar (Pages) va qatlamlar (Layers) ro‘yxati |
| Markaz (canvas) | Ishlaydigan maydon, cheksiz |
| Asboblar paneli | Frame, shakl, matn, Hand va boshqalar |
| O‘ng panel | Tanlangan qatlam sozlamalari: o‘lcham, rang, shrift, eksport |

Kamida bitta narsani eslab qoling: nimadir o‘zgarmayapti bo‘lsa, avval qatlam tanlanganini tekshiring. O‘ng panel faqat tanlangan narsaning sozlamalarini ko‘rsatadi.

## Figma bilan ishlashni qanday boshlash kerak

1. Fayllar oynasida **Drafts** bo‘limiga kiring va **Design** faylini tanlang. Manzil qatoriga `figma.new` deb yozsangiz ham yangi fayl ochiladi ([rasmiy dars](https://help.figma.com/hc/en-us/articles/30926129986199)).
2. Fayl nomini bosib, loyiha nomini yozing, masalan «Aksiya posti, yanvar».
3. **F** tugmasini bosing va o‘ng paneldagi tayyor o‘lchamlardan birini tanlang (telefon, desktop, ijtimoiy tarmoq) yoki maydonda sichqoncha bilan torting ([frame qo‘llanmasi](https://help.figma.com/hc/en-us/articles/360041539473)).
4. Frame ichiga narsa qo‘shing: matn, to‘rtburchak, rasm.
5. Ko‘rinishni markazlash uchun **Shift + 1** (hammasi ko‘rinsin) yoki **Shift + 2** (tanlangan qatlam) ni bosing.

### Frame va group farqi

Frame o‘lchami o‘zingiz qo‘ygan konteyner: post, banner yoki telefon ekrani. Group esa bir nechta qatlamni bitta qilib ushlaydi va o‘lchami ichidagilarga qarab o‘zgaradi. Eksport va Auto layout uchun odatda frame kerak ([farqlar](https://help.figma.com/hc/en-us/articles/360039832054)). Qoida: tayyor mahsulot (post, afisha) har doim frame bo‘lsin.

## Kerakli klavishalar

| Amal | Windows | Mac |
|---|---|---|
| Frame / matn | F / T | F / T |
| To‘rtburchak / ellips | R / O | R / O |
| Nusxa (dublikat) | Ctrl + D | ⌘ + D |
| Guruhlash | Ctrl + G | ⌘ + G |
| Auto layout qo‘shish | Shift + A | Shift + A |
| Komponent yaratish | Ctrl + Alt + K | ⌥ + ⌘ + K |
| Rasm joylash | Ctrl + Shift + K | ⇧ + ⌘ + K |
| Hammasini eksport | Ctrl + Shift + E | ⇧ + ⌘ + E |
| Versiyaga saqlash | Ctrl + Alt + S | ⌘ + ⌥ + S |

To‘liq ro‘yxatni **Ctrl/Control + Shift + ?** bilan ochasiz ([klaviatura qo‘llanmasi](https://help.figma.com/hc/en-us/articles/360040328653)).

## Namuna: narxli Instagram post 20 daqiqada

Quyidagi namuna shartli misol: Toshkentdagi mebel do‘koni uchun 1080 × 1350 (4:5) post. Raqamlarni o‘zingiznikiga almashtiring.

| Qatlam | Matn yoki o‘lcham | Sozlama |
|---|---|---|
| Frame | 1080 × 1350 | fon: iliq oq |
| Rasm | 1080 × 760, yuqorida | Fill → Image, **Ctrl + Shift + K** |
| Sarlavha | «Yangi oshxona 12 kunda» | 72–84 px, qalin |
| Narx | «1 metri 2 900 000 so‘mdan» | 56 px, urg‘u rangi |
| Shart | «O‘lchov bepul. 31-yanvargacha» | 32 px |
| Tugma | «Ariza qoldirish» | Auto layout, yumaloq burchak |
| Logotip | pastki chap burchak | chetdan 64 px |

Ishlash tartibi:

1. Frame yarating, o‘ng panelda o‘lchamni qo‘lda yozing.
2. Rasmni qo‘shing. Juda katta rasm (4096 px dan katta) avtomatik kichraytiriladi ([rasm qo‘llanmasi](https://help.figma.com/hc/en-us/articles/360040028034)).
3. **T** bilan sarlavha, narx va shartni alohida matn qatlamlarida yozing.
4. «Ariza qoldirish» matnini tanlab **Shift + A** bosing: matn atrofida avtomatik kengayadigan tugma hosil bo‘ladi. O‘ng panelda padding (ichki bo‘shliq) 24 va 40 px qiling, fonga rang bering.
5. Chetlardan 64 px bo‘shliq qoldiring va hamma matnni bitta chiziqqa tekislang.
6. Eksport qiling (pastda).

Narx va sana kabi o‘zgaradigan qismlarni alohida qatlam qiling: keyingi aksiyada faqat shularni yozib chiqasiz.

## Auto layout nima va qachon kerak

Auto layout frame ichidagi elementlarni yo‘nalish, oraliq va padding bo‘yicha o‘zi joylashtiradi. Matn uzaysa, tugma ham uzayadi. Uch xil oqim bor: vertikal, gorizontal va grid ([Auto layout qo‘llanmasi](https://help.figma.com/hc/en-us/articles/360040451373)). O‘lchash rejimlari: **Hug** (ichidagiga qarab), **Fill** (ota frame’ni to‘ldiradi), **Fixed** (qat’iy o‘lcham).

| Holat | Tanlov |
|---|---|
| Tugma, narx yorlig‘i | gorizontal, Hug |
| Matn ustuni: sarlavha, narx, shart | vertikal, oraliq 16–24 px |
| Mahsulot kartalari to‘ri | grid |
| Erkin kompozitsiya, rasm ustida bezak | Auto layout’siz |

Olib tashlash uchun **Alt + Shift + A** (Mac: **⌥ + ⇧ + A**).

## Komponent: bitta o‘zgarish hamma joyda

Tugma, narx bloki yoki logotipli pastki qism ko‘p takrorlansa, uni komponentga aylantiring (**Ctrl + Alt + K**). Asosiy nusxa (main component) va undan olingan nusxalar (instance) bo‘ladi: asosiysini o‘zgartirsangiz, nusxalar ham yangilanadi ([komponentlar](https://help.figma.com/hc/en-us/articles/360038662654)). Instance ichida matnni alohida o‘zgartirish mumkin, shuning uchun har bir postda boshqa narx yoziladi, ko‘rinish esa bir xil qoladi.

Misol (shartli): oyiga 12 ta post. Shablonsiz har biriga 40 daqiqa, komponentli shablonda 10 daqiqa ketsa, tejamkorlik 12 × 30 = 360 daqiqa, ya’ni 6 soat. Dizayner soati 60 000 so‘m deb olsak, oyiga 360 000 so‘mlik vaqt. Bu hisobni o‘z stavkangiz va post soningiz bilan qayta yozing.

## Level Marketing tajribasi: maketni reklama sinoviga tayyorlash

Level Marketing Toshkentdagi 3 yoshli marketing agentligi: jamoada 25 dan ortiq mutaxassis, 30 dan ortiq brend bizga ishonadi. O‘zimizning taxminan 3 000 ta reklama videomizni matnga o‘girib, birinchi soniyalarda ushlab turish va lid narxini solishtirganmiz. Video haqidagi xulosa statik bannerga to‘g‘ridan-to‘g‘ri ko‘chmaydi, lekin sinash usuli o‘xshash: bitta narsani o‘zgartirib, natijani o‘lchash.

Figma shu yerda qulay. Maslahatimiz: bitta taklif uchun uch variant tayyorlang va faqat bitta elementni farqlang, masalan sarlavhani. Rasm, rang va narx bir xil qolsin. Uchalasini bitta faylda yonma-yon frame qilib qo‘ying, nomiga aksiya va sanani yozing. Reklamaga qo‘yib, qaysi biri ko‘proq ariza olib kelganini tekshiring; chiroyli ko‘ringani emas, ariza keltirgani qolsin. Keyingi oy g‘olib variant asosida yana ikkitasini yarating.

Kichik biznesga yana bir amaliy tavsiya: faylni bitta odamning shaxsiy akkauntida emas, kompaniya pochtasida oching. Dizayner almashsa, shablonlar va logotip o‘zingizda qoladi. Faylda uchta sahifa yuritish qulay: «Shablonlar», «Ishda» va «Arxiv». Har bir yangi aksiyada shablon sahifasidagi frame’ni nusxalab, ishlanayotganlar sahifasiga o‘tkazing. Reklama to‘xtagach, variantni arxivga qo‘ying va yoniga natijasini izoh qilib yozing: keyingi safar qaysi sarlavha yaxshi ishlaganini eslab o‘tirmaysiz.

Maket tayyor bo‘lgach, telefonda ochib ko‘ring: sarlavha bir qarashda o‘qilmasa, shriftni kattalashtiring. Qaysi kreativ lid keltirayotganini tushunish uchun [lid nima va lid narxi](/blog/lid-nima/) maqolasi yordam beradi. Reklama materiallaringizni birga ko‘rib chiqishimizni istasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Layout guide (setka) va shrift

**Setka yoqish.** Figma’da eski «layout grid» endi **Layout guide** deb ataladi. Frame tanlang, o‘ng paneldagi Layout guide bo‘limida **+** bosing: avval bir xil katakli setka chiqadi, sozlamalardan ustun (column) yoki qator (row) turini tanlaysiz ([qo‘llanma](https://help.figma.com/hc/en-us/articles/360040450513)). Post uchun 4 ustun va 64 px chet yetarli.

**Shrift qo‘shish.** Google va Apple shriftlari tayyor turadi. Kompyuteringizdagi boshqa shriftni (TTF, OTF) ishlatish uchun uni tizimga o‘rnating. Brauzerda ishlasangiz, Figma font installer ham kerak, kompyuter ilovasida u ichida bor ([shrift qo‘llanmasi](https://help.figma.com/hc/en-us/articles/360039956894)). Shrift tanlashda o‘zbek lotinidagi o‘ va g‘ belgilari to‘g‘ri chiqishini tekshiring. Hamkorda shu shrift bo‘lmasa, «missing font» xatosi chiqadi.

## Figma’da eksport: rasmni qanday saqlash

1. Frame’ni tanlang.
2. O‘ng panelning pastidagi **Export** bo‘limida **+** bosing.
3. Format va masshtabni tanlang, **Export** ni bosing. Brauzerda fayl yuklamalar papkasiga tushadi ([eksport qo‘llanmasi](https://help.figma.com/hc/en-us/articles/360040028114)).

| Format | Qachon | Eslatma |
|---|---|---|
| PNG | logotip, matnli grafika | shaffoflikni saqlaydi, fayl kattaroq |
| JPG | fotosurat, tez yuklanadigan post | shaffoflik yo‘q, matn biroz xiralashishi mumkin |
| SVG | logotip va ikonka | istalgan o‘lchamga kattalashadi |
| PDF | bosmaga yoki taqdimotga | matn shakl sifatida chiqadi |

Masshtab maydoniga 2x, yoki aniq kenglik uchun `1080w`, balandlik uchun `1350h` yozish mumkin ([formatlar](https://help.figma.com/hc/en-us/articles/13402894554519)). Butun faylni nusxa qilib saqlash: **Main menu → File → Save local copy**, natijada .fig fayl (izoh va versiya tarixi kirmaydi).

## Ulashish, izoh, tarix va prototip

- **Ulashish.** Yuqoridagi **Share** → havolani nusxalang va kirish darajasini tanlang: **view** (ko‘rish) yoki **edit** (tahrirlash). Mijozga odatda ko‘rish huquqi yetadi ([ulashish](https://help.figma.com/hc/en-us/articles/360040531773)). Starter’da Drafts’dagi fayl «Anyone» havolasi bilan faqat ko‘rish uchun ochiladi.
- **Prototip.** O‘ng panelda **Prototype** yorlig‘ini oching, tugmadagi **+** belgisini keyingi frame’ga torting: bosilganda ekran almashadi ([qo‘llanma](https://help.figma.com/hc/en-us/articles/360040315773)).
- **Versiyalar tarixi.** Fayl nomi yonidagi menyudan **Show Version History**. Starter va Drafts’da 30 kun ko‘rinadi ([tarix](https://help.figma.com/hc/en-us/articles/360038006754)). Muhim bosqichda **Ctrl + Alt + S** bilan nomli versiya yarating.

## Ko‘p uchraydigan xatolar va cheklovlar

| Xato | Oqibati | Tuzatish |
|---|---|---|
| Matn frame’dan tashqarida turibdi | eksportda kesiladi yoki chiqmaydi | chap panelda qatlamni frame ichiga torting |
| Har postni noldan chizish | ko‘rinish har xil | komponent va shablon |
| Kichik shrift | telefonda o‘qilmaydi | eksportni telefonda ko‘rib tekshiring |
| Faqat JPG eksport | logotipda oq fon | PNG yoki SVG |
| Faylga «hamma tahrirlaydi» havolasi | tasodifan buziladi | ko‘rish huquqi |

Cheklovlar ham bor: telefon ilovasi ko‘rish va izoh uchun, maketni unda tahrirlab bo‘lmaydi. Internet uzilsa, faqat ochiq sahifalar bilan ishlaysiz. Bepul tarif chegarasini [Figma bepul](/blog/figma-bepul/), pullik narxlarni [Figma narxi](/blog/figma-narxi/), AI imkoniyatlarini [Figma AI](/blog/figma-ai-biznes-uchun/) maqolasida ko‘ring. Ochilmay qolsa, [Figma ishlamayapti](/blog/figma-ishlamayapti/) sahifasiga qarang.

### Pullik obunani qanday bekor qilish

Professional jamoada admin fayllar oynasida **Admin → Settings** bo‘limiga kirib, rejani bekor qilishni tanlaydi. O‘zgarish to‘lov davri oxirida kuchga kiradi, shungacha imkoniyatlar qoladi ([rasmiy tartib](https://help.figma.com/hc/en-us/articles/360046216313)). Bekor qilishdan oldin Starter chegarasiga sig‘masligi mumkin bo‘lgan fayllarni tekshiring.

## Birinchi haftalik mashq rejasi

| Kun | Vazifa |
|---|---|
| 1 | frame, matn, shakl; bitta oddiy post |
| 2 | rasm va ranglar |
| 3 | Auto layout bilan tugma va narx bloki |
| 4 | komponent va uch variant |
| 5 | layout guide, shrift, eksport |
| 6–7 | o‘z brendingiz uchun shablon va mijozga ko‘rish havolasi |

## Savol-javob

### Figma’ni qanday ishlatishni yangi boshlovchi qayerdan o‘rganadi?

Figma yordam markazida «Figma Design for beginners» darslari bor, ingliz tilida. Eng tez yo‘l: yuqoridagi post namunasini o‘zingiz takrorlash.

### Figma’ni telefonda ishlatsa bo‘ladimi?

Ko‘rish va izoh uchun ha. Maket tuzish uchun kompyuter kerak.

### Figma’da rasmni qanday saqlayman?

Frame’ni tanlang, o‘ng panelda **Export → + → PNG yoki JPG**, keyin **Export** ni bosing.

### Figma’da versiyani qanday qaytaraman?

**Show Version History** ni oching, kerakli sanani tanlang va uni tiklang yoki nusxasini yarating. Bepul rejada 30 kunlik tarix ko‘rinadi.

## Xulosa

Boshlash uchun to‘rtta narsa yetadi: frame, matn, Auto layout va eksport. Keyin bitta shablonni komponentlar bilan yig‘ing va har aksiyada faqat matn va rasmni almashtiring. Reklama kreativlari ariza keltirmayotgan bo‘lsa, [bepul audit uchun ariza qoldiring](/ariza/).

## Shu mavzuda yana

- [Figma bepul: Starter limitlari, talabalar va telefon](/blog/figma-bepul/)
- [Figma narxi 2026: tariflar, o‘rinlar va so‘mda hisob](/blog/figma-narxi/)
- [Figma AI nima: Figma Make, kreditlar va landing prototipi](/blog/figma-ai-biznes-uchun/)
