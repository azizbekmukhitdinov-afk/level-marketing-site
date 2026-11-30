---
title: Alt matn nima: sayt va Instagram rasmlari uchun tavsif yozish
description: Alt matn nima va nega kerak: ko‘rish imkoni cheklangan foydalanuvchilar, Google rasm qidiruvi, yozish formulasi, fayl nomlari, mahsulot fotolari va Instagram’da alt matn.
date: 2026-11-30
slug: alt-matn
type: article
tags: alt matn, rasm SEO, sayt optimallashtirish, Instagram, qulaylik
key: alt-matn
rubric: target
---

Alt matn (alt text, alternativ matn) — bu rasmning so‘z bilan yozilgan qisqa tavsifi bo‘lib, sahifa kodida `alt` atributiga yoziladi. Uni ekranni ovoz bilan o‘qib beruvchi dastur (screen reader) foydalanuvchiga o‘qib beradi, rasm yuklanmasa brauzer uning o‘rnida ko‘rsatadi, qidiruv tizimlari esa rasmda nima borligini tushunish uchun ishlatadi. Sayt egasi uchun bu kichik maydon ikki narsani beradi: sahifa hamma uchun qulay bo‘ladi va rasmlar Google rasm qidiruvidan qo‘shimcha trafik olib keladi.

## Alt matn qanday ishlaydi

Sahifadagi rasm kodda taxminan shunday ko‘rinadi: `<img src="divan-kulrang-3-orinli.jpg" alt="Kulrang uch o‘rinli divan, mato qoplamali">`. Foydalanuvchi tavsifni odatda ko‘rmaydi, lekin uch holatda u ishga tushadi:

- **Qulaylik (accessibility).** Ko‘rish imkoni cheklangan odam sahifani screen reader bilan o‘qiydi. Alt bo‘lmasa, dastur fayl nomini yoki «rasm» so‘zini o‘qiydi — mazmun yo‘qoladi.
- **Sekin internet yoki xato.** Rasm yuklanmasa, uning o‘rnida alt matn chiqadi va odam nima bo‘lishi kerakligini tushunadi.
- **Qidiruv tizimlari.** Google o‘z [rasm SEO bo‘yicha qo‘llanmasida](https://developers.google.com/search/docs/appearance/google-images) alt matnni rasm haqida qo‘shimcha ma’lumot beruvchi eng muhim atribut deb ataydi. Google uni kompyuter ko‘rish texnologiyasi va sahifa matni bilan birga ishlatadi. Agar rasm havola bo‘lsa, alt matn havola matni (anchor) vazifasini ham bajaradi.

Ya’ni alt matn — «SEO uchun kalit so‘z qo‘yiladigan joy» emas, balki rasmni ko‘ra olmaydigan odam va robot uchun tarjima. Saytni qidiruvda ko‘tarishning umumiy mantiqi haqida — [SEO nima](/blog/seo-nima/) maqolasida.

## Yaxshi alt matn qanday yoziladi

Oddiy qoida: rasmni telefonda do‘stingizga ta’riflayotgandek yozing — u rasmni ko‘rmayapti, lekin sahifa nima haqida ekanini tushunishi kerak.

**Formula:** nima + muhim belgi (rang, material, o‘lcham, joy) + kontekst (agar sahifa uchun kerak bo‘lsa).

Google qo‘llanmasidagi misol mantig‘i bo‘yicha taqqoslaymiz (bizning misollar):

| Variant | Baho | Nega |
|---|---|---|
| alt yo‘q | Yomon | Robot ham, odam ham rasm mazmunini bilmaydi |
| `alt="divan divanlar divan Toshkent arzon divan"` | Yomon | Kalit so‘zlar to‘plami — Google buni spam deb hisoblashi mumkin |
| `alt="divan"` | O‘rtacha | To‘g‘ri, lekin hech narsani farqlamaydi |
| `alt="Kulrang uch o‘rinli divan, velur qoplamali, yog‘och oyoqlari bilan"` | Yaxshi | Aniq, foydali, sahifa mavzusiga mos |

Kalit so‘zlarni tiqishtirish haqida Google ochiq ogohlantiradi: bu foydalanuvchi tajribasini buzadi va sayt spam sifatida ko‘rilishiga olib kelishi mumkin.

### Qaysi rasmga qanday alt kerak

W3C’ning [alt matn qaror daraxti](https://www.w3.org/WAI/tutorials/images/decision-tree/) bo‘yicha qisqacha:

- **Bezak rasmlari** (fon naqshi, ajratuvchi chiziq, hech narsa bildirmaydigan ikonka) — bo‘sh alt: `alt=""`. Shunda screen reader ularni o‘tkazib yuboradi.
- **Funksional rasm** (havola yoki tugma bo‘lib turgan rasm, masalan, Telegram logotipi-havola) — alt harakatni bildiradi: «Telegram’da yozish».
- **Matnli rasm** (banner ichida aksiya yozuvi) — agar shu matn sahifada boshqa joyda bo‘lmasa, uni alt’ga yozing.
- **Murakkab rasm** (grafik, narxlar jadvali surati) — alt qisqa, to‘liq ma’lumot esa sahifa matnida.

### Uzunlik

Qat’iy limit yo‘q, lekin amaliy qoida — bir jumla, taxminan 5–15 so‘z. Uzun tavsif kerak bo‘lsa, u alt’ga emas, rasm ostidagi izohga yoki matnga yoziladi. «Rasm», «foto» so‘zlari bilan boshlash shart emas — screen reader baribir bu rasm ekanini aytadi.

## Fayl nomi va rasm atrofidagi matn

Alt matn yolg‘iz ishlamaydi. Google qo‘llanmasiga ko‘ra, fayl nomi ham rasm mavzusi haqida «juda yengil ishora» beradi: `IMG00023.JPG` o‘rniga `qora-mushukcha.jpg` kabi qisqa, tavsiflovchi nom yaxshiroq. Lotin bo‘lmagan belgilar uchun URL kodlash qoidalariga rioya qilish kerak, shuning uchun o‘zbekcha fayl nomlarini lotin harflarida va defis bilan yozish qulay: `bolalar-krovati-oq.jpg`.

Google rasm mavzusini sahifadagi boshqa matndan ham oladi: sarlavha, rasm izohi, yaqin turgan matn. Shu sabab rasmni mavzuga mos sahifaga, tegishli matn yoniga qo‘ying. Bitta rasm saytning bir necha joyida ishlatilsa, bir xil URL’dan foydalaning.

O‘zbek va rus tilidagi sahifalarda alt matn ham sahifa tilida bo‘lishi kerak: ruscha sahifada — ruscha, o‘zbekcha sahifada — o‘zbekcha. Qidiruvda lotin va kirill yozuvi qanday ishlashi haqida — [Qidiruvda o‘zbek tili: lotin, kirill va rus so‘rovlari](/blog/lotin-kirill-qidiruv/).

## Mahsulot fotolari uchun alt matn

Onlayn do‘konda rasmlar ko‘p va ular bir-biriga o‘xshaydi. Bu yerda alt matn mahsulotlarni farqlashi kerak.

**Shartli misol.** Toshkentdagi mebel do‘koni saytida 120 ta mahsulot, har birida 4–6 ta foto, jami 600 ga yaqin rasm. Hamma rasmlarda `alt="mebel"` yoki umuman alt yo‘q. Tuzatish rejasi:

- **1.** Mahsulot kartochkasidagi asosiy fotoga: «Model nomi + tur + rang + material». Masalan: «Oslo kulrang uch o‘rinli divan, velur».
- **2.** Qo‘shimcha fotolarga — burchak yoki detal: «Oslo divani yon tomondan», «Oslo divani yog‘och oyog‘i yaqindan».
- **3.** Interyer fotosiga: «Oslo divani yorug‘ mehmonxona interyerida».
- **4.** Shablon: CMS’da alt maydonini mahsulot nomi + rang maydonlaridan avtomatik to‘ldirish, keyin asosiy 30 ta mahsulotni qo‘lda tekshirish.

Vaqt hisobi (shartli): shablonni sozlash 2–3 soat, 30 ta asosiy mahsulotni qo‘lda yozish — yana 2 soat. Ya’ni bir ish kunida butun katalog alt matnga ega bo‘ladi. Natijani 2–3 oydan keyin Search Console’da rasm qidiruvidagi bosishlar bo‘yicha taqqoslash mumkin — qanday qilishni pastda ko‘rsatamiz.

AI bilan tayyorlangan mahsulot fotolari ham xuddi shunday tavsifga muhtoj — [AI bilan mahsulot fotosi: studiyasiz katalog](/blog/ai-mahsulot-fotosi/). Marketpleys kartochkalarida esa rasm va tavsif qoidalari platformaning o‘zida belgilanadi — [Uzum Market kartochkasi AI bilan](/blog/uzum-kartochka-ai/).

## Instagram’da alt matn

Instagram’da ham alt matn bor. [Instagram yordam markazi](https://help.instagram.com/503708446705527) bo‘yicha, post joylashda filtrdan keyin «Kengaytirilgan sozlamalar» (Advanced settings) bo‘limiga kirib, alt matn yozish bandini tanlash mumkin. Agar o‘zingiz yozmasangiz, Instagram obyektlarni tanish texnologiyasi bilan avtomatik tavsif yaratadi, lekin uni o‘z matningiz bilan almashtirish mumkin. Menyu nomlari ilova versiyasiga qarab o‘zgarishi mumkin, shuning uchun joriy yo‘lni yordam markazida tekshiring.

Biznes uchun amaliy qoidalar:

- Avtomatik tavsif ko‘pincha «1 kishi, ichki makon» kabi umumiy bo‘ladi. Mahsulot postlarida o‘zingiz yozing: «Qizil atlas ko‘ylak, uzun yeng, manekenda».
- Karuselda har bir rasmga alohida tavsif yozish mumkin — faqat birinchisiga emas.
- Alt matnni xeshteg yoki kalit so‘zlar ro‘yxatiga aylantirmang. U rasmni ta’riflashi kerak.
- Rasm ichida matn bo‘lsa (narx, aksiya shartlari), o‘sha matnni alt’ga ham yozing — screen reader rasmni «o‘qiy olmaydi».

Alt matn Instagram qamrovini to‘g‘ridan-to‘g‘ri oshiradi degan rasmiy tasdiq yo‘q. Uni qamrov hiylasi emas, qulaylik va kontent tavsifining bir qismi sifatida ko‘ring.

## Amalda qanday tekshirish kerak

| Vosita | Nimani ko‘rasiz |
|---|---|
| Brauzer (sichqoncha o‘ng tugmasi → «Kodni ko‘rish» yoki «Inspect») | Har bir rasmning `alt` atributi bor-yo‘qligi va mazmuni |
| PageSpeed Insights, «Accessibility» bo‘limi | Alt atributi bo‘lmagan rasmlar ro‘yxati |
| Google Search Console, «Samaradorlik» hisoboti, qidiruv turi «Rasm» | Rasm qidiruvidan kelgan ko‘rsatishlar va bosishlar |
| Yandex Webmaster | Sahifalar indekslanishi va qidiruv so‘rovlari |
| Google Sheets | Rasm URL — sahifa — alt — holat jadvali, audit uchun |

Search Console bilan ishlash bo‘yicha batafsil — [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/).

### Qaror qoidalari

- Rasm ma’lumot beradimi? Ha — mazmunli alt. Yo‘q (bezak) — `alt=""`.
- Rasm havola yoki tugmami? Alt — harakat yoki manzil.
- Rasmda matn bormi va u boshqa joyda yo‘qmi? Matnni alt’ga yozing.
- Alt’ni ovoz chiqarib o‘qing: tabiiy jumla bo‘lsa — yaxshi, kalit so‘zlar ro‘yxatiga o‘xshasa — qayta yozing.

## Ko‘p uchraydigan xatolar va afsonalar

- **«Alt — kalit so‘z joyi».** Yo‘q. Kalit so‘z tabiiy tushsa yaxshi, lekin tiqishtirish zarar qiladi.
- **Barcha rasmlarga bir xil alt.** 40 ta mahsulotda «Bizning mahsulot» — bu altsiz bilan deyarli teng.
- **Bezak rasmlarga uzun tavsif.** Screen reader foydalanuvchisi har bir chiziq va fon haqida eshitishga majbur bo‘ladi.
- **Konstruktor fayl nomini avtomatik alt qiladi.** «IMG_4587» kabi alt ko‘pincha sayt konstruktorlarida uchraydi. Saytni topshirib olishda buni tekshiring — [Biznes uchun sayt yasash](/blog/sayt-yasash/).
- **«Alt matn bilan sayt birinchi o‘ringa chiqadi».** Alt — ko‘p signallardan biri. U sahifa mazmuni, tezlik va havolalar o‘rnini bosmaydi.

## Savol-javob

### Alt matn va title atributi bir xil narsami?

Yo‘q. `title` — sichqonchani rasm ustiga olib borganda chiqadigan qalqib chiquvchi yozuv, uni ko‘pchilik ko‘rmaydi va screen reader’lar uni har doim o‘qimaydi. Asosiy tavsif uchun `alt` ishlatiladi.

### Logotipga qanday alt yoziladi?

Kompaniya nomi: «Level Marketing». Agar logotip bosh sahifaga havola bo‘lsa, «Level Marketing — bosh sahifa» deb yozish mumkin. «Logotip» so‘zini qo‘shish shart emas.

### Alt matnni qaysi tilda yozish kerak?

Sahifa tilida. Uch tilli saytda har bir til versiyasida rasm tavsifi o‘sha tilda bo‘lishi kerak.

### Eski 1000 ta rasmni nima qilish kerak?

Hammasini birdan emas. Avval trafik olib keladigan sahifalar va asosiy mahsulotlar, keyin qolganlarini shablon orqali. Bezak rasmlarga `alt=""` qo‘yish ham ish.

## Xulosa

Alt matn — kichik, lekin bepul imkoniyat: sayt ko‘rish imkoni cheklangan odamlar uchun ochiq bo‘ladi, qidiruv tizimlari rasmlarni yaxshiroq tushunadi, mahsulot fotolari rasm qidiruvidan qo‘shimcha trafik olishi mumkin. Formula oddiy: nima, qanday, qayerda — kalit so‘z to‘plamisiz. Saytingiz rasmlari va SEO holatini tekshirib, qayerdan boshlash kerakligini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/)
- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
- [AI bilan mahsulot fotosi: studiyasiz katalog](/blog/ai-mahsulot-fotosi/)
