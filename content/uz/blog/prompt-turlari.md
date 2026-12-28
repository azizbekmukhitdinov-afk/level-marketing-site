---
title: Prompt turlari: 10 usul, misol va qachon ishlatish
description: Prompt turlari: oddiy, misolli (few-shot), rolli, bosqichma-bosqich, tizimli, formatli va zanjirli promptlar, har biriga tayyor namuna va natijani tekshirish.
date: 2026-12-26
slug: prompt-turlari
type: article
tags: prompt, sun’iy intellekt, ChatGPT, biznes
key: prompt-turlari
rubric: biznes
cohort: biz2
---

Prompt turlari asosan quyidagilar: misolsiz (zero-shot), bir yoki bir nechta misolli (few-shot), rolli, kontekstli, bosqichma-bosqich fikrlatadigan, format talab qiluvchi, cheklovli, tekshiruvchi, tizimli va zanjirli promptlar. Har biri boshqa vazifaga mos: oddiy savolga qisqa so‘rov, murakkab ishga kontekst va misolli prompt kerak.

## Prompt turlari jadvali

| Prompt turi | Mohiyati | Qachon mos |
|---|---|---|
| Misolsiz | faqat vazifa aytiladi | oddiy savol, qoralama |
| Misolli | 1–3 namuna beriladi | ohang va format muhim bo‘lsa |
| Rolli | «sen ... sifatida» | soha nuqtai nazari |
| Kontekstli | mahsulot, auditoriya beriladi | reklama, xat |
| Bosqichma-bosqich | qadamlarni ko‘rsatib yechish | hisob, taqqoslash |
| Formatli | jadval, ro‘yxat, uzunlik | hisobot, katalog |
| Cheklovli | nima mumkin emas | brend va huquq |
| Tekshiruvchi | o‘z javobini tekshirish | xato qimmat bo‘lsa |
| Tizimli | doimiy qoidalar | bot va yordamchilar |
| Zanjirli | ishni bosqichga bo‘lish | katta loyiha |

Prompt nima ekani va tuzilishi [Prompt nima: tuzilishi, namunalar va tez-tez xatolar](/blog/prompt-nima/) maqolasida.

## Misolsiz va misolli promptlar

Misolsiz prompt tez: «Mijozga buyurtma kechikkani haqida uzr xati yoz». Javob umumiy chiqsa, misol qo‘shing. Misolli promptda o‘zingiz yaxshi deb bilgan ikki-uch javobni ko‘rsatasiz — model ohang va uzunlikni shulardan oladi. Misollar bir-biriga juda o‘xshash bo‘lsa, natija ham ko‘chirmaga o‘xshab qoladi.

## Rolli va kontekstli promptlar

Rol berish («tajribali sotuv menejeri sifatida yoz») javob nuqtai nazarini belgilaydi, lekin yakka o‘zi yetarli emas. Kontekst ko‘proq foyda beradi: nima sotasiz, kimga, narx oralig‘i, mijoz nimadan shubhalanadi. «Tajribali marketolog bo‘l» degan so‘z mahsulotingiz haqidagi beshta faktning o‘rnini bosa olmaydi.

## Bosqichma-bosqich, format va cheklov

Hisob yoki taqqoslashda «avval ma’lumotlarni ro‘yxatlang, keyin formulani yozing, oxirida natijani chiqaring» deb so‘rang. Format aniq bo‘lsin: «3 ustunli jadval, har qator 12 so‘zdan oshmasin». Cheklovlar ham yozilsin: «chegirma va kafolat va’da qilma, raqam o‘ylab topma, bilmasang so‘ra».

## Tizimli va zanjirli promptlar

Tizimli prompt butun suhbat davomida ishlaydigan qoidalarni belgilaydi: til, ohang, nimani rad etish, qachon odamga uzatish. U haqida [Tizimli prompt nima: namuna va yozish tartibi](/blog/tizimli-prompt-nima/) sahifasida batafsil. Zanjirli usulda bitta katta topshiriq bo‘linadi: avval auditoriya savollari, keyin sarlavhalar, keyin matn, oxirida tahrir. Har qadamni tekshirib keyingisiga o‘tasiz.

## Nusxa olib ishlatiladigan 5 ta prompt

```
1. (Misolsiz) Ish vaqti o‘zgargani haqida 3 qatorli xabar yoz.
2. (Rolli + kontekst) Sen mebel do‘koni sotuvchisisan. Mijoz “qimmat” dedi.
   Narx: [oraliq]. 2 ta xushmuomala javob taklif qil.
3. (Misolli) Quyidagi 2 post uslubida yangi post yoz: [misol 1] [misol 2].
4. (Formatli) Bu 20 ta izohni jadvalga ajrat: mavzu | soni | misol.
5. (Tekshiruvchi) Yuqoridagi matnda tasdiqlanmagan va’da yoki raqam
   borligini ro‘yxat qil.
```

## Namuna: kirish va natija

**Kirish (misol):** «Toshkentdagi o‘quv markazi, 7–12 yoshli bolalar uchun ingliz tili, sinov darsi bepul. 25 so‘zli e’lon yoz, ota-onaga murojaat qil».

**Natija (misol):** «Farzandingiz ingliz tilida gapirishni boshlasin: 7–12 yosh guruhlari, bepul sinov darsi. Qulay vaqtni tanlash uchun yozing».

Haqiqiy javob boshqacha chiqishi mumkin. Uni faktlarga solishtiring: yosh, sinov sharti va manzil to‘g‘rimi.

## Level Marketing tajribasi: promptni o‘lchanadigan vazifaga bog‘lash

Level Marketing — Toshkentdagi marketing agentligi; 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. O‘z reklama videolarimizdan taxminan 3 000 tasini matnga o‘girib, boshida ushlab qolish va lid narxini solishtirganmiz. CRM’imizda qo‘ng‘iroq sifatini tekshiruvchi AI yordamchi ham bor.

Har oyning natijasini mijoz ofisida yuzma-yuz hisobot qilib beramiz, shuning uchun har bir ishni raqam bilan asoslash kerak bo‘ladi. Prompt bo‘yicha maslahatimiz: model yozgan matnni yakuniy deb qabul qilmang. Har bir so‘rovga natija qanday tekshirilishini qo‘shing: sarlavha uchun besh variant so‘rab, ikkitasini reklamada kichik byudjetda sinash; javob xati uchun sotuv xodimidan «shunday gapirarmidingiz?» deb so‘rash. Narx, muddat va kafolatni modeldan emas, o‘zingizning hujjatingizdan kiriting.

Kontent va arizalar jarayonini birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

## Qaysi usulni tanlash: qisqa qaror sxemasi

| Vaziyat | Boshlang‘ich tanlov |
|---|---|
| Javob tez kerak, xavf past | misolsiz |
| Brend ohangi muhim | misolli + cheklov |
| Raqam va hisob | bosqichma-bosqich + qo‘lda tekshiruv |
| Takrorlanadigan ish | formatli shablon |
| Mijoz bilan bot | tizimli prompt + odamga uzatish |
| Katta matn | zanjirli |

## Promptlarda ko‘p uchraydigan xatolar

Juda umumiy vazifa («reklama yoz») umumiy javob beradi. Bitta promptda besh ishni so‘rash sifatni tushiradi. Natijani tekshirmasdan e’lon qilish xato faktning tarqalishiga olib keladi. Parol, pasport, karta raqami va mijozning shaxsiy ma’lumotlarini promptga yozmang. Yaxshi ishlagan promptlarni bitta faylda saqlang, qaysi vazifaga mosligini va sanasini belgilang. Model yangilansa, ularni qayta sinab ko‘ring.

## Bitta vazifada usullarni birlashtirish: to‘liq namuna

Amalda bir promptda bir nechta usul qo‘shiladi. Quyidagi shablonda rol, kontekst, format, cheklov va tekshiruv birga:

```
Rol: sen kichik mebel do‘konining kontent muharririsan.
Kontekst: Toshkent, buyurtma shkaflar; mijozlar muddat va narxdan xavotirda.
Vazifa: Instagram uchun karusel matni, 5 slayd.
Format: har slaydda sarlavha (6 so‘zgacha) va 1 jumla.
Cheklov: chegirma, muddat va kafolatni o‘ylab topma.
Tekshiruv: oxirida qaysi faktni menga aniqlashtirishim kerakligini yoz.
```

Javobdan keyin bir-ikki aniq tuzatish so‘rang: «2-slaydni qisqartir», «sarlavhalarni savol shaklida yoz». Butun so‘rovni qaytadan yozgandan ko‘ra, kichik tuzatishlar tezroq natija beradi.

## Jamoa uchun prompt kutubxonasi

Har bir shablonga to‘rt narsani yozing: nomi, qaysi vazifaga, o‘zgaradigan joylari (kvadrat qavsda) va javobni kim tekshiradi. Oyiga bir marta ishlamayotganlarini o‘chiring. Yangi xodim kutubxonadan tayyor namuna olib, birinchi kunidanoq bir xil sifatda ishlay boshlaydi, lekin tekshiruv qoidasi ham shu faylda turishi shart.

## Savol-javob

### Prompt ingliz tilida bo‘lishi shartmi?
Yo‘q. Ko‘p yordamchilar o‘zbekcha tushunadi, lekin sifatni o‘z matningizda tekshiring va natija tilini aniq yozing.

### Uzun prompt har doim yaxshiroqmi?
Yo‘q. Foydali ma’lumot ko‘p bo‘lsa yaxshi, takror va umumiy gaplar esa xalaqit beradi.

### Few-shot prompt nima?
Modelga bir nechta namuna ko‘rsatib, shunga o‘xshash natija so‘rash.

### Eng ko‘p foyda beradigan qo‘shimcha nima?
Auditoriya, maqsad va kutilgan formatni yozish.

## Xulosa

Oddiy vazifaga qisqa prompt, muhim vazifaga kontekst, misol, cheklov va tekshiruv qo‘shing. Yaxshi shablonlarni jamoada saqlang. Marketingda AI’ni qayerda ishlatishni aniqlash uchun bepul auditdan boshlang.

## Shu mavzuda yana

- [Prompt nima: tuzilishi, namunalar va tez-tez xatolar](/blog/prompt-nima/)
- [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/)
- [Tizimli prompt nima: namuna va yozish tartibi](/blog/tizimli-prompt-nima/)
