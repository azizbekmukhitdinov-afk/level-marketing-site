---
title: Kling prompts: the formula and 20 ready-to-use video prompts
description: Kling AI prompts: a 6-part formula, camera move vocabulary, negative prompt, 20 ready templates for products, food, real estate and fashion, and typical artefacts.
date: 2026-12-11
slug: kling-prompts
type: article
tags: Kling prompts, Kling AI, AI video, image to video, video ads
key: kling-uchun-promptlar
rubric: video
---

A Kling prompt is the text description you send to Kling AI, with or without a starting image, to get a video. A working prompt has six parts: subject, action, camera, light, style, and duration with format. Below you will find that formula, a camera vocabulary, a negative prompt and 20 prompts you can copy.

## The Kling prompt formula: 6 parts

If you type "make a beautiful video", Kling draws something different every time. A precise request gets you closer to the same result. The formula:

**[subject] + [action] + [camera] + [light] + [style] + [duration and format]**

| Part | Question | Good example | Bad example |
|---|---|---|---|
| Subject | What is in the frame | black leather bag on a white table | a nice thing |
| Action | What happens to it | the bag slowly turns 45° | moves |
| Camera | How the camera moves | slow dolly-in | cool camera |
| Light | Where the light comes from | soft daylight from a window | bright |
| Style | How it looks | like an ad photo, clean background | cinematic |
| Duration, format | How many seconds, which orientation | 5 seconds, 9:16 | long |

Give one main action per prompt. "The bag turns, a hand picks it up, a person smiles" is three events, and Kling will blend them. Model versions and features change fast, so before you start open [Kling's plan page](https://kling.ai/app/membership/membership-plan). Prices and credits are covered in [Kling AI: prices, credits and video for business](/en/blog/kling-ai-for-business/).

## Kling camera moves: a vocabulary

If a prompt has no camera words, Kling picks a move itself. The most used phrases (kept in English, because that is usually how the model reads them best):

| Phrase | What it does | When to use |
|---|---|---|
| slow dolly-in | the camera moves toward the product | product ads |
| orbit | half circle around the object | bag, watch, jewellery |
| pan left/right | camera turns sideways | room, street |
| tilt up | from bottom to top | building, apartment block |
| tracking shot | follows a person | clothing, walking |
| top-down | view from above | food, table |
| static shot | camera does not move | steam, light, liquid |

## Negative prompt: say what must not appear

A negative prompt is a list of things that should not appear in the video. Kling's official API documentation (the Motion Control 3.0 section) says a text prompt can contain positive and negative description, up to 2500 characters ([documentation](https://kling.ai/document-api/api/video/motion-control)). Whether the app has a separate "negative" field depends on the version, so check the interface. A list that works in practice:

> text, logo, watermark, extra fingers, deformation, flicker, fast motion, strange face

In product videos add "text and logo" to the negative list: Kling often draws letters wrongly. Add logos and captions later in editing.

## Ready prompts for Kling: 20 templates

All prompts are written in English with [variables]. In image-to-video mode, upload your own photo first and describe only the motion in the prompt. If the result is weak, make the prompt shorter and more literal.

### A. Product ads (1–6)

| No. | Prompt | Check |
|---|---|---|
| 1 | The [product] from the photo stands on a white table. The camera slowly pushes in, soft daylight, clean background, 5 seconds, 9:16. | Shape and colour match the photo |
| 2 | The camera moves in a half circle around the [product], light glints on the metal, studio style, 5 seconds. | Shape does not warp during the orbit |
| 3 | A hand picks up the [product] from the table and shows it to the camera. Static camera, warm home light, 5 seconds. | Hand and fingers look natural |
| 4 | The [product] slowly slides out of its box, light dust particles around it, dark background, soft top light, 5 seconds. | Packaging text is not corrupted |
| 5 | Three [products] drop into the frame one by one and land softly on the table, camera does not move, 5 seconds. | Exactly three products |
| 6 | Next to the [product] the [colour] background shifts smoothly, the product stays in place, minimal style, 5 seconds, 1:1. | Background colour has not bled onto the product |

### B. Food and drinks (7–11)

| No. | Prompt | Check |
|---|---|---|
| 7 | Camera from above: steam rises over the [dish] on the table, a hand pours tea, warm kitchen light, 5 seconds. | The dish looks like the real menu item |
| 8 | Close-up: [drink] slowly pours into a glass, droplets glisten, slow motion, 5 seconds, 9:16. | Liquid behaves naturally |
| 9 | A knife cuts the cooked [dish] in half, steam comes out, macro shot, 4 seconds. | Inside matches the real recipe |
| 10 | On the table is the [dish], a guest's hand picks up a fork, blurred cafe behind, warm light, camera slowly pushes in, 5 seconds. | Shape of fork and hand |
| 11 | [Flatbread or samsa] is taken out of the tandoor, smoke and steam, slow push-in, reddish light, 5 seconds. | The bakery item looks like yours |

### C. Real estate and interiors (12–15)

| No. | Prompt | Check |
|---|---|---|
| 12 | In the living room from the photo the camera walks slowly forward, the curtain sways slightly, daylight, 6 seconds. | Layout and window count unchanged |
| 13 | A multi-storey building from outside: the camera tilts up from bottom to top, clear sky, morning light, 5 seconds. | Floors and windows match the real project |
| 14 | From the kitchen photo: the camera drifts slowly left to right, tea steams on the table, bright interior, 5 seconds. | Furniture position and size |
| 15 | From the yard photo: tree leaves move in the wind, camera does not move, late autumn light, 5 seconds. | The area is not embellished |

### D. Clothing and fashion (16–18)

| No. | Prompt | Check |
|---|---|---|
| 16 | The model in the [garment] from the photo walks slowly, the camera follows from behind (tracking), city street, soft light, 5 seconds, 9:16. | Fabric colour and cut |
| 17 | The garment hangs on a hanger, the fabric sways slightly in the wind, close-up, dark background, 4 seconds. | Fabric texture matches the real one |
| 18 | The model turns, looks at the camera and smiles, medium shot, studio light, 5 seconds. | Face and hands; do not make the model resemble a real person |

### E. Motion control and sequences (19–20)

| No. | Prompt | Check |
|---|---|---|
| 19 | Motion control: the [subject] from the image repeats the movement from the reference video. Background and clothing stay unchanged, 5 seconds. | You hold the rights to the reference video |
| 20 | Shot 1: close-up of the [product]; shot 2: the [product] in a hand. Each shot 3 seconds, same light and colour. | Both shots show the same product |

According to Kling's official documentation, motion control is a mode that accepts an image and a reference video together with text. It is used to repeat hand, face and dance movements. Mind the copyright of the reference video.

## From Level Marketing's experience: an AI clip is material, not an ad

Level Marketing is a marketing agency in Tashkent: 3 years on the market, 25+ specialists (targeting, SMM, video, analytics), 30+ brands, more than 200 projects and over $700,000 in ad budgets managed in Meta accounts. Generators like Kling speed up production, but a clip does not sell an ad; its first second and its offer do. We know this from measurement: we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost. Our rules on hooks and video length come from that analysis.

Average lead cost across our ad accounts (Meta lead-form ads, to November 2026) in niches where video is common:

| Niche | Average lead cost |
|---|---|
| Electronics and tool stores | $0.39 |
| Real estate and construction | $2.02 |
| Furniture and interior | $4.39 |

These are ad numbers, not sales. The takeaway: in the most expensive niches (interior) it is the offer and the form that decide, not clip quality, so once you have generated clips from the 20 prompts, fill them with a real offer. Check three things: what is seen in the first second, whether the benefit is named and where the button leads. If one of them is missing, the clip stays a pretty draft, so finish it before launch.

We produce Reels in 48 hours, reply to a lead within 30 minutes, and the AI assistant in our CRM reminds the team about leads with no call. For electronics see [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/); for real estate there is the [Global Avenue case: 100 apartments sold in 6 months](/en/blog/case-global-avenue/). To go through your videos together, [leave a request for a free audit](/en/request/).

## Worked example: rough cost of 20 shots

Illustrative example (the numbers are not official; check the price in the app): a shop wants 20 shots. A 5-second clip costs 60 credits and every third attempt is usable.

- Attempts: 20 × 3 = 60.
- Credits: 60 × 60 = 3,600.
- Result: 20 usable shots, that is 100 seconds of raw material.

In editing, 100 seconds become a 30-second ad. The main point: spend is set by the number of attempts, so the more precise the prompt, the fewer credits go. Plan credits are covered in the article on [Kling AI prices](/en/blog/kling-ai-for-business/).

## Typical Kling artefacts and how to fix them

| Artefact | Why it happens | What to do |
|---|---|---|
| Text and logo are garbled | the model draws letters as an image | add text in editing, put "text" in negative |
| Product shape changes | the object "melts" while moving | image-to-video, slow and simple motion |
| Hands and fingers are wrong | complex hand motion | a shot without hands or one simple action |
| Flicker | too many light and style descriptions | name one light source |
| Physics breaks (liquid, fabric) | the model guesses physics | short clip, slow motion |
| A "room that does not exist" in real estate | the model fills in space | work only from a real photo |

An important rule: the apartment, office and dimensions must match reality. Do not show an AI-made "sample interior" as the room you are selling; write "visualisation" in the headline. For sound and voice in the clip see [AI voice-over and dubbing in ads: what works in Uzbek](/en/blog/ai-voiceover-ads/); for the overall video workflow, [How to make a video with AI: a 6-step process for business](/en/blog/how-to-make-video-with-ai/). Product video mistakes are covered in [Product video for marketplaces and ads: 7 mistakes](/en/blog/product-video-mistakes/).

## Does Kling work from Uzbekistan

On Kling's official pages we found no separate information about Uzbekistan: check yourself whether the service opens and whether your payment card goes through; we do not promise it works. Privacy: do not upload customer photos, documents or personal data ([AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)). For Google's video model see [Veo 3.1 is now Gemini Omni: price and options for business](/en/blog/veo-for-business/).

## Questions and answers

### How do I write a prompt for Kling?

Describe the subject, action, camera, light, style and duration in one sentence and give one main action per prompt. Take camera words from the vocabulary above (dolly-in, orbit, tilt up).

### Where can I get ready prompts for Kling AI?

Above are 20 templates for products, food, real estate and fashion. Replace the [variables] with your own details and test on a 5-second clip first.

### Why are text and logos garbled in Kling?

The model draws letters as an image, so they come out wrong. Add text and logos in editing and list them in the negative prompt.

### What is motion control in Kling?

In Kling's official documentation it is a mode that accepts an image, a reference video and a text prompt together. Mind the rights to the reference video.

## Conclusion

A good Kling prompt is a precise subject, one action, a camera word and a light. Start with prompts 1, 7 and 12, test each on 5 seconds and compare the result with the real product. Once the clip is ready, [ask Level Marketing for a free audit](/en/request/) to combine it with an offer and a lead form.

## More on this topic

- [Kling AI: prices, credits and video for business](/en/blog/kling-ai-for-business/)
- [AI video prompts: 20 templates for Veo, Kling and Gemini](/en/blog/ai-video-prompts/)
- [Photo-to-video AI: bringing product photos to life](/en/blog/photo-to-video-ai/)
