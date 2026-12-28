---
title: What is Squoosh: compress images in the browser, 6 steps
description: What Squoosh is, how it compresses images without a server, WebP versus AVIF, a 6-step landing banner guide and a neutral comparison with TinyPNG as of December 2026.
date: 2026-12-13
slug: squoosh-for-business
type: article
tags: squoosh, image compression, webp, avif, website speed
key: squoosh-biznes-uchun
rubric: biznes
---

Squoosh is a free web app from Google Chrome Labs that compresses images inside the browser, so the file never goes to a server. It converts images to formats such as WebP, AVIF and MozJPEG, resizes them and shows a before-and-after view. For an ad landing banner it is a convenient way to cut 2–3 MB down to 100–200 KB.

## What Squoosh is and who made it

Squoosh (squoosh.app) is a web app for image compression. The official GitHub page (GoogleChromeLabs/squoosh) describes it as an app that reduces image sizes across several formats, and the project is open source.

Two points follow from the official description:

- The image stays on your device: compression runs in the browser itself. That suits confidential or still unpublished material.
- The project uses analytics: Google Analytics collects general visit data and file-size values, but not the images themselves.

Which codecs are available is visible in the list inside the app: usually MozJPEG, WebP, AVIF, OxiPNG and others, though the list depends on the version.

## How the Squoosh app works

The flow is simple: drop an image onto the page and the screen splits in two, original on the left and compressed version on the right. Drag the divider to compare. The file size and the percentage saved appear at the bottom.

| Control | What it does |
|---|---|
| Format (codec) | Converts to JPEG, WebP, AVIF or PNG |
| Quality slider | Lower value means a smaller file and more loss |
| Resize | Changes width and height |
| Before/after | Compares two versions |
| Download | Saves the result |

For anyone searching "squoosh image compressor": the web app handles one image at a time. It is awkward for hundreds of files, where a batch tool is needed. Command-line features in the official repository are not described here: this article covers only the web app, and its current status is best checked on the GitHub page.

## Squoosh AI: is there artificial intelligence

The official description does not list AI features for Squoosh; it relies on classic compression codecs. The query "squoosh ai" usually comes from the impression that the compression is "smart". If you need text for an image (alt text, a banner headline), use ChatGPT, Claude or Gemini, and keep Squoosh for reducing weight.

A sample prompt for alt text:

> Image description: [for example, "classroom of a learning centre in Tashkent, 8 students"]. Page topic: [service]. Write alt text in English up to 125 characters, without the word "image", natural wording.

## 6 steps: compress a landing banner

Illustrative example: the main banner of a landing page is a JPEG, 4000×2250 pixels, 3.2 MB. On screen it is shown 1280 pixels wide.

1. Open squoosh.app and drop the banner file.
2. On the right switch on Resize and set the width to 1600 pixels (headroom over 1280; if you need a 2x version for dense screens, prepare it separately).
3. Change the format to WebP and start the quality around 75.
4. Move the divider and check faces, text and product edges. If artefacts show, raise quality to 80–85.
5. Look at the size: in the illustrative example a drop from 3.2 MB to roughly 150–250 KB is a typical range; the exact value depends on the picture.
6. Save as `banner-1600.webp` and remove the old file from the site.

The file name and alt text matter for SEO: give a meaningful name instead of `banner.webp`. AVIF is usually smaller than WebP, but support in old browsers can be limited; if site statistics show many old devices, WebP is safer.

## Why image weight affects ad leads

A visitor arriving from an ad leaves if the page opens slowly, and you have already paid for the click. A heavy banner is a frequent cause. A full breakdown is in [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/). To learn to read the report, see [PageSpeed Insights explained: read the report, fix 5 things](/en/blog/pagespeed-insights-for-business/).

Uzbekistan has a lot of mobile traffic, and a heavy image loads slower over mobile internet. So shrinking one picture on the first screen is often the cheapest fix.

## From Level Marketing's experience: page speed and ad budget

Level Marketing is a marketing agency in Tashkent: 3 years in business, 25+ specialists (targeting, SMM, video, analytics), 200+ projects and more than $700,000 of ad budgets managed in Meta ad accounts. These are ad budget figures, not sales.

Landing images matter because the cost of a lead is settled on the page, after you have paid for the click. Across our ad accounts, the average cost of a lead-form lead in education is about $1.59. Illustrative example: 100 leads cost about $159; if a heavy page stops part of the visitors before the form, each lost lead wastes that money. So before publishing, open the page on a phone over mobile internet.

Practical rules:

- keep the first-screen image under 300 KB (a personal guideline for an ad landing, not a strict norm);
- do not leave a heavy background image or video before the form;
- reply to a lead within 30 minutes: a fast page brings the lead, a fast answer keeps it.

Process matters too: our work follows 6 steps: brief and point A, strategy (plan versus actual), content, launch, optimisation, report and point B. Prepare landing images together with the rest of the content, and re-measure page speed and form numbers after every change. We present the monthly report to the client in person at their office. Look at your page and your ad results together too. As an owner: before switching ads on, write down the page's mobile speed, and measure again after changes.

To see how ads and a page worked together for an electronics store, read [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/). For a free landing audit, [leave a request](/en/request/).

## Which format for which image: a decision table

| Image type | Recommendation | Note |
|---|---|---|
| Photograph (banner, product) | WebP or AVIF, quality 70–85 | The biggest saving is here |
| Logo, icon | SVG or PNG | Sharp edges needed |
| Screenshot, image with text | PNG or high-quality WebP | JPEG blurs text |
| Transparent background needed | PNG, WebP or AVIF | JPEG has no transparency |
| Tiny icon | No need to compress | Already small |

## Example: the weight budget of a 5-image page

Illustrative example: a landing page has 5 images, a main banner of 3.2 MB, three testimonial photos of 1.1 MB each and a logo of 0.1 MB. In total about 6.6 MB. If the banner is compressed to 200 KB and each of the three photos to 120 KB, the total is 200 + 360 + 100 = 660 KB, roughly ten times lighter. Results depend on the picture, so check every file by eye.

The most common mistakes: leaving the width at 4000 pixels, compressing a gallery without quality control, and saving the compressed file over the original.

## Squoosh vs TinyPNG: a neutral comparison

| Criterion | Squoosh | TinyPNG |
|---|---|---|
| Where it runs | In the browser, on your device | Online service, file is sent to a server |
| Settings | Quality, format, size by hand | Mostly automatic |
| Files at once | One image | Several (limits on the official page) |
| Formats | MozJPEG, WebP, AVIF, PNG and others | JPEG, PNG, WebP, AVIF |
| Price | Free | Free limit and paid plans |

A rule: few images and manual control, Squoosh; many files and speed, a batch service. TinyPNG's free limits and an 18 MB to 2 MB example are in [TinyPNG for business: free limits, WebP and a 18 MB to 2 MB page](/en/blog/tinypng-for-business/).

## Squooshems, squooshies, squooshy: something else

The queries "squooshems", "squooshies" and "squooshy" are usually about soft toys and similar products and have nothing to do with the image compressor. For compression the address is squoosh.app, and the official code is GoogleChromeLabs/squoosh on GitHub. Be careful with unfamiliar domains and "download this program" offers.

## A safe-use checklist

- Keep the original and save the compressed version under another name.
- If product colour matters (clothing, furniture), check before and after in full screen.
- On photos with faces do not lower quality too far.
- For logos and images with text, use PNG or high-quality WebP.
- After publishing, test the page in PageSpeed.

## Who needs it

Squoosh suits a landing or online-shop author, an SMM manager and the owner, when a few important images must be shrunk by hand with quality control. For a catalogue of 300 product photos a batch tool or automatic optimisation on the site is more convenient.

## Questions and answers

### Is Squoosh free?

The official pages present it as a free open-source app. No payment or subscription is needed.

### Is my image uploaded to a server?

According to the official privacy section, the image is not sent to a server and compression runs locally. Analytics collects only general visit and size data.

### Should I choose WebP or AVIF?

AVIF usually gives a smaller file, while WebP opens on more devices. Check your site statistics for the browsers your audience uses and compare both in Squoosh.

### Can I compress many images at once?

The web app works with one image. For many files use another batch service.

## Conclusion

Squoosh is an excellent free tool for shrinking a few heavy landing images quickly and under control. Before spending on ads, compress the first-screen image and test the page on a phone. To review the landing and the ads together, use Level Marketing's free audit: [leave a request](/en/request/).

## More on this topic

- [TinyPNG for business: free limits, WebP and a 18 MB to 2 MB page](/en/blog/tinypng-for-business/)
- [PageSpeed Insights explained: read the report, fix 5 things](/en/blog/pagespeed-insights-for-business/)
- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
