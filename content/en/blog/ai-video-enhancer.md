---
title: AI video enhancer: what it can and cannot fix
description: How to improve video quality with AI: upscaling, denoise, stabilisation, frame interpolation. What cannot be fixed, a time estimate for 12 clips and export settings for Reels.
date: 2026-12-12
slug: ai-video-enhancer
type: article
tags: video quality, AI video enhancer, upscaling, Reels, old footage
key: video-sifatini-oshirish-neyroset
rubric: video
---

An AI video enhancer does four things: it adds pixels (upscaling), removes camera noise, smooths shake and adds frames. An out-of-focus, heavily compressed or underexposed shot cannot be fixed: AI does not bring back lost data, it guesses it.

Below you will find what each function does, how to set it, which export you need for Reels and a time estimate for 12 old clips.

## How AI improves video quality: 5 functions

Five functions are usually used to improve video. Prices and free limits change quickly, so we describe only tool **types**, with no product names or prices. For specific programs see [Topaz AI: upscaling old photos and video, prices, free options](/en/blog/topaz-ai-for-business/).

| Function | What it does | When it helps | When it hurts |
|---|---|---|---|
| Upscaling | Raises 720p to 1080p or 4K and "draws" detail | An old, small-size shot | If the source is very blurry, faces turn "plastic" |
| Denoise | Smooths grain from a dark room | Evening shooting on a phone | Overdone, skin and fabric look "oiled" |
| Stabilisation | Evens out hand shake | Shots taken while walking | Edges are cropped; fast movement can get a "water" effect |
| Frame interpolation | Adds in-between frames: from 24–30 to 60 fps | A slow-motion sequence | On a talking person the face "floats" |
| Colour and light restoration | Fixes colour cast and contrast on an old tape | Archive recordings | Can distort skin tones |

Photos follow a similar logic; the difference is that [photo enhancement](/en/blog/ai-photo-enhancer/) works on a single frame, while in video the sequence of frames matters.

## What AI cannot fix in a video

AI does not create information; it draws the missing parts by probability. So some problems stay.

| Problem | Why it cannot be fixed | What to do |
|---|---|---|
| Out of focus | Edges and lettering were never recorded | Reshoot |
| Heavy compression (blocks, video from a messenger) | Detail was wiped out by compression | Ask for the original, get an uncompressed copy |
| Motion blur | Fingers, face, text are "smeared" | Reshoot or choose a short shot |
| Overexposure (white patches) | The pixels are fully white | Reshoot |
| Bad sound | Picture tools do not repair audio | Do sound separately: [improving audio quality](/en/blog/ai-audio-enhancer/) |
| A very small face (shot from far away) | The face fits in ten pixels | "Face restoration" can make a person look unlike themselves |

Pay attention to the last row. Face-restoration functions **invent** invisible detail. In a client testimonial or a personal-brand video the person can end up looking different. Why AI makes up facts and details is covered in [AI hallucinations](/en/blog/ai-hallucinations/).

## 8 settings and 3 ready prompts

Names differ between programs, but the logic of the settings is the same. Take the values below as starting points and test them on a 10-second sample.

1. **Upscale no more than 2x.** 720p to 1080p is good; a jump from 480p to 4K makes the picture artificial.
2. **Denoise at a low or medium level.** Face texture must survive. Start at 30–40 %, not 100 %.
3. **Sharpening: minimal.** AI already draws detail; extra sharpening adds a "halo".
4. **Stabilisation with a 5–10 % crop.** A heavy crop pushes faces and lettering out of the frame.
5. **Interpolation only for slow motion.** Do not raise a talking person to 60 fps: you get a "soap opera" look.
6. **Face restoration: switch it off first.** If you turn it on, compare the result with the original side by side.
7. **Old interlaced footage: deinterlace first.** Otherwise horizontal lines remain.
8. **A small sample first.** Run 10 seconds, measure the time, then start the whole clip.

You can plan the work with a chat assistant (do not enter personal data or client names):

1. "I have 12 client testimonials shot on a phone at 720p, one minute each. In what order should I process them for Reels? For each stage write what to check."
2. "Should I enhance an old ad video or is it cheaper to reshoot? Write the decision rule as 5 questions."
3. "Make a list of export settings for Instagram Reels (size, frame rate, format, audio) and remind me to verify the exact values in the platform's current recommendation."

Prompt-building principles are in [How to write prompts](/en/blog/how-to-write-prompts/).

## Export for Reels: size, frame rate, file weight

Instagram recompresses uploaded video anyway, so raising a clip to 4K is of little use. The usual enough settings are vertical 9:16, 1080×1920, 30 frames per second, MP4 (H.264) and AAC audio. The platform's recommendations change, so check Instagram's help page before uploading.

On weight: a one-minute file upscaled from 720p to 1080p often becomes 1.5–2 times heavier; processing time, depending on your computer, can be several times the clip length (measure the exact speed on your own machine with a 10-second sample). On clip length see [Instagram Reels length: how long should a Reel be?](/en/blog/instagram-reels-length/).

## From Level Marketing's experience: what to check first in an ad video

Our video practice comes from ads and Reels: more than 25 specialists (target, SMM, video, analytics) and Reels produced in 48 hours. Above all, we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost; our rules on hooks and length grew out of that comparison.

That comparison gave rules about the first seconds and about length, not about pixels. So before "enhancing" an old clip the practical order is:

| Question | How to check | Conclusion |
|---|---|---|
| Do the first 3 seconds hold people? | Hook rate in the ad account | If low, upscaling will not help: change the shot and the opening line |
| Do people watch to the end? | Hold rate, retention graph | The drop-off point is where to cut |
| Is the sound clear? | Listen on a phone without headphones | If noisy, fix the sound first |
| Is the picture quality enough? | Watch on a phone screen at 1080p | Only then upscale and denoise |

In this order, picture work becomes the last stage. Hooks and length are covered in detail in [10 Reels hooks: how to hold attention in the first 3 seconds](/en/blog/reels-hooks/). A phone-shot video can do well organically too: for an example see [iTOPS case: 6 million organic views in 3 months](/en/blog/case-itops/). Which of your old clips are worth processing and which should be reshot we can go through in a free audit: [leave a request](/en/request/).

## 12 old client testimonials: a time estimate (illustrative example)

Say you have 12 client testimonials shot on a phone: 720p, one minute each, in an office in the evening, slightly noisy. The goal is to repost them to Reels and the website. The numbers are an **illustrative example**.

| Stage | Time (1 clip) | 12 clips |
|---|---|---|
| Test sample (10 seconds, choosing settings) | — | 30 minutes (once) |
| Machine processing (2x upscale + denoise), 3 times real time | 3 minutes | 36 minutes (runs in the background) |
| Human check (face, lettering, lip sync) | 5 minutes | 60 minutes |
| Export and naming | 2 minutes | 24 minutes |
| Total human time | — | 30 + 60 + 24 = 114 minutes ≈ 2 hours |

The machine time (36 minutes) runs in the background, so your actual work is about 2 hours. Reshooting the same clients would mean 12 meetings and arrangements. But if 2 of the 12 clips are too dark or blurry, it is wiser not to spend time on them and publish them as "captions + voice" with a text layout instead.

## Step → tool type → what a human still checks

| Step | Tool type | What a human checks |
|---|---|---|
| 1. Source file | Phone, archive | Whether a better-quality copy exists (not the messenger one) |
| 2. Analysis | Ad account, viewing | Hook and hold; whether the clip is worth processing |
| 3. Upscale and denoise | AI video editor or specialised program | Whether the face went "plastic", whether lettering survived |
| 4. Stabilisation | Editor | Edge cropping, "water" effect |
| 5. Sound | Audio clean-up tool | Clarity, lip sync |
| 6. Editing and captions | Editing app ([AI for video editing](/en/blog/ai-for-video-editing/)) | Errors in captions |
| 7. Export | Editor | Format, weight, first frame |

## Privacy and client consent

Old video often contains the faces of clients and staff. Before uploading to an online service check: is there the person's consent, are there no documents, screens or car plates in the frame, and is contractual confidentiality (NDA) respected. The general rule is in [AI and data privacy](/en/blog/ai-data-privacy/). Also make sure "improving" a face does not change the person, so that the testimonial stays genuine.

## When to hire a specialist

- The video goes to television, a big screen or print advertising.
- An archive or family tapes running to hundreds of hours.
- An important event shot on a phone that cannot be reshot.
- You need to restore picture, sound and colour at once.

If you are only planning a shoot, there is a route cheaper than repair: follow the rules in [Shooting Reels on a phone: light, sound and framing](/en/blog/shooting-reels-on-a-phone/).

## Questions and answers

### Can I improve video with AI for free?

Some services have a free mode, but it is usually limited by clip length, size or a watermark. Built-in functions of phones and editing apps (noise, stabilisation) are often free. Check current terms on the service's own site.

### Can a blurry video be made sharp?

Partly. A slightly blurry, small-size shot will improve. A fully out-of-focus or smeared shot cannot be made sharp: AI invents detail, and errors appear in faces and text.

### Do I need 4K for Reels?

Usually not. Instagram recompresses video, so 1080×1920 is enough. 4K makes sense if the clip goes to a big screen or you need room to crop.

### How long does it take?

It depends on the computer; processing can take several times the clip length. Measure the time on a 10-second sample first, then calculate for the whole clip.

## Conclusion

AI will sharpen a little, remove noise and smooth shake, but it will not bring back what focus, compression and poor light have lost. The best order is to check the hook and the sound first, then tune on a sample, and export last. If you want to know which of your old clips are worth processing, use Level Marketing's free audit.

## More on this topic

- [Topaz AI: upscaling old photos and video, prices, free options](/en/blog/topaz-ai-for-business/)
- [AI for video editing: 6 stages, free options and Uzbek captions](/en/blog/ai-for-video-editing/)
- [10 Reels hooks: how to hold attention in the first 3 seconds](/en/blog/reels-hooks/)
