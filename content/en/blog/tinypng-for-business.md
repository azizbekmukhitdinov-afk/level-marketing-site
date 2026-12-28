---
title: TinyPNG for business: free limits, WebP and a 18 MB to 2 MB page
description: TinyPNG explained: official free limits, paid plans as of December 2026, WebP and API, plus a worked example of shrinking a 12-photo page from 18 MB to under 2 MB.
date: 2026-12-13
slug: tinypng-for-business
type: article
tags: tinypng, image compression, website speed, webp, ad landing page
key: tinypng-biznes-uchun
rubric: biznes
---

TinyPNG is an online image compressor from the Dutch company Tinify. It shrinks JPEG, PNG, WebP and AVIF files, usually without visible quality loss, so a landing page opens faster. On the official site the free web version takes up to 20 images per session, each up to 5 MB.

## What TinyPNG is and who makes it

TinyPNG (also called TinyJPG for JPEG files) is the web face of the Tinify service at tinypng.com. You drag images into the browser, the service recompresses them, and you download smaller files. The official home page lists AVIF, JPEG XL, WebP, PNG and JPEG as supported formats, plus a background remover and a website image analyzer.

Behind the web tool there is a developer API, an image CDN, a WordPress plugin and a Figma plugin, all described on tinypng.com. For a small business the web tool and, if the site runs on WordPress, the plugin are the parts that matter.

Whether the service can be paid for from Uzbekistan is not stated on the official pages: the pricing FAQ lists cards, PayPal and several regional methods. Check the payment step before planning on a paid plan. The free tool needs no payment at all.

## Why image weight matters for ads and search

Photos are usually the heaviest part of a page. Google's own documentation on images says they are often the largest contributor to overall page size, which makes pages slow and expensive to load ([Google Search Central, images](https://developers.google.com/search/docs/appearance/google-images)). Google's web.dev guide on Largest Contentful Paint sets 2.5 seconds or less as the good result, measured at the 75th percentile of visits ([web.dev LCP](https://web.dev/articles/lcp)). A hero photo is very often the element that decides that number.

For paid traffic this is direct money. A person who taps a Meta ad on a phone with a weak connection leaves before a heavy page finishes loading, and you have paid for that click. We covered the mechanics in [website speed: how a slow page wastes ad leads](/en/blog/website-speed/), and the checklist version is in the [SEO audit checklist](/en/blog/seo-audit-checklist/).

## How to use TinyPNG, step by step

The free web tool covers most one-off jobs.

1. Prepare the files. Delete duplicates and rename them in plain Latin letters (for example `kitchen-front-1.jpg`).
2. Resize first. A photo straight from a phone is often 4000 pixels wide, while a page rarely shows it wider than 1600. Resizing in any editor does more than compression does.
3. Open tinypng.com and drop up to 20 files. Each file must be 5 MB or less on the free plan.
4. Wait for the green result bars, then download files one by one or as a ZIP.
5. Compare the original and the result at 100 % zoom on one detail: text on a package, skin, a fabric edge. If it looks the same, keep the small file.
6. Upload the small files to the site and keep the originals in a separate folder. Compression is not reversible.

The free tool can also convert between formats, three conversions per session on the free plan, according to the pricing table.

## Free limits and paid plans (December 2026)

All figures below are from tinypng.com/pricing as of December 2026. Prices are quoted in US dollars, billed annually, so check the page before you buy.

| Plan | Price | Compressions | Max file size | Conversions |
|---|---|---|---|---|
| Web Free | $0 | 20 per session | 5 MB | 3 per session |
| Web Pro | $3.25 per month, billed annually | unlimited | 75 MB | 3 per session |
| Web Ultra | $12.42 per month, billed annually | unlimited | 150 MB | unlimited |

Developer API: the first 500 compressions each month are free, then $0.009 per compression up to 10,000 a month, with no subscription fee (tinypng.com/developers). The WordPress plugin uses this API, so a large catalogue eventually leaves the free tier.

Practical reading: if you compress a few dozen photos a month, the free plan is enough. Product catalogues, photographers' deliveries and anything above 5 MB per file push you to Pro.

## Worked example: 12 photos from 18 MB to under 2 MB

This is an illustrative example, not a measurement.

A furniture showroom has a landing page with 12 photos. Each came from a phone at about 1.5 MB, so the images alone weigh 12 × 1.5 = 18 MB.

| Step | Per photo | Total for 12 |
|---|---|---|
| Original from phone, 4000 px | 1.5 MB | 18 MB |
| Resized to 1600 px wide | about 0.5 MB | about 6 MB |
| Compressed in TinyPNG, converted to WebP | about 0.15 MB | about 1.8 MB |

Result: roughly a tenfold cut, to under 2 MB. The real numbers depend on the photo; a busy interior compresses worse than a plain product on white. Test one file first and extrapolate.

The order matters. Resizing gives most of the gain, and compression removes the rest. Skipping the resize and compressing a 4000 px file leaves you with a large file for a screen that never needs it.

## From Level Marketing's experience: why a light landing page pays back in leads

Level Marketing is a marketing agency in Tashkent. In three years we have worked on more than 200 projects and managed more than $700 000 of ad budgets in Meta ad accounts. Across those accounts, lead-form ads in education cost about $1.59 per lead on average, and in electronics and tools stores about $0.39 per lead. Those are ad numbers, not sales.

At prices like $0.39 or $1.59, a lead is cheap and the click that produces it is cheaper still. That is exactly why a heavy landing page hurts: you pay for every click, and the page decides how many of them reach the form. When the ad is the cheapest part of the chain, the page is where money leaks.

A practitioner's rule: put a light page behind the ad before raising the budget. Check these points in order.

- Hero image under about 200 KB, other images under 150 KB.
- Image width matches the display width; no 4000 px photos in a 400 px slot.
- Total images on the first screen under 1 MB.
- The form is visible without scrolling on a phone.

The same logic applies to the budget itself: a cheap lead only counts if the page lets the visitor reach the form.

| Niche | Average lead cost, lead-form ads |
|---|---|
| Education | $1.59 |
| Electronics and tools stores | $0.39 |
| B2B and production | $1.89 |

A free audit of your ads and landing page is available: [leave a request](/en/request/).

## Alternatives: Squoosh, Photoshop and Figma export

TinyPNG is not the only way to shrink an image. The honest comparison is by criteria, not by a winner.

| Criterion | TinyPNG | Squoosh (browser tool) | Export in Photoshop or Figma |
|---|---|---|---|
| Batch of many files | up to 20 per session on free | one image at a time | batch export possible |
| Manual control of quality | automatic | sliders and format choice | quality slider |
| Needs an account | no for free tool | no | the editor itself |
| Plugin for WordPress | yes, official | no | no |

Use Squoosh when you want to judge the quality slider yourself, Photoshop or Figma export when you already work there, and TinyPNG when you have a batch and no time. If you only need to change a price on a PSD banner, see [Photopea explained](/en/blog/photopea-for-business/) first and compress afterwards.

## Privacy and limits

Files you drop into any online compressor are uploaded to the provider's servers. For public marketing photos this is normal. For contracts, passports, scanned documents or unreleased product designs, read the privacy policy on tinypng.com first or compress offline.

Other limits worth knowing:

- Compression is lossy for JPEG and, in TinyPNG's approach, reduces PNG colours; check logos with gradients.
- A logo or icon with sharp text is better kept as SVG, which does not need compression this way.
- Social networks recompress uploads again. Compress for your own site, not for Instagram, where the original at a sensible size is better.
- TinyPNG itself does not list AI writing or generation features among its tools; the AI-like tool on the page is the background remover. For captions or alt text you would use a separate assistant such as ChatGPT, Claude or Gemini.

## An alt-text prompt to use next to TinyPNG

Google calls alt text the most important metadata attribute for an image. After compression, write it. A prompt you can paste into an assistant, together with the photo:

`Write alt text for this photo of [product or place] on a [business type] page in Tashkent. One sentence, under 110 characters, describe what is visible, no keyword stuffing, no words "image of".`

Always read the result and fix it by hand; assistants misjudge details such as materials and sizes.

## Who TinyPNG suits

- Owners who update a site or catalogue themselves and send photos from a phone.
- Marketers who build landing pages for ads and need a quick pass before publishing.
- Developers who need the API or the WordPress plugin for a large catalogue.

It suits less if you handle confidential documents, need to compress video, or want one image tuned by hand to the last kilobyte.

## Conclusion

Compress images before every launch of an ad: resize, compress, check on a phone. The step takes ten minutes and protects the money you pay for clicks. If you want a second pair of eyes on your landing page and ad account, Level Marketing offers a free audit.

## Questions and answers

### Is TinyPNG free?

Yes, the web tool has a free plan: 20 images per session, up to 5 MB each. Paid Web Pro and Web Ultra raise the file size to 75 MB and 150 MB, and the API gives 500 free compressions a month.

### Does TinyPNG make WebP files?

Yes. The official site lists WebP, AVIF and JPEG XL among its supported and convertible formats. Free users get three conversions per session.

### Does compression reduce quality?

Compression is lossy, so some data is removed, but TinyPNG states the aim is no visible loss. Always compare at 100 % zoom on a detail before replacing the original.

### Is there a TinyPNG alternative?

Yes: Squoosh in the browser, or the export dialogs in Photoshop and Figma. Choose by batch size and how much manual control you need.

## More on this topic

- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
- [SEO audit checklist: a step-by-step guide for small business](/en/blog/seo-audit-checklist/)
- [Photopea explained: change a PSD banner price without Photoshop](/en/blog/photopea-for-business/)
