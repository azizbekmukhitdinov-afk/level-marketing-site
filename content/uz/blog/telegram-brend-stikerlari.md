---
title: Telegram brend stikerlari va emoji: yaratish va tarqatish
description: Brend uchun Telegram stikerlar va custom emoji to‘plami: rasmiy @Stickers bot, fayl formatlari va o‘lchamlar, odamlar qaysi stikerlarni ishlatadi, qanday tarqatish.
date: 2026-12-01
slug: telegram-brend-stikerlari
type: article
tags: Telegram, stikerlar, brend, custom emoji
key: telegram-brend-stikerlari
rubric: brend
---

Brend stikeri — bu mijozlar o‘z suhbatlarida ishlatadigan kichik reklama. Agar stiker kulgili yoki foydali bo‘lsa, odamlar uni do‘stlariga yuboradi va brendingiz har kuni yuzlab chatlarda ko‘rinadi, buning uchun bir so‘m ham to‘lamaysiz. Lekin ko‘p kompaniyalar logotipni 20 xil rangda chizib, «stikerpak» deb chiqaradi — uni hech kim ishlatmaydi. Quyida texnik talablar, yaratish tartibi va stikerni haqiqatan ishlatiladigan qilish qoidalarini ko‘rib chiqamiz.

## Stiker, custom emoji va guruh to‘plami: nima farq

Telegram’da brend uchun uch xil vosita bor:

| Vosita | Qayerda ko‘rinadi | Kim ishlata oladi | Brend uchun vazifasi |
|---|---|---|---|
| Stikerlar to‘plami | Chatda alohida katta rasm | Istalgan foydalanuvchi | Hissiyot, hazil, «reaksiya» |
| Custom emoji to‘plami | Matn ichida, reaksiyalarda | Yuborish uchun Telegram Premium kerak | Postlarni bezash, belgi va ikonkalar |
| Guruh stikerlari | Guruh a’zolari uchun | Guruh a’zolari (boost darajasiga bog‘liq) | Hamjamiyat ichki tili |

Telegram [FAQ sahifasiga](https://telegram.org/faq) ko‘ra, custom emoji’ni hamma ko‘radi, lekin ularni yuborish Telegram Premium talab qiladi. Shu sahifada guruh boostlari barcha a’zolar uchun custom emoji to‘plamini ochishi mumkinligi ham aytilgan. Shuning uchun keng auditoriya uchun asosiy vosita — oddiy stikerlar, custom emoji esa ko‘proq kanal postlarini bezash va Premium foydalanuvchilar uchun qo‘shimcha.

## Texnik talablar

Talablar Telegram’ning rasmiy [stikerlar sahifasida](https://core.telegram.org/stickers) berilgan. Asosiylari:

| Tur | Format | O‘lcham | Cheklovlar |
|---|---|---|---|
| Statik stiker | PNG yoki WEBP | Bir tomoni aynan 512 px, ikkinchisi 512 px yoki kamroq | Shaffof fon tavsiya etiladi |
| Animatsion stiker | TGS (Lottie) | 512×512 px kanvas | 3 soniyagacha, 60 FPS, 64 KB gacha, takrorlanuvchi |
| Video stiker | WEBM, VP9 kodek | Bir tomoni 512 px | 3 soniyagacha, 30 FPS gacha, 256 KB gacha, ovozsiz |
| Custom emoji | Yuqoridagi formatlar | Aynan 100×100 px | Kichik o‘lchamda o‘qilishi kerak |

To‘plam hajmi bo‘yicha Telegram [Bot API](https://core.telegram.org/bots/api#addstickertoset) hujjatida: emoji to‘plamida 200 tagacha, boshqa to‘plamlarda 120 tagacha stiker bo‘lishi mumkin. Brend uchun bu chegaraga yetish shart emas — 12–24 ta yaxshi stiker 100 ta o‘rtachadan foydaliroq.

Animatsion TGS stikerlar Adobe After Effects va Telegram’ning Bodymovin-TG plagini orqali tayyorlanadi, bu dizaynerdan alohida ko‘nikma talab qiladi. Video stikerlar oddiyroq: qisqa animatsiyani WEBM formatiga eksport qilish yetadi.

## Qanday yaratiladi: rasmiy bot va ilova ichidagi muharrir

Ikki yo‘l bor.

**1. @Stickers rasmiy boti.** Bu professional to‘plam uchun asosiy yo‘l. Rasmiy sahifada bot funksiyalari matnli buyruqlar orqali ishlashi aytilgan. Botni oching, `/start` bosing va menyudan yangi to‘plam yaratishni tanlang (statik, video yoki emoji turini). Keyin har bir stikerni fayl sifatida yuborasiz, unga mos emoji belgilaysiz, oxirida to‘plam nomi va qisqa havola nomini kiritasiz. Natijada `t.me/addstickers/nom` ko‘rinishidagi havola olasiz. Bot menyusi vaqt o‘tishi bilan o‘zgaradi, shuning uchun aniq buyruqlarni botning o‘zidan ko‘ring.

**2. Ilova ichidagi stiker muharriri.** Telegram [blogida](https://telegram.org/blog/sticker-maker) tasvirlanganidek, ilovada fotosuratdan stiker yasash mumkin: fon bir bosishda olib tashlanadi, matn va rasm qo‘shiladi, tayyor stikerni o‘z to‘plamingizga qo‘shasiz. Bu tez sinov uchun qulay (masalan, xodimlar fotolaridan hazil to‘plam), lekin brend uslubidagi to‘plam uchun dizayner chizgan fayllar yaxshiroq.

Muhim: to‘plam uni yaratgan akkauntga bog‘lanadi. Shaxsiy akkauntdan emas, kompaniya nazoratidagi akkauntdan yarating va unga ikki bosqichli himoya qo‘ying — bu haqda [biznes akkaunt xavfsizligi](/blog/biznes-akkaunt-xavfsizligi/) maqolasida yozganmiz.

## Odamlar qaysi stikerlarni ishlatadi

Stiker reklama banneri emas, u suhbatdagi so‘z o‘rnini bosadi. Odamlar stikerni o‘zlarini ifodalash uchun yuboradi, sizni reklama qilish uchun emas. Shu sababli qoidalar:

- **Har bir stiker — tayyor javob.** «Rahmat», «Kelishdik», «Kutyapman», «Yo‘ldaman», «Tabriklayman», «Voy!», «Ish ko‘p» kabi kundalik vaziyatlar. Avval 20 ta tez-tez yoziladigan iborani ro‘yxatga oling, keyin chizing.
- **Qahramon, logotip emas.** Brendning maskoti yoki personaj hissiyot ko‘rsata oladi, logotip esa yo‘q. Logotipni kichik detal sifatida qoldiring.
- **Mahalliy til va hazil.** O‘zbek va rus tilidagi qisqa yozuvlar, mahalliy vaziyatlar (tirbandlik, to‘y, choy) stikerni «o‘zimizniki» qiladi.
- **Kichik o‘lchamda o‘qilishi.** Stiker chatda kichik ko‘rinadi; matn 2–3 so‘zdan oshmasin, chiziqlar qalin bo‘lsin.
- **Yagona uslub.** Ranglar va chiziq [brendbuk](/blog/brendbuk-nima/) bilan mos bo‘lsin, shunda stiker brendni tanitadi.
- **Ovoz ohangi.** Stikerdagi iboralar brendning [ovoz ohangi](/blog/brend-ovoz-ohangi/)ga mos bo‘lishi kerak: bank stikeri va qahvaxona stikeri turlicha «gapiradi».

| Yaxshi stiker | Yomon stiker |
|---|---|
| Maskot «Rahmat!» deb qo‘l silkitadi | Logotip oq fonda |
| «Yo‘ldaman» — mashinada shoshayotgan personaj | Mahsulot fotosurati va narx |
| Bitta kuchli hissiyot | Bir rasmda uch xabar |
| 2–3 so‘zlik yozuv | Uzun shior |

## Shartli misol: qahvaxona tarmog‘i

Shartli misol. Toshkentdagi 5 filialli qahvaxona tarmog‘ining Telegram kanalida 6 000 obunachi bor. Tarmoq maskot (stakan-personaj) bilan 16 ta statik stiker buyurtma qiladi:

- dizayner xizmati: 16 stiker × 150 000 so‘m = 2,4 mln so‘m;
- tarqatish: kanalda post, kassadagi QR-kod, sadoqat botida «sovg‘a» sifatida;
- 2 oyda to‘plamni 1 200 kishi qo‘shdi deb faraz qilaylik;
- har bir faol foydalanuvchi haftasiga o‘rtacha 3 marta stiker yuborsa, va har stikerni 1–2 kishi ko‘rsa, oyiga taxminan 1 200 × 3 × 4 × 1,5 ≈ 21 600 ta ko‘rish bo‘ladi.

Bitta ko‘rish narxi juda past chiqadi, lekin bu «tanilish» ko‘rsatkichi, sotuv emas. Stikerni sotuvga bog‘lash uchun uni aksiya bilan birga bering: masalan, «stikerpakni qo‘shib, kassada ko‘rsating — kapuchino 10% arzon». Shunda nechta odam kelganini sanaysiz. Brend tanilishini qanday o‘lchash haqida [brend tanilishi](/blog/brend-tanilishi/) maqolasida batafsil yozganmiz.

## Tarqatish: stikerpak o‘z-o‘zidan tarqalmaydi

To‘plam havolasi tayyor bo‘lgach, uni odamlar ko‘radigan joylarga qo‘ying:

1. Kanalda e’lon post: 3–4 ta eng yaxshi stikerni ko‘rsating va havolani bering.
2. Kanal tavsifiga va pin qilingan postga havola qo‘shing.
3. Botingizda xush kelibsiz xabari yoki sadoqat dasturida «sovg‘a» sifatida bering.
4. Oflayn: kassa, menyu, paket yoki chekdagi QR-kod.
5. Xodimlar mijozlar bilan yozishmada stikerlardan foydalansin — bu eng tabiiy namoyish.
6. Mijozlardan stiker g‘oyalarini so‘rang: bunday ishtirok [UGC kontent](/blog/ugc-kontent/) kabi ishlaydi va yangi to‘plamga sabab bo‘ladi.

## Chiqarishdan oldin tekshiruv ro‘yxati

- 20 ta kundalik ibora ro‘yxati tuzilgan va har biriga bitta stiker to‘g‘ri keladi.
- Har bir fayl o‘lcham va hajm talablariga mos, shaffof fon tekshirilgan.
- Har bir stikerga mos emoji belgilangan — Telegram stikerni shu emoji orqali taklif qiladi.
- To‘plam nomi brend nomini o‘z ichiga oladi, havola nomi qisqa va esda qoladigan.
- To‘plam kompaniya akkauntida, akkauntga ikki bosqichli himoya qo‘yilgan.
- Dizayner bilan shartnomada personaj va fayllarga huquq kompaniyaga o‘tishi yozilgan.
- E’lon posti, QR-kod va bot xabari tayyor, aksiya sharti (agar bo‘lsa) kassirlarga tushuntirilgan.

## Ko‘p uchraydigan xatolar

- **Logotip to‘plami.** Hech kim do‘stiga logotip yubormaydi.
- **Juda ko‘p stiker birdan.** 60 ta o‘rtacha stiker o‘rniga 16 ta kuchli stiker chiqaring, keyin to‘ldiring.
- **Shaxsiy akkauntdan yaratish.** Xodim ketsa, to‘plamni boshqarish ham ketadi.
- **Talablarga mos kelmagan fayllar.** 512 px yoki fayl hajmi chegarasini buzsangiz, bot faylni qabul qilmaydi.
- **Bir marta e’lon qilib unutish.** To‘plamni bayramlarga yangi stikerlar bilan yangilab turing.
- **Begona personaj yoki shrift.** Boshqa mualliflarning personajlarini ishlatish huquqiy muammoga olib keladi; dizayner bilan huquqlarni shartnomada belgilang.

## Savol-javob

### Brend stikerlarini yaratish pullimi?

Telegram’da to‘plam yaratish va joylash uchun to‘lov talab qilinmaydi. Xarajat faqat dizaynga ketadi: statik stikerlar arzonroq, animatsion TGS esa qimmatroq va uzoqroq tayyorlanadi.

### Custom emoji to‘plamini qilish kerakmi?

Agar kanalingiz postlarida belgilardan ko‘p foydalansangiz, ha. Lekin yuborish uchun Premium kerakligini hisobga oling: keng auditoriya uchun avval oddiy stikerlar, keyin emoji.

### Stikerlarni qanchalik ko‘p ishlatishganini bilsa bo‘ladimi?

@Stickers botida to‘plamlar bo‘yicha ma’lumot bo‘lishi mumkin — menyusini tekshiring. Biznes uchun ishonchli usul — stikerni aksiya yoki QR-kod bilan bog‘lab, harakatni sanash.

### To‘plamga keyin stiker qo‘shsa bo‘ladimi?

Ha, to‘plamni yaratgan akkaunt keyinroq yangi stikerlar qo‘shishi va almashtirishi mumkin. Shuning uchun to‘plam kompaniya nazoratidagi akkauntda bo‘lishi muhim.

## Xulosa

Brend stikeri — kundalik suhbatga kirib boradigan arzon tanilish vositasi, lekin u faqat foydali va hissiyotli bo‘lsa ishlaydi. Personaj, tayyor iboralar, texnik talablarga rioya va doimiy tarqatish — asosiy shartlar. Stiker va boshqa brend vositalari sizning Telegram strategiyangizga qanday mos kelishini bilmoqchi bo‘lsangiz, Level Marketing’dan bepul audit so‘rang.

## Shu mavzuda yana

- [Brend nima: turlari, misollar va tayyor brend shabloni](/blog/brend-nima/)
- [Hamjamiyat marketingi: brend atrofida jamoa qurish](/blog/hamjamiyat-marketingi/)
- [Telegram kanalni noldan qanday o‘stirish mumkin](/blog/telegram-kanal-osish/)
