---
title: Hugging Face yuklab olish: model, dataset va hf buyrug‘i
description: Hugging Face yuklab olish: saytdan bitta faylni olish, hf download buyrug‘i, gated modellar, telefon masalasi, xatolar va xavfsiz fayl tanlash.
date: 2026-12-25
slug: huggingface-yuklab-olish
type: article
tags: Hugging Face yuklab olish, huggingface_hub, hf download, ochiq modellar, dataset
key: huggingface-yuklab-olish
rubric: biznes
cohort: reach
---

Hugging Face o‘rnatiladigan bitta dastur emas, u [huggingface.co](https://huggingface.co) saytidagi platforma. Modelni yuklab olish uchun uning sahifasida **Files and versions** bo‘limini oching va faylni bosib yuklang yoki kompyuterda rasmiy `hf download` buyrug‘idan foydalaning. Modellarni yuklab boshqaradigan rasmiy ilovasini do‘konlarda topmadik.

Bu mustaqil qo‘llanma, Hugging Face sahifasi emas. Parol yoki tokenni hech kimga yubormang.

## Saytdan bitta faylni yuklash

1. Brauzerda huggingface.co manzilini yozing va modelni qidiring.
2. Model sahifasida tavsifni va **License** yozuvini o‘qing.
3. **Files and versions** bo‘limiga o‘ting.
4. Fayl yonidagi yuklash belgisini bosing.
5. Katta fayl uchun diskda joy borligini oldin tekshiring.

Butun modelda o‘nlab fayl bo‘lishi mumkin, ba’zilari bir xil og‘irliklarning boshqa formati. Hammasini olish shart emas.

## hf buyrug‘i: kompyuterda

Python 3.10 yoki yangirog‘i kerak bo‘ladi. [Rasmiy o‘rnatish yo‘riqnomasi](https://huggingface.co/docs/huggingface_hub/installation):

1. Terminalni oching.
2. `pip install --upgrade huggingface_hub` yozing.
3. `hf --help` bilan o‘rnatilganini tekshiring.
4. Kerakli modelni oling: `hf download openai-community/gpt2 --local-dir gpt2`.

Foydali variantlar ([CLI hujjati](https://huggingface.co/docs/huggingface_hub/guides/cli)):

| Maqsad | Buyruq |
|---|---|
| Faqat bitta fayl | `hf download gpt2 config.json` |
| Faqat safetensors fayllar | `hf download <model> --include "*.safetensors"` |
| Hajmni oldindan ko‘rish | `hf download <model> --dry-run` |
| Dataset yuklash | `hf download <nom> --repo-type dataset` |
| Papkaga saqlash | `... --local-dir papka` |

Python kodida shu ishni `hf_hub_download()` (bitta fayl) va `snapshot_download()` (butun repozitoriy) funksiyalari bajaradi.

`--local-dir` ko‘rsatilmasa, fayllar umumiy kesh papkasiga tushadi. Disk to‘lib qolsa, avval shu keshni tekshiring.

## Gated model: ruxsat so‘rash

Ba’zi modellar yopiq ([gated](https://huggingface.co/docs/hub/models-gated)). Tartib:

1. Hisobga kiring. Hisobingiz bo‘lmasa, huggingface.co da bepul oching.
2. Model sahifasini brauzerda oching va shartlarni o‘qing.
3. **Agree** yoki so‘rov tugmasini bosing: muallif ismingiz va e-mailingizni ko‘rishi mumkin.
4. Ruxsat tushgach, terminalda `hf auth login` qilib, **read** turidagi tokenni kiriting.

Tokenni kodga, skrinshotga yoki messenjerga qo‘ymang.

## Level Marketing tajribasi: yuklashdan oldin vazifa

Level Marketing Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, 200 dan ortiq loyiha. Model tanlayotgan tadbirkorga maslahatimiz: avval 5–10 ta haqiqiy, maxfiy bo‘lmagan namunani (mijoz savollari, e’lon matnlari) tayyorlab, modelni sahifadagi demo yoki Space’da sinang. Yaramasa, gigabaytlab yuklashning hojati yo‘q.

Litsenziyani ham vazifa bilan birga tekshiring: reklama yoki mijozga xizmatda ishlatmoqchi bo‘lsangiz, tijoriy foydalanishga ruxsat borligini o‘qing. Mijoz ismi va telefonini sinovga kiritmang. Qaysi jarayonni avtomatlashtirish arizalarga yordam berishini birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

Kompaniyada bir nechta odam model sinasa, kim qaysi modelni nima uchun yuklaganini bitta jadvalga yozib boring: model nomi, litsenziya, sana va sinov xulosasi. Bir oydan keyin diskdagi keraksiz gigabaytlarni o‘chirish va bir xil ishni ikki marta qilmaslik osonlashadi.

## Telefonga yuklab olsa bo‘ladimi

Sayt o‘rnini bosadigan, istalgan modelni yuklab beradigan rasmiy ilovani App Store va Google Play’da topmadik. Kompaniyaning tor vazifali ilovalari bor, masalan iPhone uchun [HuggingSnap](https://apps.apple.com/uz/app/huggingsnap/id6742157364): u kamera ko‘rgan narsani qurilmaning o‘zida tasvirlab beradi. Nomi o‘xshash ilovada ishlab chiqaruvchini tekshiring.

- Saytni telefon brauzerida oching: modellarni o‘qish va ko‘p demoni sinash mumkin.
- Android’da modelni qurilmaning o‘zida ishlatish uchun uchinchi tomon ilovalari bor, masalan Google’ning [AI Edge Gallery](https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery) ilovasi. Bu Hugging Face’ning ilovasi emas, qo‘llab-quvvatlanadigan modellar ro‘yxati cheklangan.
- Katta modellar telefonga sig‘maydi yoki juda sekin ishlaydi.

## Qaysi faylni tanlash

- `.safetensors` — og‘irliklar uchun xavfsizroq format.
- `.bin`, `.pt`, `.pkl` — pickle asosida bo‘lishi mumkin; [rasmiy ogohlantirishga](https://huggingface.co/docs/hub/security-pickle) ko‘ra, bunday fayl ochilganda begona kod ishlashi mumkin. Faqat ishonchli mualliflarnikini oching.
- `.gguf` — ko‘pincha shaxsiy kompyuterda ishlatiladigan siqilgan variantlar: kichikrog‘i kam xotira talab qiladi, sifati ham pastroq.

## Datasetni yuklab olish

Datasetlar modellar kabi alohida repozitoriyda turadi: saytda **Datasets** bo‘limini ochib, **Files and versions** ichidan faylni oling yoki `--repo-type dataset` bilan buyruq bering. Yuklashdan oldin dataset kartochkasidan uchta narsani o‘qing: ma’lumot qayerdan olingan, litsenziyasi qanday va ichida shaxsiy ma’lumot bormi. O‘zbek tilidagi ma’lumot qidirsangiz, chapdagi til filtridan foydalaning va bir nechta qatorni ko‘z bilan tekshiring: til belgisi noto‘g‘ri qo‘yilgan bo‘lishi mumkin.

## Kesh va internetsiz ishlash

Yuklangan fayllar odatda `~/.cache/huggingface/hub` papkasida saqlanadi ([kesh hujjati](https://huggingface.co/docs/huggingface_hub/guides/manage-cache)).

1. `hf cache ls` — nima qancha joy olganini ko‘rsatadi.
2. `hf cache rm model/<nom>` — keraksiz modelni o‘chiradi.
3. `hf cache prune` — tugallanmagan va ortiqcha qoldiqlarni tozalaydi.

Model to‘liq yuklangach, `HF_HUB_OFFLINE=1` muhit o‘zgaruvchisi qo‘yilsa, kutubxona internetga murojaat qilmaydi va faqat keshdan o‘qiydi. Fayl keshda bo‘lmasa, xato beradi, shuning uchun avval hammasi yuklanganini tekshiring.

## Muammo, sabab va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| `401` yoki `403` | gated model yoki token yo‘q | brauzerda ruxsat oling, `hf auth login` |
| `hf` topilmadi | o‘rnatilmagan yoki muhit yoqilmagan | virtual muhitni yoqib, qayta o‘rnating |
| Yuklash uzilib qoladi | internet sekin | buyruqni qayta ishga tushiring |
| Disk to‘ldi | kesh yoki keraksiz formatlar | `--include` bilan faqat kerakligini oling |
| Model ishlamaydi | xotira yetmaydi | kichikroq model tanlang |

## Soxta fayl va saytlar

- Manzil aynan huggingface.co bo‘lsin.
- Telegram yoki boshqa saytdan tarqatilayotgan «tayyor model» arxivlarini ochmang.
- Mashhur model nomini takrorlagan begona hisobga e’tibor bering: muallif tashkilot nomini tekshiring.

## Savol-javob

### Hugging Face’dan model yuklash bepulmi?

Ochiq modellarni yuklash pulsiz; internet trafigi va kompyuter quvvati o‘zingizdan. Limitlar haqida: [Hugging Face bepul](/blog/huggingface-bepul/).

### huggingface_hub’ni qanday yuklab olaman?

Terminalda `pip install --upgrade huggingface_hub` buyrug‘i bilan.

### Android uchun Hugging Face bormi?

Modellarni yuklaydigan rasmiy ilovasini topmadik; brauzerdan foydalaning.

### Yuklangan modelni internetsiz ishlatsa bo‘ladimi?

Fayllar to‘liq yuklangach, ko‘p modellar o‘z kompyuteringizda ishlaydi, lekin buning uchun mos dastur va yetarli xotira kerak.

## Shu mavzuda yana

- [Hugging Face bepul: modellar, Spaces va API limitlari](/blog/huggingface-bepul/)
- [Hugging Face nima: biznes uchun modellar, Spaces va narx](/blog/hugging-face-biznes-uchun/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
