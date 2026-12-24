---
title: Kandinsky qanday ishlatiladi: ishga tushirish va promptlar
description: Kandinsky qanday ishlatiladi: studiya shartlari, o‘rnatmasdan demo, kompyuterda ishga tushirish, so‘rov formulasi va 10 ta tayyor prompt namunasi.
date: 2026-12-24
slug: kandinsky-qanday-ishlatiladi
type: article
tags: Kandinsky, qanday ishlatiladi, promptlar, video neyroset, rasm yaratish
key: kandinsky-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Kandinsky qanday ishlatiladi: yo‘lni tanlang (veb-studiya, Hugging Face demosi yoki videokartali kompyuter), so‘rovda predmet, harakat, joy, yorug‘lik va uslubni yozing, yaratishni boshlang va natijani tekshiring. O‘zbekistondagi biznesga studiya shartlari mos kelmaydi; sinash uchun demo, doimiy ish uchun ochiq modellar qulay.

Bu Level Marketing tayyorlagan mustaqil qo‘llanma, Kandinsky Lab yoki Sber sahifasi emas. Shartlar va interfeyslar ochiq sahifalar bo‘yicha 2026-yil 24-dekabr holatiga tekshirilgan, tugma nomlari o‘zgarishi mumkin.

## Qaysi yo‘lni tanlash kerak

Kandinsky nomi ostida bir nechta har xil narsa ishlaydi: modellar haqidagi sayt, shartli kirishli veb-studiya, ochiq kod va Sber chati ichidagi rasm chizish. Ko‘p muvaffaqiyatsizlik noto‘g‘ri eshikdan kirishdan boshlanadi. Jadvalga qarang.

| Sizga nima kerak | Yo‘l | Nima talab qilinadi | Asosiy cheklov |
|---|---|---|---|
| Model nimaga qodirligini ko‘rish | Hugging Face demosi | faqat brauzer | 5 soniyalik video, navbat bo‘lishi mumkin |
| Rossiya fuqarosi bo‘lsangiz, shaxsiy rasm va video | Kandinsky Studio | pochta yoki Yandex akkaunti | faqat notijorat foydalanish |
| Chat ichida rasm | GigaChat | Sber ID va Rossiya SIM-kartasi | O‘zbekistondan yo‘l amalda yopiq |
| Biznes uchun video o‘z serveringizda | 6.0 ochiq kodi | NVIDIA videokartasi va dasturchi | sozlash va elektr bepul emas |
| O‘z xizmatingizga ulash | rasmiy API | so‘rov orqali token | sahifada ochiq tarif yo‘q |

Bu modellar oilasi nima va qaysi litsenziya bilan chiqqanini [Kandinsky AI nima](/blog/kandinsky-biznes-uchun/) maqolasida tushuntirganmiz. Bu yerda faqat amaliyot.

## Kandinsky Studio’ga kirishdan oldin shartni o‘qing

Rasmiy sayt — [kandinskylab.ai](https://kandinskylab.ai), undagi sinab ko‘rish tugmasi kandinskylab.pro studiyasiga olib boradi. Kirish pochta yoki Yandex orqali; ro‘yxatdan o‘tish qadamlari va xatolari [Kandinsky kirish](/blog/kandinsky-kirish/) qo‘llanmasida.

Ro‘yxatdan o‘tishdan oldin [foydalanuvchi kelishuvini](https://kandinskylab.pro/terms) o‘qing. Unda foydalanuvchi deb Rossiya fuqarosi yoki Rossiya tashkiloti ko‘rsatilgan va faqat shaxsiy, notijorat foydalanishga ruxsat berilgan. Aksiya posti, banner, reklama videosi — bu tijorat. Shuning uchun sayt akkaunt ochishga ruxsat bersa ham, O‘zbekistondagi biznesga ishni studiyaga qurishni maslahat bermaymiz. VPN yoki begona raqam bu cheklovni olib tashlamaydi.

Agar shartlarga mos bo‘lsangiz, ichidagi tartib oddiy: vazifa turini tanlang (rasm yoki video), so‘rov yozing, natijani kuting va saqlang. Yaratishlar ballar bilan hisoblanadi, shuning uchun bitta matn bilan ketma-ket o‘n marta bosmang: avval so‘rovni aniqlashtiring.

## O‘rnatmasdan ishga tushirish: Hugging Face demosi

Kandinsky Lab jamoasining [Kandinsky 6.0 Pro Distill rasmiy demosi](https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-Pro-distill-5s) bor. Unga havola ishlab chiquvchilar repozitoriyida turadi. Bu modelni sinashning eng oson usuli: hech narsa yuklab olinmaydi. Demo ovozli qisqa video yaratadi.

1. Demo sahifasini telefon yoki kompyuter brauzerida oching.
2. **Prompt** maydoniga sahnani yozing. Inglizchadan boshlang: bu ishonchliroq.
3. O‘z fotongizni jonlantirmoqchi bo‘lsangiz, uni **First frame** (birinchi kadr) maydoniga yuklang. Faqat matndan video uchun maydonni bo‘sh qoldiring.
4. **Advanced settings** bo‘limida promptni boyitish (model tafsilotlarni o‘zi qo‘shadi) va **Seed** maydoni bor: bir xil son tuzatishlarni solishtirishga yordam beradi.
5. **Generate** tugmasini bosing va kuting. Demo Hugging Face’ning umumiy bepul uskunasida ishlaydi, shuning uchun navbat va ishga tushirish limiti bo‘lishi mumkin.
6. Videoni ovozi bilan oxirigacha ko‘ring va yaroqli bo‘lsa yuklab oling.

U yerga mijozlar yuzi, hujjatlar va hali e’lon qilinmagan tovarni yuklamang: bu ochiq maydon, sizning serveringiz emas. Demo ochilmasa yoki xato bersa, keyinroq urining; sabablar [Kandinsky ishlamayapti](/blog/kandinsky-ishlamayapti/) maqolasida.

## So‘rov qanday yoziladi: besh qismli formula

«Do‘kon uchun chiroyli video» kabi qisqa so‘rov tasodifiy natija beradi. Ishlaydigan formula:

**predmet + harakat + joy + yorug‘lik va kamera + nima bo‘lmasligi kerak**

Qismlarga bo‘lingan misol: «shisha stakandagi ayron» + «sirtida tomchilar paydo bo‘ladi» + «yozgi ayvondagi yog‘och stol» + «ertalabki yon yorug‘lik, kamera sekin yaqinlashadi» + «yozuvsiz, odamsiz, logotipsiz».

Demo uchun inglizcha yozish qulay, quyida o‘zbekcha ma’nosi bilan o‘nta tayyor namuna bor:

| Vazifa | So‘rov (nusxa oling) | Ma’nosi |
|---|---|---|
| Kofexona | A cup of cappuccino on a wooden counter, steam rising, slow zoom in, warm morning light, soft cafe noise, no text | yog‘och peshtaxtada kapuchino, bug‘ |
| Nonvoyxona | Fresh flatbread placed on a towel, close-up, soft window light, crispy sound, no faces | issiq non yaqin planda |
| Gullar | A bouquet of tulips on a light table, petals moving in a light breeze, daylight, no text | shabadada lolalar |
| Mebel | An empty bright living room, camera glides from the window along the wall, quiet, no people | bo‘sh yorug‘ xona |
| O‘quv markazi | An open notebook and pencil on a desk, a page turns, sunlight, sound of paper | varaqlanadigan daftar |
| Avtoyuvish | Water washing foam off a dark car hood, close-up, reflections, water sound, no logos | kapotdan ko‘pik yuvilishi |
| Go‘zallik saloni | Bottles on a marble shelf, a light glint moves across the glass, camera moves sideways, no labels | marmar tokchada flakonlar |
| Yetkazib berish | A kraft paper bag at an apartment door, soft evening light, doorbell sound, no text | eshik oldidagi paket |
| Aksiya foni | Beige background with soft leaf shadows moving slowly, lots of empty space at the top | matn uchun joyli fon |
| Bayram | A garland and gift boxes, bokeh, camera slowly pulls back, quiet festive music | bayramona kayfiyat |

Har safar bitta qismni o‘zgartiring. Hammasini birdan qayta yozsangiz, natijani nima yaxshilaganini bilmaysiz. Harakatsiz kadrlar uchun yana shablonlar [rasm uchun promptlar](/blog/rasm-uchun-promptlar/) maqolasida.

## Level Marketing tajribasi: foydali kadrni chiroylisidan ajratish

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis bor, Meta reklama kabinetlarimiz orqali 600 000 dollardan ortiq byudjet o‘tgan. Biz o‘zimizning 3 000 ga yaqin reklama videomizni o‘rgandik: matnini yozib chiqib, hook rate (boshida qancha odam to‘xtagani), hold rate (qanchasi davomini ko‘rgani) va lid narxini solishtirdik. Birinchi soniyalar va video uzunligi haqidagi qoidalarimiz shu ishdan chiqqan.

Neyrotarmoq kadriga butun reklama emas, oraliq lavha sifatida qarashni maslahat beramiz. Besh soniyalik kayfiyatli video rolikni chiroyli ochadi, lekin nima sotayotganingiz, narxi va buyurtma usulini tushuntirmaydi. Shuning uchun avval taklifni bitta gapda yozing, keyin unga yaratilgan kadr kerakmi, hal qiling.

Ishga tushirishdan oldingi qulay tekshiruv:

| Savol | Javob «yo‘q» bo‘lsa |
|---|---|
| Birinchi soniyalarda rolik nima haqidaligi ko‘rinadimi? | oldinga haqiqiy tovar yoki odamni qo‘ying |
| Kadr mijoz oladigan narsaga mosmi? | kadrni olib tashlang, u yolg‘on kutish uyg‘otadi |
| Shartlar tijorat foydalanishga ruxsat beradimi? | g‘oya qoralamasi sifatida qoldiring |

Odatiy xato shunday: jamoa effektli kadrni ko‘rib xursand bo‘ladi va uni rolikning boshiga qo‘yadi, taklif esa oxiriga qolib ketadi. Buning o‘rniga ikkita variant tayyorlang: birinchisi haqiqiy tovar bilan boshlansin, ikkinchisi yaratilgan lavha bilan. Matn, narx va murojaat ikkalasida bir xil bo‘lsin, shunda farq faqat birinchi kadrdan kelib chiqadi. Qaysi biri odamni ko‘proq ushlab turganini va lidi arzonroq tushganini hisobot ko‘rsatadi. Bitta sinov bilan xulosa chiqarmang: ikkinchi hafta boshqa lavha bilan takrorlang.

Tayyor rolikni jamoaning didi bilan emas, ishga tushgandan keyingi kabinet raqamlari bilan baholang. Kreativ va taklifingizni [bepul auditda](/ariza/) birga ko‘rib chiqishimiz mumkin.

## Kandinsky’ni kompyuterga o‘rnatish

Halol javob shunday: bu tugmali dastur emas, dasturchi uchun kod. 6.0 versiyaning rasmiy repozitoriyi — [kandinskylab/kandinsky-6](https://github.com/kandinskylab/kandinsky-6), modellar 5 soniyalik ovozli lavha yaratadi. NVIDIA videokartasi hamda uv va just vositalari kerak. Loyiha tavsifidagi buyruqlar:

- **1.** `git clone https://github.com/kandinskylab/kandinsky-6.git`
- **2.** `cd kandinsky-6`
- **3.** `just setup`
- **4.** `just download pro-distill`
- **5.** `just generate 'A cup of tea on a wooden table, steam rising, soft morning light'`

Yuklab olishdan oldin uskunani baholang. Ishlab chiquvchilar jadvalida 480×864 lavha uchun eng kichik sinalgan karta — 16 GB xotirali RTX 5060 Ti: yengil tezlashtirilgan model (Lite Distill) unda taxminan 174 soniya, katta tezlashtirilgani (Pro Distill) taxminan 718 soniya ishlaydi. RTX 5090’da shu vazifalar taxminan 44 va 175 soniya. Oddiy ofis noutbuki bunga yaramaydi.

Oldingi 5.0 avlodi (rasm va video) [alohida repozitoriyda](https://github.com/kandinskylab/kandinsky-5); u yerda Video Pro modellari inglizcha va ruscha so‘rovlarni qabul qilishi yozilgan. Telegram’dagi tayyor APK va «buzilgan» yig‘malarni o‘rnatmang — batafsil [Kandinsky yuklab olish](/blog/kandinsky-yuklab-olish/) sahifasida.

## GigaChat orqali rasm chizsa bo‘ladimi

Sber o‘zining [rasm yaratish haqidagi yordam maqolasida](https://giga.chat/help/articles/how-to-generate-images) GigaChat ichida Kandinsky 3.1 modeli rasm chizishini aytadi. Tartib odatiy: rasmni tasvirlaysiz, natijani olasiz, o‘sha chatda aniqlashtirasiz («fonni yorug‘roq qil»). Rasm ustidagi matnni muharrirda qo‘shish tavsiya etiladi: harflar modelga yomon chiqadi. Ammo Rossiyadan tashqarida GigaChat Rossiya IP-manzili va Rossiya SIM-kartali Sber ID talab qiladi, shuning uchun +998 raqam bilan bu usulga umid qilmang.

## So‘mda qancha turadi: shartli hisob

Bu yerda asosiy xarajat — ish vaqti. Quyidagi sonlar shartli misol, o‘zingiznikini qo‘ying: xodimning bir soati kompaniyaga 50 000 so‘mga tushadi, oyiga 8 ta qisqa lavha kerak.

- Bitta lavhaga o‘rtacha 4 urinish ketadi, har biri so‘rovni tuzatish va ko‘rish bilan 6 daqiqa: jami 24 daqiqa.
- 8 lavhaga: 192 daqiqa, ya’ni 3,2 soat.
- Xodim vaqti: 3,2 × 50 000 = oyiga **160 000 so‘m**.

Taqqoslash uchun shu 8 kadrni telefonda oling. Bir soat ketsa, 50 000 so‘m bo‘ladi va ekranda haqiqiy tovar turadi. Neyroset suratga oladigan narsa yo‘q yoki qimmat bo‘lgan joyda yutadi: mavhum fon, mavsumiy kayfiyat, operator uchun g‘oya eskizi.

## Yangi boshlovchining yettita xatosi

1. Modeldan narx, telefon yoki do‘kon nomini yozib berishni so‘rash. Yozuvni montajda qo‘shing.
2. O‘z tovaringizni yaratish: shakli va rangi o‘zgarib ketadi.
3. O‘zbekcha yozib, aniqlik kutish. Biz o‘qigan tavsiflarda o‘zbek tili qo‘llab-quvvatlanishi aytilmagan.
4. Notijorat studiyada yaratilgan narsani reklamaga qo‘yish.
5. Mashhur odamlar yuzi va begona logotiplardan foydalanish.
6. Videoni ovozsiz baholab, keyin unda g‘alati nutq topish.
7. Yaxshi chiqqan so‘rovni saqlamaslik. Oddiy jadval yuriting: so‘rov, seed, natija.

## E’londan oldin natijani tekshirish

Videoni uch marta ko‘ring. Birinchisida butunligicha: sahna tushunarlimi. Ikkinchisida kadrma-kadr: qo‘llar, shisha, g‘ildiraklar va predmet chetlari ko‘pincha «suzadi». Uchinchisida faqat ovozini tinglang. So‘ng so‘rovni ko‘rmagan odamga ko‘rsating va nimani ko‘rganini so‘rang. Javob niyatingizga mos kelmasa, bunday kadr reklamaga chiqmaydi.

## Savol-javob

### Kandinsky qanday o‘qiladi?

«Kandinskiy». Bu rassom Vasiliy Kandinskiy familiyasining lotin yozuvi.

### Kandinsky 5.0 qanday ishlatiladi?

Bu dasturchilar uchun ochiq avlod: kod va og‘irliklar GitHub’da, o‘z uskunangizda ishga tushadi. O‘rnatmasdan tez sinash uchun 6.0 demosini oling.

### Kandinsky’ni telefonga qanday yuklab olaman?

Alohida rasmiy ilova topmadik. Telefondan demo yoki saytni brauzerda oching.

### Bu bepulmi?

Ochiq kod MIT litsenziyasi bilan tarqatiladi, lekin kompyuter va vaqt pul turadi. Nima bepul, nima yo‘qligi [Kandinsky bepul](/blog/kandinsky-bepul/) maqolasida.

## Bugun nima qilish kerak

Bitta haqiqiy vazifani tanlang, demoni oching va besh qismli formula bo‘yicha uchta so‘rov bering. Eng yaxshi videoni hamkasbingizga ko‘rsating va tekshiruv jadvalidan o‘tkazing. Reklamangizga qanday kreativ kerakligini aniqlamoqchi bo‘lsangiz, Level Marketing’ning [bepul auditiga yoziling](/ariza/).

## Shu mavzuda yana

- [Kandinsky kirish: rasmiy sayt va ro‘yxatdan o‘tish](/blog/kandinsky-kirish/)
- [Kandinsky bepul: kimga ruxsat va tijoratda qayerda to‘xtaydi](/blog/kandinsky-bepul/)
- [Fotodan video: neyroset bilan mahsulot suratini jonlantirish](/blog/fotodan-video-neyroset/)
