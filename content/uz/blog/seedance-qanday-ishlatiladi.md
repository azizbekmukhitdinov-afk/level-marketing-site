---
title: Seedance qanday ishlatiladi: qadamlar va prompt shabloni
description: Seedance qanday ishlatiladi: Dreamina’da modelni tanlash, namuna fayl yuklash, 8 qismli prompt shabloni, kredit hisobi va xatolarni tuzatish jadvali.
date: 2026-12-24
slug: seedance-qanday-ishlatiladi
type: article
tags: Seedance, Dreamina, AI video, video prompt, reklama videosi
key: seedance-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Seedance alohida dastur emas, ByteDance’ning video modeli. Uni ishlatish uchun [Dreamina](https://dreamina.capcut.com/) sahifasida akkauntga kirasiz, **AI Video** bo‘limini ochasiz, modellar ro‘yxatidan Seedance’ni tanlaysiz, matn va kerak bo‘lsa rasm yuklaysiz, so‘ng **Generate** tugmasini bosasiz.

Quyida shu yo‘lning har bir bosqichi, tayyor prompt shabloni, mahsulot videosi uchun to‘ldirilgan misol va natija buzilganda nimani o‘zgartirish kerakligi. Ma’lumotlar 2026-yil dekabr holatiga, rasmiy sahifalardan.

## Boshlashdan oldin nima tayyor bo‘lishi kerak

Ilovani hali o‘rnatmagan bo‘lsangiz, avval [Seedance yuklab olish](/blog/seedance-yuklab-olish/) qo‘llanmasidan rasmiy yo‘lni oling. Keyin quyidagilarni yig‘ing:

- **Maqsad bitta gapda.** Masalan: «Instagram reklamasi uchun choynakning 10 soniyalik vertikal videosi».
- **Toza rasm.** Mahsulot bir tekis yorug‘likda, logotip va shakl aniq ko‘rinsin.
- **Kadrlar rejasi.** Har bir kadrda bitta harakat.
- **Format.** Reels va Stories uchun 9:16, YouTube uchun 16:9.
- **Ovoz qarori.** Musiqa, matn o‘qish yoki jimlik. O‘zbekcha ovozni keyin montajda qo‘shasiz.

Bu besh bandni yozmasdan generatsiyani boshlash kreditni ko‘p yeydi: model siz o‘ylamagan narsani o‘zi tanlaydi.

## Seedance’dan qanday foydalaniladi: 7 qadam

1. dreamina.capcut.com sahifasida yoki Dreamina ilovasida akkauntingizga kiring.
2. **AI Video** bo‘limini oching.
3. Modellar ro‘yxatidan **Seedance 2.5** yoki menyuda ko‘rsatilgan boshqa Seedance versiyasini tanlang.
4. Namuna fayl ishlatmoqchi bo‘lsangiz, **Omni reference** rejimini yoqing va **«+»** tugmasi bilan rasm, video yoki audio qo‘shing.
5. Matn maydoniga prompt yozing. Fayllarga @Image1, @Image2 kabi nom bilan murojaat qiling.
6. Davomiylik, tomonlar nisbati va ruxsatni tanlang, tugma yonidagi taxminiy kredit sarfini o‘qing.
7. **Generate** ni bosing, natijani oxirigacha ko‘ring, yoqsa **Download** bilan saqlang.

Menyu nomlari va joylashuvi akkaunt, mamlakat va ilova versiyasiga qarab farq qilishi mumkin. Rasmiy [qo‘llanma](https://dreamina.capcut.com/seedance/how-to-use-seedance-2-5) ham shu tartibni beradi.

## Qaysi rejimni tanlash kerak

Dreamina [Seedance 2.5 sahifasida](https://dreamina.capcut.com/seedance/seedance-2-5) uchta variant ko‘rsatilgan.

| Variant | Ruxsat | Qachon tanlash |
|---|---|---|
| Seedance 2.5 Draft | 480p ko‘rinish, keyin 1080p yakuniy | g‘oyani arzon tekshirish |
| Seedance 2.5 Flash | 480p yoki 720p | ko‘p urinish, ijtimoiy tarmoq uchun sinov |
| Seedance 2.5 | 720p, 1080p yoki 4K | tayyor reklama kadri |

Sahifada 4K uchun ruxsatni oshirish (upscale) kerak bo‘lishi mumkinligi ham yozilgan. Sayt yangiroq Seedance 2.6 va 2.6 Flash ishga tushganini e’lon qilmoqda, shuning uchun ro‘yxatingizda boshqa nomlar ham chiqishi mumkin. Amaliy tartib: avval Draft yoki Flash’da to‘g‘ri harakatni toping, faqat keyin sifatli variantni yoqing.

Davomiylik bo‘yicha rasmiy ma’lumot: bitta generatsiyada 30 soniyagacha, sinov (beta) uzun rejimda 180 soniyagacha. Reklama uchun 30 soniyani to‘liq ishlatish shart emas: 5–10 soniyalik kadrlar boshqarishga oson.

## Qancha fayl yuklash mumkin

Rasmiy sahifaga ko‘ra Seedance 2.5 bitta so‘rovda 50 tagacha fayl oladi: 30 ta rasm, 10 ta video va 10 ta audio. Bu chegara, tavsiya emas. Birinchi urinish uchun bitta yaxshi rasm yetadi. Keyingi fayl faqat aniq vazifa bersa qo‘shiladi:

| Fayl | Vazifasi | Promptda qanday yoziladi |
|---|---|---|
| Mahsulot rasmi | shakl va logotipni saqlash | @Image1 is the product, keep its shape |
| Interyer rasmi | fon va yorug‘lik | use the room from @Image2 |
| Qisqa video | kamera harakati | copy the camera move from @Video1 |
| Audio | ritm va kayfiyat | match the cuts to @Audio1 |

Bir-biriga zid namunalar (ikki xil yorug‘lik, ikki xil burchak) natijani chalkashtiradi.

## Prompt shabloni: 8 qism

Dreamina’ning [prompt qo‘llanmasi](https://dreamina.capcut.com/seedance/seedance-2-5-prompt) shu tartibni taklif qiladi: format, obyekt, harakat, muhit, kamera, ko‘rinish, vaqt, ovoz va cheklovlar. Nusxa olib, qavs ichini to‘ldiring:

```
Format: [davomiylik], [9:16 yoki 16:9], [bitta kadr yoki kadrlar soni].
Subject: [mahsulot], same as @Image1.
Action: [bitta aniq harakat].
Environment: [joy, fon].
Camera: [plan o‘lchami va bitta harakat].
Look: [yorug‘lik, ranglar].
Timing: 0-3s [...], 3-7s [...], 7-10s [...].
Audio and constraints: [musiqa yoki jimlik]. No subtitles, no watermarks, do not change the logo.
```

Rasmiy sahifadagi qo‘llab-quvvatlanadigan tillar ro‘yxatida xitoy, ingliz, ispan, arab, yapon, koreys va yana bir nechta til bor; o‘zbek va rus tili ko‘rsatilmagan. Shuning uchun promptni inglizcha yozing, o‘zbekcha matn va ovozni montajda qo‘shing.

## To‘ldirilgan misol: keramik choynak reklamasi

Shartli misol: Toshkentdagi idish do‘koni 10 soniyalik Reels kadri tayyorlamoqchi.

```
Format: 10 seconds, 9:16, one continuous shot.
Subject: the white ceramic teapot from @Image1, same shape, handle and pattern.
Action: hot tea is poured from the spout into a small bowl, steam rises.
Environment: wooden table near a window, soft morning light, plain background.
Camera: close-up, slow push-in, no cuts, no handheld shake.
Look: warm natural colours, shallow depth of field.
Timing: 0-3s teapot still, 3-8s pouring, 8-10s camera rests on the bowl.
Audio and constraints: quiet pouring sound only. No text, no hands covering the pattern, no extra objects.
```

Nega shunday: bitta harakat (choy quyish), bitta kamera yurishi va oxirida tinch kadr. Montajchi shu oxirgi 2 soniyaga narx va manzil yozuvini qo‘yadi. Boshqa sohalar uchun tayyor matnlar [video uchun promptlar](/blog/video-uchun-promptlar/) maqolasida.

Choyni qo‘l bilan quyish kerak bo‘lsa, Action qatorini o‘zgartiring va «one hand only, five fingers» deb qo‘shing. Baribir barmoqlarni diqqat bilan tekshiring.

## Level Marketing tajribasi: klipdan reklamagacha nima tekshiriladi

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Reels videolarini 48 soatda tayyorlaymiz. O‘zimizning 3 000 ga yaqin reklama videomizni matnga o‘girib, hook rate (nechta odam birinchi soniyalarda qolgani), hold rate (nechtasi ko‘rishda davom etgani) va lid narxini solishtirganmiz.

Shu tajribadan AI klip uchun maslahatimiz:

- Birinchi soniyani alohida o‘ylang. Chiroyli, lekin sekin ochiladigan kadr reklamada ishlamasligi mumkin, shuning uchun 2–3 xil boshlanish yasang va statistikada solishtiring.
- Taklifni model emas, odam yozadi: nima, kimga, qancha, qayerga yozish kerak.
- Bitta klipga qarab xulosa qilmang, kichik byudjet bilan sinab, raqamlarga qarang.

Kutilgan natijani sohaga qarab o‘ylang. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lid-forma reklamalari, 2026-yil noyabrgacha):

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asbob do‘konlari | $0,39 |
| Ta’lim | $1,59 |
| Mebel va interyer | $4,39 |

Bu reklama raqamlari, sotuv emas. Lid qimmatroq sohada kadrdagi mahsulot haqiqiyga aynan o‘xshashi ayniqsa muhim: AI o‘lcham yoki faktura o‘ylab topsa, mijoz boshqa narsani kutib keladi.

Sinov natijasini oldindan kelishilgan uch savol bilan o‘qing: odam birinchi soniyalarda qoldimi, videoni ko‘rishda davom etdimi, qoldirgan arizasi sizga qanchaga tushdi. Birinchisiga javob yomon bo‘lsa, boshlang‘ich kadrni almashtiring; ikkinchisi yomon bo‘lsa, o‘rtadagi cho‘zilgan joyni qirqing; arizalar qimmat bo‘lsa, klipdan tashqari taklif va auditoriyani ham tekshiring. Hammasini birdan o‘zgartirsangiz, qaysi biri yordam berganini bilmay qolasiz.

Ishlash tartibimiz olti bosqich: brif, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot. AI klip faqat kontent bosqichining bir qismi. Videongiz va reklamangizni birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Klipni tayyor reklamaga aylantirish

Seedance bergan fayl hali reklama emas. Montajda to‘rt ishni bajaring:

1. Sekin boshlangan qismini qirqing: harakat birinchi kadrdanoq ko‘rinsin.
2. Taklifni yirik harfda yozing va telefon ekranida o‘qib tekshiring.
3. O‘zbekcha yoki ruscha ovozni o‘z xodimingiz o‘qisin: mahsulot nomi va narx to‘g‘ri aytiladi.
4. Oxiriga bitta harakatga chaqiriq qo‘ying, masalan «Ariza qoldiring» yoki «Manzilni ko‘ring».

Tayyor faylni joylashdan oldin ovozsiz bir marta ko‘ring. Ma’nosi tushunarsiz bo‘lsa, yozuv yetishmayapti.

## Hisob-kitob: 10 ta mahsulot qancha kredit oladi

Rasmiy sahifadagi misol: 720p’da Seedance 2.5 bir soniyaga 37 kredit sarflaydi, 5 soniyalik klip 185 kredit, 10 soniyalik 370 kredit.

10 ta mahsulotga bittadan 5 soniyalik klip kerak, har birida o‘rtacha 3 urinish qildingiz deylik (urinishlar soni shartli):

- urinishlar: 10 × 3 = 30;
- kredit: 30 × 185 = 5 550.

Kreditning puldagi narxi tarifga bog‘liq, uni tarif sahifasidan oling. Shartli misol: 10 000 kredit $30 tursa, 5 550 kredit $16,65 bo‘ladi. [Markaziy bankning](https://cbu.uz/uz/arkhiv-kursov-valyut/) 24.12.2026 kursi (12 064,88 so‘m) bilan bu taxminan 201 000 so‘m, bitta tayyor klip esa 20 000 so‘m atrofida. Draft rejimida g‘oyani tekshirib olsangiz, qimmat urinishlar kamayadi.

Tugmani bosishdan oldin ilova ko‘rsatgan sonni yozib boring: hafta oxirida qaysi turdagi kadr qimmatga tushayotgani ko‘rinadi.

## Natija buzilsa: nimani o‘zgartirish kerak

Asosiy qoida: bir urinishda faqat bitta narsani o‘zgartiring.

| Muammo | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Mahsulot shakli o‘zgaryapti | namunalar zid yoki qoida noaniq | bitta asosiy rasm qoldiring, saqlanadigan belgilarni yozing |
| Ortiqcha kesishlar | kadrlar soni aytilmagan | «one continuous shot» deb yozing |
| Kamera buyruqni eshitmadi | uslub so‘zlari ko‘p | kamera qatorini yuqoriga chiqaring, bitta harakat qoldiring |
| Harakat shoshqaloq | voqea ko‘p, vaqt kam | ikkinchi darajali harakatni olib tashlang |
| Yozuvlar xato chiqdi | model matn chizyapti | «no subtitles» qo‘shing, matnni montajda yozing |
| Natija zerikarli | tavsif umumiy | material, yorug‘lik yo‘nalishi va joyni aniq ayting |

## Seedance bepulmi

Rasmiy sahifa javobi shartli: akkauntingizda model ochiq bo‘lsa va bepul kreditlar klipga yetsa, sinab ko‘rish mumkin. Miqdor oldindan va’da qilinmaydi. Ayrim obunalarda cheksiz generatsiya bor, lekin u bepul kreditlar bilan ochilmaydi va hamma ruxsat hamda davomiylikni qamramasligi mumkin. Obuna va bitta videoning narxi [Seedance narxi](/blog/seedance-narxi/) maqolasida, kredit shartlari [Dreamina Seedance](/blog/dreamina-seedance-biznes-uchun/) da.

## Qaysi vazifaga mos, qaysisiga mos emas

| Vazifa | Seedance mosmi | Izoh |
|---|---|---|
| Mahsulot atrofida kamera harakati | ha | haqiqiy rasmdan boshlang |
| Reklama boshidagi diqqat tortuvchi kadr | ha | 3–5 soniya yetadi |
| Ta’mir yoki kosmetologiyada «oldin va keyin» | yo‘q | faqat haqiqiy suratlar |
| Mijoz fikri | yo‘q | o‘ylab topilgan odam aldash bo‘ladi |
| Aniq o‘lcham va detal muhim tovar | ehtiyot bilan | har kadrni asl mahsulot bilan solishtiring |

Harakatsiz rasmni jonlantirishning umumiy usullari [fotodan video](/blog/fotodan-video-neyroset/) maqolasida, boshqa vositalar va ularning chegarasi [AI bilan reklama videosi](/blog/ai-bilan-reklama-videosi/) da.

## Ko‘p uchraydigan xatolar

- Bitta promptga uchta voqea tiqish.
- Birinchi urinishni 4K va 30 soniyada boshlash.
- Begona odamning yuzi yoki ovozini ruxsatsiz yuklash.
- Klipdagi mahsulotni asli bilan solishtirmasdan reklamaga qo‘yish.
- «Seedance» nomli begona saytda karta ma’lumotini kiritish.

## Savol-javob

### Seedance 2.5 dan qanday foydalaniladi?

Dreamina’da AI Video bo‘limini oching, Seedance 2.5 ni tanlang, kerak bo‘lsa Omni reference bilan fayl qo‘shing, prompt yozib Generate ni bosing.

### O‘zbekcha prompt yozsa bo‘ladimi?

Rasmiy tillar ro‘yxatida o‘zbek tili yo‘q. Inglizcha yozsangiz, natijani boshqarish osonroq bo‘ladi.

### Seedance 2.0 ham qoldimi?

Dreamina’da 2.0 sahifalari ochiq, lekin akkauntingizda qaysi versiyalar borligini modellar ro‘yxati ko‘rsatadi. Qadamlar o‘xshash.

### Telefonda ishlasa bo‘ladimi?

Ha, Dreamina ilovasi orqali. Tugmalar joyi brauzerdagidan farq qilishi mumkin.

Birinchi klipingizni 5 soniyadan boshlang, bitta harakat bilan. Natija reklamada ariza olib kelishini tekshirish uchun yordam kerak bo‘lsa, [bepul audit so‘rang](/ariza/).

## Shu mavzuda yana

- [Seedance yuklab olish: alohida ilova yo‘q, mana yo‘li](/blog/seedance-yuklab-olish/)
- [Video uchun promptlar: Veo, Kling va Gemini uchun 20 shablon](/blog/video-uchun-promptlar/)
- [Reklama videosi uzunligi: 6, 15, 30 yoki 60 soniya](/blog/reklama-videosi-uzunligi/)
