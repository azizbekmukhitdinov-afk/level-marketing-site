---
title: GitHub ishlamayapti: status, SSH, parol va tarmoq yechimlari
description: GitHub ishlamayapti: xizmat holatini qayerdan tekshirish, sayt, git push, SSH, token va 403 xatosi, katta fayllar va ofis tarmog‘i bilan nima qilish.
date: 2026-12-24
slug: github-ishlamayapti
type: article
tags: GitHub ishlamayapti, git push, SSH, token, 403 xatosi
key: github-ishlamayapti
rubric: biznes
cohort: reach
---

GitHub ishlamayotgan bo‘lsa, avval rasmiy holat sahifasi [githubstatus.com](https://www.githubstatus.com/) ni oching: xizmatning o‘zida nosozlik bormi, shu yerda ko‘rinadi. Hammasi yashil bo‘lsa, sabab odatda sizda: brauzer, tarmoq, proksi yoki git uchun noto‘g‘ri kirish ma’lumoti. Quyidagi tekshiruvlar tezidan murakkabiga qarab ketadi.

Bu mustaqil qo‘llanma, GitHub sahifasi emas. Parol va token so‘ramaymiz.

## Bugun ishlamayaptimi: aybdor xizmatmi

1. githubstatus.com’ni oching.
2. Komponentlarga qarang: **Git Operations** (clone, push, pull), **API Requests**, **Actions**, **Pages**, **Codespaces**, **Copilot** va boshqalar.
3. Sizga kerakli qism yonida hodisa bo‘lsa, kuting va shu sahifadagi yangilanishlarni kuzating. Git’ni qayta o‘rnatish foyda bermaydi.
4. Hodisa yo‘q bo‘lsa, pastdagi tekshiruvlarga o‘ting.

Bu yarim daqiqalik ish ko‘pincha bir soatlik behuda sozlashdan qutqaradi.

## Sayt ochilmayapti

1. Inkognito rejimida oching: ishlasa, kesh yoki kengaytma xalaqit berayotgan bo‘ladi.
2. Brauzerni yangilang. GitHub Chrome, Edge, Firefox va Safari’ning oxirgi versiyalarini [tavsiya qiladi](https://docs.github.com/en/get-started/using-github/supported-browsers).
3. Reklama va skript bloklagichlarni o‘chiring.
4. Wi-Fi’dan mobil internetga o‘ting. Boshqa tarmoqda ochilsa, muammo birinchisida.
5. Ofis tarmog‘ida administratordan so‘rang: firewall yoki proksi [ulanishni to‘sib qo‘yishi mumkin](https://docs.github.com/en/get-started/using-github/troubleshooting-connectivity-problems).
6. CAPTCHA tekshiruvi qotsa, JavaScript’ni yoqib, kengaytmalarni olib tashlang.

## Muammo, sabab va yechim

| Ko‘rinayotgan xato | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| `Could not resolve host: github.com` | DNS yoki internet yo‘q | tarmoqni tekshiring, routerni qayta yoqing |
| 22-portda `Connection timed out` | firewall SSH’ni yopgan | SSH’ni 443-port orqali ishlating |
| `Permission denied (publickey)` | kalit qo‘shilmagan yoki boshqa | kalit va git foydalanuvchisini tekshiring |
| push’da `Authentication failed` | token o‘rniga parol yozilgan | token yarating yoki SSH sozlang |
| 403 xatosi | repozitoriyga huquq yo‘q yoki eski ma’lumot | ruxsat va saqlangan ma’lumotni tekshiring |
| `pack exceeds maximum allowed size` | push 2 GiB’dan katta | qismlarga bo‘ling |
| Fayl qabul qilinmaydi | 100 MiB’dan katta | Git LFS yoki tarixdan olib tashlash |

## git clone, pull va push o‘tmasa

**Parol.** HTTPS orqali git amallari uchun akkaunt paroli qabul qilinmaydi: [personal access token](https://docs.github.com/en/repositories/creating-and-managing-repositories/troubleshooting-cloning-errors) yoki Git Credential Manager kerak.

**Mac’dagi eski ma’lumot.** «Keychain Access»da `github.com` yozuvini topib, o‘chiring yoki yangilang ([ko‘rsatma](https://docs.github.com/en/get-started/git-basics/updating-credentials-from-the-macos-keychain)). Windows’da «Credential Manager»ni tekshiring.

**Repozitoriy manzili noto‘g‘ri.** `git remote -v` qayerga yuborayotganingizni ko‘rsatadi. Repozitoriy nomi o‘zgargan bo‘lsa: `git remote set-url origin <yangi manzil>`.

**Git sozlamasidagi proksi.** `git config --global --get http.proxy` manzilni ko‘rsatadi. Kerak bo‘lmasa: `git config --global --unset http.proxy`. Kompaniyada avval administratordan so‘rang.

## SSH ulanmayapti

1. Kalitni tekshiring: `ssh -T git@github.com`. Muvaffaqiyatda ismingiz bilan salomlashadi.
2. O‘z loginingiz emas, `git` foydalanuvchisi bilan ulaning.
3. `sudo` ishlatmang: administrator kalitlari boshqa.
4. 22-port yopiq bo‘lsa, `ssh -T -p 443 git@ssh.github.com` sinab ko‘ring.
5. Ishlasa, `~/.ssh/config`ga `Host github.com`, `Hostname ssh.github.com`, `Port 443`, `User git` blokini qo‘shing ([rasmiy maqola](https://docs.github.com/en/authentication/troubleshooting-ssh/using-ssh-over-the-https-port)).

## Level Marketing tajribasi: kod uzilishi sotuvni to‘xtatmasin

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25 dan ortiq mutaxassis va 200 dan ko‘p loyiha. Tadbirkor uchun GitHub odatda sayt yoki bot kodi turadigan joy. U vaqtincha ochilmasa, alohida xostingdagi (GitHub Pages emas) sayt odatda ochiq qoladi, lekin yangilanish chiqarib bo‘lmaydi. Shu sabab maslahatimiz: ariza formasi yoki narxdagi o‘zgarishni aksiya arafasidagi kechga qoldirmang.

Yana mijoz yo‘lini koddan alohida tekshiring: telefondan sinov arizasi yuborib, menejerga yetib borganiga ishonch hosil qiling. Bizda arizaga 30 daqiqa ichida javob berish qoidasi bor — jamoangiz shunga ulguryaptimi, tekshiring. Sayt uchun kim javobgar, ruxsatlar qayerda va dam olish kuni kimga yozish kerakligini bitta sahifaga yozib qo‘ying. Trafik bor, ariza yo‘q bo‘lsa, [bepul auditga ariza qoldiring](/ariza/).

## Kirish yoki telefon ilovasi ishlamasa

Parol, passkey va 2FA muammolari [GitHub kirish](/blog/github-kirish/) maqolasida. GitHub mobil ilovasida avval ilovani yangilang va o‘sha holat sahifasini tekshiring; o‘rnatish havolalari [GitHub yuklab olish](/blog/github-yuklab-olish/) maqolasida.

## Boshqa davlatlarda ishlamasa

Cheklovlar davlat va sanksiya qoidalariga bog‘liq: GitHub ularni [savdo nazorati sahifasida](https://docs.github.com/en/site-policy/other-site-policies/github-and-trade-controls) tushuntiradi. O‘zbekistonda bloklanish haqida rasmiy ma’lumot topmadik. Cheklovni aylanib o‘tish uchun VPN yoki begona raqamlarni maslahat bermaymiz; faqat bitta tarmoqda ochilmasa, provayder yoki administratordan boshlang.

## Soxtani qanday bilish mumkin

- Rasmiy domen — github.com, holat sahifasi — githubstatus.com.
- «GitHub tezlatgich», APK va noma’lum dasturlarni o‘rnatmang.
- Boshqa domendan «akkaunt bloklandi» degan xat — fishing.
- «Yordam» chatiga token, parol yoki kod yubormang.

## Yordamga yozishdan oldin

Uzilish vaqti, xato matni to‘liq, buyruq, tarmog‘ingiz (uy, ofis, mobil) va tekshirganlaringizni yig‘ing. Token va yopiq kalitni xabardan olib tashlang.

## Savol-javob

### GitHub bugun ishlamayaptimi?

githubstatus.com’ni, keyin boshqa tarmoq va inkognito rejimini tekshiring.

### Nega git push parolimni qabul qilmayapti?

HTTPS orqali git uchun akkaunt paroli yaramaydi. Token, SSH yoki Git Credential Manager kerak.

### Faqat uyda ochilmasa nima qilay?

Routerni qayta yoqing, DNS va proksini tekshiring, mobil internet bilan solishtiring.

### Katta fayl nega yuklanmayapti?

Bitta fayl chegarasi 100 MiB; yirik fayllarni Git LFS yoki Releases’da saqlang.

## Shu mavzuda yana

- [GitHub kirish: parol, passkey, 2FA va tiklash](/blog/github-kirish/)
- [GitHub yuklab olish: Desktop, telefon va ZIP fayl](/blog/github-yuklab-olish/)
- [GitHub ro‘yxatdan o‘tish: akkaunt ochish qadamlari](/blog/github-royxatdan-otish/)
