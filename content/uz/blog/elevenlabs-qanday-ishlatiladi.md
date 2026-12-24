---
title: ElevenLabs qanday ishlatiladi: ovoz, urg‘u va klonlash
description: ElevenLabs qanday ishlatiladi: ro‘yxatdan o‘tish, ovoz va model tanlash, urg‘u va raqamlar, yuklab olish, ovoz klonlash, obunani bekor qilish va so‘mda hisob.
date: 2026-12-24
slug: elevenlabs-qanday-ishlatiladi
type: article
tags: ElevenLabs, matndan ovoz, neyroset, ovoz klonlash, qo‘llanma
key: elevenlabs-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

ElevenLabs’dan foydalanish uchun [elevenlabs.io](https://elevenlabs.io) saytida Google, Apple yoki email orqali ro‘yxatdan o‘ting, Text to Speech bo‘limini oching, matnni qo‘ying, ovoz va modelni tanlab, Generate tugmasini bosing. Tayyor audio yuklab olinadi. Bepul tarifda oyiga 10 000 kredit bor, reklama uchun pullik tarif kerak.

Bu Level Marketing agentligining mustaqil qo‘llanmasi, ElevenLabs sahifasi emas. Parol va kod so‘ramaymiz. Tugma nomlari, tariflar va qoidalar 2026-yil dekabr holatiga rasmiy yordam sahifalaridan tekshirilgan; interfeys ingliz tilida va o‘zgarishi mumkin.

## ElevenLabs qaysi davlatlarda ishlamaydi

Boshlashdan oldin shuni bilib qo‘ying. [Rasmiy yordam sahifasida](https://elevenlabs.io/docs/help-center/legal/do-you-restrict-access-to-the-service-and-platform-for-any-specific-countries) cheklangan hududlar aniq sanab o‘tilgan: Rossiya, Belarus, Kuba, Eron, Shimoliy Koreya, Suriya, Qrim, Donetsk va Lugansk viloyatlari. O‘zbekiston ro‘yxatda yo‘q, lekin boshqa qo‘llab-quvvatlanmaydigan hududlarda ham kirish bo‘lmasligi mumkinligi va IP manzilingiz cheklangan hudud bilan bog‘lansa, bloklanishi mumkinligi yozilgan.

Amalda:

- O‘zbekistonda turib sayt ochilmasa va buni xato deb o‘ylasangiz, support@elevenlabs.io manziliga yozing;
- ro‘yxatdagi davlatda bo‘lsangiz, xizmat rasman yopiq. Cheklovni aylanib o‘tishni maslahat bermaymiz: akkaunt va to‘langan qoldiqni yo‘qotishingiz mumkin.

## Kirish va ro‘yxatdan o‘tish

1. elevenlabs.io manzilini o‘zingiz yozing, begona xabardagi havolaga kirmang.
2. Sign up tugmasini bosing (akkaunt bor bo‘lsa — Log in).
3. Google, Apple yoki email va parolni tanlang. GitHub va Facebook orqali kirish [endi ishlamaydi](https://elevenlabs.io/docs/help-center/account/general/can-i-still-log-in-using-github-or-facebook).
4. Email bilan ro‘yxatdan o‘tsangiz, xatdagi tasdiqlash havolasini bosing. Kelmasa, «Spam»ni tekshiring. Google yoki Apple orqali kirganda tasdiqlash shart emas ([yordam](https://elevenlabs.io/docs/help-center/account/general/why-am-i-not-receiving-a-verification-email)).

Ikki narsani yodda tuting. Bitta odam va IP uchun faqat bitta bepul akkaunt beriladi, Google bilan kirgan akkauntning emailini keyin almashtirib bo‘lmaydi. Shuning uchun ish akkauntini xodimning shaxsiy pochtasiga emas, kompaniya pochtasiga oching.

## Birinchi ovozlashtirish: qadamma-qadam

[Qo‘llanmadagi](https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech) tartib:

1. Chap menyudan **Text to Speech** bo‘limini oching.
2. Matnni maydonga qo‘ying. Saytda bitta generatsiyaga Eleven v4’da 100 000, qolgan modellarda 5 000 belgigacha sig‘adi.
3. Pastki chap qismda **ovozni** tanlang.
4. **Modelni** tanlang.
5. Boshida sozlamalarga tegmang.
6. **Generate speech** tugmasini bosing.
7. Tinglang va yuklab oling.

### Ovozni qanday tanlash kerak

Natijaga eng ko‘p ovoz ta’sir qiladi, keyin model, keyin sozlamalar — bu xizmatning o‘z tavsiyasi. Matn tilida o‘rgatilgan ovozni oling: begona ovoz o‘zbekcha yoki ruscha matnni aksent bilan o‘qiydi. Saytda tilni qo‘lda tanlab bo‘lmaydi, xizmat uni matndan aniqlaydi, shuning uchun bitta bo‘lakka o‘zbek va rus matnini aralashtirmang.

### Qaysi modelni olish kerak

| Vazifa | Model | Sababi |
|---|---|---|
| O‘zbekcha matn | Eleven v4 (yoki v3) | [o‘zbek tili](https://elevenlabs.io/docs/help-center/other/what-languages-do-you-support) shu oilalarda ko‘rsatilgan |
| Hissiyotli ruscha rolik | Eleven v4 | eng yangi va ifodali |
| Uzun, bir ohangdagi diktor matni | Multilingual v2 | barqaror, lekin o‘zbek tili yo‘q |
| API orqali tez qoralama | Flash v2.5 | tezroq va API’da arzonroq |

Ikkilansangiz, v4 dan boshlang: xizmat o‘zi shu modelga o‘tishni maslahat beradi.

### Bilish kerak bo‘lgan sozlamalar

- **Stability** — qiymat past bo‘lsa, ovoz hissiyotli va kutilmagan, yuqori bo‘lsa, bir tekis. Qo‘llanmadagi mo‘ljal: taxminan 50.
- **Similarity** — asl ovozga yaqinlik, taxminan 75. Sifatsiz yozuvda yuqori qiymat shovqinni ham takrorlaydi.
- **Speed** — 0,7 dan 1,2 gacha (v3 modelida yo‘q).
- **Style exaggeration** — 0 da qoldiring.

Bir xil matnni ikki marta generatsiya qilsangiz, natija aynan bir xil chiqmaydi: model tasodifiylik bilan ishlaydi.

## Urg‘u qo‘yish va raqamlarni to‘g‘ri o‘qitish

Alohida «urg‘u» tugmasi yo‘q. [Yordam sahifasidagi](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-can-i-force-a-certain-pronunciation-of-a-word-or-name) usullar:

1. **Eshitilishicha yozing.** Katta harf tovushni ajratadi, chiziqcha va tutuq belgisi ham yordam beradi.
2. **Eleven v4 va v3’da IPA.** Transkripsiya qiya chiziqlar ichiga yoziladi, masalan `"/ˈzamək/"`. Natija ovozga bog‘liq, albatta tinglab tekshiring.
3. **Jamoa lug‘ati.** Brend nomi qanday o‘qilishi kerakligini bir marta yozib qo‘ying va hammasi shu yozuvdan foydalansin.

O‘zbekcha matnda o‘ va g‘ harflari qanday chiqishini alohida tekshiring. Raqam, sana va qisqartmalarni so‘z bilan yozing: «100$» o‘rniga «yuz dollar». [Yordam sahifasi](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/why-are-numbers-dates-symbols-and-acronyms-not-properly-pronounced-or-spoken-in-the-correct-language) tushuntirishicha, raqamlar har tilda har xil o‘qiladi.

Pauza uchun v3 va v4’da break tegi ishlamaydi: tinish belgisi va yangi qator ishlating.

### Rolik matni uchun shablon

Generatsiyadan oldin to‘ldiring:

```
Rolik nomi: ______
Bitta blokda bitta til: o‘zbek / rus
Hook (birinchi gap, 12 so‘zgacha): ______
Foyda (2 gap): ______
Isbot (1 gap, faqat ko‘rsata oladiganingiz): ______
Chaqiriq (havola yoki ariza formasi): ______
Raqamlar so‘z bilan: narx ______, muddat ______
Brend nomining o‘qilishi: ______
Shubhali so‘zlar (quloq bilan tekshirish): ______
```

### To‘ldirilgan namuna: mebel ustaxonasi

Shartli misol, haqiqiy mijoz emas:

- Hook: «Bir yildan keyin ham g‘ijirlamaydigan shkaf».
- Foyda: «O‘lchovni bepul olamiz. O‘n to‘rt kunda yasab beramiz».
- Isbot: «Furnituraning o‘zini buyurtmadan oldin ko‘rsatamiz».
- Chaqiriq: «Havola orqali ariza qoldiring».

Gaplar qisqa, raqamlar so‘z bilan. Matn taxminan 200 belgi, 12–15 soniyada o‘qiladi: uch xil ovozni deyarli bepul sinab ko‘rishga imkon beradi.

## Audioni yuklab olish

Generatsiyadan so‘ng pastki o‘ng burchakdagi yuklash tugmasini bosing. Eski fayllar tarixda: Text to Speech → o‘ngdagi History yorlig‘i (tor ekranda Generate speech ustidagi tarix belgisi). MP3 (128 kbit/s) va WAV bor, Advanced ichida MP3 192 va 256, M4A, FLAC ([yordam](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-i-download-generated-files-from-text-to-speech)). Trekni CapCut kabi montaj dasturida video ustiga qo‘ying. Telefon ilovasi haqida: [ElevenLabs yuklab olish](/blog/elevenlabs-yuklab-olish/).

## Level Marketing tajribasi: ovozni birinchi gapdan keyin tanlaymiz

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis bor, video va target ham shular ichida. O‘zimizning taxminan 3 000 ta reklama videomizni matnga aylantirib, hook, ushlab qolish va lid narxini solishtirganmiz, Reels’ni 48 soatda tayyorlaymiz. Shu tajribadan maslahat: vaqtni ovoz tanlashga emas, matnga sarflang.

ElevenLabs bilan ishlashda shunday tartibni tavsiya qilamiz:

1. Bitta rolik uchun uch xil birinchi gap yozing.
2. Uchalasini bir ovozda ovozlashtiring: kredit kam ketadi, farq darrov eshitiladi.
3. Telefonda, quloqchinsiz, shovqinli joyda tinglang — xaridor ham shunday eshitadi.
4. Shundan keyingina butun matnni ovozlashtirib montaj qiling.

Nisha bo‘yicha lid narxini ham hisobga oling. Reklama kabinetlarimizdagi lid-formalar bo‘yicha o‘rtacha lid narxi: ta’limda $1,59, mebel va interyerda $4,39, elektronika do‘konlarida $0,39. Bu reklama raqamlari, savdo emas. Lid qancha qimmat bo‘lsa, yaxshi va zaif birinchi gap orasidagi farq shuncha sezilarli.

E’lon qilishdan oldin butun trekni tez tekshiring: nom, narx, manzil va telefon to‘g‘ri eshitiladimi, pauzalar gapni buzmayaptimi, musiqa ovozni bosib ketmayaptimi, subtitr eshitilgan gapga mosmi. Ko‘pchilik Reels’ni ovozsiz ko‘radi, shuning uchun ma’no ekranda ham o‘qilsin. Arizaga tez javob bering: biz buni 30 daqiqa ichida qilishga harakat qilamiz, aks holda yaxshi ovozlashtirish ham kutilmagan mijozni olib keladi.

Yana bir qoida: AI ovozni haqiqiy mijoz gapidek ko‘rsatmang. Fikr va «direktor so‘zi»ni faqat ruxsat bilan va halol ishlating. Matn va reklamangizni birga ko‘rib chiqishni istasangiz, [bepul auditga ariza qoldiring](/ariza/).

## Ovozni klonlash

Klonlash bepul tarifda yo‘q. Instant Voice Cloning Starter’dan, Professional Voice Cloning Creator’dan boshlanadi.

Instant klon qadamlari ([qo‘llanma](https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/instant-voice-cloning)):

1. **Voices** bo‘limida «plyus» belgisini bosing.
2. **Instant Voice Clone** ni tanlang.
3. Yozuvni yuklang yoki ovozingizni yozib oling.
4. Ovozga nom bering, uni klonlashga huquq va rozilik borligini tasdiqlang, **Save voice** ni bosing.
5. **My Voices** ichida Use voice ni bosing.

Yozuvga 1–2 daqiqa toza, aks-sadosiz nutq yetadi; uch daqiqadan ko‘pi deyarli foyda bermaydi. Bitta gapiruvchi, bir xil ohang. Professional klon ancha ko‘p material (30–180 daqiqa) va bir necha soatlik o‘rgatishni talab qiladi.

Faqat o‘z ovozingizni yoki yozma rozilik bergan odam ovozini klonlang. Kompaniyada xodim ovozidan qayerda va qancha muddat foydalanish mumkinligi, u ishdan ketsa nima bo‘lishi yozib qo‘yilsin.

## Narxi: so‘mda hisob

Markaziy bank kursi 2026-yil 24-dekabrda 1 $ = 12 065 so‘m ([cbu.uz](https://cbu.uz)). Saytda odatda bitta belgi bitta kredit; tariflarni [narxlar sahifasida](https://elevenlabs.io/pricing) tekshiring, soliqlar ustiga qo‘shiladi.

Shartli misol: qahvaxona oyiga 12 ta Reels chiqaradi, har birining matni 700 belgi.

| Xarajat | Hisob | Kredit |
|---|---|---|
| Birinchi gap sinovlari | 12 × 3 variant × 70 belgi | 2 520 |
| Asosiy ovozlashtirish | 12 × 700 | 8 400 |
| Qayta ishlash (har ikkinchi rolik) | 6 × 700 | 4 200 |
| Jami | | 15 120 |

10 000 bepul kredit yetmaydi, reklama uchun esa bepul tarif umuman mos emas. Starter $6 uchun 30 000 kredit beradi, bu 72 389 so‘m, ya’ni bitta rolikka taxminan 6 000 so‘m; qoldiq ovoz sinovlariga ketadi. Bepul limitlar haqida batafsil: [ElevenLabs bepul](/blog/elevenlabs-bepul/).

### Kreditni tejash

- Saytda matn, ovoz va model o‘zgarmasa, sahifa yangilanmasa va ikki soat ichida bo‘lsa, 2 ta bepul qayta generatsiya bor; slayderlarni o‘zgartirish mumkin. v3’da boshqacha: har bosishda to‘lanadi, lekin ikkita variant chiqadi.
- Avval 100–200 belgili bo‘lakni sinang.
- Uzun material (audiokitob, kurs) uchun Studio ishlating.
- Bepul tarifdagi ishlatilmagan kredit keyingi oyga o‘tmaydi.

## Obunani bekor qilish

[Yordam sahifasi](https://elevenlabs.io/docs/help-center/account/cancellation-refunds/how-do-i-cancel-my-subscription) bo‘yicha:

1. elevenlabs.io’ga kiring, yuqori o‘ngdagi profil belgisini bosing.
2. **Subscription**, keyin **Billing** ni tanlang.
3. **Modify Plan** blokida **Cancel Plan**, so‘ng **Proceed**.
4. **Cancel Subscription** bilan tasdiqlang.

Bekor qilish to‘langan davr oxirida kuchga kiradi: shunda akkaunt bepulga o‘tadi, qolgan kredit yo‘qoladi. Davr tugaguncha Resume subscription bosish mumkin. Obuna ilovadan olingan bo‘lsa, uni Apple yoki Google sozlamalarida bekor qilasiz. To‘lovdan keyin 14 kun ichida va shu davrda kredit ishlatmagan bo‘lsangiz, pulni qaytarishni so‘rash mumkin ([siyosat](https://elevenlabs.io/docs/help-center/account/cancellation-refunds/what-is-your-refund-policy)). To‘lov karta, Apple Pay yoki Google Pay orqali; prepaid kartalar rasman qo‘llanmaydi.

## Yangi boshlovchilar xatolari

- Butun matnni birdan ovozlashtirib, tuzatishlarga ortiqcha kredit to‘laydi.
- Raqam va «%» ni yozilganidek qoldiradi.
- O‘zbekcha rolikka inglizcha ovoz tanlaydi.
- Bepul trekni reklamada ishlatadi: bu litsenziyani buzadi.
- Hamkasb ovozini yozma roziliksiz klonlaydi.
- Trekni oxirigacha tinglamay e’lon qiladi.

## Muammo va yechim

| Nima bo‘ldi | Nimani tekshirish kerak |
|---|---|
| O‘zbekcha matn aksent bilan o‘qilyapti | v3 yoki v4 modeli, o‘zbekcha ovoz |
| So‘zga urg‘u noto‘g‘ri | eshitilishicha yozish, IPA |
| Bepul tarifda «Unusual activity detected» | VPN yoki umumiy IP; xizmat pullik tarif yoki boshqa IP taklif qiladi |
| Eski fayl topilmaydi | History yorlig‘i |
| Sayt xato beradi | [ElevenLabs ishlamayapti](/blog/elevenlabs-ishlamayapti/) |

## ElevenLabs qachon mos kelmaydi

Xaridor bilan jonli suhbat, yuridik matnning aniq tarjimasi yoki qo‘llanmaydigan sheva kerak bo‘lsa. Mijoz tanish odamni kutsa, uning o‘zini yozib oling, neyrosetni qoralamaga qoldiring. AI ovoz reklamada qayerda ishlashi haqida: [AI ovoz va dublyaj](/blog/ai-ovoz-reklamada/).

## Savol-javob

### ElevenLabs’dan bepul qanday foydalaniladi?

Ro‘yxatdan o‘ting: Free tarifida oyiga 10 000 kredit bor. Ular sinov va manba ko‘rsatilgan notijorat ishlar uchun.

### ElevenLabs Rossiyada ishlaydimi?

Rasmiy ro‘yxatda Rossiya cheklangan. Aylanib o‘tishni maslahat bermaymiz.

### Urg‘uni qanday qo‘yish mumkin?

So‘zni eshitilishicha yozing yoki v4’da IPA ishlating, keyin tinglab tekshiring.

### Obunani qanday bekor qilaman?

Profil → Subscription → Billing → Cancel Plan → Cancel Subscription. Ilovani o‘chirish obunani to‘xtatmaydi.

## Xulosa

Bepul kreditda qisqa gapdan boshlang, tilga mos ovoz tanlang, matnni shablon bo‘yicha tayyorlang, rolik reklamaga chiqadigan bo‘lsa to‘lang. Matn va ovozni reklamangizga moslashtirishda Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [ElevenLabs biznes uchun: ovoz, dublyaj va klonlash qoidalari](/blog/elevenlabs-biznes-uchun/)
- [ElevenLabs bepul: 10 000 kredit nimaga yetadi](/blog/elevenlabs-bepul/)
- [O‘zbekcha matnni ovozga aylantirish: xizmatlar va test](/blog/ozbekcha-matnni-ovozga-aylantirish/)
