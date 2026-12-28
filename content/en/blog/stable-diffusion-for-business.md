---
title: Stable Diffusion for business: local setup, licence and cost
description: What Stable Diffusion is, how to run it on your own PC, ComfyUI and Forge, the licence as of December 2026 ($1M revenue line) and a local vs cloud calculation.
date: 2026-12-10
slug: stable-diffusion-for-business
type: article
tags: Stable Diffusion, ComfyUI, local AI, AI images, Stability AI licence
key: stable-diffusion-biznes-uchun
rubric: brend
---

Stable Diffusion is an open-weights image model from Stability AI: if you run it on your own computer, you do not pay a subscription for every image. In return you take on the graphics card, the setup and the licence rules. Below: the hardware, the programs, the licence as of December 2026 and a simple calculation of when your own computer pays off and when the cloud is cheaper.

## What Stable Diffusion is and what "stable diffusion ai" means

Stable Diffusion is not one app but a family of models. You download a model and work in a front-end program (a web interface). On the official licence page the free Core models currently listed are the Stable Diffusion 3.5 suite, SDXL Turbo, Stable Audio 3.0 and Stable Fast 3D.

If you search "stable diffusion online" you often land on third-party sites: they run the model on their servers and sell it by subscription or credits. That is not a Stability AI product, so read their terms separately.

## Stable Diffusion WebUI Forge and ComfyUI: which to choose

You need an interface to run the model. Two popular options:

- **ComfyUI** builds a workflow from nodes. The official GitHub page lists support for Windows, Linux and macOS, and for NVIDIA, AMD, Intel Arc and Apple Silicon GPUs; its model list includes SD 1.5, SDXL, SD 3.5 and Flux. The program is under GPL-3.0. The page claims large models can run even on "4GB vram + 8GB ram", but that is the lightest case.
- **WebUI Forge** is a simpler, form-style interface. Which models it supports depends on the version, and the project's forks change often: read the README on GitHub before installing.

Which to pick: if you need many images in the same format every day, in ComfyUI you build the workflow once and repeat it. If you need images only now and then, a simple interface is enough.

## Computer requirements: how much video memory you need

The main limit is video memory (VRAM). For SD 3.5 Medium Stability AI quoted about 9.9 GB, but that excludes the text encoders, so a full run needs more. For SDXL Stability publishes no minimum; the community usually treats 8 GB as the floor. SD 3.5 Large is heavier. These numbers are approximate: for your own card check the model page and the program's documentation.

| Task | Approximate VRAM | Comment |
|---|---|---|
| Older models, small size | 4–6 GB | can be very slow |
| SDXL | 8–12 GB | per community experience |
| SD 3.5 Medium | about 10 GB | Stability's own 9.9 GB excludes text encoders |
| SD 3.5 Large | 12–16 GB and more | less in compressed variants |

The table shows orders of magnitude, not an exact measurement. Compare with the model documentation before buying a card.

## Licence: is Stable Diffusion free for business (as of December 2026)

According to the official Stability AI page, the Community License is free for researchers, developers, small businesses and creators with annual revenue under $1 million. Above $1 million of annual revenue an Enterprise licence is required, priced by agreement.

Important details:

- the count is the organisation's total annual revenue, not revenue from one model;
- the licence text also mentions affiliates' revenue, so read the agreement itself;
- according to Stability, you own the generated images as long as you comply with the law and the Acceptable Use Policy;
- this covers Stability AI models only. Other models (for example [Flux AI for business: image models, API prices, product shots](/en/blog/flux-ai-for-business/)) have their own licences.

Official source: stability.ai/license. If your company's turnover approaches $1 million, consult a lawyer: we do not give legal opinions.

## In Uzbekistan: what can limit you

After download the model runs on your computer without internet, so regional limits mostly affect downloading and updates. The model understands Uzbek prompts only partly: English is more reliable. Uzbek lettering inside the picture (the letters o‘ and g‘) often comes out wrong, so add text in a separate program.

## From Level Marketing's experience: when AI on your own machine pays off

Level Marketing is a marketing agency in Tashkent, 3 years old. We have 25+ specialists, 200+ projects and have managed more than $700,000 in Meta ad budgets.

We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. That work taught us not to trust a "beautiful" creative without numbers. A local model makes sense for a team that needs hundreds of images a day, but for most small businesses the bottleneck is not the number of images, it is review and decision time.

Our CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. So at our agency AI is also used for control and speed, not to "make everything". The same rule applies to images: before automating, decide which metric the task improves.

Average lead cost across our ad accounts depends on the niche:

| Niche | Average lead cost (Meta lead-form ads) |
|---|---|
| Electronics and tools stores | about $0.39 |
| B2B and production | about $1.89 |
| Furniture and interior | about $4.39 |

These are ad numbers, not sales. Takeaway: when a lead costs $0.4, even $1–2 spent on images is noticeable, so count first. If you want to review your creative strategy with us, leave a [request for a free audit](/en/request/). A real electronics example: [iTOPS case: 6 million organic views in 3 months](/en/blog/case-itops/).

## Own PC or cloud: the calculation

Illustrative example (the numbers are made up, replace them with yours): a shop makes 600 catalogue images a month.

- Cloud or API: at $0.03 per image, 600 × 0.03 = $18, which at 12,500 soums per dollar is about 225,000 soums.
- Own PC: a computer with a graphics card (say 15,000,000 soums) pays back 225,000 soums a month in 66 months, if bought only for this.

So at a few hundred images a month your own computer often loses. A local model makes sense when:

1. you already own the computer (a designer's or video editor's);
2. you need thousands of images a month;
3. customer data or images must not leave your own machine;
4. you need to repeat a specific style (your own fine-tune or LoRA).

We wrote about other local models and the cost structure in [Local AI models: when a business needs them and what they cost](/en/blog/local-ai-models/).

## Checklist before installing

- Find out your card's video memory (in Windows: Task Manager, GPU section).
- Leave a few tens of gigabytes free on the disk: models are large files.
- Download only from official sources and read the licence page.
- For a first test take one model and one prompt, make 10 images and time them.
- Check the result by hand: fingers, lettering and product shape are where errors appear.
- Decide in advance who on the team reviews images before publishing.

## Three business tasks

1. **Testing product backgrounds.** One product in 5 settings. Prompt: "a ceramic mug on a light oak table, soft window light, shallow depth of field, no text". Check that the product shape is not distorted; if you need your exact product, the route in [AI product photos: a catalogue without a studio](/en/blog/ai-product-photos/) is more reliable.
2. **Ad creative ideas.** 10 colour variants of one composition for a test on a small audience.
3. **Images for internal documents.** Presentation backgrounds, article covers. The cost of a mistake is low here.

When working with faces, documents and customer data a local model lowers the leak risk, but also read [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).

## Stable Diffusion, Midjourney and Flux: which for which task

| Criterion | Stable Diffusion (local) | Midjourney | Flux |
|---|---|---|---|
| Payment | model free (on terms), hardware yours | subscription | usually per image |
| Setup | hard | easy | medium |
| Control and privacy | high | low | medium |
| Style | via LoRA and fine-tune | own ready style | strong realism |

More in [Midjourney for business: plans, 3 uses and limits](/en/blog/midjourney-for-business/).

## Questions and answers

### Is it safe to download Stable Diffusion?

Only from official sources: the Stability AI page, official model pages on Hugging Face and the programs' official GitHub. "Installers" from unknown places can carry malware.

### Is Stable Diffusion free?

The model is free to download, and commercial use is free for organisations with annual revenue under $1 million, as of December 2026. Hardware, electricity and time are your costs.

### Does it work without a graphics card?

Technically some programs run on a CPU, but very slowly. In practice a cloud service is more convenient without a graphics card.

### How does Stable Diffusion 3.5 differ from Flux?

Both are image models, but from different companies and under different licences. Compare quality on your own product.

## Conclusion

Stable Diffusion suits a team that needs control and privacy, many images and a computer already in place. For a few hundred images a month the cloud or a ready service is usually cheaper. We will work out which path suits you in Level Marketing's free audit.

## More on this topic

- [Local AI models: when a business needs them and what they cost](/en/blog/local-ai-models/)
- [Flux AI for business: image models, API prices, product shots](/en/blog/flux-ai-for-business/)
- [Midjourney for business: plans, 3 uses and limits](/en/blog/midjourney-for-business/)
