---
title: H1–H3 sarlavhalar tuzilmasi: sahifa rejasi va xatolar
description: H1, H2, H3 sarlavhalar nima, nega sahifada bitta H1 bo‘lgani ma’qul, mantiqiy reja qanday tuziladi, sayt konstruktorlari xatolari va brauzerda tekshirish.
date: 2026-11-30
slug: h1-sarlavha-tuzilmasi
type: article
tags: SEO, H1, sarlavhalar, sayt
key: h1-sarlavha-tuzilmasi
rubric: target
---

Sarlavhalar tuzilmasi — bu sahifadagi `<h1>`–`<h6>` teglarining mantiqiy tartibi: H1 sahifaning asosiy mavzusi, H2 uning bo‘limlari, H3 esa bo‘lim ichidagi kichik qismlar. Bu kitobning mundarijasiga o‘xshaydi: odam ham, qidiruv tizimi ham, ekran o‘qish dasturi ham sahifani shu reja orqali tushunadi. Quyida bitta H1 qoidasi qayerdan kelgani, to‘g‘ri reja qanday tuzilishi, konstruktorlar qanday xato qilishi va buni brauzerda bir daqiqada qanday tekshirish.

## Sarlavhalar qanday ishlaydi

HTML’da oltita sarlavha darajasi bor: `<h1>` eng muhimi, `<h6>` eng kichigi. Muhimi — teg ma’noni bildiradi, shrift o‘lchamini emas. Ekranda katta ko‘ringan matn sarlavha bo‘lmasligi mumkin va aksincha.

Sarlavhalar uch xil o‘quvchiga xizmat qiladi:

- **Odamga.** Telefonda sahifani tez aylantirib ko‘rayotgan mijoz sarlavhalar bo‘yicha kerakli joyni topadi: «Narxlar», «Qanday buyurtma qilish», «Manzil».
- **Qidiruv tizimiga.** [Google hujjatiga](https://developers.google.com/search/docs/appearance/title-link) ko‘ra, natijadagi sarlavhani yasashda `<title>` dan tashqari sahifadagi asosiy ko‘rinadigan sarlavha va `<h1>` ham hisobga olinadi. Agar sahifada bir xil kattalikdagi bir nechta sarlavha bo‘lib, asosiysi aniq bo‘lmasa, Google title’ni o‘zi qayta yozishi mumkin. Title haqida batafsil — [meta title nima](/blog/meta-title-nima/) maqolasida.
- **Ekran o‘qish dasturiga.** [MDN hujjatida](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/Heading_Elements) yozilishicha, ko‘zi ojiz foydalanuvchilar ko‘pincha sarlavhadan sarlavhaga sakrab sahifa mazmunini tushunadi, dastur esa barcha sarlavhalar ro‘yxatini yasab beradi.

## Bitta H1 qoidasi: afsona va haqiqat

Ko‘p SEO maslahatlarda «ikkita H1 — jarima» deyiladi. Bu to‘g‘ri emas. Google’ning [SEO bo‘yicha boshlang‘ich qo‘llanmasida](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) aytilishicha, sarlavhalarning semantik tartibi ekran o‘qish dasturlari uchun juda yaxshi, lekin Google qidiruvi nuqtai nazaridan ular tartibsiz ishlatilsa ham farqi yo‘q. Qo‘llanma ideal sarlavhalar soni yo‘qligini ham ta’kidlaydi.

Unda nega bitta H1 tavsiya qilinadi? Ikki sabab:

1. **Standart va qulaylik.** MDN bir sahifada bitta `<h1>` ishlatishni va darajalarni o‘tkazib yubormaslikni tavsiya qiladi: H1 dan keyin H2, keyin H3. Bu ekran o‘qish dasturi uchun ham, sahifani keyin tahrirlaydigan odam uchun ham tushunarli.
2. **Aniq asosiy mavzu.** Bitta aniq H1 qidiruv tizimiga sahifa nima haqida ekanini aniqroq ko‘rsatadi va title qayta yozilish ehtimolini kamaytiradi.

Xulosa: bitta H1 — jarimadan qochish uchun emas, aniqlik uchun. Ikkita H1 ni tuzatish shoshilinch emas, lekin H1 umuman yo‘qligi yoki logotip H1 bo‘lib turgani — tuzatish kerak bo‘lgan xato.

## Mantiqiy reja qanday tuziladi

Yaxshi reja sahifa yozilishidan oldin tuziladi. Avval sahifaning asosiy so‘rovi aniqlanadi (qanday topish — [kalit so‘zlar tanlash](/blog/kalit-sozlar-tanlash/) maqolasida), keyin mijoz beradigan savollar bo‘limlarga aylanadi.

Shartli misol: Toshkentdagi klinikaning «Tish implanti» sahifasi uchun reja:

| Daraja | Matn | Nima uchun |
|---|---|---|
| H1 | Tish implanti Toshkentda | Asosiy so‘rov, title bilan mos |
| H2 | Implant kimga kerak va kimga mumkin emas | Birinchi savol: «menga to‘g‘ri keladimi?» |
| H2 | Implant o‘rnatish bosqichlari | Jarayon qo‘rquvini kamaytiradi |
| H3 | Konsultatsiya va 3D-snimka | Bosqich ichidagi qism |
| H3 | Implant o‘rnatish | Bosqich ichidagi qism |
| H3 | Toj qo‘yish | Bosqich ichidagi qism |
| H2 | Narxlar | Eng ko‘p qidiriladigan bo‘lim |
| H2 | Kafolat va parvarish | E’tirozga javob |
| H2 | Savollar | Qisqa javoblar |
| H2 | Konsultatsiyaga yozilish | Ariza shakli |

E’tibor bering: «Narxlar» — H2, chunki u mustaqil bo‘lim. «Konsultatsiya» — H3, chunki u «Bosqichlar» ichida. Har bir sarlavha o‘zi alohida o‘qilganda ham tushunarli: «Narxlar» deb yozish «Biz haqimizda batafsil ma’lumot» deb yozishdan foydaliroq. Sahifa bloklari tartibi haqida [landing sahifa](/blog/landing-sahifa/) maqolasida yozganmiz.

Qoidalar:

- H1 — bitta, sahifaning birinchi ekranida, title bilan bir mavzuda.
- H2 — mustaqil bo‘limlar; har biri mijozning bitta savoliga javob.
- H3 — faqat H2 ichida; H2 siz H3 ishlatmang.
- Darajani o‘tkazib yubormang: H1 dan to‘g‘ri H3 ga sakramang.
- Sarlavha — qisqa va mazmunli, bitta fikr.

## Sayt konstruktorlarining xatolari

Konstruktor va tayyor shablonlarda sarlavhalar ko‘pincha dizayn uchun qo‘yiladi, ma’no uchun emas. Eng ko‘p uchraydigan holatlar:

| Xato | Qanday ko‘rinadi | Tuzatish |
|---|---|---|
| Logotip H1 | Har sahifada H1 = kompaniya nomi | Logotipni oddiy havola qiling, H1 ni sahifa mavzusiga bering |
| Slayderda bir nechta H1 | Har slayd sarlavhasi H1 | Slaydlar matnini oddiy matn yoki H2 qiling |
| H1 yo‘q | Asosiy sarlavha oddiy katta matn | Shablonda blok turini «H1» ga o‘zgartiring |
| Sarlavha shrift uchun | «Qo‘ng‘iroq qiling!» H2, chunki katta ko‘rinishi kerak | O‘lchamni CSS yoki konstruktor sozlamasi bilan bering |
| Rasmdagi sarlavha | Asosiy sarlavha banner rasm ichida | Sarlavhani matn qilib, rasmning ustiga qo‘ying |
| Footer’da H2/H3 | «Kontaktlar», «Menyu» har sahifada H2 | Oddiy matnga o‘tkazing |
| Bir xil H1 | Barcha xizmat sahifalarida H1 = «Xizmatlarimiz» | Har sahifaga o‘z H1 |

Sayt qanday usulda yasalganidan qat’i nazar (konstruktor, AI yoki dasturchi — [sayt yasash](/blog/sayt-yasash/) maqolasida solishtirganmiz), sarlavhalar tuzilmasini topshirishdan oldin tekshirish shart.

## Hisob-kitob bilan misol

Shartli misol. Ta’mir kompaniyasining 20 sahifali saytini tekshirdik:

| Muammo | Sahifalar soni | Bitta sahifani tuzatish vaqti | Jami vaqt |
|---|---|---|---|
| H1 yo‘q | 6 | 5 daqiqa | 30 daqiqa |
| Logotip H1 (shablon) | 20 | bir marta shablonda 20 daqiqa | 20 daqiqa |
| Bir nechta H1 (slayder) | 1 | 15 daqiqa | 15 daqiqa |
| Bir xil H1 xizmat sahifalarida | 8 | 10 daqiqa | 80 daqiqa |
| H2 siz H3 | 5 | 5 daqiqa | 25 daqiqa |

Jami taxminan 2,8 soat ish. Bu ish yolg‘iz o‘zi o‘rinni kafolatli ko‘tarmaydi — sarlavhalar SEO’ning kichik qismi (umumiy rasm [SEO nima](/blog/seo-nima/) maqolasida). Lekin u sahifalarni aniqroq qiladi va keyingi ishlar (matn, title, ichki havolalar) uchun toza asos beradi. Natijani Search Console’dagi ko‘rsatish va bosishlar orqali 4–8 hafta ichida kuzating.

## Brauzerda qanday tekshirish

Hech qanday dastur o‘rnatmasdan:

1. **Sahifa kodi.** Ctrl+U, keyin Ctrl+F orqali `<h1` qidiring. Nechta topilsa, shuncha H1 bor.
2. **Element tekshiruvi.** Sarlavha ustida sichqonchaning o‘ng tugmasi → «Kodni ko‘rish» (Inspect). Katta matn haqiqatan `h1`/`h2` mi yoki oddiy `div` mi — darhol ko‘rinadi.
3. **Konsol orqali reja.** Chrome’da F12 → Console va quyidagi qatorni kiriting: `document.querySelectorAll('h1,h2,h3').forEach(h => console.log(h.tagName, h.textContent.trim()))`. Ekranga butun reja chiqadi: qaysi daraja, qaysi matn. Uni Google Sheets’ga ko‘chirib, har sahifa uchun jadval qilish mumkin.
4. **Mobil ko‘rinish.** Konstruktorlar ba’zan mobil va kompyuter uchun alohida bloklar yasaydi — ikkalasida ham H1 bo‘lsa, kodda ikkita H1 chiqadi. F12 → qurilma rejimida tekshiring.

## Keng tarqalgan xatolar va afsonalar

- **«Ikkita H1 — Google jarimasi».** Google qo‘llanmasiga ko‘ra, qidiruv uchun tartib farq qilmaydi va ideal son yo‘q; muammo aniqlikda, jarimada emas.
- **«H1 ga kalit so‘zni 3 marta yozish kerak».** Yo‘q, bitta tabiiy ibora yetarli. Takror o‘qishni qiyinlashtiradi.
- **«Sarlavha qancha ko‘p bo‘lsa, shuncha yaxshi».** Google qo‘llanmasi: sarlavhalar juda ko‘pdek tuyulsa, demak haqiqatan ko‘p.
- **Bo‘sh yoki ma’nosiz sarlavhalar.** «Biz haqimizda», «Bizning afzalliklarimiz» har sahifada — mijozga hech narsa demaydi.
- **AI javoblari uchun ham reja muhim.** Aniq bo‘limlarga bo‘lingan sahifadan kerakli javobni ajratib olish osonroq — bu mavzu [neyrotarmoqlarda ko‘rinish](/blog/neyrotarmoqlarda-korinish-geo/) maqolasida.

## Savol-javob

### H1 va title bir xil bo‘lishi kerakmi?

Bir mavzuda bo‘lishi kerak, so‘zma-so‘z bir xil bo‘lishi shart emas. Title qidiruv natijasi uchun qisqa va «bosiladigan», H1 esa sahifaga kirgan odam uchun aniq va tabiiy yoziladi.

### Bloglarda maqola sarlavhasi H1 bo‘ladimi?

Ha, maqola sahifasida H1 — maqola nomi. Ro‘yxat sahifasida (blog bosh sahifasida) esa H1 — «Blog» yoki bo‘lim nomi, maqolalar nomlari esa H2 yoki oddiy havola.

### H4–H6 kerakmi?

Oddiy xizmat sahifasi yoki maqolada deyarli kerak emas. Agar H4 kerak bo‘lib qolsa, ko‘pincha bu sahifani ikkiga bo‘lish vaqti kelganini bildiradi.

### Sarlavhalarni tuzatgandan keyin qancha kutish kerak?

Qidiruv tizimi sahifani qayta ko‘rib chiqishi kerak — bu kunlar yoki haftalar. Muhim sahifalar uchun Search Console’da URL tekshiruvi orqali qayta indekslashni so‘rash mumkin.

## Xulosa

Sarlavhalar tuzilmasi — sahifaning mundarijasi. Bitta aniq H1, mijoz savollariga mos H2 bo‘limlar va faqat ular ichidagi H3 — sahifani odamga ham, qidiruv tizimiga ham tushunarli qiladi. Bu ish bir necha soat oladi va brauzerning o‘zida tekshiriladi. Saytingiz sarlavhalari, title va tavsiflarini birga ko‘rib chiqishni istasangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Meta title nima: sarlavha tegi, uzunlik va yozish formulasi](/blog/meta-title-nima/)
- [Meta description nima: tavsif yozish formulasi va misollar](/blog/meta-description-nima/)
- [Landing sahifa: ariza olib keladigan tuzilma](/blog/landing-sahifa/)
