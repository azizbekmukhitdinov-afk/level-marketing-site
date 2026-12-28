---
title: Tayyor saytni bepul hostingga joylash: variantlar
description: Tayyor saytni bepul hostingga joylash: GitHub Pages, Cloudflare Pages, Netlify, Firebase va Vercel shartlari, limitlar jadvali, qadamlar va xatolar.
date: 2026-12-27
slug: tayyor-saytni-bepul-hostingga-joylash
type: article
tags: hosting, statik sayt, GitHub Pages, Netlify
key: tayyor-saytni-bepul-hostingga-joylash
rubric: biznes
cohort: biz3
---

Tayyor statik saytni (HTML, CSS, JavaScript fayllari) bepul Cloudflare Pages, Netlify, Firebase Hosting, GitHub Pages yoki Vercel’ga joylash mumkin. Tanlashda limitdan ham muhimrog‘i shartlar: GitHub Pages onlayn biznes yuritish uchun mo‘ljallanmagan, Vercel Hobby tarifi esa faqat shaxsiy yoki notijorat foydalanish uchun.

## Avval: sayt statikmi

Statik sayt — tayyor fayllar; serverda hisoblash yoki ma’lumotlar bazasi talab qilmaydi. Vizitka, portfolio, landing va hujjatlar shunday. Internet-do‘kon, shaxsiy kabinet yoki PHP asosidagi tizim bepul statik hostingda to‘liq ishlamaydi. Forma ma’lumotini qabul qilish uchun tashqi xizmat yoki funksiya kerak bo‘ladi.

## Variantlar va limitlar

Ma’lumot 2026-yil dekabr holatiga, rasmiy sahifalardan. Limitlar o‘zgaradi, joylashdan oldin qayta tekshiring.

| Xizmat | Bepul limit (asosiylari) | Tijorat uchun muhim shart |
|---|---|---|
| Cloudflare Pages | Oyiga 500 build, saytda 20 000 fayl, fayl 25 MiB gacha | Bepul reja shartlarini o‘qing |
| Netlify Free | Oyiga 300 kredit, qat’iy limit | Kredit tugashi mumkinligini hisoblang |
| Firebase Hosting | 10 GB saqlash, oyiga 10 GB trafik bepul | Oshsa sayt o‘chiriladi yoki pullik reja |
| GitHub Pages | Sayt 1 GB gacha, oyiga 100 GB yumshoq limit | Onlayn biznes va savdo uchun emas |
| Vercel Hobby | Oyiga 100 GB trafik | Faqat shaxsiy yoki notijorat |

Manbalar: [Cloudflare limitlari](https://developers.cloudflare.com/pages/platform/limits/), [Netlify kreditlari](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/), [Firebase](https://firebase.google.com/docs/hosting/usage-quotas-pricing), [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits), [Vercel shartlari](https://vercel.com/legal/terms).

## Biznes saytiga qaysi biri

- **Kompaniya landingi, reklama uchun sahifa:** Cloudflare Pages yoki Netlify’dan boshlang, lekin avval tijorat foydalanishi bo‘yicha amaldagi shartlarini o‘zingiz o‘qing.
- **Shaxsiy portfolio, o‘quv loyiha:** GitHub Pages ham, Vercel Hobby ham mos.
- **Google vositalari bilan ishlaydigan loyiha:** Firebase.

## Joylash qadamlari

1. Saytni kompyuterda bitta papkaga yig‘ing; bosh sahifa nomi `index.html` bo‘lsin.
2. Xizmatda akkaunt oching.
3. Papkani yuklang yoki GitHub repozitoriyini ulang. [Cloudflare Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/) papkani sudrab tashlash bilan joylashni ham beradi; bu usulni tanlasangiz, keyin Git ulanishiga o‘tib bo‘lmaydi.
4. Berilgan vaqtinchalik manzilni telefonda oching.
5. O‘z domeningizni ulang: [saytni domenga ulash](/blog/saytni-domenga-ulash-bosqichlari/).
6. HTTPS yoqilganini tekshiring.

GitHub Pages’da repozitoriy sozlamalarida Pages bo‘limidan manba tanlanadi; [boshlash qo‘llanmasi](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site) rasmiy hujjatda.

## Level Marketing tajribasi: hosting emas, arizaning yetib kelishi

Level Marketing — Toshkentdagi marketing agentligi, jamoada 25 dan ortiq mutaxassis bor, 200 dan ortiq loyiha qilganmiz. Bepul hosting sinov uchun yaxshi, ammo reklama pulini yo‘naltirishdan oldin bitta savolga javob bering: forma ma’lumoti qayerga tushadi va kim ko‘radi? Bizning maqsadimiz — arizaga 30 daqiqa ichida javob berish, shu sababli xabarnomani tekshirmasdan sahifani e’lon qilmaslikni maslahat beramiz.

Reklama trafigi ko‘p bo‘lsa, bepul limit tez tugashi mumkin. Oylik ko‘rishlar sonini taxmin qiling va sahifadagi rasmlarni siqing. Ma’lumot uchun: hisoblarimizda ta’lim nishasida lid formasi o‘rtacha $1,59 turadi — ko‘pincha sayt o‘rniga Meta lid formasini ham sinab ko‘rsa bo‘ladi, bu reklama ko‘rsatkichi, sotuv emas.

Sahifangiz va reklamangizni ko‘rib berishimiz uchun [bepul auditga yoziling](/ariza/).

## Limitni hisoblash (shartli misol)

Sahifa rasm bilan birga 2 MB og‘irlikda bo‘lsin. Oyiga 3 000 marta ochilsa: 2 MB × 3 000 = 6 000 MB, ya’ni taxminan 6 GB. 10 GB limitga sig‘adi. 6 000 marta ochilsa 12 GB bo‘ladi — limitdan oshadi. Rasmlarni siqib sahifani 1 MB ga tushirsangiz, shu 6 000 ko‘rish 6 GB bo‘ladi. Demak og‘ir rasm eng katta xarajat.

| Sahifa hajmi | Oyiga ko‘rish | Trafik |
|---|---|---|
| 2 MB | 3 000 | ≈ 6 GB |
| 2 MB | 6 000 | ≈ 12 GB |
| 1 MB | 6 000 | ≈ 6 GB |

Kesh va qayta tashriflar haqiqiy trafikni kamaytirishi mumkin, shu sababli bu hisob yuqori chegaraga yaqin taxmin.

## Ko‘p uchraydigan xatolar

- `index.html` ichki papkada qolib, bosh sahifa ochilmaydi.
- Fayl nomlarida katta-kichik harf farqi: kompyuterda ishlaydi, serverda yo‘q.
- Rasm yo‘llari kompyuterdagi manzilga bog‘langan.
- Maxfiy kalit kodda qoldirilgan: ommaviy repozitoriyda hamma ko‘radi.
- Forma hech qayerga yubormaydi.
- Domen begona shaxs nomida.

## E’lon qilishdan oldin 5 daqiqalik tekshiruv

Vaqtinchalik manzilni telefonda oching va quyidagini ko‘ring: bosh sahifa ochiladi; hamma ichki havolalar ishlaydi; rasmlar ko‘rinadi; telefon raqami bosilsa qo‘ng‘iroq oynasi chiqadi; forma sinov arizasini yetkazadi. Keyin hamkasbingizdan boshqa qurilmada tekshirishni so‘rang. Xato topsangiz, faylni tuzatib, qayta yuklang va keshni tozalab ko‘ring. Ishlayotgan versiya nusxasini sana bilan saqlang: yangisi buzilsa, shu nusxani qaytarasiz.

Akkaunt kimning pochtasida ochilganini ham yozib qo‘ying.

## Qachon pullik rejaga o‘tish kerak

Quyidagi belgilardan biri paydo bo‘lsa, bepul tarif yetmayapti: oylik trafik yoki kredit limitiga yaqinlashdingiz; sayt savdo yoki to‘lov qabul qila boshladi; bir nechta xodim nashr qilishi kerak; qo‘llab-quvvatlash javobi muhim bo‘lib qoldi. O‘tishdan oldin yangi tarif shartlarini o‘qing va sayt fayllari, domen yozuvlari hamda forma sozlamalarining nusxasini oling. Xizmatni almashtirsangiz, yangi joyni vaqtinchalik manzilda to‘liq sinab, keyingina domenni ko‘chiring. Eski joyni darhol o‘chirmang: DNS tarqalguncha ayrim tashrifchilar hali unga tushadi. Reklama davrida ko‘chirishni boshlamaganingiz ma’qul.

## Savol-javob

### Bepul hostingda o‘z domenimni ulasam bo‘ladimi?

Sanab o‘tilgan xizmatlarda o‘z domenini ulash imkoni bor, domenning o‘zi esa pullik.

### Forma ishlaydimi?

Faqat fayl joylash yetarli emas: forma xizmati yoki funksiya ulang va sinov arizasi yuboring.

### Internet-do‘kon joylasa bo‘ladimi?

Bepul statik hosting do‘kon uchun yetarli emas; tijorat shartlari va to‘lov xavfsizligini hisobga oling.

### Limit tugasa nima bo‘ladi?

Xizmatga qarab sayt to‘xtashi yoki to‘lov talab qilinishi mumkin, qoidani oldindan o‘qing.

## Xulosa

Bepul hosting — sinov va kichik sahifa uchun yaxshi boshlanish. Avval shartlarni, keyin limitni, so‘ng formani tekshiring. Biznes o‘sganda pullik rejaga o‘tishni rejalashtiring va sayt fayllarining nusxasini o‘zingizda saqlang.

## Shu mavzuda yana

- [Saytni domenga ulash bosqichlari: DNS sozlash](/blog/saytni-domenga-ulash-bosqichlari/)
- [Netlify nima: AI landingni 10 daqiqada onlayn qilish](/blog/netlify-biznes-uchun/)
- [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/)
