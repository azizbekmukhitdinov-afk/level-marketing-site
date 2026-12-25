---
title: What is a GPU for AI? VRAM maths and how to choose
description: What is a GPU for AI: how it differs from a CPU, how to estimate video memory, an RTX memory table and whether to buy a graphics card or rent capacity.
date: 2026-12-25
slug: what-is-a-gpu-for-ai
type: article
tags: GPU, graphics card, AI, VRAM
key: gpu-videokarta-ai-uchun-nima
rubric: biznes
cohort: biz
---

A GPU, or graphics processing unit, is a chip that performs a very large number of simple calculations at the same time. That is why it became the main device for training and running artificial intelligence models. When choosing a graphics card for AI, video memory (VRAM) matters alongside speed, because the model has to fit.

## GPU versus CPU

A central processor handles varied tasks quickly one after another with a few strong cores. A GPU has thousands of small units doing the same operation in parallel. Neural network maths is mostly matrix multiplication, which parallelises very well.

| Aspect | CPU | GPU |
|---|---|---|
| Job | general programs | parallel maths |
| Cores | few and strong | many and simple |
| In AI | small models, control | the main computation |
| Memory | system RAM | its own video memory |

Phones and laptops may also carry a dedicated AI block, the [neural processing unit](/en/blog/what-is-an-npu/).

## Why VRAM matters

Model parameters need to sit in graphics memory while running. If they do not fit, part spills into system memory and the work slows sharply or fails. More bits per parameter take more room; quantisation, which compresses by lowering precision, saves space but can affect quality.

## Estimating video memory

A simple formula: **number of parameters × bytes per parameter + headroom**. A parameter takes 2 bytes at 16-bit, 1 byte at 8-bit and 0.5 at 4-bit. An illustrative example with an 8 billion parameter model:

| Precision | Weights | With headroom |
|---|---|---|
| 16-bit | 16 GB | about 19–20 GB |
| 8-bit | 8 GB | about 10–11 GB |
| 4-bit | 4 GB | about 6–7 GB |

Headroom depends on conversation length and software, so check the model page. The [gpt-oss-20b page](https://huggingface.co/openai/gpt-oss-20b), for example, says the quantised model runs within 16 GB.

## GeForce RTX 50 memory

As of December 2026, [NVIDIA's comparison page](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/) lists these standard sizes:

| Model | Memory |
|---|---|
| RTX 5090 | 32 GB |
| RTX 5080 | 16 GB |
| RTX 5070 Ti | 16 GB |
| RTX 5070 | 12 GB |
| RTX 5060 Ti | 16 or 8 GB |

Laptop versions may differ. We give no prices since they move quickly; ask the seller for the current price in so'm, the warranty and power supply requirements.

## From Level Marketing's experience: you buy an outcome

At Level Marketing we have transcribed about 3,000 of our own ad videos to compare early retention with lead cost, and we deliver Reels in 48 hours. In such work speed comes from both equipment and order: with scattered files, a powerful card will not help.

Before buying, write down the task: video editing, image generation or a text model. Memory and software needs differ. If you use it a few times a month, renting or a ready service may be cheaper; for daily continuous work, cost the purchase. We can look at your content and ad process in a [free audit](/en/request/).

First produce a couple of videos on your current machine and measure which stage takes the longest. With those figures the talk with a seller is far more precise.

## Buy or rent

| Situation | Advice |
|---|---|
| Only chatting with assistants | no GPU needed |
| A test or two each week | cloud rental or a service |
| Daily image and video work | a workstation with 12–16 GB |
| Large model, sensitive data | server GPUs and a specialist |

Some free cloud notebooks exist, with limits. The economics of running locally are in [local AI models](/en/blog/local-ai-models/), and open models are covered in [this guide](/en/blog/what-is-an-open-weight-ai-model/).

## Checklist before buying

1. Task and software written down.
2. Supported cards and drivers checked.
3. Memory covers the largest model with headroom.
4. Power supply, case and cooling fit.
5. Warranty and service terms known.

## Rent or buy in so'm (illustrative example)

Decide with numbers; replace these invented figures with current prices. Suppose a workstation costs 36,000,000 so'm and lasts three years: 1,000,000 a month plus 200,000 for power and upkeep, against cloud GPU time at 15,000 so'm an hour.

| Hours a month | Rent | Buy |
|---|---|---|
| 20 | 300,000 | 1,200,000 |
| 80 | 1,200,000 | 1,200,000 |
| 200 | 3,000,000 | 1,200,000 |

Break-even here is about 80 hours. Add the time of whoever maintains the machine and check that usage will not fall during the year.

## Common mistakes

- Buying for speed with too little memory.
- Discovering afterwards that the power supply is too weak.
- Picking another maker without reading software requirements.
- Buying second-hand without a test.

## Check the computer you have

Measure before buying. In Windows Task Manager the performance tab shows the card's name and dedicated memory; compare it with the software's official minimum. Sometimes the bottleneck is system RAM or a full disk, so watch which gauge hits 100 percent.

## Questions and answers

### Do I need NVIDIA?

No, other makers exist. But much software supports NVIDIA first, so check your program's requirements.

### Will AI run on an ordinary laptop?

Small models can, though more slowly. Online services need no powerful hardware.

### Does quantisation hurt quality?

In some tasks the difference is unnoticeable, in others errors rise. Compare on your own examples.

### Can I add video memory later?

Usually not, since it is soldered to the card. Leave headroom when choosing.

## In short

For AI, look at the task and memory first, then speed and price. Rent if use is rare. Ask about your content workflow in a [free audit](/en/request/).

## More on this topic

- [What is an open-weight AI model? Licences and choosing](/en/blog/what-is-an-open-weight-ai-model/)
- [Local AI models: when a business needs them and what they cost](/en/blog/local-ai-models/)
- [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/)
