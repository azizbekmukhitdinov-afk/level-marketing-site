---
title: Hugging Face qanday ishlatiladi: model topishdan ishga tushirish
description: Hugging Face qanday ishlatiladi: model tanlash, kartasini o‘qish, Space’da sinash va kod bilan ishga tushirish. Sharhlar va o‘zbekcha nutq uchun tayyor misollar.
date: 2026-12-25
slug: huggingface-qanday-ishlatiladi
type: article
tags: Hugging Face, qo‘llanma, AI modellar, Python, o‘zbek tili
key: huggingface-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Hugging Face’dan foydalanish uchun [huggingface.co](https://huggingface.co) saytiga kiring, vazifa va til bo‘yicha model toping, uning kartasini o‘qing va o‘z misollaringizda sinang: brauzerning o‘zida (vidjet yoki Space) yoki Python’da bir necha qator kod bilan. Ko‘rish uchun ro‘yxatdan o‘tish shart emas, token va shaxsiy loyiha uchun akkaunt kerak.

Bu mustaqil qo‘llanma, Hugging Face sayti emas. Platformaning o‘zi haqida [Hugging Face nima](/blog/hugging-face-biznes-uchun/) maqolasida yozilgan. Bu yerda faqat amaliyot: qayerni bosish, nima yozish va model mos kelishini qanday bilish.

## Hugging Face saytidan foydalanishni qanday boshlash

Saytning asosiy menyusi uch bo‘limga olib boradi:

| Bo‘lim | Ichida nima bor | Qachon ochiladi |
|---|---|---|
| Models | tayyor modellar | nutqni matnga o‘girish, matn saralash, tarjima kerak bo‘lsa |
| Datasets | ma’lumotlar to‘plami | modelni o‘qitmoqchi yoki tekshirmoqchi bo‘lsangiz |
| Spaces | tayyor mini-ilovalar | kodsiz sinab ko‘rish kerak bo‘lsa |

Birinchi kirish tartibi:

1. [huggingface.co/join](https://huggingface.co/join) sahifasida ro‘yxatdan o‘ting va pochtani tasdiqlang.
2. Vazifani bitta gap bilan yozing: «AI joriy qilish» emas, «ruscha sharhlarni mavzularga ajratish».
3. **Models** bo‘limini ochib, vazifa turi va tilni tanlang.
4. 2–3 ta modelni ajratib, kartalarini o‘qing.
5. Har birini bir xil 20 ta o‘z misolingizda tekshiring.

Oxirgi qadam eng ko‘p tashlab ketiladi. Kartadagi chiroyli misolni model muallifi tanlagan, mijozlaringiz esa xato bilan yozadi, tillarni aralashtiradi va so‘zlarni qisqartiradi.

## Vazifaga mos modelni qanday topish

Filtrlardagi vazifa nomlari inglizcha. Biznes uchun eng foydalilari:

| Vazifangiz | Saytdagi nomi |
|---|---|
| Ovozli xabar yoki qo‘ng‘iroqni matnga o‘girish | Automatic Speech Recognition |
| Xabarlarni o‘z mavzularingizga ajratish | Zero-Shot Classification |
| Mamnun va norozi sharhni ajratish | Text Classification |
| Matnni tarjima qilish | Translation |
| O‘xshash savollarni topish | Sentence Similarity |
| Tavsif bo‘yicha rasm yaratish | Text-to-Image |

Keyin til filtrini yoqing. Tayyor tanlov namunasi: [o‘zbek tili uchun nutqni tanish modellari](https://huggingface.co/models?pipeline_tag=automatic-speech-recognition&language=uz). Til belgisini muallif qo‘yadi, shuning uchun u «e’lon qilingan» degani, «yaxshi ishlaydi» degani emas.

Yuklab olishlar soni bo‘yicha saralash tashlab qo‘yilgan tajribalarni chetga suradi. Lekin mashhur model ingliz tilida kuchli, o‘zbek tilida zaif bo‘lishi mumkin. Hal qiluvchi narsa sizning misollaringiz.

## Model kartasida nimani tekshirish kerak

Model card model sahifasidagi tavsifdir. Ishga tushirishdan oldin beshta savolga javob bering:

1. **Tillar.** Tilingiz ro‘yxatda bormi va model qaysi ma’lumotda o‘qitilgan.
2. **Litsenziya.** Apache 2.0 va MIT odatda tijoratda foydalanishga ruxsat beradi. «nc» (non-commercial) harflari buni taqiqlaydi: masalan, tarjima modeli [nllb-200-distilled-600M](https://huggingface.co/facebook/nllb-200-distilled-600M) shunday litsenziyalangan.
3. **Fayl hajmi.** **Files and versions** bo‘limi qancha yuklab olishni ko‘rsatadi.
4. **Sifat.** Qaysi ko‘rsatkichlar berilgan va nimada o‘lchangan. Muallif raqami sizning ma’lumotlaringizdagi sinov emas.
5. **Ruxsat.** Ba’zi modellar yopiq: avval shartlarni qabul qilib, ruxsat olish kerak.

Kartalar tuzilishi [Hugging Face hujjatlarida](https://huggingface.co/docs/hub/model-cards) tushuntirilgan.

## Kodsiz qanday sinab ko‘rish mumkin

**Model sahifasidagi vidjet.** Modelni Inference Providers provayderlaridan kamida bittasi serverda ushlab tursa, sahifada sinov oynasi chiqadi: matn yozasiz yoki audio yuklaysiz. Oyna bo‘lmasa, modelni hech kim serverda ushlamayapti ([vidjetlar haqida](https://huggingface.co/docs/hub/models-widgets)).

**Spaces.** Bular turli mualliflarning kichik ilovalari. Spaces qidiruviga model nomi yoki vazifani yozing. ZeroGPU’dagi ilovalar kunlik kvotani sarflaydi: mehmonga kuniga 2 daqiqa GPU, bepul akkauntga 5, PRO obunachiga 40 daqiqa beriladi ([ZeroGPU qoidalari](https://huggingface.co/docs/hub/spaces-zerogpu), 2026-yil dekabr holatiga). Bepul chegaralar [Hugging Face bepul](/blog/huggingface-bepul/) maqolasida batafsil.

Muhim: Space’ni begona odam yozgan. U yerga mijozlar bazasi, qo‘ng‘iroq yozuvlari va hujjatlarni yuklamang. Sinov uchun o‘ylab topilgan gaplar yetadi.

## Modellarni o‘z kompyuteringizda ishlatish

Python va Transformers kutubxonasi kerak. [Rasmiy ko‘rsatmaga](https://huggingface.co/docs/transformers/installation) ko‘ra u Python 3.11+ va PyTorch 2.6+ da sinalgan. Bitta buyruq bilan o‘rnatiladi:

```
pip install "transformers[torch]"
```

Eng oson usul [pipeline](https://huggingface.co/docs/transformers/pipeline_tutorial) deb ataladi: vazifa va model nomini berasiz, qolganini kutubxona qiladi. Birinchi ishga tushirishda fayllar yuklanadi, keyin keshdan olinadi.

## 1-misol: sharh va arizalarni mavzularga ajratish

[mDeBERTa-v3-base-mnli-xnli](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli) modeli matnni o‘qitmasdan turib siz o‘ylab topgan mavzularga ajratadi. Kartasida rus tili bor, litsenziyasi MIT, asosiy fayli taxminan 558 MB. O‘zbek tili sanab o‘tilgan tillar orasida yo‘q, shuning uchun o‘zbekcha matnda ayniqsa qattiq tekshiring.

```
from transformers import pipeline

clf = pipeline("zero-shot-classification",
    model="MoritzLaurer/mDeBERTa-v3-base-mnli-xnli")

mavzular = ["narx", "yetkazib berish", "mahsulot sifati",
            "menejer ishi", "sotib olmoqchi"]

matn = "Dushanba kuni buyurtma berdim, hali kelmadi"
javob = clf(matn, mavzular, multi_label=True)
print(javob["labels"][:2], javob["scores"][:2])
```

`multi_label=True` bir nechta mavzuga ruxsat beradi: shikoyat ham yetkazib berish, ham menejer haqida bo‘lishi mumkin. Javobda mavzular 0 dan 1 gacha baho bo‘yicha saralanadi.

O‘zingizga moslash uchun:

- mavzuni `T1` kabi kod bilan emas, oddiy so‘z bilan nomlang;
- 4–8 ta mavzu qoldiring, ma’nosi yaqinlarini birlashtiring;
- chegara qo‘ying: bahosi past xabar odamga o‘tsin;
- kinoya va ruscha-o‘zbekcha aralash matnni alohida tekshiring;
- mavzu nomlarini ruscha yoki inglizcha ham yozib ko‘ring va natijani solishtiring.

Faqat ijobiy yoki salbiy kayfiyat kerak bo‘lsa, Text Classification turidagi tayyor modellar bor. Natijalardan xulosa chiqarish [mijoz sharhlarini AI bilan tahlil qilish](/blog/sharhlarni-ai-bilan-tahlil/) maqolasida ko‘rsatilgan.

## 2-misol: o‘zbekcha audioni matnga o‘girish

O‘zbek nutqi uchun Hub’da, masalan, [Kotib/uzbek_stt_v1](https://huggingface.co/Kotib/uzbek_stt_v1) bor: bu qo‘shimcha o‘qitilgan Whisper Medium, litsenziyasi Apache 2.0, model fayli taxminan 3,1 GB. Mualliflar o‘z sinovlarida so‘z xatosi (WER) 16,7% ekanini yozadi, ya’ni taxminan har oltinchi so‘z tahrir talab qilishi mumkin. Qo‘ng‘iroqlardan mavzu qidirishga yaraydi, so‘zma-so‘z iqtibosga yaramaydi.

```
from transformers import pipeline

asr = pipeline("automatic-speech-recognition",
    model="Kotib/uzbek_stt_v1", chunk_length_s=30)

print(asr("yozuv.wav")["text"])
```

Audio faylni o‘qish uchun kompyuterda ffmpeg dasturi bo‘lishi kerak. `chunk_length_s=30` uzun yozuvni 30 soniyalik bo‘laklarga bo‘ladi. Videokartasiz noutbukda ishlov ancha sekin kechadi, shuning uchun avval bir daqiqalik parchani olib, vaqtni o‘lchang.

Suhbat yozuvlarida shaxsiy ma’lumot bo‘ladi. Mijozni yozib olish haqida ogohlantiring va fayllarni begonalar kira olmaydigan joyda saqlang. Texnologiyaning o‘zi haqida [Whisper AI nima](/blog/whisper-ai-biznes-uchun/) maqolasi bor.

## Level Marketing tajribasi: avval savol, keyin model

Level Marketing Toshkentdagi marketing agentligi: 3 yoshdamiz, jamoada 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Nutqni matnga o‘girish va matn tahlili bilan ish ustida tanishmiz: o‘zimizning 3 000 ga yaqin reklama videomizni matnga o‘girib, e’tiborni ushlab turish va lid narxini solishtirganmiz. CRM tizimimizdagi AI-yordamchi sotuvchilar qo‘ng‘irog‘i sifatini tekshiradi va qo‘ng‘iroqsiz qolgan arizalarni eslatadi.

Shundan kelib chiqib, oddiy maslahat beramiz. Model tanlashdan boshlamang. Avval natijaga qarab qanday qaror qabul qilishingizni yozing: «yetkazib berishdan shikoyat 100 tadan 15 tadan oshsa, xizmatni almashtiramiz». Qaror bo‘lmasa, sharhlar tahlili chiroyli jadval bo‘lib qoladi.

Ikkinchisi: yo‘qolgan ariza qanchaga tushishini hisoblang. Reklama kabinetlarimiz bo‘yicha lid-formadagi o‘rtacha lid narxi ta’limda taxminan $1,59, tibbiyotda $0,49, mebel va interyerda $4,39. Bu murojaat narxi, sotuv emas. Har biriga pul to‘langan bo‘lsa, model adashib «boshqa»ga tashlagan xabarning ham narxi bor. Shuning uchun shubhali xabar arxivga emas, odamga tushishi kerak.

Uchinchi maslahat: natijani kim o‘qishini oldindan belgilang. Haftasiga bir marta sotuv rahbari eng ko‘p takrorlangan uchta mavzuni va ularga tegishli bir nechta haqiqiy xabarni ko‘rsa, jadval qarorga aylanadi.

Arizalar qayerda yo‘qolayotgani noma’lum bo‘lsa, [bepul auditga ariza qoldiring](/ariza/): e’londan menejer javobigacha bo‘lgan yo‘lni, jumladan hech qanday model kerak bo‘lmagan joylarni ko‘rib chiqamiz.

## Modelga API orqali murojaat qilish

Kuchli kompyuter bo‘lmasa, so‘rovni provayder serveriga yuborish mumkin.

1. [Token sozlamalarini](https://huggingface.co/settings/tokens) ochib, **New token** tugmasini bosing.
2. Fine-grained turini va Inference Providers chaqiruvlariga ruxsatni tanlang.
3. Tokenni `HF_TOKEN` muhit o‘zgaruvchisida saqlang, kodga va chatga yozmang.
4. Kutubxonani o‘rnating: `pip install huggingface_hub`.

```
from huggingface_hub import InferenceClient

client = InferenceClient()
result = client.automatic_speech_recognition(
    "yozuv.wav", model="openai/whisper-large-v3-turbo")
print(result.text)
```

[Narxlar hujjatiga](https://huggingface.co/docs/inference-providers/pricing) ko‘ra bepul akkauntga bu so‘rovlar uchun kredit berilmaydi, uni sotib olish kerak. PRO obunasi oyiga $2 hisoblash kreditini o‘z ichiga oladi. Hamma model ham API orqali ishlamaydi, bu model sahifasida ko‘rinadi.

## Nimani tanlash: brauzer, o‘z kompyuteringiz yoki API

| Holat | Mos yo‘l | Sababi |
|---|---|---|
| Nima qila olishini ko‘rish | vidjet yoki Space | hech narsa o‘rnatilmaydi |
| Mijoz ma’lumotini tashqariga berib bo‘lmaydi | o‘z kompyuteringiz | matn begona serverga ketmaydi |
| Bir martalik vazifa, fayl kam | API | gigabaytlar yuklash shart emas |
| Arizalar oqimi doimiy | o‘z serveri yoki pullik API | barqarorlik va javobgar odam kerak |
| Kod ishga tushiradigan odam yo‘q | tayyor xizmat | qarovsiz model tez tashlab qo‘yiladi |

## So‘mda qanchaga tushadi: hisob namunasi

Shartli misol: oyiga 500 ta sharh, bittasini qo‘lda saralashga 30 soniya ketadi, jami 4 soatdan sal ko‘p. Xodimning bir soati 23 000 so‘m deb olsak, qo‘l mehnati taxminan 95 000 so‘m.

O‘z kompyuteringizdagi modelda dastur haqi nol, lekin odam baribir tanlanmani tekshiradi: 50 ta sharh 25 daqiqa, taxminan 10 000 so‘m. Bir martalik sozlashni qo‘shing: 6 soat × 23 000 = 138 000 so‘m. Sozlash taxminan ikki oyda qoplanadi.

$9 lik PRO obunasi [Markaziy bank kursi](https://cbu.uz/uz/arkhiv-kursov-valyut/) bo‘yicha (25.12.2026, 12 106,23) oyiga taxminan 109 000 so‘m, ya’ni misoldagi butun qo‘l mehnatidan qimmat. 500 ta sharh uchun u kerak emas. 5 000 ta sharhda manzara o‘zgaradi, o‘z raqamlaringiz bilan qayta hisoblang.

## 20 ta misolda tekshirish shabloni

Ustunlarni jadvalga ko‘chiring va har bir model uchun to‘ldiring:

| Misol | To‘g‘ri javob (odam) | Model javobi | Model bahosi | Mos keldimi |
|---|---|---|---|---|
| «Boshqa rang olib kelishdi» | mahsulot sifati | | | |
| «qancha turadi?» | narx | | | |
| «Rahmat, uch kun kutdim» | yetkazib berish | | | |

Shartli qoida: 20 tadan 16 tasidan kam mos kelsa, mavzu nomlarini yoki modelni almashtiring. «Sotib olmoqchi» xabarlaridan nechtasi o‘tkazib yuborilganini alohida sanang: bu xato qolganlaridan qimmat.

## Ko‘p uchraydigan xatolar

- **Eng katta modelni yuklab olish.** Noutbukda ishga tushmaydi. Kichigidan boshlang.
- **Litsenziyaga qaramaslik.** «nc» model pullik xizmatga kirib qoladi.
- **Tokenni kodga yozib, Space’ga joylash.** Bunday tokenni o‘chirib, yangisini yarating.
- **Faqat ingliz tilida tekshirish.** O‘zbek tilida natija boshqacha chiqadi.
- **Qo‘lda nazorat yo‘qligi.** Xatolar to‘planadi, hech kim ko‘rmaydi.

Fayl, dataset yuklash va `hf` buyrug‘i [Hugging Face yuklab olish](/blog/huggingface-yuklab-olish/) maqolasida yozilgan.

## Savol-javob

### Dasturlashsiz Hugging Face’dan foydalanib bo‘ladimi?

Ha, model sahifasidagi vidjet va Spaces ilovalari orqali. Minglab yozuv bilan muntazam ishlash uchun kod yoki tayyor xizmat kerak bo‘ladi.

### huggingface.co telefonda ishlaydimi?

Sayt mobil brauzerda ochiladi: kartalarni o‘qish va Spaces’ni sinash mumkin. Modelni kod bilan ishga tushirish kompyuterda qulay.

### Modellar o‘zbek tilini tushunadimi?

Hammasi emas. Til bo‘yicha filtrlang, kartani o‘qing va o‘z gaplaringizda sinang: lotin, kirill va ruscha aralash yozuv bilan.

### Videokarta shartmi?

Shart emas. Kichik saralash modellari oddiy protsessorda ishlaydi, katta nutq va rasm modellari videokartasiz sekin.

## Xulosa

Tartib shunday: vazifa, til, litsenziya, 20 ta o‘z misolingiz va faqat keyin o‘rnatish. Model sinovdan o‘tmasa, bu ham bepul olingan foydali natija. Marketing va sotuvda qaysi ishni birinchi avtomatlashtirish kerakligini bilmoqchi bo‘lsangiz, [bepul auditga keling](/ariza/).

## Shu mavzuda yana

- [Hugging Face nima: biznes uchun modellar, Spaces va narx](/blog/hugging-face-biznes-uchun/)
- [Hugging Face bepul: modellar, Spaces va API limitlari](/blog/huggingface-bepul/)
- [Hugging Face yuklab olish: model, dataset va hf buyrug‘i](/blog/huggingface-yuklab-olish/)
