---
title: JavaScript nima: qayerda ishlatiladi va qanday o‘rganiladi
description: JavaScript nima: veb-sahifani jonlantiradigan dasturlash tili. HTML va CSS’dan farqi, misol kod, qayerda ishlatilishi va noldan o‘rganish rejasi.
date: 2026-12-25
slug: javascript-nima
type: article
tags: JavaScript, dasturlash, veb-sayt, frontend
key: javascript-nima
rubric: biznes
cohort: biz
---

JavaScript — bu veb-sahifani interaktiv qiladigan dasturlash tili. Tugma bosilganda oyna ochiladi, formadagi xato darhol ko‘rsatiladi, narx hisoblanadi — bularning hammasi odatda JavaScript bilan yoziladi. U barcha zamonaviy brauzerlarda o‘rnatishsiz ishlaydi, serverda esa Node.js kabi muhitlar orqali qo‘llanadi.

## HTML va CSS’dan farqi

Uch texnologiya bir-birini to‘ldiradi. HTML sahifaning tuzilmasini, CSS ko‘rinishini, JavaScript esa xatti-harakatini belgilaydi.

| Texnologiya | Nima qiladi | Misol |
|---|---|---|
| HTML | tuzilma | sarlavha, forma, tugma |
| CSS | ko‘rinish | rang, o‘lcham, joylashuv |
| JavaScript | harakat | bosilganda hisoblash, tekshirish |

Java bilan adashtirmang: nomlari o‘xshash bo‘lsa ham, bular alohida tillar. Tilning standarti ECMAScript deb ataladi, amaliy ma’lumotnoma sifatida [MDN hujjatlari](https://developer.mozilla.org/en-US/docs/Web/JavaScript) qulay.

## Qayerda ishlatiladi

- Saytdagi forma, menyu, galereya va kalkulyator.
- Veb-ilovalar: kabinet, onlayn-do‘kon savati, chat.
- Server qismi va API (Node.js).
- Telegram Mini App kabi messenjer ichidagi ilovalar.
- Analitika: sahifadagi voqealarni o‘lchash kodi.

## Misol kod: narx kalkulyatori

Shartli misol: do‘kon yetkazib berish narxini hisoblaydi. Xarid 500 000 so‘mdan oshsa, yetkazish bepul, aks holda 30 000 so‘m.

```
function total(sum) {
  const delivery = sum >= 500000 ? 0 : 30000;
  return sum + delivery;
}
console.log(total(420000)); // 450000
console.log(total(650000)); // 650000
```

Brauzerda dasturchi konsolini ochib, shu kodni sinab ko‘rish mumkin. Shart, funksiya va natijani chiqarish — boshlang‘ich uch tushuncha shu yerda.

## Ko‘p uchraydigan boshlang‘ich xatolar

Yangi boshlovchilar ko‘pincha matn va sonni qo‘shib yuboradi: formadan kelgan qiymat matn bo‘lgani uchun 2 va 3 qo‘shilganda 23 chiqishi mumkin. Qiymatni avval songa aylantiring. Ikkinchi xato — xatolik xabarini o‘qimaslik: brauzer konsoli qaysi qatorda muammo borligini ko‘rsatadi. Uchinchisi — tayyor kodni tushunmasdan ko‘chirish.

## Level Marketing tajribasi: saytdagi kichik skript va lid

Biz Toshkentdagi 3 yillik marketing agentlikmiz, jamoada 25 dan ortiq mutaxassis bor: target, SMM, video va analitika. Reklama kabinetlarimiz bo‘yicha lid narxi nishaga qarab keskin farq qiladi: elektronika va asbob do‘konlarida o‘rtacha 0,39 dollar, ko‘chmas mulk va qurilishda 2,02 dollar. Bu lid-forma reklamasi raqamlari, sotuv emas.

Amaliy xulosa: lid qimmat bo‘lgan joyda saytdagi har bir yo‘qotish ham qimmatga tushadi. Shuning uchun maslahatimiz — formadagi skriptni telefonda o‘zingiz sinab ko‘ring: raqam noto‘g‘ri kiritilsa tushunarli xabar chiqadimi, yuborilgandan keyin tasdiq ko‘rinadimi, ariza menejerga yetib boradimi. Biz o‘z ishimizda lidga 30 daqiqa ichida javob berishni maqsad qilamiz, lekin ariza yo‘lda yo‘qolsa, tez javob ham yordam bermaydi. Sayt va reklama zanjirini [bepul auditda](/ariza/) birga ko‘rib chiqamiz.

## Noldan qanday o‘rganiladi

1. HTML va CSS asoslarini tushuning.
2. O‘zgaruvchi, shart, sikl, funksiya va massivni mashq qiling.
3. Sahifadagi elementlarni o‘zgartirishni (DOM) o‘rganing.
4. Uch kichik loyiha qiling: hisoblagich, vazifalar ro‘yxati, forma tekshiruvi.
5. Serverdan ma’lumot olish (fetch) va Git bilan tanishing.
6. Shundan keyingina React kabi kutubxonaga o‘ting.

Har kuni yarim soat kod yozish dam olish kunidagi uzun darsdan foydaliroq. Boshqa tillar bilan taqqoslash uchun [dasturlash tillari haqidagi maqola](/blog/dasturlash-tillari-nima/) va [Python](/blog/python-nima/) sahifasiga qarang.

## Biznes egasi uchun: buyurtma qanday beriladi

Dasturchiga “saytga JavaScript qo‘shing” demang, vazifani yozing. Namuna topshiriq:

| Band | Shartli misol |
|---|---|
| Vazifa | ta’mirlash narxini taxminiy hisoblagich |
| Kiritiladi | xona maydoni, ish turi |
| Natija | narx oralig‘i va ariza tugmasi |
| Tekshiruv | telefonda 3 xil ekran, noto‘g‘ri qiymat |
| Egalik | kod va domen kompaniyada |

Sayt yo‘q bo‘lsa, avval [konstruktor yoki dasturchi tanlovini](/blog/sayt-yasash/) o‘ylab oling: oddiy vizitkaga alohida kod shart emas.

## Kuchli va zaif tomonlari

Kuchli tomoni: hamma brauzerda ishlaydi, hamjamiyati katta, bitta til bilan sahifa ham, server ham yoziladi. Zaif tomoni: tur xatolari kech bilinadi, shuning uchun yirik loyihalarda TypeScript qo‘llanadi; ortiqcha skriptlar sahifani sekinlashtiradi, ayniqsa mobil internetda.

## Misol: sahifadagi matnni o‘zgartirish

JavaScript sahifadagi elementni topib, uning mazmunini almashtira oladi. Shartli misol: foydalanuvchi maydonga xona maydonini yozadi, tugmani bosadi va taxminiy narxni ko‘radi. Buning uchun uch ish bajariladi: maydondagi qiymatni o‘qish, uni narxga ko‘paytirish va natijani ekranga yozish.

```
const area = 40;
const pricePerMeter = 250000;
const total = area * pricePerMeter;
console.log(total); // 10000000
```

Bu yerda 40 kvadrat metr va metriga 250 000 so‘m (shartli) 10 000 000 so‘mni beradi. Haqiqiy saytda hisob taxminiy ekanini yozib qo‘ying, aks holda mijoz uni yakuniy narx deb o‘ylaydi.

## Frontend, backend va freymvorklar

| Yo‘nalish | Nima qiladi | Tanilgan vositalar |
|---|---|---|
| Frontend | foydalanuvchi ko‘radigan qism | React, Vue |
| Backend | server, ma’lumotlar, API | Node.js |
| Mobil | ilova | React Native |

Freymvork — tayyor tuzilma va qoidalar to‘plami. U katta loyihada vaqt tejaydi, ammo asoslarni bilmasdan boshlansa, xatoni topish qiyin bo‘ladi. Avval oddiy JavaScript bilan bir-ikki kichik loyiha qiling.

## Sayt tezligi va xavfsizlik

Har qo‘shilgan skript sahifani og‘irlashtiradi. Keraksiz kengaytma va hisoblagichlarni olib tashlang, sahifani mobil internetda sinang. Foydalanuvchi kiritgan ma’lumotni faqat brauzerda tekshirish yetarli emas: server ham qayta tekshirishi kerak. Maxfiy kalitlarni sahifa kodiga yozmang, chunki uni har kim ko‘ra oladi. Tashqi kutubxonani faqat rasmiy manbadan ulang.

## Savol-javob

### JavaScript bepulmi?

Ha. Til ochiq standartga asoslangan, brauzer va matn muharriri yetarli.

### JavaScript va Java bir xilmi?

Yo‘q. Ular sintaksisi, qo‘llanishi va ishga tushishi bilan farqlanadi.

### O‘rganish uchun kuchli matematika kerakmi?

Veb-ishlar uchun maktab darajasi va mantiqiy fikrlash odatda yetadi.

### Saytda JavaScript o‘chirilsa nima bo‘ladi?

Matn ko‘rinishi mumkin, lekin kalkulyator, savat va ayrim formalar ishlamaydi.

## Xulosa

JavaScript — vebning harakat tili. Kichik kalkulyator yoki forma tekshiruvidan boshlang. Saytingizdan ariza kam kelayotgan bo‘lsa, bepul auditga yoziling.

## Shu mavzuda yana

- [Dasturlash tillari nima: turlari va qaysi birini tanlash](/blog/dasturlash-tillari-nima/)
- [Python nima: nima uchun ishlatiladi va qanday o‘rganiladi](/blog/python-nima/)
- [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/)
