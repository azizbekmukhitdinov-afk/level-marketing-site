---
title: Meta’da domenni tasdiqlash: DNS, meta teg yoki fayl orqali
description: Meta biznes portfelida domenni tasdiqlash: DNS TXT yozuvi, meta teg va HTML fayl usullari, qaysi biri qachon qulay, xatolar va havolalarni tahrirlash nazorati.
date: 2026-12-01
slug: meta-domen-tasdiqlash
type: article
tags: meta ads, domen, dns, biznes portfel
key: meta-domen-tasdiqlash
rubric: target
---

Domenni tasdiqlash — saytingiz domeni sizning Meta biznes portfelingizga tegishli ekanini isbotlash. Bu besh daqiqalik ish, lekin ko‘p kompaniyalar uni yillar davomida qoldirib ketadi va keyin biznes verifikatsiyasi, havolalar yoki agentlik almashganda muammoga duch keladi. Quyida uchta usulni, qaysi biri sizga qulayligini va eng ko‘p uchraydigan xatolarni ko‘rib chiqamiz.

## Domenni tasdiqlash nima beradi

Meta ishlab chiquvchilar hujjatlariga ko‘ra, domen tasdiqlangach uning egasi [havolalar va kontentni tahrirlash huquqlarini boshqaradi](https://developers.facebook.com/docs/sharing/domain-verification): kim sizning saytingizga olib boradigan havola uchun sarlavha, rasm va tavsifni o‘zgartira olishini siz belgilaysiz. Bu domeningizdan boshqalar noto‘g‘ri ma’lumot tarqatishi uchun foydalanishini qiyinlashtiradi.

Amaliy foydalari:

- **Havola ko‘rinishi nazorati.** Saytingizga havola qo‘yilgan post va reklamalarda sarlavha va rasmni faqat siz ruxsat bergan portfellar o‘zgartira oladi.
- **Biznes verifikatsiyasi osonlashadi.** Tasdiqlangan domen verifikatsiyada tasdiqlash usullaridan biri bo‘lib xizmat qiladi. Batafsil — [Meta’da biznes verifikatsiyasi: hujjatlar va rad etish sabablari](/blog/meta-biznes-verifikatsiya/).
- **Aktivlar egaligi aniq bo‘ladi.** Agentlik yoki frilanser almashganda domen sizning portfelingizda qoladi.
- **Hodisalar bilan tartib.** 2020-yil oxirida iOS 14 o‘zgarishlari paytida Meta pikseli bir nechta portfelda ishlatiladigan reklama beruvchilarga [domenni tasdiqlashni tavsiya qilgan](https://developers.facebook.com/blog/post/2020/12/16/preparing-partners-ios-14-mobile-web-advertising) edi, shunda hodisalar sozlamalari buzilmaydi. Keyinchalik Meta hodisalarni sozlash tartibini soddalashtirdi, ammo Events Manager hozir ham domen bo‘yicha ogohlantirish chiqarsa, avval domenni tasdiqlang.

Pikselni o‘zi qanday o‘rnatishni [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/) maqolasida yozganmiz.

## Qaysi domenni tasdiqlash kerak

Meta asosiy domenni, ya’ni «effektiv yuqori daraja domeni plyus bitta» (eTLD+1) ni tasdiqlashni so‘raydi. Masalan, shop.oilamebel.uz va www.oilamebel.uz uchun tasdiqlanadigan domen — oilamebel.uz. Bir nechta subdomen uchun alohida-alohida ish qilish shart emas.

Muhim cheklov: agar sayt konstruktorning bepul subdomenida turgan bo‘lsa (masalan, nimadir.konstruktor.com ko‘rinishida), uning DNS’ini siz boshqarmaysiz va domenni o‘zingizniki sifatida tasdiqlay olmaysiz. Reklama uchun o‘z domeningiz bo‘lgani ma’qul — bu haqda [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/) maqolasida ham aytilgan.

Agar agentlik mijoz uchun ishlasa, Meta qo‘llanmasiga ko‘ra domen [egasining portfelida tasdiqlanishi](https://developers.facebook.com/docs/sharing/domain-verification/verifying-your-domain) kerak, keyin ega unga agentlikka kirish beradi. Agentlik portfelida tasdiqlangan domen hamkorlik tugaganda muammo tug‘diradi. Kirishni to‘g‘ri berish tartibi — [Agentlikka reklama kabinetiga kirish: aktivlar sizda qolsin](/blog/agentlikka-kabinetga-kirish/).

## Uch usul: qaysi biri sizga mos

Business Settings → Brand Safety → Domains bo‘limida «Add» tugmasini bosib, domenni kiritasiz va usulni tanlaysiz. Bitta usulni bajarish kifoya.

| Usul | Nima qilinadi | Kimga qulay | Kerakli kirish |
|---|---|---|---|
| DNS TXT yozuvi | Domen DNS’iga Meta bergan TXT qatorini qo‘shasiz | Domen paneliga kirishi bor har kimga | Registrator yoki hosting paneli |
| Meta teg | Bosh sahifa kodidagi head qismiga teg qo‘shasiz | Sayt konstruktori yoki CMS ishlatayotganlarga | Sayt admin paneli |
| HTML fayl | Meta bergan faylni sayt ildiz papkasiga yuklaysiz | O‘z serveri bor saytlarga | Hosting fayl menejeri yoki FTP |

Bizning tavsiyamiz — DNS usuli. U sayt qayta yasalganda yoki dizayn o‘zgarganda yo‘qolmaydi, meta teg esa yangi shablon bilan o‘chib ketishi mumkin. Meta uchala usulda ham yozuv, teg yoki fayl joyida qolishini so‘raydi, chunki tekshiruv vaqti-vaqti bilan takrorlanadi.

## DNS TXT usuli qadam-baqadam

1. Domains bo‘limida domeningizni tanlang va DNS Verification yorlig‘ini oching.
2. Meta bergan TXT qiymatini nusxalang.
3. Domen registratori yoki hosting panelida DNS sozlamalariga kiring.
4. Yangi TXT yozuvi qo‘shing: Host maydoniga panel talab qilsa «@» yozing, qiymatga Meta qatorini qo‘ying.
5. Saqlang va bir oz kuting.
6. Meta’da Verify tugmasini bosing.

Meta qo‘llanmasida aytilishicha, DNS o‘zgarishi odatda bir necha daqiqada tarqaladi, lekin 72 soatgacha cho‘zilishi mumkin. Shuning uchun birinchi urinishda «tasdiqlanmadi» chiqsa, yozuvni o‘chirib qayta qo‘shmang — kuting.

## Meta teg va HTML fayl usullari

Meta teg usulida Meta bergan qatorni bosh sahifaning head qismiga qo‘shasiz. Ko‘p konstruktorlarda buning uchun «sahifa sozlamalari», «qo‘shimcha kod» yoki «HTML head» degan maydon bor. Qo‘shgandan keyin bosh sahifani brauzerda ochib, sahifa kodini ko‘ring: teg haqiqatan joyida turibdimi. Keyin Verify bosing.

HTML fayl usulida Meta’dan faylni yuklab olasiz va uni saytning ildiz papkasiga joylaysiz, ya’ni fayl oilamebel.uz/fayl-nomi.html manzilida ochilishi kerak. Bu usul uchun hostingda ildiz papkaga kirish huquqi kerak, shuning uchun konstruktorlarda u ko‘pincha ishlamaydi.

## Tasdiqlanmasa: tez-tez uchraydigan xatolar

| Belgi | Ehtimoliy sabab | Nima qilish kerak |
|---|---|---|
| DNS usulida «topilmadi» | O‘zgarish hali tarqalmagan | 1–24 soat kuting, keyin qayta tekshiring |
| DNS yozuvi bor, lekin tasdiqlanmaydi | Yozuv subdomenga (www) qo‘shilgan | TXT’ni asosiy domenga (@) qo‘shing |
| Meta teg topilmadi | Teg body ichida yoki boshqa sahifada | Tegni bosh sahifa head qismiga ko‘chiring |
| Teg bor edi, keyin tasdiq yo‘qoldi | Shablon almashganda teg o‘chib ketgan | Tegni qaytaring yoki DNS usuliga o‘ting |
| «Domen boshqa portfelda» | Avval agentlik yoki eski xodim tasdiqlagan | U portfeldan domenni olib tashlashni so‘rang |
| HTML fayl 404 beradi | Fayl ildiz emas, ichki papkaga yuklangan | Faylni ildiz papkaga ko‘chiring |

## Tasdiqlangandan keyin nima qilish

Domen yashil «Verified» holatiga o‘tgach, ish tugamaydi. Uchta odatni joriy qiling:

- **Kirishni tartibga soling.** Domains bo‘limida domenga qaysi odamlar va qaysi hamkor portfellar kirishi borligini ko‘ring. Agentlikka faqat ish uchun kerakli darajadagi kirishni bering, xodim ketganda esa uni darhol olib tashlang.
- **Aktivlar ro‘yxatini yuriting.** Oddiy jadvalda domen, uni tasdiqlash usuli, DNS paneliga kirish kimda ekanini va tasdiqlangan sanani yozib qo‘ying. Bir yildan keyin bu ma’lumotni eslash qiyin bo‘ladi.
- **Sayt o‘zgarganda tekshiring.** Hosting, registrator yoki sayt shablonini almashtirganingizda Domains bo‘limida holat o‘zgarmaganini ko‘ring. DNS boshqa provayderga ko‘chirilganda TXT yozuvi ko‘pincha unutiladi.

Bu uch odat agentlik almashganda yoki xodim ketganda bir necha kunlik yozishmalarni tejaydi.

## Shartli misol: tasdiqlash rejasi

Shartli misol. Mebel do‘koni ikki sayt bilan ishlaydi: asosiy oilamebel.uz va aksiyalar uchun sale.oilamebel.uz. Sayt konstruktorda, domen esa registratorda. Mas’ul — marketolog.

- **1.** Tasdiqlanadigan domen: faqat oilamebel.uz (eTLD+1), sale subdomeni ham shu bilan qamraladi.
- **2.** Usul: DNS TXT, chunki konstruktor shabloni yiliga 2–3 marta yangilanadi va meta teg yo‘qolish xavfi bor.
- **3.** Vaqt: yozuv qo‘shish 5 daqiqa, DNS yozuvining TTL qiymati 3600 soniya bo‘lsa, birinchi tekshiruvni taxminan 1 soatdan keyin qilish mantiqli.
- **4.** Natija: domen do‘kon portfelida, agentlik faqat kirish huquqi bilan ishlaydi.

Hisob-kitob oddiy: jami ish vaqti 10–15 daqiqa. Taqqoslash uchun, agar domen eski agentlik portfelida tasdiqlangan bo‘lib chiqsa va uni qaytarish uchun yozishmalar bir hafta davom etsa, shu hafta davomida havola ko‘rinishini nazorat qilish va domen orqali verifikatsiya sizda bo‘lmaydi.

## Savol-javob

### Domen tasdiqlanmasa reklama ishlamaydimi?

Ishlaydi. Domenni tasdiqlash reklama ko‘rsatish uchun shart emas. Ammo havolalarni nazorat qilish, biznes verifikatsiyasi va aktivlar egaligi uchun u kerak, shuning uchun uni bir marta qilib qo‘ygan ma’qul.

### Bitta domenni ikki portfelda tasdiqlash mumkinmi?

Domen bitta portfelga tegishli bo‘lishi kerak — odatda biznes egasining portfeliga. Boshqa portfellar (agentlik, filial) unga ega tomonidan beriladigan kirish orqali ishlaydi.

### TXT yozuvini keyin o‘chirsam bo‘ladimi?

Yo‘q. Meta tekshiruvni vaqti-vaqti bilan takrorlaydi va yozuv topilmasa, tasdiq bekor bo‘lishi mumkin. Yozuv sayt ishiga ta’sir qilmaydi, uni qoldiring.

### Sayt Instagram’dagi Taplink kabi sahifada bo‘lsa-chi?

Bunday xizmatlarning subdomenini o‘zingizniki sifatida tasdiqlay olmaysiz, chunki DNS ular qo‘lida. Reklama va verifikatsiya uchun o‘z domeningizni oling va unga hech bo‘lmasa bitta sahifa joylang.

## Xulosa

Domenni tasdiqlash — kichik texnik ish, lekin u havolalaringizni nazorat qilish, biznes verifikatsiyasi va aktivlar egaligini tartibga soladi. Asosiy domenni tanlang, DNS TXT usulini afzal ko‘ring, yozuvni o‘chirmang va domenni faqat o‘z portfelingizda tasdiqlang. Portfel, domen va piksel to‘g‘ri sozlanganini tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Meta biznes portfeli (Business Manager): ochish va sozlash](/blog/meta-business-portfolio/)
- [Atributsiya oynasi Meta’da: hisobotdagi natijani qanday o‘qish](/blog/meta-atributsiya-oynasi/)
- [Kabinetdagi lidlar va CRM mos kelmasa: 7 sabab va tekshiruv](/blog/kabinet-va-crm-lidlar/)
