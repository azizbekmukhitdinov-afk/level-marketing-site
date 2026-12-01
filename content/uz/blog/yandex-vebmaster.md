---
title: Yandex Vebmaster: saytni qo‘shish, region va indeksatsiya
description: Yandex Vebmaster bo‘yicha qo‘llanma: saytni qo‘shish va tasdiqlash, Toshkent regionini belgilash, sitemap, indeksatsiya, qidiruv so‘rovlari va oylik tekshiruv jadvali.
date: 2026-12-01
slug: yandex-vebmaster
type: article
tags: Yandex Vebmaster, SEO, indeksatsiya, sitemap, Yandex
key: yandex-vebmaster
rubric: target
---

Yandex Vebmaster — sayt egasi Yandex qidiruvi bilan «gaplashadigan» bepul panel. U saytning qaysi sahifalari qidiruvda borligini, qaysi so‘rovlar bo‘yicha ko‘rinayotganini va robot qanday xatolarni topganini ko‘rsatadi. O‘zbekistonda rus tilidagi qidiruvlarning bir qismi Yandex orqali o‘tadi, shuning uchun uni faqat Google’ga qarab tashlab qo‘yish — mijozlarning bir qismini ko‘rmaslik demak. Quyida saytni qo‘shishdan tortib har oy nimani tekshirishgacha bo‘lgan tartib.

## Yandex Vebmaster nima beradi va kimga kerak

Vebmaster reklama vositasi emas, u o‘lchov va diagnostika paneli. Uning Google’dagi eng yaqin analogi — [Google Search Console](/blog/google-search-console/). Ikkalasini ham ulash kerak: Yandex va Google sahifalarni turlicha indekslaydi, bir xil sayt ikkala qidiruvda turlicha natija beradi.

Kimga eng kerak:

- rus tilida qidiriladigan xizmatlar: ta’mirlash, klinikalar, o‘quv markazlari, yuk tashish;
- sahifalari ko‘p saytlar: onlayn do‘kon, katalog, blog;
- saytini ko‘chirgan yoki domenini almashtirgan bizneslar — xatolar aynan shu paytda ko‘payadi.

Agar saytingiz bitta sahifadan iborat bo‘lsa ham, Vebmaster kamida xavfsizlik va qoidabuzarlik haqidagi ogohlantirishlar uchun kerak.

## 1-qadam: saytni qo‘shish va huquqni tasdiqlash

Yandex akkaunt bilan webmaster.yandex.ru’ga kiring va sayt manzilini to‘liq yozing — https bilan, www bor-yo‘qligini saytingiz qanday ochilsa, shunday. Keyin Yandex siz haqiqatan sayt egasi ekaningizni tasdiqlashni so‘raydi. [Yandex yordam markazida](https://yandex.ru/support/webmaster/ru/service/rights) quyidagi usullar ko‘rsatilgan:

| Usul | Nima qilinadi | Kimga qulay |
|---|---|---|
| HTML-fayl | Berilgan faylni saytning ildiz papkasiga joylash (Yandex tavsiya qiladigan usul) | Hostingga kirishi bor dasturchi |
| Meta-teg | Bosh sahifaning head qismiga teg qo‘shish | Konstruktor saytlar (Tilda va h.k.) |
| DNS TXT yozuvi | Domen sozlamalariga TXT yozuv qo‘shish | Domen paneli sizda bo‘lsa |
| Teg menejeri | Metrika yoki Google Tag Manager orqali o‘rnatish | Teg menejeri allaqachon ishlayotgan saytlar |

Yordam markaziga ko‘ra, tasdiqlash 24 soatgacha davom etishi mumkin. Maslahat: tasdiqlash kodini o‘chirmang. Dasturchi saytni qayta yig‘ganda meta-teg yoki fayl yo‘qolib qolsa, huquq ham yo‘qolishi mumkin.

Kompaniya akkauntidan foydalaning, xodimning shaxsiy pochtasidan emas. Dasturchi yoki agentlikka alohida kirish huquqi bering — xodim ketganda sayt «egasiz» qolmaydi.

## 2-qadam: sayt regionini belgilash

Region — Toshkentdagi biznes uchun eng ko‘p unutiladigan sozlama. Yandex «geobog‘liq» so‘rovlarda (masalan, «konditsioner ta’mirlash», «stomatologiya yaqinida» yoki ularning ruscha variantlari) foydalanuvchiga uning hududiga tegishli saytlarni ko‘proq ko‘rsatadi. [Yandex yordamiga ko‘ra](https://yandex.ru/support/webmaster/ru/site-geography/site-region), regionni Vebmasterda belgilash yoki Yandex Biznes kartochkasi orqali berish mumkin, keyin uni moderator tekshiradi.

Qaysi regionni tanlash:

- Toshkentda xizmat ko‘rsatsangiz — Toshkent;
- butun mamlakat bo‘ylab yetkazib bersangiz — O‘zbekiston;
- har bir shahar uchun alohida subdomen bo‘lsa — har biriga o‘z regioni.

Moderatsiyadan o‘tish uchun saytda manzil va telefon ko‘rinib turishi kerak, odatda «Kontaktlar» sahifasida. Region sayt boshqa hududlarda chiqmasligini anglatmaydi — Yandex buni alohida ta’kidlaydi. Region shunchaki o‘z shahringizdagi geobog‘liq qidiruvda yordam beradi. Yandex Xaritalardagi kartochka bilan bog‘liqligi haqida — [Yandex Xaritalarda ko‘tarilish](/blog/yandex-xaritalarda-kotarilish/).

## 3-qadam: sitemap va robots.txt

Sitemap — robotga «mana bu sahifalarim bor» deb aytadigan ro‘yxat. Uni Vebmasterning Indeksatsiya bo‘limidagi sitemap fayllari sahifasiga qo‘shasiz yoki robots.txt’da Sitemap direktivasi bilan ko‘rsatasiz. [Yandex yozishicha](https://yandex.ru/support/webmaster/ru/indexing-options/sitemap), qo‘shilgan fayl navbatga tushadi va robot uni ikki hafta ichida yuklaydi. Fayl holati quyidagicha bo‘lishi mumkin:

| Holat | Ma’nosi | Nima qilish |
|---|---|---|
| OK | Fayl to‘g‘ri, yuklangan | Hech narsa, faqat sanani kuzating |
| Redirekt | Manzil boshqa joyga yo‘naltiradi | To‘g‘ridan-to‘g‘ri manzilni bering |
| Xato | Fayl formati buzilgan | Xato tafsilotini ochib, dasturchiga bering |
| Indekslanmagan | Server 200 dan boshqa kod qaytaradi yoki robots.txt yopib qo‘ygan | Faylni brauzerda ochib, robots.txt’ni tekshiring |

Sitemap’ni o‘zgartirsangiz, uni o‘chirib qayta qo‘shish shart emas — robot faylni o‘zi muntazam tekshiradi. Sitemap’ga nimani kiritish kerakligi — [sitemap.xml haqidagi maqolada](/blog/sitemap-xml/).

## 4-qadam: indeksatsiya va qayta aylanish

«Qidiruvdagi sahifalar» hisobotida nechta sahifa qidiruvda borligi, qaysilari qo‘shilgani va qaysilari chiqarilgani hamda sababi ko‘rinadi. Eng ko‘p uchraydigan sabablar: dubl sahifa, 404, redirekt, robots.txt orqali yopilgan yoki «sifatsiz» deb topilgan sahifa.

Yangi xizmat sahifasini qo‘shgan bo‘lsangiz, qayta aylanish (reindex) vositasiga uning manzilini yuboring. [Yandex yordamiga ko‘ra](https://yandex.ru/support/webmaster/ru/robot-workings/site-reindex), navbatdagi sahifani robot uch kundan ko‘p bo‘lmagan muddatda ziyorat qiladi, yuborish soni esa kunlik limit bilan cheklangan. Shuning uchun limitni har bir mayda tahrirga emas, muhim sahifalarga sarflang. robots.txt va sitemap fayllarini bu vositaga yuborish kerak emas.

Nima uchun sahifa umuman qidiruvga chiqmasligi mumkinligi — [sayt indeksatsiyasi](/blog/sayt-indeksatsiyasi/) maqolasida batafsil.

## 5-qadam: qidiruv so‘rovlari hisoboti

Bu Vebmasterning eng foydali qismi. U saytingiz qaysi so‘rovlarda ko‘ringanini, ko‘rsatishlar, kliklar, CTR va o‘rtacha pozitsiyani beradi. Ikki muhim nuance: [Yandex yordamida](https://yandex.ru/support/webmaster/ru/service/queries-analytic) yozilishicha, Vebmaster faqat 50-pozitsiyagacha bo‘lgan ko‘rsatish va kliklarni hisobga oladi, ma’lumotlar esa Wordstat va Metrika raqamlaridan farq qilishi mumkin. Ya’ni bu hisobot talabning to‘liq hajmi emas, saytingizning qidiruvdagi «vitrinasi».

### Hisoblash misoli (shartli misol)

Konditsioner ta’mirlash xizmati sayti, bir oylik ma’lumot:

| So‘rov | Ko‘rsatish | Klik | CTR | O‘rtacha pozitsiya |
|---|---|---|---|---|
| konditsioner ta’mirlash toshkent (ruscha) | 2 400 | 36 | 1,5% | 8,2 |
| konditsionerga freon quyish (ruscha) | 1 100 | 66 | 6,0% | 3,1 |
| konditsioner ta’mirlash | 300 | 15 | 5,0% | 4,0 |

Birinchi so‘rovda ko‘rsatish ko‘p, lekin CTR past va pozitsiya 8 atrofida — birinchi sahifaning pastki qismi. Agar sahifani kuchaytirib (sarlavhada aniq xizmat va shahar, narx «dan», kafolat, savol-javob) pozitsiyani 3–4 ga ko‘tarsak va CTR 5% bo‘lsa: 2 400 × 5% = 120 klik, ya’ni qo‘shimcha 84 ta tashrif. Saytga kelganlarning 8% murojaat qilsa, bu oyiga taxminan 7 ta qo‘shimcha ariza. Shu tarzda qaysi sahifani birinchi bo‘lib yaxshilash kerakligini raqam bilan tanlaysiz.

Qoida: avval «ko‘rsatish ko‘p, pozitsiya 5–15, CTR past» so‘rovlarni ko‘ring — ular eng arzon o‘sish nuqtasi. O‘zbek tilidagi so‘rovlar lotin va kirillda alohida chiqishini ham hisobga oling — [qidiruvda o‘zbek tili](/blog/lotin-kirill-qidiruv/).

## 6-qadam: diagnostika va bildirishnomalar

Yandex har kuni saytni tekshiradi va topilgan muammolarni diagnostika bo‘limida «xatolar» va «tavsiyalar»ga ajratib ko‘rsatadi. Eng xavflisi — xavfsizlik va qoidabuzarlik haqidagi xabarlar: [Yandex ta’kidlashicha](https://yandex.ru/support/webmaster/ru/service/site-diagnostics), ular butun saytning pozitsiyasiga ta’sir qilishi mumkin. Bildirishnomalarga obuna bo‘ling — xabar pochtangizga kelsin, siz panelni haftalab ochmasangiz ham.

Tipik diagnostika xabarlari: bosh sahifa ochilmayapti, sitemap’da xato, sahifalarda title yoki description yo‘q, saytda dubl sahifalar ko‘p, sayt sekin javob beryapti.

## Oylik tekshiruv: 20 daqiqalik tartib

| Nima tekshiriladi | Qayerda | Qachon harakat qilish kerak |
|---|---|---|
| Diagnostika xatolari | Diagnostika | Har qanday yangi kritik xato — shu hafta tuzatish |
| Xavfsizlik va qoidabuzarlik | Diagnostika ichida | Har qanday xabar — darhol |
| Qidiruvdagi sahifalar soni | Indeksatsiya | Oyiga 10% dan ortiq kamaysa — sababini ochish |
| Chiqarilgan sahifalar sababi | Indeksatsiya | Muhim xizmat sahifasi chiqib ketgan bo‘lsa |
| Sitemap holati | Sitemap fayllari | OK bo‘lmasa |
| Asosiy 10–20 so‘rov | Qidiruv so‘rovlari | Pozitsiya 3+ pog‘ona tushsa yoki CTR yarmiga kamaysa |
| Sayt regioni | Region sozlamasi | Ko‘chish yoki yangi filialdan keyin |

Raqamlarni bir jadvalga yozib boring: oy, sahifalar soni, kliklar, top-10 dagi so‘rovlar soni. Uch oydan keyin tendensiya ko‘rinadi va «SEO ishlayaptimi?» degan savolga his bilan emas, raqam bilan javob berasiz. Saytga kelgandan keyingi xatti-harakatni [Yandex Metrika](/blog/yandex-metrika-sozlash/) ko‘rsatadi — ikkalasini birga o‘qing.

## Ko‘p uchraydigan xatolar

- **Saytning ikki versiyasi**: http va https yoki www va www’siz — ikkalasi ham ochiladi va redirekt yo‘q. Robot ularni dubl deb ko‘radi.
- **Region belgilanmagan**: Toshkentdagi klinika sayti «umumiy» sayt sifatida raqobatlashadi.
- **Ishlab chiqish paytidagi yopiq robots.txt** sayt ishga tushgandan keyin ham qolib ketadi — butun sayt qidiruvdan tushadi.
- **IKS’ga qarab xulosa chiqarish**: bu ko‘rsatkich nimani bildirishi — [domen reytingi afsonalari](/blog/domen-reytingi-afsonalari/). Asosiy o‘lchov — kliklar va arizalar.
- **Vebmasterni bir marta ulab, unutish**: xatolar oylab to‘planadi, buni faqat pozitsiyalar tushganda bilib qolasiz.

## Savol-javob

### Saytim faqat o‘zbek tilida bo‘lsa, Yandex Vebmaster kerakmi?

Ha, lekin ustuvorligi pastroq. Yandex o‘zbekcha sahifalarni ham indekslaydi va Vebmaster xatolarni bepul ko‘rsatadi. Ulash 15 daqiqa oladi, shuning uchun uni qoldirishga sabab yo‘q.

### Tasdiqlashdan keyin natija qachon ko‘rinadi?

Sitemap ikki hafta ichida yuklanadi, qidiruv so‘rovlari statistikasi esa sayt ko‘rsatila boshlagan kundan to‘planadi. Birinchi xulosalarni bir oydan keyin, tendensiyani uch oydan keyin chiqarish mumkin.

### Regionni Toshkent qilib qo‘ysam, Samarqanddagi mijozlar meni topmaydimi?

Yandex yordamiga ko‘ra, region saytni boshqa hududlar natijalaridan chiqarib tashlamaydi. Agar siz bir necha shaharda ishlasangiz, har bir shahar uchun manzil va telefon bilan alohida sahifa qiling.

### Vebmaster va Metrika’ning farqi nima?

Vebmaster sayt qidiruvda qanday ko‘rinishini (so‘rov, pozitsiya, klik) ko‘rsatadi, Metrika esa saytga kirgandan keyin odam nima qilganini (sahifalar, maqsadlar, arizalar). Biri qidiruvdagi vitrina, ikkinchisi do‘kon ichi.

## Xulosa

Yandex Vebmaster — bepul, lekin intizom talab qiladigan vosita: bir marta to‘g‘ri sozlang (tasdiqlash, region, sitemap), keyin oyiga 20 daqiqa ajratib, xatolar va so‘rovlarni tekshiring. Eng katta foyda «ko‘rsatish ko‘p, CTR past» so‘rovlardan keladi. Saytingiz Yandex va Google’da qanday ko‘rinayotganini bilmoqchi bo‘lsangiz, Level Marketing’dan bepul audit so‘rang — qayerdan boshlash kerakligini aniq ko‘rsatamiz.

## Shu mavzuda yana

- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
- [Sitemap.xml nima: sayt xaritasini to‘g‘ri tuzish va yuborish](/blog/sitemap-xml/)
- [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/)
