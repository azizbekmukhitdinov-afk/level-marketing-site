---
title: Tilda saytiga Meta pikselini o‘rnatish tartibi va tekshiruv
description: Tilda saytiga Meta pikselini o‘rnatish tartibi: Pixel ID bilan sozlash, kod orqali usul, Conversions API, avtomatik hodisalar va tekshirish ro‘yxati.
date: 2026-12-27
slug: tilda-saytiga-meta-pikselini-ornatish-tartibi
type: article
tags: tilda, meta pixel, conversions api, sayt, target
key: tilda-saytiga-meta-pikselini-ornatish-tartibi
rubric: sotuv
cohort: biz3
---

Tilda saytiga Meta pikselini o‘rnatish tartibi oddiy: sayt sozlamalarida Analitika bo‘limidagi Facebook Pixel maydoniga Pixel ID kiritasiz, saqlaysiz va barcha sahifalarni qayta nashr qilasiz. Forma yuborilganda Lead hodisasi avtomatik ketadi. Muqobil yo‘l — piksel kodini head qismiga qo‘yish.

## Boshlashdan oldin

Sizga Meta’da yaratilgan piksel va uning ID raqami, Tilda loyihasiga sozlash huquqi va domen kerak. ID raqami Events Manager’da pikselning umumiy sahifasida ko‘rinadi. Piksel kompaniyaning kabineti yoki portfelida yaratilsin, xodimning shaxsiy hisobida emas. Piksel nima qilishini bilmasangiz: [Piksel nima: reklama pikseli qanday ishlaydi](/blog/piksel-nima/).

## 1-usul: Pixel ID orqali

[Tilda yordam markazi](https://help-ru.tilda.cc/facebook-pixel) va [savol-javob sahifasi](https://tilda.cc/ru/answers/a/facebook-pixel/) tavsiflaydigan yo‘l:

1. Sayt sozlamalarini oching.
2. «Analitika» bo‘limida Facebook Pixel maydonini toping.
3. Pixel ID’ni kiriting va saqlang.
4. Saytning barcha sahifalarini qayta nashr qiling.

Qayta nashr qilish shart, aks holda o‘zgarish saytga chiqmaydi.

## 2-usul: kod orqali

Kod qo‘lda kerak bo‘lsa, Meta’dan piksel kodini nusxalang, Tilda’da sayt sozlamalari → qo‘shimcha → head qismiga HTML kod bo‘limiga joylang, saqlang va qayta nashr qiling ([inglizcha yordam sahifasi](https://help.tilda.cc/facebook-pixel) ham shu yo‘lni ko‘rsatadi). **Ikkala usulni birga qo‘llamang**: kod ikki nusxa bo‘lib, hodisalar ikki marta sanalishi mumkin: [Piksel hodisalari ikki marta sanalsa nima qilish kerak](/blog/piksel-hodisalari-ikki-marta-sanalsa-nima-qilish/).

## Tilda avtomatik yuboradigan hodisalar

Yordam sahifasidagi ro‘yxat bo‘yicha:

| Hodisa | Qachon ketadi |
|---|---|
| PageView | Sahifa ko‘rilganda |
| Lead | Forma muvaffaqiyatli yuborilganda |
| InitiateCheckout | Valyuta va narx ko‘rsatilgan savat yuborilganda |
| ViewContent | Belgi yoqilgan popup yoki tugmada |
| AddToCart | ST100 savat blokida belgi yoqilgan bo‘lsa |

Boshqa amallar (masalan, telefon raqamini bosish) uchun kodga qo‘shimcha kerak. Lead avtomatik yuborilishini xohlamasangiz, yordam sahifasida buni o‘chiradigan maxsus skript berilgan.

## Level Marketing tajribasi: forma yoki qo‘ng‘iroq

Level Marketing — Toshkentdagi marketing agentligi. Meta lid-forma reklama kabinetlarimiz bo‘yicha B2B va ishlab chiqarish sohasida o‘rtacha ariza narxi 1,89 $: viloyatlarda 1,33 $, Toshkentda 2,18 $. Bu raqamlar Meta’ning lid formasiga tegishli, sayt formasiga emas, shuning uchun saytingiz natijasini o‘zingiz o‘lchang.

B2B’da amaliy kuzatuvimiz: ko‘pincha forma o‘rniga qo‘ng‘iroq tugmasi yaxshiroq ishlaydi. Agar Tilda sahifangizda telefon tugmasi bo‘lsa, uning bosilishini ham hisoblashni rejalashtiring — aks holda reklama kabinetida faqat formalar ko‘rinadi va haqiqiy murojaatning bir qismi yo‘qoladi. Sayt va kuzatuvni birga ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

Sinov arizasidan keyin telefon va forma murojaatlarini bitta jadvalda yuriting, shunda qaysi biri ishlayotgani ko‘rinadi.

## Conversions API’ni ulash

Conversions API — hodisani server orqali yuborish. Yordam sahifasiga ko‘ra: Events Manager’da ma’lumot manbasi qo‘shib (Web), Conversions API usulini tanlaysiz, piksel sozlamalarida kirish tokeni yaratasiz. Keyin Tilda’da sayt sozlamalari → Formalar → Facebook Conversion API bo‘limiga Pixel ID va tokenni kiritib saqlaysiz. So‘ng kerakli formaning kontent sozlamalarida Facebook Conversion API qabul qiluvchisini belgilaysiz. Ulanganda bitta sinov Lead hodisasi tilda.cc domenidan yuboriladi.

Tokenni parol kabi saqlang: chatga yubormang. Piksel va server birga ishlayotganda bitta arizaning ikki marta sanalmaganini tekshiring. Umumiy tushuntirish: [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/).

## Tekshirish ro‘yxati

- Sahifalar qayta nashr qilingan.
- [Meta Pixel Helper nima va qanday ishlatiladi: tekshiruv](/blog/meta-pixel-helper-nima-va-qanday-ishlatiladi/) bitta piksel ko‘rsatyapti.
- Sinov arizasi Events Manager’da bitta Lead bo‘lib ko‘rindi.
- Barcha sahifalarda, jumladan rahmat sahifasida kod bor.
- Sayt domeni to‘g‘ri ulangan va HTTPS ishlayapti.
- Maxfiylik siyosatida ma’lumot yig‘ilishi haqida yozilgan.

## Shartli misol

Toshkentdagi mebel buyurtmasi sahifasi: ID kiritildi, qayta nashr qilindi, lekin Lead yo‘q. Tekshirsa, forma xizmatga ulanmagan va yuborilmayapti. Forma qabul qiluvchisi sozlangach, sinov ariza hodisani beradi.

## Lead qayerdan kelayotganini ajratish

Saytda bir nechta forma bo‘lsa, hodisalar bir xil ko‘rinadi. Qaysi sahifa yoki forma ko‘proq ariza berayotganini bilish uchun reklama havolalariga UTM-belgi qo‘ying ([UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/)) va ariza jadvalida manba ustunini yuriting. Shunda Meta’dagi Lead soni bilan sizdagi ariza soni yonma-yon turadi.

| Ustun | Namuna (shartli) |
|---|---|
| Sana | 12-mart |
| Forma | Bosh sahifa, narx formasi |
| Manba | instagram / mart aksiyasi |
| Aloqa natijasi | Gaplashildi |
| Sotuv | Ha yoki yo‘q |

## Ko‘p uchraydigan xatolar

- Pixel ID o‘rniga reklama kabineti raqami kiritilgan — bu ikki xil raqam.
- Saqlangan, lekin sahifalar qayta nashr qilinmagan.
- Kod faqat bitta sahifaga qo‘yilgan, rahmat sahifasida yo‘q.
- ID ham, kod ham qo‘yilgan.
- Sinov o‘z telefoningizda reklama blokirovkasi bilan o‘tkazilgan va hodisa ko‘rinmagan.
- Forma ariza qabul qiluvchisiga ulanmagan, shuning uchun yuborish muvaffaqiyatli bo‘lmaydi.

## Pikseldan keyin nima qilish

Piksel o‘rnatilgani reklama darhol yaxshilanadi degani emas. Avval bir necha kun hodisalar to‘g‘ri kelayotganini kuzating. Keyin kampaniya maqsadini hodisaga moslang va saytga kirganlardan auditoriya yig‘ishni o‘ylang: [Retargeting: sotib olmaganlarni qanday qaytarish mumkin](/blog/retargeting-qanday-ishlaydi/). Mijozlar ma’lumoti bilan ishlashda maxfiylik siyosatini yangilang va faqat kerakli ma’lumotni so‘rang. Sayt yangi shablonga o‘tkazilsa yoki forma almashsa, sinov arizasini yana yuboring: o‘zgarishlardan keyin kuzatuv sezilmasdan buzilishi mumkin.

O‘rnatgan sana va kim o‘rnatganini ham yozib qo‘ying, keyingi muammoda qidirish osonlashadi.

## Savol-javob

### Tilda’ning bepul tarifida ishlaydimi?

Yordam sahifasida tarif cheklovi aytilmagan; o‘z tarifingizda bo‘limlar ochiqligini tekshiring va Tilda narx sahifasiga qarang.

### Hodisa darhol ko‘rinadimi?

Events Manager’da biroz kechikish bo‘lishi mumkin; sahifani yangilab qayta tekshiring.

### Domen almashtirsam?

Piksel ID sozlamada qoladi, lekin qayta nashr qilib, hodisalarni yana sinang.

## Xulosa

ID’ni bitta joyga kiriting, qayta nashr qiling, sinov arizasi bilan tekshiring va kerak bo‘lsa Conversions API’ni qo‘shing. Yordam kerak bo‘lsa, [bepul audit](/ariza/) mavjud.

## Shu mavzuda yana

- [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/)
- [Piksel hodisalari ikki marta sanalsa nima qilish kerak](/blog/piksel-hodisalari-ikki-marta-sanalsa-nima-qilish/)
- [Meta Pixel Helper nima va qanday ishlatiladi: tekshiruv](/blog/meta-pixel-helper-nima-va-qanday-ishlatiladi/)
