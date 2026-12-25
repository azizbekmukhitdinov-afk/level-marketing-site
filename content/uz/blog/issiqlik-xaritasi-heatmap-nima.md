---
title: Issiqlik xaritasi (heatmap) nima va qanday o‘qiladi
description: Issiqlik xaritasi nima: bosish, aylantirish va harakat xaritalari, qanday o‘qiladi, bepul vositalar, telefon sahifasi tahlili va tuzatish jadvali.
date: 2026-12-25
slug: issiqlik-xaritasi-heatmap-nima
type: article
tags: heatmap, sayt, UX, analitika
key: issiqlik-xaritasi-heatmap-nima
rubric: target
cohort: biz
---

**Issiqlik xaritasi (heatmap)** — saytdagi foydalanuvchi harakatini rangda ko‘rsatadigan tasvir: ko‘p bosilgan yoki ko‘rilgan joylar issiq (qizil), kam e’tibor olgan joylar sovuq (ko‘k) rangda chiqadi. U raqamlar jadvalidan ko‘ra tezroq javob beradi: odam qayerni bosyapti, qayergacha aylantiryapti va nimani ko‘rmayapti.

## Issiqlik xaritasining turlari

| Tur | Nimani ko‘rsatadi | Qaysi savolga javob beradi |
|---|---|---|
| Bosish (click) | qayer bosilgani | tugma topilyaptimi |
| Aylantirish (scroll) | sahifaning qancha qismi ko‘rilgani | muhim blok pastda qolmadimi |
| Harakat (move) | sichqoncha yo‘li | nimaga qaralyapti (taxminiy) |
| Hudud (area) | bloklar bo‘yicha faollik | qaysi bo‘lim qiziq |

Telefonda sichqoncha yo‘q, shuning uchun mobil sahifada bosish va aylantirish xaritasi asosiy.

## Qanday o‘qiladi

Birinchidan, tugma bo‘lmagan joylarga ko‘p bosilsa, odam u yerni bosiladigan deb o‘ylaydi — rasm yoki sarlavhani havola qiling yoki ko‘rinishini o‘zgartiring. Ikkinchidan, aylantirish 40% da keskin tushsa, shundan pastdagi taklifni ko‘pchilik ko‘rmayapti. Uchinchidan, asosiy tugma sovuq bo‘lsa, matni, rangi yoki joyi muammo.

## Qaysi vositalar

[Microsoft Clarity](/blog/microsoft-clarity-biznes-uchun/) va [Hotjar](/blog/hotjar-biznes-uchun/) issiqlik xaritasi va sessiya yozuvlarini beradi; Yandex Metrica’da ham xaritalar bor. Tariflar va cheklovlar o‘zgarib turadi, rasmiy sahifadan tekshiring. O‘rnatish odatda bitta kod parchasini saytga qo‘shishdan iborat.

## Aylantirish xaritasini o‘qish misoli

Shartli misol: o‘quv markazi sahifasida tashrifchilarning 100% i yuqorini ko‘radi, narx bloki joylashgan o‘rtaga 45% i, ariza formasiga esa atigi 20% i yetadi. Demak, muammo formaning o‘zida emas: odamlar unga bormayapti. Yechim: birinchi ekranga «Sinov darsiga yozilish» tugmasini qo‘yish, narx diapazonini yuqoriga chiqarish va takroriy matnni qisqartirish.

| Sahifa qismi | Ko‘rganlar (shartli) | Qaror |
|---|---|---|
| Birinchi ekran | 100% | tugma qo‘shish |
| O‘qituvchilar | 70% | qisqartirish |
| Narx | 45% | yuqoriga ko‘tarish |
| Forma | 20% | tepada ham takrorlash |

## Level Marketing tajribasi: sahifa reklamaning davomi

Toshkentdagi agentligimizda jarayon olti bosqichli, optimallashtirish esa ishga tushirishdan keyingi doimiy ish. Saytga reklama yuborsangiz, xaritani bir-ikki hafta yig‘ib, so‘ng sahifani tuzatishni maslahat beramiz.

Lekin sayt yagona yo‘l emas. Kabinetlarimizdagi lid-formalar o‘rtacha narxi klinikalarda $0,49, mebel va interyerda $4,39; ko‘p B2B loyihalarda qo‘ng‘iroq tugmasi formadan yaxshiroq ishlaydi. Sahifada tugma sovuq qolsa, qisqa forma yoki qo‘ng‘iroqni sinab ko‘ring. Sahifa va reklamangizni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Xaritani o‘qiyotganda reklamadan kelgan tashrifni alohida filtrlang: doimiy mijoz va birinchi marta kirgan odam sahifada butunlay boshqacha harakat qiladi. Xulosani faqat shu guruh bo‘yicha chiqaring.

Masalan, reklama va’dasi «bepul o‘lchov» bo‘lsa-yu, xaritada odamlar narx blokini izlab aylantirsa, sahifaning birinchi ekraniga ikkalasini ham chiqaring. Keyin yana bir hafta kuzating.

## Xaritadan amaliy tuzatishga

| Xaritada ko‘rinadi | Nima qilish |
|---|---|
| Narx bo‘limiga bormayapti | narx diapazonini yuqoriga chiqarish |
| Bosilmaydigan rasm bosiladi | havola yoki katta ko‘rinish |
| Forma ko‘rilmaydi | yuqorida tugma, qisqa forma |
| Menyu ko‘p bosiladi | foydalanuvchi izlayotgan narsani sahifaga qo‘shish |
| Telefon tugmasi kam bosiladi | pastda doimiy tugma |

Bir vaqtning o‘zida bitta narsani o‘zgartiring va ikki hafta kuzating. Natijani [bounce rate](/blog/bounce-rate-nima/) va ariza soni bilan birga baholang.

## Cheklovlar va maxfiylik

Kam tashrifli sahifada xarita tasodifiy bo‘ladi: bir necha yuz sessiya bo‘lmaguncha xulosa qilmang. Xarita «nima»ni ko‘rsatadi, «nega»ni esa mijoz bilan suhbat yoki so‘rov ochadi. Sessiya yozuvlarida parol va shaxsiy ma’lumot yashirilganini tekshiring, maxfiylik siyosatida kuzatuvni yozing.

## Ko‘p uchraydigan xatolar

- mobil va kompyuter xaritalarini aralashtirish;
- reklama sahifasini umumiy tashrif bilan birga tahlil qilish;
- bir marta ko‘rib, butun dizaynni o‘zgartirish;
- natijani sotuv bilan bog‘lamaslik.

## Tahlilni boshlash tartibi

1. Eng ko‘p reklama trafigi tushadigan bitta sahifani tanlang.
2. Vositani o‘rnatib, maxfiylik sozlamasini yoqing.
3. Kamida bir-ikki hafta ma’lumot yig‘ing.
4. Telefon va kompyuter xaritalarini alohida ko‘ring.
5. Uchta muammoni yozing va eng og‘irini birinchi tuzating.
6. O‘zgarishdan keyin xaritani qayta oling va solishtiring.

## Sessiya yozuvlari bilan birga

Xarita umumiy manzarani, yozuv esa bitta odamning yo‘lini ko‘rsatadi. 10–20 ta yozuvni ko‘rib, takrorlanayotgan to‘siqni toping: odam qayerda qaytadi, qaysi maydonda forma to‘ldirishni tashlaydi, qayerda ketma-ket bosadi (g‘azabli bosish). Bunday kuzatuv dizayn bahsini fikrga emas, faktga aylantiradi. Jamoaga natijani qisqa slayd yoki bitta rasm bilan ko‘rsating.

## Natijani jamoaga qanday taqdim etish

Uchta narsadan iborat qisqa hisobot kifoya: xarita rasmi, kuzatilgan muammo va taklif qilingan o‘zgarish. Har biriga taxminiy ta’sirni va mas’ul odamni yozing. Masalan: «Narx bloki ko‘rinmayapti — bloklar tartibini almashtirish — dasturchi, payshanbagacha». O‘zgarishdan keyin shu formatda «oldin va keyin» natijasini ko‘rsating. Shunda xarita chiroyli rasm bo‘lib qolmaydi, balki qaror manbaiga aylanadi. Muhim bo‘lmagan mayda narsalarni keyinga qoldiring va avval pulga eng yaqin bosqichni — ariza yoki xarid tugmasini tuzating.

Har chorakda xaritani qayta oling: trafik va mavsum o‘zgaradi, eski xulosalar eskiradi. Sayt yangilanganda mobil ko‘rinishni ham tekshiring.

## Savol-javob

### Heatmap bepulmi?
Ba’zi vositalarda bepul foydalanish bor; shartlar rasmiy sahifada.

### Sayt tezligiga ta’sir qiladimi?
Qo‘shimcha kod ozgina yuk beradi, o‘rnatgach tezlikni tekshiring.

### Instagram profiliga qo‘yiladimi?
Yo‘q, faqat o‘z saytingizga.

## Xulosa

Issiqlik xaritasi sahifadagi to‘siqlarni ko‘rsatadi. Eng muhim sahifadan boshlang, mobil ko‘rinishni alohida tahlil qiling va har bir o‘zgarishni o‘lchang.

## Shu mavzuda yana

- [Microsoft Clarity nima: bepul heatmap va sessiya yozuvlari](/blog/microsoft-clarity-biznes-uchun/)
- [Hotjar nima: Contentsquare’ga o‘tish, bepul tarif va heatmap](/blog/hotjar-biznes-uchun/)
- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
