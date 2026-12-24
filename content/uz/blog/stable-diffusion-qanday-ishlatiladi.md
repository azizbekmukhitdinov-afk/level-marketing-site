---
title: Stable Diffusion qanday ishlatiladi: prompt va sozlamalar
description: Stable Diffusion qanday ishlatiladi: bepul onlayn sinov, ComfyUI’da birinchi rasm, tayyor prompt shabloni, steps, CFG, seed, denoise jadvali va so‘mda hisob.
date: 2026-12-24
slug: stable-diffusion-qanday-ishlatiladi
type: article
tags: Stable Diffusion, prompt, ComfyUI, AI rasm, neyrotarmoq
key: stable-diffusion-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Stable Diffusion shunday ishlatiladi: interfeysni ochasiz (brauzerdagi sinov sahifasi yoki kompyuterdagi ComfyUI), inglizcha prompt yozasiz, rasm o‘lchami va sozlamalarni tanlab yaratasiz. Keyin bir xil seed bilan bittadan parametr o‘zgartirib, natijani yaxshilaysiz. Kompyutersiz boshlash uchun [rasmiy SD 3.5 Large sinov sahifasi](https://huggingface.co/spaces/stabilityai/stable-diffusion-3.5-large) bor.

Bu yerda aynan ishlatish haqida gap: prompt, sozlamalar, rasmni tahrirlash va hisob. Dasturni o‘rnatish [Stable Diffusion yuklab olish](/blog/stable-diffusion-yuklab-olish/) maqolasida, model va litsenziya haqida tushuncha [Stable Diffusion nima](/blog/stable-diffusion-biznes-uchun/) maqolasida.

## Stable Diffusion’dan qanday foydalanishni tanlash

Uchta yo‘l bor va ular qiyinligi bilan farq qiladi.

| Yo‘l | Nima kerak | Kimga mos | Asosiy cheklov |
|---|---|---|---|
| Brauzerdagi sinov sahifasi (Hugging Face) | faqat internet | birinchi tanishuv | kunlik kvota, navbat, o‘lcham 1024 gacha |
| Kompyuterda ComfyUI | mos videokarta, model fayli | muntazam ish, mahsulot rasmlari | o‘rnatish va o‘rganish vaqti |
| Uchinchi tomon ilova yoki sayti | obuna yoki kredit | sozlamasiz tez natija | shartlari va narxi har xil |

Stability AI’ning avvalgi DreamStudio va Stable Assistant manzillari 2026-yil dekabrda boshqa sahifalarga yo‘naltiriladi: birinchisi Brand Studio’ga, ikkinchisi kompaniya bosh sahifasiga. Eski qo‘llanmalarda shu nomlarni ko‘rsangiz, ular eskirgan.

## Stable Diffusion bepul: kompyutersiz sinab ko‘rish

1. Sinov sahifasini oching va matn maydoniga inglizcha prompt yozing.
2. **Run** tugmasini bosing.
3. **Advanced Settings** bo‘limida **Negative prompt**, **Seed**, **Randomize seed**, **Width** va **Height** maydonlarini ko‘rasiz; yo‘naltirish kuchi (guidance) va qadamlar soni ham shu yerda.
4. Yoqqan rasmni saqlang va seed raqamini yozib qo‘ying.

2026-yil dekabrda sahifadagi boshlang‘ich qiymatlar: 1024×1024, 40 qadam, guidance 4,5. Hugging Face’ning [ZeroGPU qoidasiga](https://huggingface.co/docs/hub/spaces-zerogpu) ko‘ra kunlik videokarta vaqti ro‘yxatsiz foydalanuvchiga 2 daqiqa, bepul akkauntga 5 daqiqa. Bu sahifa bitta yaratish uchun 65 soniyagacha so‘raydi, ya’ni bepul akkauntda kuniga taxminan bir necha rasm chiqadi. Aniq son navbat va real vaqtga bog‘liq. Maxfiy rasm yoki mijoz ma’lumotini ommaviy sahifaga kiritmang.

## Stable Diffusion kompyuterda: birinchi rasm

ComfyUI o‘rnatilgan va model fayli `models/checkpoints` papkasida turgan bo‘lsa ([rasmiy qo‘llanma](https://docs.comfy.org/tutorials/basic/text-to-image)):

1. Matndan rasm (text to image) shablonini oching.
2. **Load Checkpoint** tugunida model faylini tanlang.
3. Yuqoridagi **CLIP Text Encode** maydoniga, ya’ni KSampler’ning **positive** kirishiga ulanganiga, nima ko‘rmoqchi ekaningizni yozing.
4. **negative** kirishiga ulangan maydonga ortiqcha narsalarni yozing.
5. **Empty Latent Image** tugunida o‘lchamni kiriting.
6. **Queue** tugmasini yoki Ctrl+Enter ni bosing.

Eski SD 1.5 modeli 512×512 da o‘rgatilgan, SDXL va SD 3.5 uchun 1024×1024 atrofidagi o‘lcham odatiy. Model bilan o‘lcham mos kelmasa, odam yoki buyum ikkilanib chiqishi mumkin.

## Stable Diffusion prompt: tayyor shablon

Prompt — ingliz tilida aniq tasvir. Uzun “eng zo‘r sifat” so‘zlari emas, kadrda nima borligi muhim. Nusxa oling:

`[obyekt va materiali], [qayerda turibdi], [yorug‘lik], [kamera yoki kadr], [fon], [uslub]`

To‘ldirilgan namuna (Toshkentdagi asal do‘koni, shartli misol):

`a glass jar of dark mountain honey with a wooden dipper, on a light linen tablecloth, soft morning window light from the left, close-up 3/4 view, plain warm beige background with empty space on top, natural product photography`

Negative prompt: `blurry, distorted jar, extra objects, watermark, text`

Nega bunday:

- **Obyekt birinchi.** Model nimani chizishni darhol oladi.
- **Bo‘sh joy so‘raladi.** Sarlavha va narxni keyin dizayn dasturida qo‘shasiz.
- **Yozuv so‘ralmaydi.** SDXL’ning [rasmiy model kartasida](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0) o‘qiladigan matn chiza olmasligi yozilgan. O‘zbekcha o‘ va g‘ harflari uchun ayniqsa ishonmang.
- **Ruscha yoki o‘zbekcha o‘rniga inglizcha.** Tarjimonda tarjima qilib, natijani bir o‘qing.

## Sozlamalar: steps, CFG, seed, sampler

| Sozlama | Nima qiladi | Qayerdan boshlash |
|---|---|---|
| steps | shovqin tozalash qadamlari; ko‘pi sekinroq | shablondagi qiymat; SD 3.5 Large sahifasida 40 |
| cfg (guidance) | promptga qanchalik qattiq bo‘ysunish | shablondagi qiymat; juda yuqorisi rasmni “kuydiradi” |
| seed | tasodif raqami | sinovda qotiring (fixed) |
| sampler / scheduler | hisoblash usuli | o‘zgartirmang, avval qolganini o‘rganing |
| denoise | asl rasmdan qancha uzoqlashish | matndan rasmda 1 |

Turbo variantlari kam qadam va past cfg uchun mo‘ljallangan, shuning uchun oddiy model sozlamasini ularga ko‘chirmang. Qoida: bir urinishda bitta narsani o‘zgartiring. Seed qotirilmasa, rasm sozlama tufayli o‘zgardimi yoki tasodifanmi, bilmaysiz. ComfyUI’da seed’ni boshqarish **control_after_generate** maydonida.

## Mavjud rasmni o‘zgartirish: img2img va inpaint

**Image to image** — o‘z rasmingizni asos qilasiz ([qo‘llanma](https://docs.comfy.org/tutorials/basic/image-to-image)). Asosiy tugma — KSampler’dagi **denoise**, u 1 dan kichik bo‘lishi kerak. Kichik qiymat asl rasmga yaqin natija, katta qiymat erkinroq variant beradi. Mahsulot shakli muhim bo‘lsa, past qiymatdan boshlang va asta oshiring.

**Inpaint** — faqat belgilangan joyni qayta chizish ([qo‘llanma](https://docs.comfy.org/tutorials/basic/inpaint)):

1. **Load Image** tugunida rasmni yuklang.
2. O‘ng tugma bilan **Open in MaskEditor** ni tanlang va o‘zgaradigan joyni bo‘yang.
3. **VAE Encode (for Inpainting)** tuguni ishlatiladigan sxemani oching.
4. **grow_mask_by** niqob chetini kengaytiradi, shunda chok sezilmaydi.
5. Promptda o‘sha joyda nima bo‘lishini yozing.

## Level Marketing tajribasi: reklama rasmini qanday tekshiramiz deb o‘ylang

Level Marketing Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 30 dan ortiq brend, Meta reklama kabinetlarida 600 000 dollardan ortiq boshqarilgan byudjet. Qariyb 3 000 ta o‘z reklama rolikimizning matnini yozib chiqib, boshidagi ushlab qolish, oxirigacha ko‘rish va lid narxini yonma-yon qo‘yganmiz. Undan olgan saboq: kreativning chiroyliligi haqida bahslashish o‘rniga uni raqam bilan o‘lchash kerak.

Rasmga ham shunday qarang. Stable Diffusion o‘nlab variant beradi, ammo ularning hammasini reklamaga qo‘yish shart emas. Maslahatimiz:

- aniq farq qiladigan 2–3 g‘oyani tanlang (boshqa fon, boshqa rakurs), bir xil rasmning 20 ta nusxasini emas;
- matn va narxni har variantga bir xil qo‘ying, aks holda nima ishlaganini bilmaysiz;
- natijani lid narxi va lid sifati bo‘yicha solishtiring.

Nisha farqi katta. Reklama kabinetlarimiz bo‘yicha lid-forma narxi:

| Nisha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asbob do‘konlari | taxminan $0,39 |
| Ta’lim | taxminan $1,59 |
| Mebel va interer | taxminan $4,39 |

Bular reklama raqamlari, sotuv emas. Mebel kabi qimmat lidli nishada noto‘g‘ri rasm (masalan, mavjud bo‘lmagan model) keraksiz arizalarga pul ketkazadi, shuning uchun AI rasmda aynan sotilayotgan mahsulot shakli saqlanganini tekshiring. Elektronika sohasidan ochiq misol: [iTOPS keysi: 3 oyda 6 million organik ko‘rish](/blog/keys-itops/). Qaysi kreativ ariza keltirayotganini birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

## LoRA va bir xil uslub

LoRA — asosiy modelga qo‘shiladigan kichik fayl, ma’lum uslub yoki obyektni beradi ([qo‘llanma](https://docs.comfy.org/tutorials/basic/lora)). Faylni `models/loras` papkasiga qo‘ying, **Load LoRA** tugunida tanlang va **strength_model** bilan kuchini sozlang. LoRA asosiy model avlodiga mos bo‘lishi shart: SD 1.5 uchun yasalgani SDXL’da ishlamaydi. Internetdan olgan har bir faylning litsenziyasini o‘qing va faqat `.safetensors` formatini oling. Haqiqiy odam yuzi yoki begona brendni rozilik bo‘lmasdan o‘rgatmang.

## Sozlamalarni saqlash: keyingi safar qaytarish

ComfyUI yaratgan rasm ichida ish sxemasi saqlanishi mumkin: rasmni oynaga sudrab tashlasangiz, tugunlar tiklanadi. Menyuda **Workflows → Open** ham bor. Messenjer orqali yuborilgan rasm bu ma’lumotni yo‘qotishi mumkin, shuning uchun sxemani alohida faylda ham saqlang. Jamoada ishlasangiz, jadvalga yozing: model nomi, prompt, seed, steps, cfg, o‘lcham.

## Stable Diffusion telefonda qanday ishlatiladi

Eng oson yo‘l — sinov sahifasini telefon brauzerida ochish: hisoblash serverda bo‘ladi. iPhone uchun telefonning o‘zida ishlaydigan uchinchi tomon ilovasi ham bor, tafsiloti [yuklab olish qo‘llanmasida](/blog/stable-diffusion-yuklab-olish/). Lokal ishlaganda rasm sekin chiqadi va batareya tez sarflanadi.

## Hisob-kitob: bitta tayyor rasm qancha turadi

Quyidagi raqamlar shartli misol, o‘zingiznikiga almashtiring. Dollar kursi 24.12.2026 holatiga [cbu.uz](https://cbu.uz/uz/arkhiv-kursov-valyut/) bo‘yicha 12 064,88 so‘m.

| Qism | Hisob | Summa |
|---|---|---|
| Yaratish | 40 urinish × 30 soniya = 20 daqiqa | elektr va qurilma sizniki |
| Tanlash va tuzatish | 40 daqiqa | — |
| Odam vaqti | 1 soat × 40 000 so‘m | 40 000 so‘m |
| 3 ta yaroqli rasm chiqsa | 40 000 ÷ 3 | taxminan 13 300 so‘m (~$1,1) |

Xulosa: “bepul model”da asosiy xarajat — odamning soati. 40 urinishdan bittasi ham yaramasa, promptni emas, usulni o‘zgartiring: mahsulotni suratga oling va faqat fonini [AI bilan mahsulot fotosi](/blog/ai-mahsulot-fotosi/) usulida almashtiring.

## Biznes uchun yana uchta prompt namunasi

Bularni shablon sifatida oling va o‘z mahsulotingizga moslang (shartli misollar):

- **Kafe taomi:** `a bowl of lagman on a dark wooden table, steam rising, side window light, top-down view, empty space on the right, food photography`
- **Mebel do‘koni uchun muhit:** `a bright living room with an empty wall where a sofa would stand, light oak floor, daylight, wide angle, realistic interior photo`
- **O‘quv markazi muqovasi:** `a tidy classroom desk with an open notebook, pencils and a laptop, warm morning light, shallow depth of field, plain background for a headline`

Mebel misoliga e’tibor bering: xona bo‘sh so‘ralgan. Sotilayotgan divan suratini keyin dizayn dasturida joylashtirasiz, model o‘ylab topgan divanni mijozga ko‘rsatmaysiz.

## Ko‘p uchraydigan xatolar

| Natija | Sababi | Nima qilish |
|---|---|---|
| Ikkita bosh yoki takror buyum | o‘lcham modelga mos emas | modelning odatiy o‘lchamiga qayting |
| Rasm “kuygan”, ranglar keskin | cfg juda yuqori | cfg ni kamaytiring |
| Har safar butunlay boshqa rasm | seed tasodifiy | seed’ni qotiring |
| Qo‘l barmoqlari buzilgan | modelning zaif joyi | inpaint qiling yoki kadrdan qo‘lni oling |
| Yozuv tushunarsiz | model matnda zaif | matnni dizayn dasturida qo‘shing |
| img2img mahsulotni o‘zgartirib yubordi | denoise katta | pasaytiring |

Tijoriy foydalanishdan oldin model litsenziyasini tekshiring: [Stability AI Community License](https://stability.ai/license) va SDXL’ning alohida shartlari bor.

## Savol-javob

### Stable Diffusion’dan qanday foydalanish bepul?

Brauzerdagi sinov sahifasida kunlik kvota doirasida yoki o‘z kompyuteringizda ComfyUI orqali. Ikkinchi holatda qurilma va elektr sizniki.

### O‘zbekcha prompt yozsa bo‘ladimi?

Yozish mumkin, lekin natija beqaror bo‘ladi. Inglizcha yozish ishonchliroq.

### Stable Diffusion’ni qanday boshlash kerak?

Avval sinov sahifasida 5–10 rasm yarating. Muntazam kerak bo‘lsa, ComfyUI o‘rnating.

### Yaratilgan rasmni reklamaga qo‘ysa bo‘ladimi?

Model litsenziyasi va reklama platformasi qoidasiga rioya qilsangiz. Rasm haqiqiy mahsulotni noto‘g‘ri ko‘rsatmasin.

## Xulosa

Bitta prompt shabloni, qotirilgan seed va bir vaqtda bitta o‘zgarish — tez o‘rganishning yo‘li. Rasm esa o‘zi savdo qilmaydi: uni reklamada tekshirish kerak. Buni birga ko‘rish uchun Level Marketing bepul audit o‘tkazadi.

## Shu mavzuda yana

- [Stable Diffusion yuklab olish: kompyuter, Mac va telefon](/blog/stable-diffusion-yuklab-olish/)
- [ComfyUI nima: biznes uchun bepul rasm va video dasturi](/blog/comfyui-biznes-uchun/)
- [Midjourney uchun promptlar: 25 ta tayyor prompt va parametrlar](/blog/midjourney-uchun-promptlar/)
