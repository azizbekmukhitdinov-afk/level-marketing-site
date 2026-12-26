---
title: AI bilan savol-javob boti yasash: 6 qadamli yo‘riqnoma
description: AI bilan savol-javob boti yasash: bilim bazasi shabloni, tayyor promptlar, Gem, ChatGPT Projects yoki Telegram bot tanlovi va 20 savollik sinov jadvali.
date: 2026-12-26
slug: ai-bilan-savol-javob-boti-yasash
type: article
tags: AI, chatbot, savol-javob, Telegram bot, prompt
key: ai-bilan-savol-javob-boti-yasash
rubric: biznes
cohort: biz2
---

AI bilan savol-javob boti yasash uchun avval mijozlar so‘raydigan savollar va tasdiqlangan javoblardan bilim bazasi tuziladi, keyin AI’ga faqat shu bazadan javob berish buyuriladi, so‘ng bot haqiqiy savollar bilan sinaladi va murakkab holatlar odamga uzatiladi. Eng katta ish kod emas, aniq javoblar ro‘yxati.

## Qaysi turdagi bot kerakligini tanlash

Tanlov botni kim ishlatishiga bog‘liq: xodimmi yoki mijozmi.

| Variant | Kim uchun | Nima kerak |
|---|---|---|
| Gemini’dagi Gem | Xodimlar va egasi | Google akkaunti, ko‘rsatma va fayllar |
| ChatGPT Projects | Jamoa ichki ishlari | ChatGPT akkaunti, fayllar |
| Telegram bot | Mijozlar | Konstruktor yoki dasturchi, AI ulanishi |
| Saytdagi chat | Sayt mehmonlari | Tayyor xizmat yoki integratsiya |

Gem’da ko‘rsatma yozib, qo‘shimcha fayl yuklash mumkin ([Gemini yordam markazi](https://support.google.com/gemini/answer/15235603)). ChatGPT’dagi maxsus GPT’lar esa 2026-yil 11-dekabrda yopildi (ayrim Enterprise va davlat ish maydonlarida 2027-yil 28-fevralgacha qoladi) ([OpenAI yordam markazi](https://help.openai.com/en/articles/8554407)), shuning uchun yangi bot uchun ularga tayanmang. Loyihalar haqida [ChatGPT Projects va GPT’lar](/blog/chatgpt-loyihalar-va-gpts/) maqolasini o‘qing.

## Bilim bazasi: tayyor shablon

Bot sifati shu faylga bog‘liq. Har bir savol uchun bitta yozuv:

| Ustun | Misol (shartli) |
|---|---|
| Savol | Ingliz tili kursi qancha turadi? |
| Boshqa shakllari | narxi, oylik to‘lov, qancha pul |
| Javob | Boshlang‘ich guruh oyiga 600 000 so‘m, haftada 3 dars |
| Yangilangan sana | 2026-12-20 |
| Odamga uzatish | Chegirma so‘ralsa |

Kamida 30–50 ta savol yig‘ing: Direct va Telegram yozishmalari, qo‘ng‘iroqlar va operator eslatmalaridan. Takroriy savollarni birlashtirish uchun [Tayyor javoblar kitobi: Direct va telefon uchun 15 savolga javob](/blog/tayyor-javoblar-kitobi/) namunasi yordam beradi.

## Botni yasash: 6 qadam

1. **Maqsadni bir jumlada yozing:** masalan, «kurs haqidagi savollarga javob berib, sinov darsiga yozish».
2. **Bazani tayyorlang** va eskirgan narxlarni olib tashlang.
3. **Ko‘rsatma yozing** (pastdagi prompt).
4. **Vositani ulang:** Gem, Projects yoki Telegram konstruktori. Telegram boti bo‘lsa, [Telegram bot yaratish](/blog/telegram-bot-yaratish/) bo‘yicha BotFather’dan boshlang.
5. **20 ta savol bilan sinang.**
6. **Odamga uzatish yo‘lini qo‘shing** va haftada bir marta javoblarni ko‘rib chiqing.

## Tayyor promptlar

Qavs ichini o‘zingizniki bilan almashtiring.

**Asosiy ko‘rsatma:**
> Sen [kompaniya nomi] ning yordamchisisan. Faqat biriktirilgan bilim bazasidan javob ber. Javob bazada bo‘lmasa, «Buni aniqlab, menejer yozadi» deb ayt va telefon raqamini so‘ra. Narx, chegirma yoki va’da o‘ylab topma. Javob 3–4 jumlali, o‘zbek yoki rus tilida, mijoz yozgan tilda bo‘lsin.

**Bazadagi bo‘shliqlarni topish:**
> Mana 100 ta mijoz xabari. Qaysi savollar bilim bazamda yo‘q? Ularni chastota bo‘yicha tartibla.

**Sinov savollari yaratish:**
> Bazam asosida mijoz yozishi mumkin bo‘lgan 20 ta qiyin savol tuz: xato yozilgan, aralash tilli va bazada yo‘q savollar ham bo‘lsin.

**Ohangni tekshirish:**
> Quyidagi javoblarni muloyim va qisqa qilib qayta yoz, faktlarni o‘zgartirma.

Prompt asoslari: [Prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/).

## Level Marketing tajribasi: javob tezligi va nazorat

Biz Toshkentdagi marketing agentlikmiz: 3 yil, 25 dan ortiq mutaxassis. Ish qoidamiz: lidga 30 daqiqa ichida javob berish. O‘z CRM’imizda AI yordamchi qo‘ng‘iroq sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi; ya’ni mashina nazorat qiladi, suhbatni odam olib boradi.

Shu yondashuvni botga ham tavsiya qilamiz: bot birinchi savolga darhol javob bersin, narx kelishuvi va shikoyat esa odamga o‘tsin. Javobsiz qolgan murojaatni ko‘rsatadigan ro‘yxat bo‘lsin. Reklamadan keladigan arizalarni qabul qilish bilan botni birga loyihalamoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/).

Reklama arizalari bilan ishlaganda yana bir narsa muhim: mijoz bir kanaldan yozib, boshqasidan javob kutishi mumkin. Shuning uchun bot yig‘gan ism, telefon va savol bitta joyga tushsin, menejer esa suhbat tarixini ko‘rib tursin. Botni ishga tushirishdan oldin kim va qaysi soatlarda javob berishini kelishib oling.

## Sinov jadvali: natijani qanday tekshirish

Quyidagi misol shartli.

| Sinov savoli | Kutilgan javob | Natija |
|---|---|---|
| «Qancha turadi?» | Bazadagi narx | To‘g‘ri |
| «Chegirma bormi?» | Menejerga uzatish | Bot o‘zi va’da berdi — xato |
| «Manzil qayerda?» | Manzil va mo‘ljal | To‘g‘ri |
| Bazada yo‘q savol | «Aniqlab yozamiz» | To‘g‘ri |

Sinov natijasi: har bir xato uchun sababni toping — bazada yo‘qmi, ko‘rsatma noaniqmi yoki savol tushunilmadimi. To‘g‘rilab, o‘sha savollarni qayta yuboring.

## Kiritmaslik kerak bo‘lgan ma’lumot

Bazaga mijozlar telefoni, pasport ma’lumotlari, karta raqami, xodim maoshi yoki parol yozmang. Yozishmalarni AI’ga berishdan oldin ism va raqamlarni olib tashlang. Qoidalar [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasida. Bot ham fakt to‘qishi mumkin, sababi [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/) maqolasida.

## Ishga tushirgandan keyin nimani kuzatish

Bot ishga tushishi bilan ish tugamaydi. Haftada bir marta 20–30 ta suhbatni o‘qing va quyidagilarni yozib boring:

| Ko‘rsatkich | Nimani bildiradi |
|---|---|
| Javobsiz savollar soni | Baza qayerda bo‘sh |
| Odamga uzatilgan suhbatlar | Bot chegarasi qayerda |
| Noto‘g‘ri javoblar | Ko‘rsatma yoki ma’lumot xatosi |
| Suhbatdan keyin qoldirilgan telefonlar | Bot biznesga foyda beryaptimi |

Narx yoki jadval o‘zgarsa, avval bazani yangilang, keyin botni qayta sinang. Har bir yozuvdagi sana eskirgan javobni tez topishga yordam beradi. Bitta mas’ul xodim tayinlang: hech kimniki bo‘lmagan bot bir necha oyda eski narx aytadigan botga aylanadi.

Mijozga bot bilan gaplashayotganini ochiq ayting va «operator» deb yozsa, odamga ulanish imkonini bering. Bu ishonchni saqlaydi.

## Savol-javob

### Bot yasash uchun dasturchi kerakmi?

Ichki yordamchi uchun yo‘q. Mijozlar uchun Telegram boti va CRM ulanishi kerak bo‘lsa, ko‘pincha dasturchi yordami kerak bo‘ladi.

### Bot o‘zbek tilida javob bera oladimi?

Zamonaviy modellar tushunadi va yozadi, lekin imlo va ohangni albatta sinab ko‘ring.

### Bot bepul bo‘ladimi?

Ichki sinov uchun bepul tarif yetishi mumkin. Telegram boti va API ishlatilsa, xizmat haqi bo‘ladi; narxni rasmiy sahifadan tekshiring.

### Bot operatorni almashtiradimi?

Takroriy savollarni oladi, lekin shikoyat, kelishuv va nozik holatlar odamda qolishi kerak.

## Xulosa

Avval aniq javoblar bazasi, keyin qat’iy ko‘rsatma, so‘ng sinov va odamga uzatish. Biznesingizga qaysi variant mosligini [bepul auditda](/ariza/) gaplashamiz.

## Shu mavzuda yana

- [Chatbot nima: turlari, misol va biznesga foydasi](/blog/chatbot-nima/)
- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Saytga AI chatbot: qachon foyda beradi va qanday sozlash kerak](/blog/sayt-uchun-ai-chatbot/)
