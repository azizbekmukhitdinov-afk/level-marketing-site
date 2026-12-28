---
title: Whisper AI nima: nutqni matnga o‘girish, narx va o‘zbek tili
description: Whisper AI — OpenAI’ning nutqni matnga o‘giruvchi modeli. Narxi, kompyuterda bepul ishlatish, o‘zbek tilidagi sifatni 10 daqiqada tekshirish va qo‘ng‘iroq misoli.
date: 2026-12-10
slug: whisper-ai-biznes-uchun
type: article
tags: Whisper AI, nutqni matnga o‘girish, transkripsiya, OpenAI, sotuv qo‘ng‘iroqlari
key: whisper-ai-biznes-uchun
rubric: biznes
---

Whisper AI — OpenAI tomonidan yaratilgan nutqni tanish modeli: audio yoki videoni matnga aylantiradi (speech to text). Uni ikki yo‘l bilan ishlatish mumkin: OpenAI API orqali daqiqasiga taxminan $0,006 evaziga yoki ochiq modelni o‘z kompyuteringizda bepul. Eng muhim savol — o‘zbek tilida sifat qanday; uni 10 daqiqalik testda tekshirish tartibi quyida.

## Whisper AI nima va kim yaratgan

Whisper — OpenAI’ning nutqni matnga o‘giruvchi modeli. Kod va model og‘irliklari MIT litsenziyasi bilan ochiq e’lon qilingan, ya’ni uni yuklab olib, kompyuteringizda ishga tushirish mumkin ([rasmiy GitHub sahifasi](https://github.com/openai/whisper)).

Whisper — tayyor “ilova” emas, balki dvigatel. ChatGPT kabi oyna ochib gaplashmaysiz: unga audio fayl berasiz, u matn qaytaradi. Shu sababli bozordagi ko‘plab transkripsiya ilovalari ichida aynan Whisper yoki unga o‘xshash model ishlaydi. “Whisper AI app” deb qidirganlar ko‘pincha shunday tayyor ilovalarni topadi.

## Whisper AI qanday ishlatiladi: 3 yo‘l

Uchta yo‘l bor va ular narxi, maxfiyligi va qulayligi bilan farq qiladi.

| Yo‘l | Narx | Kimga mos | Maxfiylik |
|---|---|---|---|
| OpenAI API | $0,006/daqiqa (whisper-1) | dasturchisi bor jamoa, avtomatik oqim | fayl OpenAI serveriga ketadi |
| Ochiq model kompyuterda | bepul (elektr va vaqt) | texnik xodim, ko‘p fayl, maxfiy yozuvlar | fayl kompyuterdan chiqmaydi |
| Tayyor ilova (Whisper asosida) | ilovaning o‘z tarifi | dasturchisiz kichik biznes | ilovaning siyosatiga bog‘liq |

OpenAI narx sahifasida (2026-yil dekabr holatiga) whisper-1 daqiqasiga $0,006, gpt-4o-transcribe taxminan $0,006, gpt-4o-mini-transcribe taxminan $0,003, yangi gpt-transcribe esa $0,0045 turadi ([OpenAI narxlari](https://developers.openai.com/api/docs/pricing)). Modellar tez almashadi, shuning uchun ulanishdan oldin sahifani qayta ko‘ring.

## Whisper AI download: kompyuterga o‘rnatish

Whisper AI download so‘rovi bo‘yicha rasmiy yo‘l — Python paketi `openai-whisper` va `ffmpeg` dasturi. README bo‘yicha o‘rnatish `pip install -U openai-whisper` buyrug‘i bilan bajariladi.

Model o‘lchamlari: tiny (~1 GB video xotira), base (~1 GB), small (~2 GB), medium (~5 GB), large (~10 GB), turbo (~6 GB). Katta model aniqroq, lekin sekinroq va kuchli videokarta talab qiladi. Oddiy ofis noutbugida odatda small yoki base ishlaydi, ammo aniqlik pastroq bo‘ladi.

Agar bu so‘zlar sizga tushunarsiz bo‘lsa, buni dasturchi yoki texnik xodimga topshiring: o‘rnatish odatda bir ish kunidan ko‘p vaqt olmaydi.

Ish tartibi ham oddiy: papkaga audio fayllar tushadi, skript har birini matnga o‘giradi, natija `.txt` yoki subtitr (`.srt`) fayl bo‘lib saqlanadi. Keyin matnni CRM’dagi mijoz kartasiga biriktirish yoki tahlil uchun AI’ga yuborish mumkin. Eng muhim sozlama — tilni qo‘lda belgilash (masalan, rus yoki o‘zbek): model tilni o‘zi aniqlasa, qisqa yoki shovqinli yozuvda adashishi mumkin.

## Whisper AI o‘zbek va rus tilida qanday ishlaydi

README’da aytilishicha, Whisper sifati tilga qarab keskin farq qiladi, va har til uchun alohida xatolik jadvaliga havola beriladi. O‘zbek tili uchun rasmiy kafolat yo‘q. Mustaqil testlar natijalari ham bir-biridan farq qiladi, shuning uchun “Whisper o‘zbekchani yaxshi tushunadi” yoki “tushunmaydi” deb ishonib bo‘lmaydi.

Rus tili bo‘yicha sifat odatda ancha yaxshi, lekin ism, brend, telefon raqamlari va aralash o‘zbek-rus nutqida (kod almashinuvi) xatolar ko‘payadi.

Shuning uchun o‘zingiz tekshiring. Pastdagi test hech qanday dasturlashni talab qilmaydi.

## 10 daqiqada o‘zbek tilidagi sifatni tekshirish

Bu testni o‘zimiz tavsiya qilamiz, chunki “aniqlik 95%” kabi reklama raqamlari sizning ovozingiz, shovqiningiz va lahjangizga taalluqli emas.

1. O‘zingizning haqiqiy 3 ta yozuvingizni oling: toza gap (kabinet), telefon qo‘ng‘irog‘i, shovqinli muhit. Har biri 2–3 daqiqa.
2. Har birini transkripsiya qiling va bir xil 100 so‘zli bo‘lakni ajrating.
3. O‘zingiz quloq bilan tinglab, to‘g‘ri matnni yozing.
4. Xato so‘zlarni sanang: noto‘g‘ri, tushib qolgan va ortiqcha qo‘shilgan so‘zlar.
5. Formula: **xato ulushi = xato so‘zlar ÷ 100 × 100%**.

Qaror qoidasi (shartli, o‘zingiz belgilaysiz):

| Xato ulushi | Qaror |
|---|---|
| 10% gacha | qayd va qidiruv uchun yetarli, tezkor ko‘rib chiqish |
| 10–25% | umumiy mazmun uchun foydali, lekin raqam va ismlarni qo‘lda tekshiring |
| 25% dan yuqori | matnga tayanmang; boshqa model yoki rus tilidagi yozuv bilan sinab ko‘ring |

Sukunat joylarida modellar ba’zan mavjud bo‘lmagan matn “o‘ylab topadi”. Shuning uchun tinch bo‘laklarni ham tinglab ko‘ring.

## Sotuv qo‘ng‘iroqlarini matnga o‘girish: to‘ldirilgan misol

Maqsad — menejer qo‘ng‘iroqlarini tinglamasdan, matn orqali tekshirish. Batafsil sotuv bo‘limi nazorati uchun [AI bilan qo‘ng‘iroq tahlili](/blog/ai-qongiroq-tahlili/) maqolasini ko‘ring.

Shartli misol: 3 ta menejer, har biri kuniga 20 ta qo‘ng‘iroq, o‘rtacha 6 daqiqa, oyiga 22 ish kuni.

- Daqiqalar: 3 × 20 × 6 × 22 = 7 920 daqiqa.
- API narxi (whisper-1, $0,006): 7 920 × 0,006 ≈ $47,5 oyiga.
- Kursni 12 500 so‘m deb olsak, taxminan 594 000 so‘m.

Ya’ni matnga o‘girish arzon; asosiy xarajat — natijani o‘qiydigan odamning vaqti. Shuning uchun transkriptni darrov quyidagi so‘rov bilan tahlil qiling:

> Quyida sotuv qo‘ng‘irog‘ining matni. 1) Mijoz nima so‘ragan? 2) Menejer narxni qaysi daqiqada aytgan? 3) Mijoz e’tirozi bormi va menejer qanday javob bergan? 4) Keyingi qadam kelishilganmi (sana, vaqt)? 5) Menejerga 2 ta tavsiya. Faqat matndagi gaplarga tayan, o‘ylab topma. Matnda tushunarsiz joy bo‘lsa, “aniq emas” deb yoz.

“Faqat matndagi gaplarga tayan” qatori [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/) xavfini kamaytiradi, lekin yo‘qotmaydi: natijani tanlab tinglab tekshiring.

## Level Marketing tajribasi: 3 000 ta videoni matnga o‘girgandan keyin

Level Marketing — Toshkentdagi marketing agentligi, bozorda 3 yil; jamoada 25 dan ortiq mutaxassis (targetolog, SMM, video, analitika), 200 dan ortiq loyiha va 700 000 dollardan ko‘p reklama byudjeti boshqarilgan.

Matnga o‘girish bizda amaliy ish. Biz o‘z reklama videolarimizdan taxminan 3 000 tasini matnga o‘girib, ularning hook rate, hold rate va lid narxini solishtirdik. Bu ishdan chiqqan xulosa: matn qo‘lingizda bo‘lganda videoning birinchi jumlalarini yuzlab nusxa bilan yonma-yon qo‘yib ko‘rish mumkin — quloq bilan buni qilib bo‘lmaydi. Shundan bizning hook va video uzunligi qoidalarimiz paydo bo‘ldi.

Ikkinchi tomon — sotuv. Reklamadan keyingi lid sifatini mijoz tomonida CRM hal qiladi, shuning uchun o‘z CRM’imizda AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi. Biz mijozlarga lidga 30 daqiqa ichida javob berishni tavsiya qilamiz: matn va yozuv bo‘lmasa, bu qoidani nazorat qilib bo‘lmaydi.

Bundan sizga amaliy qoida:

- Avval bitta vazifani tanlang (masalan, “narx aytilganmi”), keyin transkripsiyani yoqing.
- Matnni saqlashdan oldin kim eshitishini va qancha saqlanishini belgilang.
- Ekspertlar va shaxsiy brend uchun intervyuni matnga o‘girib, undan post va Reels g‘oyalari olish mumkin; shu yo‘nalishdagi ishimiz: [Shaxsiy brend keyslari: yuristlar, shifokorlar va ekspertlar](/blog/keys-shaxsiy-brend/).

Sizning qo‘ng‘iroqlaringiz va reklamangiz bo‘yicha bepul audit kerak bo‘lsa, [ariza qoldiring](/ariza/).

## Maxfiylik: yozuvlar qayerga ketadi

API orqali yuborilgan audio uchinchi tomon serveriga boradi. Yozuvda mijozning pasport yoki karta raqami eshitilsa, yuborishdan oldin OpenAI shartlarini va mijozlar bilan kelishuvingizni ko‘rib chiqing. Maxfiy yozuvlar uchun kompyuterda ishlaydigan ochiq model qulayroq: fayl tashqariga chiqmaydi.

Qo‘ng‘iroqni yozib olish haqida mijozni ogohlantiring (“suhbat sifat nazorati uchun yoziladi”). Qonuniy talablarni yurist bilan aniqlang. Umumiy qoidalar uchun: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).

## Whisper AI kimga kerak, kimga kerak emas

| Vaziyat | Whisper kerakmi |
|---|---|
| Kuniga 50+ qo‘ng‘iroq, dasturchi bor | ha, API yoki lokal model |
| Haftada 2–3 intervyu, texnik xodim yo‘q | tayyor ilova yoki onlayn xizmat qulayroq |
| Faqat o‘zbek tili, sifat 25%+ xato | boshqa vosita bilan solishtiring |
| Juda maxfiy yozuvlar | faqat lokal model |
| Video subtitrlari kerak | [CapCut AI](/blog/capcut-ai-biznes-uchun/) kabi tayyor muharrir osonroq |

Bir vaqtning o‘zida ovoz yaratish kerak bo‘lsa (teskari yo‘nalish), [ElevenLabs biznes uchun](/blog/elevenlabs-biznes-uchun/) maqolasini ko‘ring.

## Savol-javob

### Whisper AI bepulmi?

Model o‘zi bepul va ochiq (MIT), uni kompyuteringizda ishga tushirsangiz to‘lov yo‘q, faqat kompyuter resursi. OpenAI API orqali esa daqiqasiga to‘lanadi.

### Whisper AI online ishlaydimi?

Rasmiy model — kompyuter yoki API. “Whisper online” nomli saytlar uchinchi tomon xizmatlari: ularning narxi, maxfiyligi va cheklovlari alohida.

### Whisper AI o‘zbek tilini taniydimi?

Rasmiy README tilga qarab sifat farqini tan oladi va o‘zbek uchun kafolat bermaydi. O‘z yozuvlaringizda 100 so‘zli testni o‘tkazing.

### Whisper bilan ChatGPT bir narsami?

Yo‘q. Whisper nutqni matnga o‘giradi; ChatGPT esa matn yozadi va tahlil qiladi. Ular ko‘pincha ketma-ket ishlatiladi: avval transkripsiya, keyin tahlil.

## Xulosa

Whisper AI — arzon va kuchli dvigatel, lekin o‘zbek tilidagi sifat sizning yozuvlaringizda tekshirilgandan keyingina ishonchli. Avval 10 daqiqalik test, keyin bitta aniq vazifa va maxfiylik qoidasi. Transkripsiyadan keyingi qadam — sotuv va reklamadagi qarorlar. Level Marketing’ning bepul auditi shu qadamlarni tartibga solishga yordam beradi.

## Shu mavzuda yana

- [AI bilan qo‘ng‘iroq tahlili: sotuv bo‘limini nazorat qilish](/blog/ai-qongiroq-tahlili/)
- [AI bilan uchrashuv qaydlari: protokol, rozilik va shablon](/blog/ai-bilan-uchrashuv-qaydlari/)
- [AI vositalari taqqoslash: biznes uchun qaysi biri qaysi vazifaga](/blog/ai-vositalari-taqqoslash/)
