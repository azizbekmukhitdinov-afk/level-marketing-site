---
title: Dizayn kontrasti va o‘qilishi: matn telefonda ko‘rinishi uchun
description: O‘qiladigan dizayn: WCAG kontrast nisbatlari, telefonda shrift o‘lchami, foto ustidagi matn, qator uzunligi, rang ajrata olmaydiganlar va tez tekshirish vositalari.
date: 2026-12-01
slug: dizayn-kontrasti-oqilishi
type: article
tags: dizayn, kontrast, o‘qilishi, WCAG, SMM dizayn
key: dizayn-kontrasti-oqilishi
rubric: smm
---

Chiroyli banner o‘qilmasa, u reklama emas, balki bezak. Ko‘p post va sayt bloklari aynan shu sababli ishlamaydi: sariq fonda oq matn, fotosuratning ola-chalpoq joyida ingichka shrift, kulrang fonda kulrang yozuv. Bu maqolada kontrastni qanday o‘lchash, telefonda matn qanday o‘lchamda bo‘lishi, foto ustiga yozuvni qanday qo‘yish va rangni ajrata olmaydigan odamlarni qanday hisobga olishni ko‘rib chiqamiz.

## Nega o‘qilishi — bu konversiya masalasi

Instagram lentasida odam postga taxminan bir-ikki soniya qaraydi. Shu vaqt ichida u sarlavhani o‘qiy olmasa, taklifni ham, narxni ham, chaqiriqni ham bilmay qoladi. Saytda ham xuddi shunday: tugma yozuvi fonga qo‘shilib ketsa, odam qayerni bosishni izlab vaqt yo‘qotadi va ko‘pincha chiqib ketadi.

Qo‘shimcha omillar ham bor. Ko‘chada, quyosh ostida telefon ekrani xiraroq ko‘rinadi. Ko‘p odamlar yorqinlikni tejash rejimida ishlatadi. Arzon telefonlarda ranglar dizayner monitoridagidan boshqacha chiqadi. Dizayner katta monitorda «ko‘rinadi» deb hisoblagan narsa avtobusdagi xaridor uchun ko‘rinmasligi mumkin. Shuning uchun o‘qilishini did masalasi emas, o‘lchanadigan parametr sifatida qarash kerak.

## Kontrast nisbati: WCAG nima deydi

Kontrastni ko‘z bilan baholash ishonchsiz, uni raqam bilan o‘lchash mumkin. Veb uchun xalqaro qo‘llanma — W3C’ning [WCAG 2.2](https://www.w3.org/TR/WCAG22/) standarti. U matn rangi va fon rangi yorqinligi o‘rtasidagi nisbatni 1:1 dan (bir xil rang) 21:1 gacha (qora oq ustida) hisoblaydi.

| Talab | Oddiy matn | Katta matn | Daraja |
|---|---|---|---|
| Minimal kontrast (1.4.3) | kamida 4.5:1 | kamida 3:1 | AA |
| Kuchaytirilgan kontrast (1.4.6) | kamida 7:1 | kamida 4.5:1 | AAA |
| Matn bo‘lmagan elementlar: ikonka, tugma chegarasi (1.4.11) | — | kamida 3:1 | AA |

WCAG’da «katta matn» — kamida 18 punkt yoki 14 punkt qalin (bold) shrift. Biznes uchun amaliy qoida oddiy: hamma asosiy matn kamida AA darajasidan o‘tsin, sarlavha va tugmalardagi muhim yozuvlar esa iloji boricha 7:1 ga yaqin bo‘lsin.

Standart sayt uchun yozilgan, lekin post, banner va Reels muqovasi uchun ham yaxshi mo‘ljal beradi. Ijtimoiy tarmoqdagi rasm kichraytirilgan holda ko‘rinadi, shuning uchun u yerda zaxira yanada kerak.

## Raqamli misol: brend ranglari tekshiruvi

Shartli misol. Kafe brendining asosiy rangi — yorqin sariq (#FFD400), qo‘shimcha rangi — to‘q sariq (#FF6A00). Dizayner aksiya bannerida sariq fonga oq matn qo‘ygan. Tekshiramiz:

| Juftlik | Kontrast | Xulosa |
|---|---|---|
| Oq matn sariq (#FFD400) fonda | 1.43:1 | Deyarli o‘qilmaydi |
| Qora matn sariq (#FFD400) fonda | 14.67:1 | Juda yaxshi |
| Oq matn to‘q sariq (#FF6A00) fonda | 2.87:1 | Oddiy matnga yaramaydi |
| To‘q (#1A1A1A) matn to‘q sariq fonda | 6.06:1 | AA dan o‘tadi |
| Kulrang (#999999) matn oq fonda | 2.85:1 | Kichik yozuvga yaramaydi |
| Kulrang (#767676) matn oq fonda | 4.54:1 | AA chegarasida |

Xulosa: brend ranglari o‘zgarmaydi, faqat matn rangi qoidasi o‘zgaradi — sariq va to‘q sariq fonlarda matn faqat to‘q rangda. Kichik «izoh» yozuvlarida och kulrangdan voz kechiladi. Bu qoidani bir marta [brendbukka](/blog/brendbuk-nima/) yozib qo‘ysangiz, har bir yangi dizayner va SMM-mutaxassis bir xil xatoni takrorlamaydi.

## Telefonda matn o‘lchami

Telefon ekranida post taxminan 360–430 piksel kenglikdagi maydonda ko‘rinadi. 1080 piksel kenglikdagi rasm deyarli uch barobar kichrayadi. Ya’ni maketda 30 piksel bo‘lgan yozuv ekranda taxminan 10–11 pikselga tushadi — bu juda mayda.

Bizning ishchi qoidalarimiz (bu standart emas, amaliy mo‘ljal):

- 1080 px kenglikdagi post yoki karuselda asosiy sarlavha — kamida 70–90 px, oddiy matn — kamida 40–48 px.
- Bitta slaydda 25–30 so‘zdan ko‘p bo‘lmasin. Ko‘proq bo‘lsa, slaydni ikkiga bo‘ling.
- Saytda asosiy matn telefonda kamida 16 px atrofida bo‘lsin, izohlar 14 px dan kichik bo‘lmasin.
- Juda ingichka (Thin, Light) shriftlar faqat katta sarlavhalarda. Kichik matnda ular och fonda «erib» ketadi.
- Hammasi bosh harflarda yozilgan uzun matn sekinroq o‘qiladi — bunday uslubni qisqa sarlavhaga qoldiring.

Eng oddiy test: maketni telefonga yuboring, qo‘lni cho‘zgan holda qarang va 2 soniyada sarlavhani o‘qiy olasizmi, tekshiring. Profil to‘rida rasmlar qanday kesilishini [Instagram’da 3:4 profil to‘ri: o‘lchamlar va xavfsiz zona](/blog/instagram-setka-3-4/) maqolasida yozganmiz.

## Foto ustidagi matn

Fotosurat — eng qiyin fon, chunki unda yorug‘ va qorong‘i joylar aralash. Matn bir qismi oq devor ustida, bir qismi qora kiyim ustida qolishi mumkin. To‘rtta ishonchli usul bor:

- **Bo‘sh joy tanlash.** Suratga olishdayoq matn uchun tekis joy qoldiring: osmon, devor, stol yuzasi. Bu eng toza yechim.
- **Gradient yoki qoraytirish.** Rasmning matn turgan qismiga 40–60% shaffoflikdagi qora gradient qo‘ying. Foto ko‘rinib turadi, matn esa barqaror fonga ega bo‘ladi.
- **Plashka.** Matn ostiga brend rangidagi to‘rtburchak qo‘ying. Bu holda kontrast plashka va matn o‘rtasida o‘lchanadi.
- **Xiralashtirish.** Matn ortidagi qismni biroz xiralashtirish (blur) mayda detallarni yo‘qotadi va harflar aniqroq ko‘rinadi.

Soya (drop shadow) bilan «qutqarish» odatda arzon ko‘rinadi va kichik o‘lchamda baribir yordam bermaydi. Foto ustida kontrastni o‘lchashda fonning eng och nuqtasini oling — o‘rtacha rangni emas. Reels muqovasidagi matn bo‘yicha batafsil: [Reels muqovasi: profil to‘ri, matn va nisha shablonlari](/blog/reels-muqovasi/).

## Qator uzunligi va interval

Matn faqat kontrast bilan emas, tuzilishi bilan ham o‘qiladi. Juda uzun qatorda ko‘z keyingi qatorning boshini yo‘qotadi, juda qisqa qatorda esa doim sakrab yuradi. WCAG’ning AAA darajasidagi 1.4.8 mezoni blok matn kengligini 80 belgidan oshirmaslik imkonini talab qiladi. Tipografiyada keng tarqalgan mo‘ljal — bir qatorda taxminan 45–75 belgi.

Amalda bu shunday ko‘rinadi:

- Sayt maqolasida matn ustuni ekran bo‘ylab cho‘zilib ketmasin; kompyuterda 680–760 px atrofidagi kenglik qulay.
- Qatorlar orasidagi interval shrift o‘lchamining 1.4–1.6 baravariga yaqin bo‘lsin.
- Abzatslar 3–4 qatordan oshmasin, ayniqsa telefonda.
- Matnni chap tomonga tekislang. Ikki tomondan tekislash (justify) telefonda so‘zlar orasida katta teshiklar hosil qiladi.

## Rangni ajrata olmaydigan odamlar

[MedlinePlus](https://medlineplus.gov/genetics/condition/color-vision-deficiency/) ma’lumotiga ko‘ra, Shimoliy Yevropa kelib chiqishidagi populyatsiyalarda qizil-yashil rangni ajratishdagi buzilish taxminan har 12 erkakdan birida va har 200 ayoldan birida uchraydi; boshqa populyatsiyalarda bu ko‘rsatkich odatda pastroq. Baribir, katta auditoriyada bunday odamlar albatta bor.

Ular uchun eng katta muammo — faqat rang bilan berilgan ma’lumot. WCAG’ning 1.4.1 mezoni ham aynan shuni aytadi: rang ma’lumot berishning yagona usuli bo‘lmasligi kerak. Misollar:

- «Qizil narx — eski, yashil — yangi» deb faqat rangga tayanmang. Eski narxni kichikroq va «edi» so‘zi bilan yozing.
- Grafikda chiziqlarni rang bilan birga belgi yoki to‘g‘ridan-to‘g‘ri yozuv bilan ajrating.
- Formadagi xato maydonni faqat qizil chegara bilan emas, matnli izoh bilan ko‘rsating.
- Qizil va yashilni yonma-yon «ha/yo‘q» belgisi sifatida ishlatmang.

## Tez tekshirish vositalari

| Vazifa | Vosita | Nima beradi |
|---|---|---|
| Ikki rang kontrasti | [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | Nisbat va AA/AAA natijasi |
| Saytdagi kontrast | Chrome DevTools’dagi rang tanlagich | Element ustida nisbat |
| Rang ko‘rish buzilishi simulyatsiyasi | Chrome DevTools, Rendering bo‘limi | Sahifani turli ko‘rish turlarida ko‘rsatadi |
| Maketlar | Figma va Canva’dagi kontrast plaginlari | Dizayn bosqichida tekshirish |
| Real sharoit | O‘z telefoningiz, quyosh ostida | Eng halol test |

Oddiy jarayon: brend palitrasidagi har bir «matn + fon» juftligini bir marta o‘lchang, ruxsat etilgan juftliklar jadvalini tuzing va uni dizayn shablonlariga qo‘shing. Shundan keyin har bir postni alohida o‘lchash shart emas.

## Eng ko‘p uchraydigan xatolar

- Yorqin brend rangi (sariq, och yashil, pushti) ustida oq matn.
- Foto ustida plashkasiz va gradientsiz mayda matn.
- «Nafis» ko‘rinsin deb och kulrang izohlar.
- Bitta slaydga butun abzats.
- Tugma rangi atrofdagi elementlardan ajralmaydi.
- Dizayn faqat katta monitorda tasdiqlanadi, telefonda hech kim tekshirmaydi.

## Savol-javob

### WCAG ijtimoiy tarmoq postlari uchun majburiymi?

Yo‘q, WCAG veb-kontent uchun qo‘llanma, postlar uchun majburiy talab emas. Lekin uning kontrast nisbatlari har qanday ekran dizayni uchun yaxshi minimal mo‘ljal. Postda u yanada muhim, chunki rasm kichraytirib ko‘rsatiladi.

### Brend rangimiz kontrast talabiga to‘g‘ri kelmasa, uni o‘zgartirish kerakmi?

Odatda yo‘q. Rangni fon, aksent yoki dekor sifatida qoldiring, matn uchun esa unga mos to‘q yoki och rangni tanlang. Ba’zan rangning biroz to‘qroq «matn versiyasi» qo‘shiladi — u brendbukda alohida ko‘rsatiladi.

### Qorong‘i rejimda ham tekshirish kerakmi?

Agar sayt yoki ilova qorong‘i mavzuni qo‘llasa — ha, har bir juftlikni alohida o‘lchang. Qorong‘i fonda sof oq matn ba’zan ko‘zni charchatadi, shuning uchun biroz yumshoqroq och rang tanlanadi, lekin kontrast baribir AA dan past tushmasligi kerak.

### Bitta postda nechta shrift o‘lchami bo‘lishi kerak?

Ikki-uchta: sarlavha, asosiy matn va ixtiyoriy kichik izoh. Ko‘proq o‘lcham ierarxiyani buzadi va ko‘z nimani birinchi o‘qishni bilmay qoladi.

## Xulosa

O‘qiladigan dizayn — bu raqam bilan tekshiriladigan qoidalar to‘plami: kamida 4.5:1 kontrast, telefonga mos o‘lcham, foto ustida plashka yoki gradient, qisqa qatorlar va faqat rangga tayanmaydigan ma’lumot. Bir marta palitra va shablonlarni tekshirib chiqsangiz, har bir post avtomatik ravishda o‘qiladigan bo‘ladi. Agar postlaringiz yoki saytingiz kutilgan natijani bermayotgan bo‘lsa, Level Marketing’ning bepul auditiga yoziling — dizayn, kontent va reklamani birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Avatar va muqova dizayni: logotipni doiraga moslash va o‘lchamlar](/blog/avatar-va-muqova-dizayni/)
- [Vizual uslub va aydentika: kichik biznes uchun minimum](/blog/vizual-uslub-aydentika/)
- [Instagram’da 3:4 profil to‘ri: o‘lchamlar va xavfsiz zona](/blog/instagram-setka-3-4/)
