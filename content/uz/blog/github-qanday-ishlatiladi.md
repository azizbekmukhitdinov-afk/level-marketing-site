---
title: GitHub qanday ishlatiladi: repozitoriydan pull request’gacha
description: GitHub qanday ishlatiladi: repozitoriy ochish, fayl yuklash, commit, branch va pull request, ochiq yoki yopiq qilish, o‘chirish. Tayyor README va jadval bilan.
date: 2026-12-24
slug: github-qanday-ishlatiladi
type: article
tags: github qanday ishlatiladi, GitHub darslik, repozitoriy, pull request, Git
key: github-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

GitHub’dan foydalanish besh qadamdan iborat: akkaunt ochasiz, repozitoriy (loyiha papkasi) yaratasiz, fayllarni yuklaysiz, har o‘zgarishni commit qilib saqlaysiz va jamoada bo‘lsangiz pull request orqali tasdiqlaysiz. Boshlash uchun dasturlash bilish, buyruq satri yoki Git o‘rnatish shart emas: hammasi [github.com](https://github.com/) brauzerida bajariladi.

Bu mustaqil qo‘llanma, GitHub’ning sahifasi emas. Tugma nomlari inglizcha berildi, chunki sayt shunday ko‘rsatadi; ekraningiz biroz farq qilishi mumkin.

## GitHub nima va kimga kerak

GitHub — fayllarning har bir o‘zgarishini tarix bilan saqlaydigan onlayn xizmat. U Git versiya nazorati tizimi ustida ishlaydi: kim, qachon, nimani o‘zgartirganini ko‘rasiz va istalgan avvalgi holatga qaytasiz. Dasturchilar uchun bu kundalik vosita, biznes egasi uchun esa sayt yoki bot kodi qayerda turganini nazorat qilish usuli.

Asosiy atamalar:

| Atama | Oddiy tilda | Qachon uchraydi |
|---|---|---|
| Repository (repo) | loyiha papkasi va uning tarixi | birinchi qadam |
| Commit | izohli saqlash nuqtasi | har o‘zgarishda |
| Branch | asosiy nusxaga tegmaydigan alohida tarmoq | yangi g‘oyani sinashda |
| Pull request | «o‘zgarishimni ko‘rib, qo‘shing» so‘rovi | jamoada |
| Merge | tarmoqni asosiyga qo‘shish | tasdiqdan keyin |
| Fork | birovning loyihasining sizdagi nusxasi | ochiq loyihada |
| Clone | repozitoriyni kompyuterga to‘liq ko‘chirish | mahalliy ishda |

## GitHub’da ishlashni nimadan boshlash kerak

Avval akkaunt kerak: qadamlari [GitHub ro‘yxatdan o‘tish: akkaunt ochish qadamlari](/blog/github-royxatdan-otish/) maqolasida, kirishdagi muammolar esa [GitHub kirish: parol, passkey, 2FA va tiklash](/blog/github-kirish/) sahifasida. Keyin ikki bosqichli himoyani yoqing va quyidagi mashqni 15 daqiqada bajarib chiqing. U [rasmiy Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world) tartibiga asoslangan.

### Repozitoriy yaratish

1. O‘ng yuqoridagi **+** belgisini, so‘ng **New repository** ni bosing.
2. **Repository name** ga lotin harflarida nom yozing, masalan `dokon-sayti`.
3. **Description** ga bir qator izoh yozing.
4. **Public** yoki **Private** ni tanlang (farqi pastda).
5. **Add a README file** ni belgilang.
6. **Create repository** ni bosing.

### Fayl yuklash va papka yaratish

Tayyor faylni yuklash uchun repozitoriyda **Add file** → **Upload files** ni bosing, fayllarni sichqoncha bilan sudrab tashlang, pastda qisqa izoh yozing va saqlang. Brauzerda bitta fayl 25 MiB gacha, bir martada 100 tagacha fayl ([rasmiy sahifa](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)).

GitHub’da bo‘sh papka alohida yaratilmaydi: papka fayl bilan birga paydo bo‘ladi. **Add file** → **Create new file** ni bosib, nom maydoniga `rasmlar/banner.txt` kabi yozing. Qiya chiziq `/` yangi papka ochadi ([hujjat](https://docs.github.com/en/repositories/working-with-files/managing-files/creating-new-files)).

### O‘zgartirish va commit

Faylni oching, qalam belgisini bosing, matnni tahrirlang va **Commit changes** ni bosing. Izohni «nimaga» savoliga javob qilib yozing: «Yetkazib berish narxi yangilandi», «fix» emas.

## Branch va pull request: asosiy nusxani buzmaslik

Sayt ishlab turgan bo‘lsa, to‘g‘ridan-to‘g‘ri asosiy `main` tarmog‘ida tajriba qilmang.

1. Fayllar ro‘yxati ustidagi **main** tugmasini bosing, yangi nom yozing (`yangi-narxlar`) va **Create branch** ni tanlang.
2. Shu tarmoqda faylni o‘zgartirib, commit qiling.
3. **Pull requests** → **New pull request** ni oching va yangi tarmoqni `main` bilan solishtiring.
4. Qizil (o‘chgan) va yashil (qo‘shilgan) qatorlarni o‘qing.
5. **Create pull request** ni bosing, nima o‘zgarganini yozing.
6. Tekshiruvdan keyin **Merge pull request** → **Confirm merge**, so‘ng **Delete branch**.

Jamoada pull request’ni yozgan odam emas, boshqa odam ko‘rsa, xato ancha erta topiladi.

## Kompyuterda ishlash: eng kerakli buyruqlar

Ko‘p fayl bilan ishlasangiz, rasmiy GitHub Desktop yoki Git qulay. O‘rnatish tartibi [GitHub yuklab olish: Desktop, telefon va ZIP fayl](/blog/github-yuklab-olish/) sahifasida. Git buyruqlari:

| Buyruq | Vazifasi |
|---|---|
| `git clone <manzil>` | repozitoriyni kompyuterga ko‘chiradi |
| `git pull` | serverdagi yangi o‘zgarishlarni oladi |
| `git add .` | o‘zgargan fayllarni belgilaydi |
| `git commit -m "izoh"` | saqlash nuqtasini yaratadi |
| `git push` | commit’larni GitHub’ga yuboradi |

Birinchi kunlarda tartib oddiy: ish boshida `pull`, ish oxirida `add`, `commit`, `push`. `push` o‘tmasa, sabablar [GitHub ishlamayapti](/blog/github-ishlamayapti/) maqolasida.

## GitHub’dan fayl yuklab olish

Butun loyiha kerak bo‘lsa, repozitoriy sahifasida **Code** → **Download ZIP** ni bosing. Bitta fayl uchun faylni ochib, yuqoridagi **Download raw file** belgisini bosing. Tayyor dastur esa odatda **Releases** bo‘limidagi **Assets** ichida bo‘ladi ([rasmiy qo‘llanma](https://docs.github.com/en/get-started/start-your-journey/downloading-files-from-github)). Begona dasturni ishga tushirishdan oldin muallif va izohlarni tekshiring.

## Repozitoriyni ochiq yoki yopiq qilish

1. Repozitoriyda **Settings** ni oching (ko‘rinmasa, **…** menyusidan).
2. Sahifa pastidagi **Danger Zone** ga tushing.
3. **Change repository visibility** yonidagi **Change visibility** ni bosing.
4. Holatni tanlang va ogohlantirishlarni tasdiqlang.

Ochiq (public) repozitoriyni internetdagi har kim ko‘radi va fork qiladi. Yopiq (private) faqat siz taklif qilgan odamlarga ko‘rinadi. Ochiqdan yopiqqa o‘tkazsangiz, yulduzlar o‘chadi, avvalgi ochiq fork’lar ochiqligicha qoladi, Free rejada Pages sayti avtomatik o‘chadi ([hujjat](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility)).

Muhim: bir marta ochiqqa chiqqan parol yoki kalitni «yashirib» bo‘lmaydi. Uni darhol bekor qilib, yangisini oling.

## GitHub’dagi repozitoriyni o‘chirish

**Settings** → **Danger Zone** → **Delete this repository** → **I want to delete this repository** → ogohlantirishni o‘qing va repozitoriy nomini yozib tasdiqlang. Ba’zi o‘chirilgan repozitoriylarni 90 kun ichida tiklash mumkin, ammo jamoa ruxsatlari qaytmaydi, yopiq repozitoriyning fork’lari ham o‘chadi ([rasmiy sahifa](https://docs.github.com/en/repositories/creating-and-managing-repositories/deleting-a-repository)). O‘chirishdan oldin ZIP nusxasini saqlang.

## Hamkor qo‘shish

**Settings** → chap menyuda **Collaborators** (Access bo‘limi) → **Add people**. Foydalanuvchi nomi yoki email orqali taklif yuboriladi, u qabul qilgach kirishi ochiladi ([tartib](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/inviting-collaborators-to-a-personal-repository)). Har bir kishiga o‘z akkaunti bo‘lsin, parol ulashmang.

## Tayyor README shabloni

README repozitoriyning birinchi sahifasi. Quyidagini nusxalab, o‘zingiznikini yozing:

```
# Loyiha nomi
Nima qiladi: (bir gap)
Sayt manzili: https://...
Egasi: (kompaniya) | Dasturchi: (ism, aloqa)
Ishga tushirish: (3–5 qadam)
Parollar va kalitlar: repozitoriyda YO‘Q, saqlanadigan joy: (parol menejeri)
Domen va xosting: (qayerda, kim to‘laydi, muddati)
Oxirgi yangilanish: (sana)
```

Parol, token va `.env` fayllarini repozitoriyga qo‘shmang. Ularni `.gitignore` faylida sanab qo‘ying, shunda Git ularni commit qilmaydi ([hujjat](https://docs.github.com/en/get-started/getting-started-with-git/ignoring-files)).

## Level Marketing tajribasi: kod topshirilganda nimani yozib olamiz

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis, 30 dan ortiq brend bizga ishonadi va 200 dan ortiq loyihani bajardik. Reklama kampaniyasi qanchalik yaxshi bo‘lmasin, ariza keladigan sahifa ishlamasa, byudjet behuda ketadi. Shuning uchun sayt yoki bot buyurtma qilayotgan tadbirkorga maslahatimiz: kodni «dasturchida» emas, biznes nazoratidagi joyda saqlang.

Amalda to‘rt savolni shartnomadan oldin yozib qo‘ying:

| Savol | Yaxshi javob |
|---|---|
| Repozitoriy kim nomida? | kompaniya organization’ida |
| Kim admin? | egasi va ikkinchi ishonchli odam |
| Kalitlar qayerda? | parol menejerida, repozitoriyda emas |
| Dasturchi ketsa-chi? | a’zolikdan chiqariladi, kod qoladi |

Ishimizdagi 6 bosqichli jarayonda (nuqta A, strategiya, kontent, ishga tushirish, optimizatsiya, hisobot) sayt ishlashi ishga tushirishdan oldin tekshiriladigan narsalardan bo‘lishi kerak. Lidga 30 daqiqa ichida javob berishga intilsangiz, forma haqiqatan yetib borayotganini ham sinov arizasi bilan tekshiring.

Kod bilan birga yana uch narsa ham biznesda qolsin: domen kabineti, xosting hisobi va ariza tushadigan bot yoki CRM. Ular dasturchining shaxsiy pochtasida bo‘lsa, repozitoriy sizniki bo‘lgani bilan saytni yangilay olmaysiz. Har oy bir marta oddiy nazorat qiling: oxirgi commit qachon qilingan, admin ro‘yxatida ishdan ketgan odam qolmaganmi, to‘lov muddati yaqinlashayotgan xizmat bormi. Bu 10 daqiqalik ish.

Reklamani ishga tushirishdan oldin tartib bunday bo‘lsin: avval sahifa, forma va xabarnoma telefondan sinovdan o‘tadi, keyin byudjet yoqiladi. Bizning CRM’imizda AI yordamchi qo‘ng‘iroq qilinmagan lidlarni eslatadi, ammo arizaning o‘zi yetib kelmasa, hech qanday eslatma yordam bermaydi. Reklama va ariza yo‘lingizni birga ko‘rib chiqaylik: [bepul auditga ariza qoldiring](/ariza/).

## GitHub’da qaysi usulni tanlash

| Vaziyat | Usul | Nega |
|---|---|---|
| Bir-ikkita matn o‘zgarishi | brauzerda tahrir | hech narsa o‘rnatilmaydi |
| Ko‘p fayl, har kuni ish | GitHub Desktop | tugmalar bilan, tarix ko‘rinadi |
| Dasturchi va server | Git buyruqlari | avtomatlashtirish mumkin |
| Birovning loyihasiga taklif | Fork va pull request | asl nusxaga tegilmaydi |
| Faqat ko‘rib chiqish | ZIP yuklab olish | akkaunt tarixi shart emas |

## Pulni hisoblash: jamoa qachon to‘laydi

Shaxsiy Free rejada ochiq va yopiq repozitoriylar cheklanmagan ([narxlar](https://github.com/pricing)). Jamoa qoidalari kerak bo‘lsa, Team rejasi oyiga har foydalanuvchiga $4. Misol: dasturchi, dizayner va loyiha egasi, ya’ni 3 kishi.

- Oyiga: 3 × $4 = $12, Markaziy bankning 24.12.2026 kursi 12 064,88 so‘m bo‘yicha taxminan 145 000 so‘m.
- Yiliga: $144, shu kursda taxminan 1,74 million so‘m (soliq va bank komissiyasisiz).

Bitta dasturchi va bitta sayt bo‘lsa, ko‘pincha Free yetadi. Nima kirishi va limitlar [GitHub bepulmi](/blog/github-bepul/) maqolasida.

## Eng ko‘p uchraydigan xatolar

| Xato | Oqibat | To‘g‘risi |
|---|---|---|
| `.env` yoki parolni yuklash | kalit o‘g‘irlanishi mumkin | `.gitignore`, kalitni darhol almashtirish |
| 100 MiB dan katta fayl | push rad etiladi | Git LFS yoki fayl omborida saqlash |
| To‘g‘ridan-to‘g‘ri `main` da sinov | ishlab turgan sayt buziladi | branch va pull request |
| «fix», «update» kabi izohlar | tarixdan hech narsa tushunilmaydi | nima va nega o‘zgarganini yozish |
| Kodni shaxsiy akkauntda qoldirish | odam ketsa kirish yo‘qoladi | organization va ikkita admin |
| Ikki kishi bir vaqtda `pull` qilmaslik | konflikt | ish boshida `git pull` |

Bilib qo‘yish kerak bo‘lgan chegaralar: brauzerda 25 MiB, buyruq satrida 100 MiB; undan katta fayllar uchun Git LFS kerak. GitHub Pages statik sayt uchun, onlayn do‘kon uchun bepul xosting sifatida mo‘ljallanmagan.

## Ishni boshlash uchun 1 haftalik reja

1. 1-kun: akkaunt, ikki bosqichli himoya, birinchi repozitoriy.
2. 2-kun: fayl yuklash, papka, 3 ta mazmunli commit.
3. 3-kun: branch va pull request mashqi.
4. 4-kun: README va `.gitignore` yozish.
5. 5-kun: hamkorni taklif qilib, uning pull request’ini tekshirish.

Har kuni 20–30 daqiqa yetadi.

## Savol-javob

### GitHub’da fayl qanday yuklab olinadi?

Bitta fayl uchun faylni ochib **Download raw file** belgisini bosing, hammasi uchun **Code** → **Download ZIP**.

### GitHub’da repozitoriy qanday ochiq qilinadi?

**Settings** → **Danger Zone** → **Change visibility** → **Public**. Avval kodda parol yo‘qligiga ishonch hosil qiling.

### GitHub’da repozitoriy qanday o‘chiriladi?

**Settings** → **Danger Zone** → **Delete this repository**. Nomni yozib tasdiqlaysiz; avval zaxira nusxa oling.

### Dasturlashni bilmasam GitHub’dan foydalana olamanmi?

Ha. Brauzerda repozitoriy ochish, fayl yuklash va matn tahrirlash kod yozishni talab qilmaydi.

## Xulosa

GitHub’da muhimi to‘rt odat: har o‘zgarishga izohli commit, ishlayotgan saytga branch orqali tegish, kalitlarni repozitoriydan tashqarida saqlash va loyihani biznes nomida tutish. Sayt yoki bot atrofida reklama rejalashtirsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [GitHub ro‘yxatdan o‘tish: akkaunt ochish qadamlari](/blog/github-royxatdan-otish/)
- [GitHub bepulmi: Free rejaga nima kiradi va limitlar](/blog/github-bepul/)
- [GitHub yuklab olish: Desktop, telefon va ZIP fayl](/blog/github-yuklab-olish/)
