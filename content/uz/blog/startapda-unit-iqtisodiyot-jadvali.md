---
title: Startapda unit iqtisodiyot jadvali: shablon va formulalar
description: Startapda unit iqtisodiyot jadvali: kiritiladigan ko‘rsatkichlar, tayyor formulalar, so‘mdagi shartli misol va natijani to‘g‘ri o‘qish tartibi.
date: 2026-12-27
slug: startapda-unit-iqtisodiyot-jadvali
type: article
tags: unit iqtisodiyot, startap, CAC, LTV, moliya
key: startapda-unit-iqtisodiyot-jadvali
rubric: biznes
cohort: biz3
---

Startapda unit iqtisodiyot jadvali — bitta mijozdan qancha pul kelishini va uni jalb qilishga qancha ketishini oylar kesimida ko‘rsatadigan hisob. Unda narx, yalpi marja, ketish foizi, CAC va LTV bor. Jadval asosiy savolga javob beradi: mijoz sonini ko‘paytirsak, foyda o‘sadimi yoki zarar?

Umumiy tushuncha va reklama to‘lovi chegarasi [unit-ekonomika haqidagi maqolada](/blog/unit-ekonomika/) tushuntirilgan. Bu yerda esa obuna yoki takroriy xaridga tayanadigan startap uchun jadvalning o‘zini tuzamiz.

## Jadvalga qanday ko‘rsatkichlar kiritiladi

Jadvalga faqat oltita kirish raqami yoziladi, qolgan hammasi formula bilan chiqadi. Kirish kataklarini boshqa rangda belgilang, shunda kim nimani o‘zgartirayotgani ko‘rinib turadi.

| Katak | Ko‘rsatkich | Qayerdan olinadi |
|---|---|---|
| B2 | Bitta mijozdan oylik tushum | to‘lov tizimi yoki kassa |
| B3 | Bitta mijozga o‘zgaruvchan xarajat | server, SMS, komissiya, qo‘llab-quvvatlash |
| B4 | Oylik ketish foizi | ketgan mijozlar ÷ oy boshidagi mijozlar |
| B5 | Oylik marketing va sotuv xarajati | reklama, sotuvchi oyligi, bonus |
| B6 | Shu oyda kelgan yangi mijozlar | CRM |
| B7 | Oylik doimiy xarajat | ijara, jamoa, dasturlar |

Raqam hali yo‘q bo‘lsa, taxminni yozing va yoniga «taxmin» deb belgi qo‘ying. Birinchi haqiqiy oydan keyin taxmin faktga almashtiriladi.

## Unit iqtisodiyot formulalari

Beshta formula jadvalning asosini tashkil qiladi. Ularni Google Sheets yoki Excel’ga shundayligicha ko‘chiring.

| Natija | Formula | Ma’nosi |
|---|---|---|
| Oylik yalpi foyda | =B2-B3 | bitta mijozdan qoladigan pul |
| Mijoz umri (oy) | =1/B4 | o‘rtacha necha oy to‘laydi |
| LTV | =(B2-B3)/B4 | butun umr davomidagi yalpi foyda |
| CAC | =B5/B6 | bitta mijoz narxi |
| Qoplanish muddati (oy) | =(B5/B6)/(B2-B3) | CAC necha oyda qaytadi |

B4 katakka foiz kiriting: 8 foiz — bu 0,08. CAC ichiga faqat reklama emas, sotuvga ketgan hamma xarajat kiradi. Bu haqda [mijoz jalb qilish narxi](/blog/mijoz-jalb-qilish-narxi-cac/) maqolasida alohida yozilgan.

## So‘mda to‘ldirilgan shartli misol

Toshkentdagi o‘quv markazlari uchun hisob-kitob xizmatini sotadigan startapni olaylik. Raqamlar shartli misol.

| Ko‘rsatkich | Ssenariy A | Ssenariy B |
|---|---|---|
| Oylik tushum, bitta mijoz | 300 000 so‘m | 300 000 so‘m |
| O‘zgaruvchan xarajat | 60 000 so‘m | 60 000 so‘m |
| Oylik ketish | 8 % | 4 % |
| Marketing va sotuv, oyiga | 30 000 000 so‘m | 30 000 000 so‘m |
| Yangi mijozlar | 20 | 20 |
| CAC | 1 500 000 so‘m | 1 500 000 so‘m |
| LTV | 3 000 000 so‘m | 6 000 000 so‘m |
| LTV ÷ CAC | 2 | 4 |
| Qoplanish muddati | 6,25 oy | 6,25 oy |

Ikki ssenariy orasida faqat ketish foizi farq qiladi, ammo LTV ikki barobar o‘zgardi. Demak, bu startap avval reklamani emas, mijozni ushlab qolishni yaxshilashi kerak. Nisbat chegaralari haqida [LTV:CAC maqolasida](/blog/ltv-cac-nisbati/) batafsil.

## Level Marketing tajribasi: CAC lid narxidan boshlanadi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, reklama kabinetlarida 700 000 dollardan ortiq byudjet boshqarilgan. Jadvaldagi CAC katagini to‘ldirayotganlarga bitta narsani eslatamiz: reklama kabineti ko‘rsatadigan raqam — lid narxi, mijoz narxi emas.

Meta lid-formalari bo‘yicha kabinetlarimizda ta’lim yo‘nalishida bitta lid o‘rtacha 1,59 dollar, B2B va ishlab chiqarishda 1,89 dollar. Ta’limda Toshkentda 1,27, hududlarda 2,13 dollar chiqqan. Bu raqamlar arizalarni bildiradi, to‘lagan mijozni emas.

Shuning uchun jadvalga ikkita oraliq qator qo‘shishni maslahat beramiz: «liddan uchrashuvga» va «uchrashuvdan to‘lovga» foizi. Shunda CAC lid narxi, konversiya va sotuvchi xarajatidan yig‘iladi va qaysi bo‘g‘in qimmatlashayotgani ko‘rinadi. Start oldidan bu hisobni [bepul auditda](/ariza/) birga ko‘rib chiqish mumkin.

## Natija qanday o‘qiladi

Avval bitta mijozning yalpi foydasi musbat ekanini tekshiring, keyin qolganiga o‘ting. U manfiy bo‘lsa, har yangi mijoz zararni kattalashtiradi.

| Holat | Nimani bildiradi | Birinchi qadam |
|---|---|---|
| Yalpi foyda manfiy | model ishlamayapti | narx yoki tannarxni o‘zgartirish |
| LTV CAC’dan kichik | jalb qilish qimmat yoki mijoz tez ketadi | ketish sababini so‘rash |
| Nisbat yaxshi, muddat uzun | pul oqimi bosim ostida | yillik to‘lovni taklif qilish |
| Nisbat yaxshi, muddat qisqa | o‘sishni sinash mumkin | byudjetni bosqichma-bosqich oshirish |

## Runway bilan qanday bog‘lanadi

Unit iqtisodiyot bitta mijozni, runway esa butun kompaniyaning puli necha oyga yetishini ko‘rsatadi. Misoldagi startapda B7 oyiga 60 000 000 so‘m bo‘lsa va har mijoz 240 000 so‘m yalpi foyda bersa, doimiy xarajat va marketingni (jami 90 000 000 so‘m) yopish uchun 375 ta faol mijoz kerak. Shu nuqtagacha kompaniya pul sarflaydi. Ammo oyiga 20 ta yangi mijoz o‘zgarmasa, faol baza 8 foiz ketishda taxminan 250 ta (20 ÷ 0,08) atrofida to‘xtaydi: A ssenariyda bu nuqtaga yetib bo‘lmaydi. 4 foiz ketishda esa chegara 500 ta. Uni hisoblash tartibi [burn rate va runway](/blog/burn-rate-va-runway-nima/) maqolasida.

## Kanal va kogorta kesimida hisoblash

Bitta umumiy CAC o‘rniga har kanal va har oy uchun alohida qator yuriting. Kanal kesimi qaysi manba qimmatligini ko‘rsatadi, kogorta (bir oyda kelgan mijozlar guruhi) esa sifat yaxshilanyaptimi yoki yo‘qmi, bildiradi.

Buning uchun ikkinchi varaq oching va unga shu ustunlarni qo‘ying: kelgan oy, kanal, yangi mijozlar, sarflangan pul, 1, 3 va 6 oydan keyin faol qolganlar. Masalan (shartli misol), yanvarda tavsiyadan kelgan 10 mijozning 9 tasi uch oydan keyin ham to‘layotgan, reklamadan kelgan 20 mijozning esa 14 tasi qolgan bo‘lsa, ikkala manbaning LTV’si turlicha bo‘ladi. Reklamani o‘chirish shart emas: avval yangi mijozning birinchi haftasida nima yetishmayotganini aniqlang.

## Ko‘p uchraydigan xatolar

- LTV tushum bo‘yicha hisoblanadi: o‘zgaruvchan xarajat ayirilmaydi.
- Asoschining sotuvga ketgan vaqti CAC’ga kirmaydi.
- Ikki oylik ma’lumotdan yillik ketish foizi chiqariladi.
- Barcha kanallar bitta o‘rtachaga qo‘shiladi, qimmat kanal ko‘rinmay qoladi.

## Savol-javob

### Hali sotuv yo‘q bo‘lsa, jadval kerakmi?

Ha. U qaysi taxmin eng muhimligini ko‘rsatadi: narxmi, ketishmi yoki CAC. Birinchi sinovni aynan shu taxminga qarating.

### Jadvalni qanchada bir yangilash kerak?

Har oy, hisobot yopilgach. Kirish raqami qanday olinganini izohda yozib boring, aks holda oylarni solishtirib bo‘lmaydi.

### Bir nechta tarif bo‘lsa nima qilinadi?

Har tarif uchun alohida ustun oching. Umumiy o‘rtacha arzon tarifdagi yo‘qotishni yashirishi mumkin.

## Xulosa

Jadvalning kuchi murakkablikda emas, halol kirish raqamlarida: oltita katak, beshta formula va har oy bitta yangilash. Qaysi raqam natijani ko‘proq o‘zgartirishini topib, o‘shani yaxshilang. Jalb qilish qismi noaniq bo‘lsa, [bepul auditga](/ariza/) ariza qoldiring.

## Shu mavzuda yana

- [Unit-ekonomika: reklamaga qancha to‘lash mumkinligini qanday bilish](/blog/unit-ekonomika/)
- [LTV:CAC nisbati: marja bo‘yicha hisoblash va 3:1 nimani anglatadi](/blog/ltv-cac-nisbati/)
- [Burn rate va runway nima: formula va hisob misoli](/blog/burn-rate-va-runway-nima/)
