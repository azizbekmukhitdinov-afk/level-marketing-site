---
title: Bolt.new nima: brauzerda AI bilan ilova yasash, tokenlar
description: Bolt.new nima, tariflari va tokenlar (2026-yil dekabr holatiga), kalkulyator va mini-CRM prototipi qanday yasaladi, xavfsizlik va chegaralar: biznes uchun amaliy qo‘llanma.
date: 2026-12-10
slug: bolt-new-biznes-uchun
type: article
tags: bolt new, ai ilova yasash, prototip, tokenlar, kodsiz
key: bolt-new-biznes-uchun
rubric: biznes
---
Bolt.new — bu brauzerning o‘zida ishlaydigan AI quruvchi: siz oddiy tilda yozasiz, u sayt yoki ilova kodini yaratadi, bazani ulaydi va nashr qiladi. Dasturni kompyuterga o‘rnatish shart emas. Biznes uchun u asosan tez prototip, kalkulyator va ichki jadval-panel yasashda foydali.

## Bolt.new nima va nimalar yasaydi

Bolt’ning rasmiy yordam markazi uni “veb-sayt va ilovalar quruvchisi” deb ta’riflaydi: marketing saytlari, portfoliolar, onlayn do‘konlar, dashbordlar va ichki vositalar, shuningdek taqdimotlar (Bolt Slides). Tayyor loyihani jonli saytga chiqarish va o‘zingizdagi domenni ulash mumkin ([yordam markazi](https://support.bolt.new/)).

Ma’lumot saqlash uchun Bolt Database bor; Bolt Cloud esa hosting, baza va domenlarni birlashtiradi. Supabase’ni ulash ham mumkin, lekin bu Pro yoki Teams tarifini talab qiladi (hujjat: [Supabase integratsiyasi](https://support.bolt.new/integrations/supabase)).

Eslatma: bu mahsulotlar tez o‘zgaradi. Quyidagi tavsiflar 2026-yil dekabr holatiga, har qanday qaror oldidan rasmiy sahifani qayta o‘qing.

## Bolt.new tariflari va tokenlar (2026-yil dekabr)

Bolt’da to‘lov “token”lar orqali: har bir prompt va AI harakati token sarflaydi. Rasmiy narxlar sahifasidan ([bolt.new/pricing](https://bolt.new/pricing)):

| Tarif | Narxi (oyiga) | Tokenlar | Asosiy imkoniyatlar |
|---|---|---|---|
| Free | $0 | oyiga 1 mln; kuniga 300 ming (taxminan 3 ta prompt) | ochiq va yopiq loyihalar, hosting; maxsus domen yo‘q; 10 MB gacha fayl |
| Pro | $25 | oyiga 10 mln, qoldig‘i keyingi oyga o‘tadi; kunlik cheklov yo‘q | maxsus domen, Bolt belgisi olib tashlanadi, ma’lumot omborlash uchun SOC 2 Type II, ulagichlar |
| Teams | $30 (bir o‘rinli) | har o‘ringa 10 mln | Pro + jamoa boshqaruvi, markazlashgan hisob, SSO |
| Enterprise | kelishuv | foydalanish bo‘yicha | audit jurnali, alohida infratuzilma |

Free tarifdagi kunlik 300 ming token bir-ikki katta prompt bilan tugaydi, shuning uchun u “sinab ko‘rish” uchun, ishlash uchun emas. Taxminiy hisob: Pro $25 ≈ 310 000 so‘m (kursni yangilang).

## O‘zbekistonda ishlaydimi va o‘zbek tilida

Rasmiy sahifalarda qo‘llab-quvvatlanadigan mamlakatlar ro‘yxati topilmadi, O‘zbekiston haqida ham hech narsa yozilmagan. Ishlashini va’da qilmaymiz: Free tarifda ro‘yxatdan o‘tib sinang, to‘lov uchun xalqaro karta kerakligini ham oldindan aniqlang.

Interfeys va yordam inglizcha. Promptni o‘zbekcha yozsa bo‘ladi, lekin natijadagi matnni o‘zingiz tekshiring: qo‘shimchalar va o‘, g‘ harflari ba’zan buziladi. Yaxshi usul — tuzilmani inglizcha, tayyor matnni o‘zbekcha berish.

## Bolt.new bilan biznes uchun 3 ta prototip

### 1. Narx kalkulyatori

Prompt: “Toshkentdagi ofis remonti kompaniyasi uchun kalkulyator: maydon (m²), remont turi (kosmetik, kapital, dizayn), muddat. Narx = maydon × tarif; tariflar jadvalda. Natijadan keyin ism va telefon formasi.” Kalkulyator mijozga raqam beradi, siz esa telefon olasiz. Raqamni kodga qotirib qo‘yishdan ko‘ra, tariflarni alohida jadvalda saqlashni so‘rang — keyin narx o‘zgarganda kodni emas, jadvalni tahrir qilasiz.

### 2. Mini-CRM: lidlar jadvali

“Lidlar ro‘yxati: ism, telefon, manba, holat (yangi, qo‘ng‘iroq qilindi, uchrashuv, shartnoma). Holat bo‘yicha filtr; har lidning yoniga izoh.” Bu 5–10 kishilik jamoa uchun boshlang‘ich panel bo‘lishi mumkin. Ammo lidlar haqiqiy mijoz ma’lumoti: kirish va kim nimani ko‘rishi qoidalarini o‘rnatmasdan tayyor deb hisoblamang.

### 3. Taklif (KP) generatori

“Mijoz nomi, xizmat va narxni kiritsam, PDF-ga mos chiroyli taklif sahifasi chiqsin.” Matn shablonini o‘zingiz bering; AI faqat dizayn va forma beradi.

### Shartli misol: mini-CRM qancha tejaydi

Bu shartli misol, haqiqiy natija emas. Aytaylik, kuniga 20 ta ariza keladi va menejer har birini Excel’ga qo‘lda kiritadi: 2 daqiqadan jami 40 daqiqa. Oyiga (26 kun) ≈ 17 soat. Soatiga 30 000 so‘mlik ish vaqti bilan bu ≈ 520 000 so‘m. Bolt’ning Pro tarifi (≈ 310 000 so‘m) prototip uchun to‘laydi, lekin faqat panel haqiqatan ishlasa va xatolar tuzatilgan bo‘lsa. Ariza qayerdan kelayotganini kuzatish uchun [lid nima](/blog/lid-nima/) maqolasini ko‘ring.

## Prompt navbati: tokenni tejash qoidalari

1. Avval bitta sahifa va bitta ma’lumot jadvali so‘rang, keyin boshqa narsa qo‘shing.
2. Har qadamdan so‘ng ishlayotganini tekshiring; ishlamasa, “faqat shuni tuzat” deb yozing.
3. Bir xil xatoni 3 marta tuzatib bo‘lmasa, to‘xtang: har urinish token oladi. Muammoni boshqacha tasvirlang yoki dasturchidan so‘rang.
4. Rangni, matnni, tartibni oxirida o‘zgartiring; arxitekturani esa boshida.

Ishga tushirishdan oldin [sayt dizayni chek-listi](/blog/sayt-dizayni-chek-list/) va [sayt tezligi](/blog/sayt-tezligi/) bo‘yicha o‘ting.

## Birinchi loyiha: 5 qadam

1. **Vazifani bitta jumlada yozing.** Masalan: “Remont narxini hisoblab, telefon qoldirtiradigan kalkulyator”. Bir jumlaga sig‘masa, vazifa katta: bo‘laklarga bo‘ling.
2. **Ma’lumotni tayyorlang.** Tariflar, xizmat ro‘yxati, matnlar jadvalda bo‘lsin. AI shu jadvalga tayanadi va raqamni o‘zi to‘qimaydi.
3. **Prompt bering va natijani ochib ko‘ring.** Telefonda ham tekshiring: Toshkentdagi mijozlarning aksariyati sahifani telefonda ochadi.
4. **Ssenarilarni sinang.** Kamida 5 ta qiymat kiriting, shu jumladan 0, juda katta son va bo‘sh maydon.
5. **Nashr qiling va o‘lchang.** Nechta kishi kirdi, nechtasi forma to‘ldirdi: konversiya formulasi [konversiya nima](/blog/konversiya-nima/) maqolasida.

Shu tartibda boring: prototip bir kunda tayyor bo‘ladi, lekin “ishonchli” deb hisoblash uchun bir hafta sinov kerak. Bu vaqtda Free tarifdagi kunlik limit sizni to‘xtatib qo‘yishi mumkin, shuning uchun jiddiy ish uchun Pro’ni oldindan rejalang.

## Level Marketing tajribasi: panel emas, javob tezligi daromad beradi

Biz Toshkentdagi marketing agentligimiz: 3 yil, 50 dan ortiq loyiha, Meta kabinetlarida $600 000 dan ortiq reklama byudjeti. Mini-CRM yoki kalkulyator yasash — qulay, lekin biz doim bitta narsani kuzatamiz: ariza tushgandan keyin nima bo‘ladi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma reklamalari, 2026-yil noyabrgacha): B2B va ishlab chiqarishda lid narxi taxminan $1,89, viloyatlarda $1,33, Toshkentda $2,18. B2B’da forma o‘rniga qo‘ng‘iroq tugmasi ko‘pincha yaxshiroq ishlaydi, shuning uchun kalkulyatoringizga “qo‘ng‘iroq qiling” tugmasini ham qo‘ying va ikkalasini taqqoslang. Bular reklama raqamlari, sotuv emas.

Qoidamiz oddiy: lidga 30 daqiqa ichida javob. Biz o‘z jarayonimizda shunday ishlaymiz. O‘zimizning CRM’imizda AI yordamchi qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi va savdo qo‘ng‘iroqlari sifatini tekshiradi. Shuning uchun Bolt’da yasagan panelingizga ham eslatma mantig‘ini qo‘shing: “2 soatdan beri holati o‘zgarmagan lidlar qizil”.

| Soha | Loyihalar | O‘rtacha lid narxi |
|---|---|---|
| B2B va ishlab chiqarish | 10+ | $1,89 |
| Ko‘chmas mulk va qurilish | 10+ | $2,02 |
| Mebel va interer | 20+ | $4,39 |

Kalkulyator yoki panel tayyor bo‘lsa, uni reklama bilan bog‘lash haqida [bepul audit uchun ariza qoldiring](/ariza/): lid yo‘lini boshidan oxirigacha ko‘rib chiqamiz.

## Bolt.new cheklovlari va xavfsizlik

- **Tokenlar tez tugaydi**, ayniqsa loyiha o‘sganda; murakkab tuzatishlar qimmat.
- **Xavfsizlik.** AI yaratgan kodda kirish tekshiruvi yetishmasligi mumkin. Mijoz ma’lumoti bo‘lsa, ilovani dasturchiga ko‘rsating. Bu kabi risklar [AI’ga nima topshirilmaydi](/blog/ai-ga-topshirmaslik-kerak/) maqolasida.
- **Maxfiylik.** Biz Bolt’ning ma’lumot bilan o‘qitish siyosatini rasmiy manbadan tasdiqlay olmadik: StackBlitz maxfiylik siyosatini o‘qing va kerak bo‘lsa opt-out sozlamasini tekshiring ([AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/)). Haqiqiy mijoz ro‘yxatini prototipga yuklamang.
- **Natija tekshiruvi.** AI hisobni noto‘g‘ri yozishi mumkin: kalkulyatorni 5–10 xil qiymatda qo‘lda tekshiring ([AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/)).
- **Ma’lumot yo‘qolishi.** Mavjud Bolt Database’ga Supabase’ni ulash ulanishni almashtiradi va ma’lumot yo‘qolishi mumkin, avval nusxa oling.

## Bolt, Lovable yoki v0

| Vazifa | Tanlov |
|---|---|
| Kalkulyator, jadval-panel, tez prototip | Bolt.new |
| Kirish va baza bilan suhbatdagi ilova | [Lovable](/blog/lovable-ai-biznes-uchun/) yoki Bolt |
| Interfeys va landing dizayni | [v0 by Vercel](/blog/v0-vercel-biznes-uchun/) |

Kengroq taqqoslash: [AI vositalari taqqoslash](/blog/ai-vositalari-taqqoslash/).

## Savol-javob

### Bolt.new nima?

Brauzerdagi AI quruvchi: tavsif yozasiz, u sayt yoki ilova kodini yaratib, nashr qiladi.

### Bolt.new bepulmi?

Free tarif bor: oyiga 1 mln token, kuniga 300 ming. Maxsus domen va katta hajm uchun Pro ($25 oyiga, 2026-yil dekabr holatiga).

### Bolt.new login qayerda?

Kirish rasmiy bolt.new sayti orqali. Parolni boshqa saytlarga kiritmang.

### Bolt.new bilan to‘liq sayt yasasa bo‘ladimi?

Ha, oddiy sayt va panel uchun. Lekin to‘lov, ombor yoki ko‘p foydalanuvchili tizim uchun dasturchi tekshiruvi kerak. Sayt tanlovi bo‘yicha [sayt yasash](/blog/sayt-yasash/) maqolasiga qarang.

## Xulosa

Bolt.new g‘oyani bir kunda ishlaydigan prototipga aylantiradi, lekin tokenlar, xavfsizlik va xatolar uchun javobgarlik sizda. Kichikdan boshlang, haqiqiy ma’lumotni qo‘ymang va natijani raqamlarda o‘lchang. Prototip va reklama birga ishlayaptimi — Level Marketing’ning bepul auditida ko‘rib chiqamiz.

## Shu mavzuda yana

- [Lovable AI nima: biznes uchun sayt va ilova, narxi](/blog/lovable-ai-biznes-uchun/)
- [v0 by Vercel nima: AI bilan landing va interfeys, kreditlar](/blog/v0-vercel-biznes-uchun/)
- [AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi](/blog/ai-xarajatlari/)
