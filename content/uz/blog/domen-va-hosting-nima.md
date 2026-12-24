---
title: Domen nima, hosting nima: farqi, .uz olish va yillik xarajat
description: Domen — sayt manzili, hosting — sayt turadigan server. .uz olish qoidalari, egasini tekshirish, yillik xarajat so‘mda va pudratchiga tayyor xabar.
date: 2026-12-06
updated: 2026-12-24
cohort: quality
slug: domen-va-hosting-nima
type: article
tags: domen, hosting, sayt, uz domeni, biznes uchun sayt
key: domen-va-hosting-nima
rubric: biznes
---

Domen — bu saytning internetdagi manzili, masalan `levelm.uz`. Hosting (xosting) esa sayt fayllari saqlanadigan va kechayu kunduz yoqilgan server joyi. Domen — uyning manzili, hosting — uyning o‘zi. Sayt ochilishi uchun ikkalasi ham kerak: manzil bo‘lmasa topib bo‘lmaydi, uy bo‘lmasa boradigan joy yo‘q.

## Domen va hosting farqi: uy misolida

| Tushuncha | Uy misolida | Aslida nima | To‘lanmasa nima bo‘ladi |
|---|---|---|---|
| Domen | Ko‘cha va uy raqami | Nomdan foydalanish huquqi, kamida 1 yilga | Nom bo‘shaydi, uni boshqa odam olishi mumkin |
| Hosting | Uyning o‘zi | Serverdagi joy, xotira va trafik | Sayt ochilmaydi, fayllar o‘chirilishi mumkin |
| DNS | Manzillar kitobi | Domenni server raqamiga (IP) bog‘laydigan yozuvlar | Manzil bor, lekin yo‘l ko‘rsatilmagan |
| SSL sertifikat | Eshikdagi qulf | Sayt va mijoz orasidagi himoyalangan ulanish (https) | Brauzer «xavfsiz emas» deb ogohlantiradi |
| Sayt | Uy ichidagi mebel | Matn, rasm, forma, savat | Uy bor, lekin ichi bo‘sh |

Amaliy xulosa: bu besh narsa alohida sotiladi va alohida buziladi. «Sayt ishlamayapti» degan gap ularning qaysi biri ekanini aytmaydi.

## Domen nomi nima va u nimadan iborat

Domen nomi — raqamli IP manzil o‘rniga yoziladigan so‘z. `shop.levelm.uz` uch qismdan tuzilgan: `.uz` — zona, `levelm` — siz tanlagan nom, `shop` — subdomen. Subdomenni egasi o‘z DNS panelida qo‘shimcha to‘lovsiz yaratadi.

Domen butunlay sotib olinmaydi. Siz undan ma’lum muddat foydalanish huquqini olasiz va uni uzaytirib turasiz. Nomni qanday tanlash va qaysi zonani olish [domen tanlash](/blog/domen-tanlash/) maqolasida alohida yozilgan.

## Hosting nima va uning turlari

Hosting — sayt turadigan serverning ijarasi. Turlari orasidagi asosiy farq bitta: server resursini necha kishi bilan bo‘lishasiz.

| Tur | Uy misolida | Kimga mos | Cheklovi |
|---|---|---|---|
| Umumiy (shared, web hosting) | Yotoqxona | Vizitka, landing, kichik katalog | Qo‘shni saytga yuk tushsa, sizniki ham sekinlashadi |
| VPS / VDS | Kvartira | Onlayn do‘kon, CRM bilan bog‘langan sayt | Sozlashni biladigan odam kerak |
| Bulut (cloud) | Xonasini kengaytirsa bo‘ladigan uy | Trafik keskin oshadigan loyiha | Hisob oyma-oy o‘zgaradi |
| Alohida server | Hovli | Katta portal, maxsus xavfsizlik talabi | Qimmat, ma’mur kerak |
| Konstruktor ichidagi hosting | Mebelli ijara | Bir kechada ochiladigan oddiy sayt | Saytni boshqa joyga ko‘chirish qiyin |

Tanlash qoidasi: reklama bilan ishlaydigan oddiy sayt uchun umumiy hosting yetadi. Savat, to‘lov va mahsulot qoldig‘i bo‘lsa, VPS’dan boshlang. Qaror qabul qilishda joy hajmiga emas, zaxira nusxaga, yordam xizmati tezligiga va [sayt tezligiga](/blog/sayt-tezligi/) qarang.

## Sayt qanday ochiladi va nega ochilmay qoladi

Mijoz manzilni yozgandan sahifa ko‘ringuncha bir soniya atrofida quyidagilar sodir bo‘ladi:

1. Brauzer DNS’dan so‘raydi: bu domen qaysi serverda?
2. [DNS](https://www.icann.org/resources/pages/dns-2022-09-13-en) server raqamini qaytaradi.
3. Brauzer o‘sha serverga ulanadi va SSL sertifikatni tekshiradi.
4. Server sahifani yuboradi, brauzer uni chizadi.

Har bir bosqichning o‘z xatosi bor. Quyidagi jadval bilan aybdorni dasturchisiz aniqlaysiz.

| Ekranda nima ko‘rinadi | Qaysi bosqich buzilgan | Kimga murojaat qilish |
|---|---|---|
| «Server IP manzili topilmadi» (DNS_PROBE…) | Domen muddati tugagan yoki DNS yozuvi yo‘q | Domen registratori |
| «Ulanish xavfsiz emas» | SSL muddati tugagan | Hosting |
| 500, 502, 503 xatolari | Server yoki dastur ishlamayapti | Hosting, keyin dasturchi |
| 404 «Sahifa topilmadi» | Faqat shu sahifa o‘chirilgan yoki ko‘chirilgan | Dasturchi yoki kontent-menejer |
| «Account suspended» | Hosting to‘lovi o‘tmagan | Buxgalteriya |
| Sayt sizda ochiladi, mijozda yo‘q | DNS yangi almashtirilgan yoki mijozning keshi eski | Biroz kuting, boshqa tarmoqda tekshiring |

## .uz domenini qanday olish mumkin

.uz domeni rasmiy registrator orqali olinadi: ro‘yxat [cctld.uz](https://cctld.uz/reg/) saytida turadi. Qoidalar [1830-sonli Nizomda](https://lex.uz/docs/1368177) yozilgan, 2026-yil dekabr holatiga muhimlari quyidagilar:

- **Kim oladi.** Millati va yashash joyidan qat’i nazar, istalgan jismoniy yoki yuridik shaxs.
- **Nomda nima bo‘ladi.** Lotin harflari, raqamlar va defis, kamida ikki belgi. Nom defis bilan boshlanmaydi va tugamaydi.
- **Muddat.** Kamida bir yil; [cctld.uz savol-javoblariga](https://new.cctld.uz/faq) ko‘ra, 10 yilgacha olish mumkin.
- **Ogohlantirish.** Registrator muddat tugashidan ikki oy oldin arizadagi kontaktlarga xabar yuborishga majbur. Demak, arizada eski xodimning pochtasi tursa, xabar sizga yetib kelmaydi.
- **Muddat o‘tsa.** Domen o‘chiriladi va yana yetti kun sizga tegishli bo‘lib turadi. Keyingi bosqichlar quyidagi jadvalda.
- **Egasini almashtirish.** Faqat ro‘yxatdan o‘tganidan olti oy o‘tgach va muddat tugashiga kamida 30 kun qolganda. Sud nizosi davomida mumkin emas.

Oxirgi band ko‘pchilikka noma’lum. Biznesni sotayotgan yoki domenni sobiq pudratchidan qaytarayotgan bo‘lsangiz, oxirgi oyga qoldirmang: avval uzaytirasiz, keyin qayta rasmiylashtirasiz.

## Muddati o‘tgan domen bilan nima bo‘ladi

[cctld.uz statuslar sahifasi](https://cctld.uz/info/statusd/?lang=ru) bo‘yicha jarayon shunday ko‘rinadi:

| Status | Qachon | Siz nima qila olasiz |
|---|---|---|
| Faol | To‘lov muddati ichida | Uzaytiring, hammasi ishlaydi |
| Uzaytirishni kutish | Muddat tugagach, bo‘shatishga 7 ish kuni qolganda; NS o‘chiq | Sayt ochilmaydi, darhol to‘lang |
| Redemption period | 7 ish kunidan keyin, 30 kalendar kun | Domen ma’muriyatga o‘tadi, sobiq egasi qaytarib olishi mumkin |
| Bo‘sh | Bundan keyin | Istalgan odam ro‘yxatdan o‘tkaza oladi |

Qaytarib olish narxini registratordan so‘rang. Uchinchi bosqichga yetib borish reklama, vizitka va pochtaning uzoq vaqt ishlamasligi demak.

## Domen egasini qanday tekshirish mumkin

[whois.cctld.uz](https://whois.cctld.uz/) sahifasiga domen nomini yozing va natijada to‘rt narsaga qarang: **administrator** (kimning nomida), **registrator** (kimga to‘lanadi), **tugash sanasi** va **DNS serverlar**. Administrator sifatida dasturchi, sobiq xodim yoki agentlik yozilgan bo‘lsa, pastdagi xabarni yuboring va qayta rasmiylashtirishni boshlang. Tekshiruv bir daqiqa oladi va bepul.

## Level Marketing tajribasi: sayt kutilayotganda ham ariza yig‘iladi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 30 dan ortiq brend ishonadi, Meta kabinetlarida 600 000 dollardan ortiq reklama byudjeti boshqarilgan. Domen va hosting haqida gap ketganda bitta savol chiqadi: sayt tayyor bo‘lmaguncha reklamani to‘xtatib turish kerakmi? Bizning raqamlar lid-forma reklamasidan, unga sayt umuman kerak emas. Kabinetlarimiz bo‘yicha o‘rtacha lid narxi (bu reklama raqami, savdo emas):

| Nisha | Lid narxi | Amaliy izoh |
|---|---|---|
| Ta’lim | $1,59 | Toshkentda $1,27, viloyatlarda $2,13 |
| Ishlab chiqarish va B2B | $1,89 | ko‘pincha forma o‘rniga qo‘ng‘iroq tugmasi yaxshi ishlaydi |
| Ko‘chmas mulk | $2,02 | butun mamlakat bo‘yicha $1,29 |

Bundan qoida chiqadi: sayt qurilishi reklamani kechiktirishga sabab bo‘lmasin. Lid-forma bilan ikki-uch hafta talabni sinang, qaysi taklif ariza keltirayotganini bilib oling, keyin sayt tuzilmasini shu taklif atrofida qiling. Ariza kelgach, ko‘p narsa tezlikka bog‘liq: biz 30 daqiqa ichida javob beramiz, CRM’imizdagi AI yordamchi qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Ariza forma yoki sayt orqali kelsa ham, uni ko‘radigan bitta mas’ul bo‘lishi kerak. Ikkinchi amaliy xulosa — sayt ochilgandan keyin ham o‘lchang. Ariza formasidan tushgan har bir murojaat qaysi reklamadan kelgani yozilsin, aks holda sayt xarajati o‘zini oqlayaptimi, bilib bo‘lmaydi. Jarayonimizda har bir loyiha boshlang‘ich nuqtadan strategiya, kontent, ishga tushirish, optimallashtirish va hisobot bosqichlaridan o‘tadi; sayt ham shu zanjirning bir bo‘g‘ini, alohida maqsad emas. Domen va hosting to‘lovlarini ham hisobot kalendariga qo‘shib qo‘ying.

Reklama, sayt va arizalar yo‘lini birga ko‘rib chiqish uchun [bepul audit so‘rang](/ariza/).

## Domen va hosting narxi: bir yillik hisob

Narxni har bir registrator va hosting o‘zi belgilaydi. Quyida xarajat tuzilmasi ko‘rsatilgan, **raqamlar shartli misol**, o‘z taklifingizni qo‘yib hisoblang.

| Qator | Hisob | Yiliga, so‘m |
|---|---|---|
| .uz domeni | 1 yil | 120 000 |
| Himoya uchun .com | 1 yil | 200 000 |
| Umumiy hosting | 60 000 × 12 | 720 000 |
| SSL | [Let’s Encrypt](https://letsencrypt.org/) kabi bepul sertifikat | 0 |
| Zaxira nusxa | 20 000 × 12 | 240 000 |
| Korporativ pochta, 3 ta quti | 3 × 40 000 × 12 | 1 440 000 |
| **Jami, texnik yordamsiz** | | **2 720 000** |
| Texnik yordam | 300 000 × 12 | 3 600 000 |
| **Jami, yordam bilan** | | **6 320 000** |

Domenning o‘zi bu summaning 2 foizidan kam, lekin eng katta zarar aynan undan keladi. Shartli hisob: kuniga 300 000 so‘mlik reklama ishlayapti, domen to‘lanmagani uchun sayt uch kun ochilmadi. Yo‘qotish 900 000 so‘m, ya’ni yillik domen narxidan 7,5 barobar ko‘p. Bunga kelmagan [lidlar](/blog/lid-nima/) hali qo‘shilmagan.

Saytni ishlab chiqish bu hisobga kirmaydi, u alohida: [sayt narxi](/blog/sayt-narxi/).

## Uch yillik hisob: xarajat bir martalik emas

Yuqoridagi shartli raqamlar bilan uch yilni sanasak, texnik yordamsiz 8 160 000 so‘m, yordam bilan 18 960 000 so‘m chiqadi. Shu tafovut — 10 800 000 so‘m — «arzon sayt» taklifida ko‘rinmaydigan qism. Pudratchidan taklif olayotganda domen, hosting, pochta va yordamni alohida qatorlarda so‘rang: birinchi yil chegirma bo‘lsa, ikkinchi yil narxini ham yozib bersin.

## Sizga qaysi yo‘l mos: tanlov jadvali

| Ehtiyoj | Nima olasiz | Nimadan voz kechasiz |
|---|---|---|
| Faqat bog‘lanish havolasi kerak | Taplink kabi sahifa yoki Instagram | O‘z nomingiz va to‘liq nazorat |
| Bitta aksiya sahifasi | Konstruktor va o‘z domeningiz | Murakkab funksiyalar |
| Kompaniya sayti, katalog | .uz domen va umumiy xosting | Ortiqcha server xarajati |
| Onlayn savdo, to‘lov | .uz domen va VPS | Arzon boshlash |

Tanlashda bitta savol bering: bir yildan keyin saytni boshqa pudratchiga bera olasizmi? Domen sizda, hosting va admin kirishi kompaniyada bo‘lsa, javob «ha».

## Ko‘p uchraydigan xatolar

- Domenni dasturchi nomiga olib, keyin u bilan aloqani yo‘qotish.
- Arizaga ishdan ketadigan xodimning shaxsiy pochtasini yozish.
- Domen va hosting to‘lov sanasini bitta odamning xotirasiga qoldirish.
- Saytni ko‘chirishda pochta (MX) yozuvlarini unutish.
- «Xosting bepul» degan taklifda zaxira nusxa va SSL bor-yo‘qligini so‘ramaslik.

## Domen kimning nomida bo‘lishi kerak

Domen egasi kompaniya yoki asoschining o‘zi bo‘lishi kerak, dasturchi emas. Nizom tilida bu odam «domen nomining ma’muri» deyiladi: kim shunday yozilgan bo‘lsa, huquq o‘shaniki. Pudratchiga texnik kirish yetadi.

| Kirish | Egasi | Pudratchi |
|---|---|---|
| Registrator kabineti | Asoschi, kompaniya pochtasi | Yo‘q |
| DNS paneli | Asoschi | Vaqtincha |
| Hosting paneli | Kompaniya | Alohida login |
| Sayt admin paneli | Kompaniya, to‘liq huquq | Muharrir yoki vaqtincha admin |

Hozir kimda nima turganini bilmasangiz, pudratchiga shu xabarni yuboring:

> Assalomu alaykum! Saytimiz hujjatlarini tartibga solyapmiz. Iltimos, juma kunigacha yozib bering: 1) domen qaysi registratorda, kimning nomida va qachongacha to‘langan; 2) hosting qayerda, tarifi va keyingi to‘lov sanasi; 3) DNS qayerda boshqariladi; 4) oxirgi zaxira nusxa qachon olingan va qayerda turibdi; 5) kimlarda admin huquqi bor. Domen boshqa nomda bo‘lsa, uni kompaniyamizga qayta rasmiylashtirish uchun qanday hujjat kerakligini ham yozing.

## Sozlash chek-listi

1. Domenni kompaniya yoki asoschi nomiga oling, arizada xodim almashsa ham qoladigan pochtani ko‘rsating.
2. Avtouzaytirishni yoqing va kalendarga muddatdan 60 hamda 30 kun oldingi eslatmani qo‘ying.
3. Hostingni sayt turiga qarab tanlang va avval bir oyga oling.
4. Registrator panelida hostingning NS-serverlarini yozing.
5. SSL’ni o‘rnating, `http` manzil `https`ga o‘tishini tekshiring.
6. `www` bilan va `www`siz yozilganda ham bitta sahifa ochilsin.
7. Kunlik zaxira nusxani yoqing va bir marta uni tiklab ko‘ring.
8. Domen pochtasini oching va xat spamga tushmasligi uchun SPF, DKIM yozuvlarini so‘rang.
9. Reklama bersangiz, [domenni Meta’da tasdiqlang](/blog/meta-domen-tasdiqlash/).
10. Barcha login va to‘lov sanalarini bitta jadvalga yozing.

## Savol-javob

### Domenni bir joydan, hostingni boshqa joydan olsa bo‘ladimi?

Ha. Domenni registratordan olib, hostingni boshqa kompaniyada tutish mumkin, ular NS-yozuv orqali bog‘lanadi. Bu xavfni ham kamaytiradi: hosting bilan kelishmovchilik bo‘lsa, domen sizda qoladi.

### Bepul domen bormi?

Uchinchi darajali bepul manzillar bor: masalan, cctld.uz `.for.uz` zonasida bepul nom taklif qiladi. Sinov yoki o‘quv loyihasi uchun yetadi. Biznes uchun esa o‘z nomingiz kerak: reklama, vizitka va qidiruvdagi obro‘ o‘sha manzilda to‘planadi.

### Domenni boshqa registratorga ko‘chirsa bo‘ladimi?

Ha. Nizomga ko‘ra, talabingizni olgan registrator ikki ish kuni ichida zarur ishlarni bajarishi kerak. Ko‘chirishdan oldin DNS yozuvlaridan nusxa oling, aks holda pochta to‘xtab qolishi mumkin.

### Sayt hali yo‘q, domenni hozir olish kerakmi?

Ha, nom bo‘sh bo‘lsa, kutmang. Domen saytsiz ham turaveradi. Sayt umuman kerakligini esa [biznesga sayt kerakmi](/blog/biznesga-sayt-kerakmi/) maqolasidagi mezonlar bilan tekshiring.

## Xulosa

Domen — manzil, hosting — joy, DNS — ularni bog‘laydigan yozuv. Arzoni domen, lekin eng qimmat xato ham o‘shanda: uni o‘z nomingizga oling, muddatini kalendarga yozing, kirishlarni qaytarib oling. Saytingiz tayyor, lekin ariza kam bo‘lsa, Level Marketing bepul audit qiladi: sayt, reklama va arizalar yo‘lini ko‘rib, qayerda mijoz yo‘qolayotganini aytamiz.

## Shu mavzuda yana

- [Domen tanlash: .uz yoki .com, nom va egalik qoidalari](/blog/domen-tanlash/)
- [Sayt narxi O‘zbekistonda: landing, korporativ sayt va do‘kon](/blog/sayt-narxi/)
- [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/)
