---
title: Wan AI explained: Alibaba video model, price, 3 business uses
description: What Wan AI is, wan.video versus the API, per-second price, open-weights licence, how it compares with Kling and Veo, plus 3 ad prompts and a clip budget formula.
date: 2026-12-11
updated: 2026-12-25
slug: wan-ai-for-business
type: article
tags: wan ai, ai video, alibaba, video generator, video ads
key: wan-ai-biznes-uchun
rubric: video
---

Wan AI is a family of video-generation models from Alibaba: give it text or an image and it returns a clip a few seconds long. You can use it on the official site, through a paid API or, for versions 2.1 and 2.2, on your own computer with open weights. Below are prices, licence, limits and ready prompts for ads. Information as of December 2026.

## What Wan AI video is and who makes it

Wan is Alibaba's video model, with the official site wan.video. The family has several versions: 2.1 and 2.2 were released with open weights, while newer ones (2.5, 2.6, 2.7, 3.0), as far as we could confirm, are offered as a service, meaning through the website and an API. The latest is [Wan3.0](https://www.alibabacloud.com/blog/alibaba-unveils-wan3-0-with-twice-as-long-video-outputs-from-a-richer-variety-of-inputs_603439), released in August 2026: clips of up to 30 seconds, and besides text, images, audio and video it accepts PDFs, presentations and web pages as input.

One warning: search for "wan ai video generator" and the results are full of third-party sites. Many of them resell Wan with their own credits and prices. That can be legitimate, but it is not the official service. Check whose domain it is before you enter card details.

What Wan can do (per the official [Wan2.2 repository](https://github.com/Wan-Video/Wan2.2)):

- text-to-video;
- image-to-video, which is how you animate a product photo;
- speech-to-video and character animation (Animate), as separate models;
- 480P and 720P output, with the 5B model at 24 frames per second.

## Wan AI free: is there a free option

There are two free routes, both with conditions. The first is the starter or daily credits on wan.video. Such bonuses change often, so we do not quote a number: register and check your own balance. The second is running the Wan 2.1/2.2 weights yourself: the model is free, but you need a strong graphics card.

In order:

1. **Credits on the official site**: enough to try it, usually not enough for regular work.
2. **Hugging Face Spaces**: community demos with long queues, no quality guarantee, and not a place for confidential material.
3. **Locally** through [ComfyUI](https://docs.comfy.org/tutorials/video/wan/wan2_2). According to the README, the 5B model runs on a consumer card such as an RTX 4090; the larger 14B models need more memory.

"Free" does not mean free of time: a good clip usually takes several attempts.

## Wan AI apk download and app: be careful

"Wan ai apk download" is a popular search. The fact is that Wan mainly runs in the browser. Check for official apps only through links on wan.video. An .apk file from an unknown site can put malware on your phone and expose your Instagram and banking apps. For business accounts that is a serious risk. The rule: only an app store (Google Play, App Store) or a link from the official site.

## Wan AI pricing: API and credits

Alibaba Cloud Model Studio charges per second of video. The [official price page](https://www.alibabacloud.com/help/en/model-studio/model-pricing) lists the international rate for wan3.0-video (Singapore) at $0.05 per second in 480p, $0.10 in 720p and $0.20 in 1080p; a dearer wan3.0-video-prime also exists. With Wan3.0 the seconds of any video you upload as input are billed too. A free quota of 30 seconds is listed for the Singapore region. Rates change, so open the page again before paying. Resellers price differently: credit packs, sometimes cheaper, sometimes dearer.

### How to budget clips (illustrative example)

In advertising you pay for attempts, not for the clip you finally use. The formula:

**Cost of a usable clip = price per second × clip length × number of attempts**

Illustrative example: $0.10 per second, a 5-second clip, 4 attempts on average per usable clip.

| Item | Value |
|---|---|
| One attempt | 5 s × $0.10 = $0.50 |
| 4 attempts = 1 usable clip | $2.00 |
| An ad of 8 clips | $16 |
| Illustrative rate $1 = 12,500 soums | ≈ 200,000 soums |

200,000 soums for 8 clips is cheaper than a shooting day, but it is raw material, not a finished video: editing, sound, text and a logo are still needed. The easiest way to cut attempts is a good source photo and a short, exact prompt.

## Wan licence: can you use it in ads

This question gets forgotten. On the official GitHub, Wan 2.2 is released under the [Apache 2.0 licence](https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt): you may download and use the weights, commercially too. Two caveats, though.

- Apache 2.0 applies only to the versions with open weights. For closed versions (2.5 and later) the terms sit in the service's rules and depend on the site or API provider.
- Rights to a video made on a reseller's site are set by that site's terms. Look for the commercial-use clause on the paid plan.

If you make video for a client, record which service and plan produced it: in a dispute that protects you. For the general picture see our article on [content copyright in Uzbekistan](/en/blog/content-copyright-uzbekistan/).

## Does Wan work from Uzbekistan

In the official documents we found neither a ban nor a permission for Uzbekistan, so we promise nothing: try registering on wan.video yourself. Payment is a separate question: Alibaba Cloud usually asks for an international card and resellers accept different methods. For card payment rules see [accepting card payments in Uzbekistan](/en/blog/accepting-card-payments-uzbekistan/). Running locally (ComfyUI) needs no payment, only a computer.

Prompt language: Wan works best with descriptions in English and Chinese. Uzbek and Russian prompts give unstable results, so write the prompt in English and add on-screen text later in editing; do not rely on lettering drawn by the model.

## From Level Marketing's experience: AI clips versus ad results

We are a marketing agency in Tashkent: three years in business, more than 25 specialists (targeting, SMM, video, analytics) and over $600,000 of ad budgets managed in Meta accounts. We produce Reels in 48 hours.

We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. For AI clips this gives one practical rule: check whether the first seconds hold the viewer; a beautiful frame proves nothing. That is why we suggest using an AI clip mostly as b-roll, an insert between shots of a speaking person or a real product. A clip that replaces a real building, product or person can lower trust. We covered this in [what is B-roll](/en/blog/what-is-b-roll/).

The numbers below come from Meta lead-form ads, averages across our ad accounts. They are ad metrics, not sales:

| Niche | Average cost per lead |
|---|---|
| Electronics and tools stores | $0.39 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |

The takeaway: lead cost differs several times between niches, while clip generation costs almost the same. So set the budget from your lead cost and revenue first, and choose the tool second. For organic video without a big spend see the [iTOPS case](/en/blog/case-itops/), where content and pace did the work. [Leave a request for a free audit](/en/request/) and we will look at your ads and video plan together.

## Wan AI for ads: 3 uses

You can copy the prompts below, but do not expect a perfect result on the first try.

### 1. A live shot from a product photo

Upload an official product photo in image-to-video mode. Example (a coffee shop, illustrative):

```
A paper cup of coffee on a wooden table, soft morning light, steam rising slowly, slow camera push-in, shallow depth of field, no text, no people
```

You get a 3–5 second shot for the start of a Reel or an ad background. Check that the product shape, logo and lettering are not distorted; if they are, do not use the shot.

### 2. B-roll for Reels

Between real shots of a speaking person, add 2-second illustrations: "office", "city", "delivery". Prompt:

```
Aerial view of a modern city street at golden hour, light traffic, gentle drone movement, cinematic, no text, no logos
```

Such an insert illustrates the word but shows no real place and imitates no competitor.

### 3. A background for an offer ad

A moving background (confetti, light particles) holds attention on a promotion. Prompt:

```
Abstract soft gradient background with slowly floating light particles, loop-friendly, calm, no text
```

Write the text and price in an editor (CapCut, Canva) rather than asking the model: if the price on screen is wrong, the responsibility is yours.

## Wan, Kling and Veo: which to choose when

The table shows selection logic, not a quality ranking. Check exact prices and features on each official page.

| Criterion | Wan | Kling | Veo |
|---|---|---|---|
| Owner | Alibaba | Kuaishou | Google |
| Local run | possible with 2.1/2.2 weights | no | no |
| How you use it | site, API, resellers | site, credits | through Google products |
| Best for | technical teams, experiments | those who want a ready interface | teams in the Google ecosystem |

More detail: [Kling AI prices and credits](/en/blog/kling-ai-for-business/), [Veo, now Gemini Omni](/en/blog/veo-for-business/), and for Alibaba's text model see the [Qwen AI article](/en/blog/qwen-for-business/). For the overall picture read [making video ads with AI](/en/blog/ai-video-ads/).

## Limits and privacy

- **Short clips.** Usually 5–10 seconds, up to 30 with Wan3.0; a longer story is assembled from several clips in editing.
- **Stability.** Faces, hands and lettering can drift: check every frame.
- **Image rights.** Get permission before uploading a person's face or a client's product. See [permission for UGC](/en/blog/ugc-permission-instagram/).
- **Privacy.** Do not upload reports, contracts, customer lists or price lists to free Spaces or reseller sites. Upload only what the public will see in the ad anyway.
- **Things change.** Versions and plans update fast; recheck the official page before deciding.

## Questions and answers

### Is Wan AI free?

Partly. Versions 2.1 and 2.2 with open weights are free, but you need a powerful computer. Credits on the site and the API are paid; bonus credits change, so check your account balance.

### Is Wan better than Kling?

There is no single answer. Wan's strength is local running, Kling's is a ready-made interface. Take one photo of your product, run it through both and compare.

### Can I use Wan video in advertising?

Open-weights versions are under Apache 2.0. For video made through a service, that service's terms apply. Read the commercial-use clause and keep the file and plan details.

### Does Wan understand Uzbek prompts?

There is no guarantee. For stable results write the prompt in English and add Uzbek text in editing.

## Conclusion

Wan is an interesting and open video model, but there is no "one button" for ads: budget by attempts, use AI clips as b-roll and settle rights and privacy in advance. To go through your ads and video plan together, book Level Marketing's free audit.

## More on this topic

- [Kling AI: prices, credits and video for business](/en/blog/kling-ai-for-business/)
- [Veo 3.1 is now Gemini Omni: price and options for business](/en/blog/veo-for-business/)
- [Making video ads with AI: tools and limits](/en/blog/ai-video-ads/)
