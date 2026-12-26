---
title: What is LottieFiles and how to use it: light animation
description: LottieFiles is a platform for Lottie animations on websites and apps. File formats, embed code, licence, plans and an animation brief for a business owner.
date: 2026-12-26
slug: what-is-lottiefiles-and-how-to-use-it
type: article
tags: animation, lottiefiles, website, ui design
key: lottiefiles-nima-va-qanday-ishlatiladi
rubric: video
cohort: biz2
---

LottieFiles is a platform for working with lightweight Lottie animations: you can find, edit, test and embed them on a website or in an app. Lottie is not video but a set of vector instructions, so it stays crisp when scaled. There are free features and paid plans for teams.

## What Lottie and LottieFiles are

Lottie is an open format that stores animation as JSON; the `.lottie` (dotLottie) container makes the file more compact. LottieFiles is the platform around it: library, editor, After Effects and Figma plugins and embedding tools. Two people use it: a designer prepares the animation and a developer puts it on the site.

| Format | When it fits | Limit |
|---|---|---|
| Lottie / dotLottie | button, loader, icon | not for photorealism |
| GIF | opens everywhere | heavy, limited colours |
| MP4 | photos and complex clips | transparency and edits are hard |

## Where it helps

- a tick after a button press;
- a "thank you" after an enquiry;
- a loading indicator;
- art for an empty list in an app;
- a small movement in a presentation or email banner.

The simplest example for a Tashkent online shop is the mark shown after an order: the customer sees the action worked.

## How to use it in six steps

1. Create an account and search the library.
2. Check the licence and premium mark.
3. Match colours to your brand.
4. Preview on a phone.
5. Download as JSON or dotLottie.
6. Embed with a player.

An example for a developer (path is a placeholder; take the exact player package and version from the official docs):

```html
<dotlottie-player src="/anim/thanks.lottie" autoplay></dotlottie-player>
```

## Plans and licence

The [pricing page](https://lottiefiles.com/pricing) (as of December 2026) shows Individual at $9.99 per user a month and Team at $24.99, billed annually, plus free features for newcomers. Free animations under the [Lottie Simple License](https://lottiefiles.com/page/license) may be used commercially; attribution is not required but encouraged. Premium assets have different terms, so read them separately.

## Effect on site speed

A vector file is often lighter than a GIF, but complex animation taxes a phone. Rules: one or two animations per page, lazy-load what is off screen and respect the reduced-motion setting. Measure speed before and after, using our [website speed](/en/blog/website-speed/) and [Core Web Vitals](/en/blog/core-web-vitals/) articles.

## An animation brief

> Where: after an enquiry is sent. Length: 2 seconds, no loop. Colours: brand palette. File: dotLottie under 100 KB (illustrative requirement). Test on a phone. Deliver the source (AEP or Figma).

For richer interactive animation, look at [Rive](/en/blog/what-is-rive-and-how-to-use-it/) too.

## From Level Marketing's experience: animation and enquiries

Level Marketing is a marketing agency in Tashkent, three years old, with more than 25 specialists. We transcribed about 3,000 of our own ad videos and compared first seconds, watch time and lead cost. We produce Reels in 48 hours.

We have no figures on how website animation affects sales, so we promise nothing. Our advice: add animation to explain a state rather than to decorate — enquiry sent, payment processing, step complete. After sending, a person waits for a reply, so say when you will call. We aim to answer a lead within 30 minutes ourselves. We can trace the enquiry path on your site in a [free audit](/en/request/).

Run a small test too: watch enquiries with and without the animation for a few weeks. If there is no difference, keep the simpler version — speed and clarity matter more.

## Checks before acceptance

| Check | Expected state |
|---|---|
| Opens on a phone | smooth, no delay |
| File size | within the agreed limit |
| Colours and font | on brand |
| Loop | stops where it should |
| Rights | licence recorded |

If the animation fails to load, the page content must still be visible: button and text should make sense without the script.

## Who needs it and who does the work

A small business owner need not learn Lottie; what matters is a good task. There are three roles:

| Role | Job | Delivers |
|---|---|---|
| Marketer | decides where and why animation is needed | a short brief |
| Designer | prepares motion and colours | Lottie and source file |
| Developer | embeds it and checks speed | a working page |

## A cost calculation: illustrative

Say you need three animations: a confirmation tick, a loader and a thank-you screen. The designer spends two hours on each and the developer three hours on embedding. At 100,000 soums an hour that is 9 × 100,000 = 900,000 soums. This only shows the method; use your team's rates. A ready library animation saves design time, but adapting it to the brand and checking the licence are still needed.

## Common mistakes

- Too many animations on a page, scattering attention.
- Large endless motion that hinders reading.
- Not checking colours that vanish on dark backgrounds.
- Not getting the source file, so recolouring later costs more.
- Not recording the licence of a ready animation.

View each new animation on a test page before the live one, and show a static image when a device has reduced motion switched on.

## Questions and answers

### Is LottieFiles free?

There are free features and a library; advanced features are paid.

### Does Lottie replace video?

No. It is for small graphic animation; photo-based clips suit MP4.

### Is After Effects required?

No, you can start with ready animations and the online editor. [After Effects](/en/blog/after-effects-for-business/) helps with complex work.

## Conclusion

LottieFiles is a handy way to add light motion to a website or app: check the licence, measure speed and use animation with a purpose. Start with a [free audit](/en/request/).

## More on this topic

- [What is Rive and how to use it: interactive animation](/en/blog/what-is-rive-and-how-to-use-it/)
- [After Effects explained: price, vs Premiere, and a motion brief](/en/blog/after-effects-for-business/)
- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
