---
title: LottieFiles nima va qanday ishlatiladi: yengil animatsiya
description: LottieFiles nima: sayt va ilovalar uchun Lottie animatsiyalari platformasi. Fayl formatlari, joylashtirish kodi, litsenziya, tariflar va buyurtma brifi.
date: 2026-12-26
slug: lottiefiles-nima-va-qanday-ishlatiladi
type: article
tags: animatsiya, lottiefiles, sayt, ui dizayn
key: lottiefiles-nima-va-qanday-ishlatiladi
rubric: video
cohort: biz2
---

LottieFiles — bu Lottie formatidagi yengil animatsiyalar bilan ishlash platformasi: tayyor animatsiya topish, tahrirlash, sinash va sayt yoki ilovaga joylashtirish mumkin. Lottie animatsiyasi video emas, vektor ko‘rsatmalari bo‘lgani uchun kattalashtirilganda tiniq qoladi. Bepul imkoniyatlar bor, jamoa uchun pullik tariflar mavjud.

## Lottie va LottieFiles nima

Lottie — animatsiyani JSON ko‘rinishida saqlaydigan ochiq format; yangi `.lottie` (dotLottie) konteyneri faylni ixchamlashtiradi. LottieFiles esa shu format atrofidagi platforma: kutubxona, muharrir, After Effects va Figma plaginlari, joylashtirish vositalari. Uni ikki xil odam ishlatadi: dizayner animatsiya tayyorlaydi, dasturchi saytga qo‘yadi.

| Format | Qachon mos | Cheklov |
|---|---|---|
| Lottie / dotLottie | tugma, yuklanish belgisi, ikonka | murakkab fotorealizm uchun emas |
| GIF | hamma joyda ochiladi | og‘ir, rangi cheklangan |
| MP4 | fotosurat va murakkab rolik | shaffof fon va o‘zgartirish qiyin |

## Qayerda foydali

- sayt tugmasi bosilganda tasdiq belgisi;
- ariza yuborilgach «rahmat» animatsiyasi;
- yuklanayotgan sahifa indikatori;
- ilovada bo‘sh ro‘yxat rasmi;
- taqdimot yoki email bannerida kichik harakat.

Toshkentdagi onlayn do‘kon uchun eng oddiy misol: buyurtma qabul qilinganda chiqadigan belgi. Animatsiya mijozga harakat bajarilganini ko‘rsatadi.

## Qanday ishlatiladi: 6 qadam

1. Akkaunt oching va kutubxonadan animatsiya qidiring.
2. Litsenziya va premium belgisini tekshiring.
3. Ranglarni brendingizga moslang.
4. Telefonda ko‘rib chiqing.
5. JSON yoki dotLottie ko‘rinishida yuklab oling.
6. Saytga pleyer orqali joylashtiring.

Dasturchiga namuna (manzil shartli, aniq pleyer paketi va versiyasini rasmiy hujjatdan oling):

```html
<dotlottie-player src="/anim/rahmat.lottie" autoplay></dotlottie-player>
```

## Tariflar va litsenziya

[Narx sahifasiga](https://lottiefiles.com/pricing) ko‘ra (2026-yil dekabr holatiga), Individual tarifi foydalanuvchiga oyiga 9,99 $, Team 24,99 $, yillik to‘lov bilan; yangi boshlovchilar uchun bepul imkoniyatlar ham bor. Bepul animatsiyalar [Lottie Simple License](https://lottiefiles.com/page/license) asosida tijorat maqsadida ishlatilishi mumkin, muallifni ko‘rsatish majburiy emas, lekin tavsiya etiladi. Premium materiallarning shartlari boshqacha — alohida o‘qing.

## Sayt tezligiga ta’siri

Vektor fayl ko‘pincha GIF’dan yengil, ammo murakkab animatsiya telefonni qiynaydi. Qoidalar: bir sahifada bir-ikkita animatsiya, ekrandan tashqaridagisini kechiktirib yuklash, harakatni kamaytirish sozlamasini hurmat qilish. Tezlikni o‘zgartirishdan oldin va keyin o‘lchang: [sayt tezligi](/blog/sayt-tezligi/) va [Core Web Vitals](/blog/core-web-vitals/) maqolalari yordam beradi.

## Buyurtma brifi

> Qayerda: ariza yuborilgach. Davomiyligi: 2 soniya, takrorlanmaydi. Ranglar: brend palitrasi. Fayl: dotLottie, 100 KB dan oshmasin (shartli talab). Telefonda tekshirilsin. Manba fayl (AEP yoki Figma) topshirilsin.

Murakkabroq interaktiv animatsiya uchun [Rive](/blog/rive-nima-va-qanday-ishlatiladi/) ham ko‘rib chiqiladi.

## Level Marketing tajribasi: animatsiya va ariza

Level Marketing — Toshkentdagi marketing agentlik, 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis bor. Video va kreativ bo‘yicha o‘zimizning 3000 ga yaqin reklama videomizni yozib olib, dastlabki soniyalar, tomosha davomiyligi va lid narxini solishtirganmiz. Reels’ni 48 soatda tayyorlaymiz.

Sayt animatsiyasining sotuvga ta’siri bo‘yicha raqamimiz yo‘q, shuning uchun va’da bermaymiz. Maslahatimiz: animatsiyani bezak uchun emas, holatni tushuntirish uchun qo‘ying — ariza ketdi, to‘lov kutilmoqda, qadam bajarildi. Ariza yuborilgandan keyin odam javob kutadi: unga qachon qo‘ng‘iroq qilinishini yozing. O‘zimiz lidga 30 daqiqa ichida javob berishga intilamiz. Saytingizdagi ariza yo‘lini birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Kichik bir sinov ham qiling: sahifaning animatsiyali va animatsiyasiz variantida arizalar sonini bir necha hafta kuzating. Farq sezilmasa, soddaroq variantni qoldiring — tezlik va tushunarlilik muhimroq.

## Qabul qilishdan oldin tekshiruv

| Tekshiruv | Kutilgan holat |
|---|---|
| Telefonda ochilishi | silliq, kechikishsiz |
| Fayl hajmi | kelishilgan chegarada |
| Rang va shrift | brendga mos |
| Takrorlanish | kerakli joyda to‘xtaydi |
| Huquq | litsenziya yozib olingan |

Animatsiya ishlamasa ham sahifa mazmuni ko‘rinib turishi kerak: tugma va matn JavaScript yuklanmasa ham tushunarli bo‘lsin.

## Kimga kerak va kim bajaradi

Kichik biznes egasiga Lottie’ni o‘zi o‘rganish shart emas: kerakli narsa — to‘g‘ri topshiriq. Jamoada uch rol bor:

| Rol | Vazifasi | Natijada topshiradi |
|---|---|---|
| Marketolog | animatsiya qayerda va nima uchun kerakligini belgilaydi | qisqa brif |
| Dizayner | harakat va ranglarni tayyorlaydi | Lottie va manba fayl |
| Dasturchi | saytga ulaydi va tezlikni tekshiradi | ishlaydigan sahifa |

## Xarajat hisobi: shartli misol

Uchta animatsiya kerak deb faraz qilamiz: tasdiq belgisi, yuklanish indikatori va «rahmat» ekrani. Dizayner har biriga 2 soat, dasturchi ulashga jami 3 soat sarflaydi. Soatiga 100 000 so‘m bo‘lsa, jami 9 soat × 100 000 = 900 000 so‘m. Bu faqat hisob usuli; o‘z jamoangiz stavkasini qo‘ying. Kutubxonadagi tayyor animatsiya ishlatilsa, dizayner vaqti kamayadi, lekin brendga moslash va litsenziyani tekshirish baribir kerak.

## Ko‘p uchraydigan xatolar

- Bir sahifaga juda ko‘p animatsiya qo‘yish: diqqat tarqaladi.
- Cheksiz takrorlanadigan katta harakat: o‘qishga xalaqit beradi.
- Qora fonda yo‘qoladigan ranglarni tekshirmaslik.
- Manba faylni olmaslik: keyin rang o‘zgartirish qimmatga tushadi.
- Tayyor animatsiyaning litsenziyasini yozib olmaslik.

Har yangi animatsiyani avval sinov sahifasida ko‘ring, keyin asosiy sahifaga chiqaring. Qurilmalarda «harakatni kamaytirish» yoqilgan bo‘lsa, statik rasm ko‘rsating. Bu ham qulaylik, ham odamlarga hurmat.

## Savol-javob

### LottieFiles bepulmi?

Bepul imkoniyatlar va kutubxona bor, kengaytirilgan imkoniyatlar pullik.

### Lottie video o‘rnini bosadimi?

Yo‘q. U kichik grafik animatsiyalar uchun; suratli rolikka MP4 mos.

### After Effects shartmi?

Shart emas, tayyor animatsiya va onlayn muharrirdan boshlash mumkin. Murakkab ish uchun [After Effects](/blog/after-effects-biznes-uchun/) foydali.

### Telefon ilovasida ham ishlaydimi?

Lottie formati web, Android va iOS’da keng ishlatiladi, ammo har platformada pleyer kutubxonasi va qo‘llab-quvvatlanadigan effektlar farq qilishi mumkin. Shuning uchun dizayner animatsiyani tayyorlab bo‘lgach, dasturchi uni aynan kerakli qurilmalarda sinab ko‘rsin. Murakkab effekt ko‘rinmasa, soddalashtirilgan variant tayyorlang.

### Animatsiyani kim tahrirlashi kerak?

Rang va matnni ko‘pincha onlayn muharrirda o‘zgartirish mumkin. Harakat mantiqini o‘zgartirish kerak bo‘lsa, manba fayl va dizayner zarur bo‘ladi, shu sababli uni oldindan oling.

## Xulosa

LottieFiles sayt va ilovaga yengil harakat qo‘shishning qulay yo‘li: litsenziyani tekshiring, tezlikni o‘lchang va animatsiyani vazifa uchun ishlating. [Bepul auditdan](/ariza/) boshlang.

Bugungi qadam: saytingizda holati tushunarsiz bitta joyni toping — masalan, ariza yuborilgandan keyingi ekran — va shu yerdan boshlang. Topshiriqni uch gapda yozib, telefondan olingan skrinshot bilan dizaynerga yuboring. Kutilgan muddatni ham yozing.

## Shu mavzuda yana

- [Rive nima va qanday ishlatiladi: interaktiv animatsiya](/blog/rive-nima-va-qanday-ishlatiladi/)
- [After Effects nima: narxi, Premiere farqi va animatsiya brifi](/blog/after-effects-biznes-uchun/)
- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
