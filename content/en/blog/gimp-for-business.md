---
title: GIMP explained: free editor, 1080×1350 banner, background removal
description: What GIMP is and how it differs from Photoshop, the 3.2 version as of December 2026, and steps for a 1080×1350 banner, background removal and batch resizing.
date: 2026-12-13
slug: gimp-for-business
type: article
tags: GIMP, image editor, banner, background removal, free software
key: gimp-biznes-uchun
rubric: brend
---

GIMP is a free, open-source image editor: you retouch photos, build banners, remove backgrounds and resize pictures in it. The official site is gimp.org and the licence is GNU GPL, so it can be used commercially at no charge. For a small business it is a free alternative to Photoshop, but it takes time to learn.

## What GIMP is and who makes it

The name stands for GNU Image Manipulation Program. The official site describes it as a freely distributed program for photo retouching, image composition and image authoring. It is developed by a community rather than one company, so there is no subscription and no licence fee.

For a business that means three things. First, you do not pay per workstation. Second, the feature set differs from paid programs, so check the tools you need in advance. Third, you have to find training material yourself: official documentation exists, but there are few "one-click" solutions.

An editor is only a tool: the main work is done by the logo, colours and fonts. We wrote about that in [what a brand is and how it differs from a logo](/en/blog/what-is-a-brand/).

## GIMP download: which version is current

The official downloads page (gimp.org/downloads) lists GIMP 3.2.8 as the stable version, released on 2 November 2026. So as of December 2026 the current line is 3.2.

Requirements on the page: the Windows installer needs Windows 10 (1903) or newer, the Microsoft Store version needs Windows 11 or Windows Server 2022 or newer; for macOS there are Intel and Apple Silicon builds and macOS 11 or newer is required; for Linux there are AppImage, Flathub and Snap.

An important warning: according to the site, GIMP is not in the Apple App Store, and listings there come from third parties. Download the program only from gimp.org: cracked builds and unknown sites can carry malware.

## GIMP online: does it run in a browser

GIMP is a program you install on a computer; the official pages do not list a browser version. People who search "GIMP online" usually land on other editors that run in a browser. If you need to open a PSD file in a browser, see [Photopea explained](/en/blog/photopea-for-business/), which shows how to change a price on a banner without Photoshop.

## GIMP and Photoshop: a neutral comparison

Choose by criteria, not by "better or worse". For Photoshop's price and PSD requirements, see [Adobe Photoshop explained](/en/blog/adobe-photoshop-for-business/).

| Criterion | GIMP | Adobe Photoshop |
|---|---|---|
| Price | free | subscription (see Adobe's site) |
| Licence | open source, GPL | closed source |
| Layers and masks | yes | yes |
| Editable filters | since GIMP 3.0 the main filters stay active | yes |
| CMYK | 3.0 imports and exports CMYK in JPEG, TIFF, PSD; no full CMYK mode yet | yes |
| Templates and AI | not described on the official pages | see Adobe's site |

The CMYK row matters for print: the GIMP 3.0 release notes say that full CMYK modes are groundwork for the future. If you prepare a print layout, ask the print shop in advance which format and colour profile it needs.

## Does GIMP have AI

The official "About" page and the 3.0 release notes do not describe built-in generative AI. So we do not promise that GIMP has "image from text" or one-click background removal.

AI works next to it. ChatGPT, Claude or Gemini can write banner text variants, headlines and an image description, and you place them in GIMP. AI methods for background removal are described in [AI background remover](/en/blog/ai-background-remover/). A privacy rule: do not upload client documents or passport photos to third-party AI services.

## Task 1: a 1080×1350 ad banner

1080×1350 pixels is a vertical 4:5 format often used for the Instagram feed. Steps:

1. File → New: width 1080, height 1350 pixels.
2. Fill the background with the brand colour.
3. Add the product photo with File → Open as Layers and adjust it with the Scale tool if needed.
4. Write a headline with the Text tool: one idea, 6–8 words. Keep text and background contrast high and check it on a phone ([readable design and contrast](/en/blog/readable-design-contrast/)).
5. Leave 100–150 pixels free at the top and bottom: a platform interface may cover the text.
6. File → Export As: JPEG or PNG. Name the file clearly: "banner_sale_1080x1350_v1".

To tie the banner to the brand, set colours and fonts beforehand ([choosing brand colours](/en/blog/choosing-brand-colors/)).

## Task 2: background removal

For a catalogue you often need the product on white or transparent. In GIMP:

1. Open the photo, then Layer → Transparency → Add Alpha Channel.
2. If the background is a single colour, click it with the Fuzzy Select tool; on a complex edge select the product with the Foreground Select tool.
3. Select → Shrink (1 pixel) and Feather (1–2 pixels) for a cleaner edge.
4. If the background is selected, press Delete; if the product is selected, first choose Select → Invert.
5. File → Export As: PNG if you need transparency.

Photos with shadows or fine details (fur, hair) take long by hand; for those a dedicated service or a retoucher is more economical.

## Task 3: resize many photos at once

An illustrative example: 40 product photos at 4000×3000 pixels must become 1080×1350 for a catalogue. By hand that is Image → Scale Image and Export As, about 1 minute per file: roughly 40 minutes in total.

Options when there are many photos:

- do 5–10 pictures by hand and name the files in order;
- for hundreds, GIMP has popular third-party plug-ins and Script-Fu and Python scripts; check that a plug-in supports your GIMP version;
- the 3.0 release notes say the plug-in and scripting API was updated, so plug-ins written for GIMP 2 may not work.

Keep originals in a separate folder: do not overwrite the original with a reduced copy.

## File order in a team

A free program does not save you from mess. Create three folders per project: "originals", "working (XCF)" and "final". XCF is GIMP's own format and keeps layers; in a finished JPEG or PNG the text can no longer be changed. Put client, purpose, size and version in the file name: "furniture_sale_1080x1350_v2.xcf". Then a new employee can swap the price on a banner in a minute.

Check fonts too: Uzbek Latin letters (o‘, g‘) and Cyrillic are not in every font, so run the check from [brand typography](/en/blog/brand-typography/), otherwise "boxes" may appear on the banner.

## From Level Marketing's experience: a banner is only part of the ad

Level Marketing is a marketing agency in Tashkent, 3 years old, trusted by 30+ brands, with 25+ specialists and more than $600,000 of ad budgets managed. A banner does not sell by itself: it is supported by an offer, a clear goal and a fast reply to the customer.

Averages across our ad accounts (lead-form ads, through November 2026): in electronics and tool stores a lead costs $0.39 on average (about $12,000 of spend, ≈ 30,000 leads). When the offer includes instalments, the lead cost falls to $0.16–0.47. These are ad numbers, not sales. The conclusion: put a concrete offer on the banner rather than clever design, for example payment terms or a free first step.

We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost; our rules for hooks and video length come from that. For a banner the idea is the same: first one word or number that catches the eye, then the offer.

Our process has 6 steps: brief and point A, strategy (plan versus actual), content, launch, optimisation, report and point B. We present the monthly report in person in the client's office. We produce Reels in 48 hours and reply to a lead within 30 minutes.

A practical tip: prepare three banner variants as three files with the version in the name and test them at the same time. You can request a free audit of your ads on the [/en/request/](/en/request/) page.

## When GIMP, when Canva or a designer

| Situation | Choice |
|---|---|
| Photo retouching, background, small fixes, zero budget | GIMP |
| Several posts a week, team works from templates | [Canva](/en/blog/canva-for-business/) |
| PSD layout, workflow built on Photoshop | Photoshop or Photopea |
| Logo and brand identity | a designer |

GIMP is powerful, but its interface is complex. If there is no designer on the team and you make 10–20 posts a month, a template service saves time. If you need serious retouching, GIMP is worth learning.

## A first-week plan

30–40 minutes a day is enough. Day 1: interface, layers, opening files. Day 2: Text and Scale. Day 3: selections and masks. Day 4: background removal. Day 5: a banner template (XCF). By the end of the week you have two working templates: a banner and a background for product photos. An illustrative estimate: all of it takes about 3 hours, after which each banner takes 10–15 minutes.

## Questions and answers

### Is GIMP free?
Yes, GIMP is free software under the GNU GPL and can be downloaded from the official site at no charge.

### Can I download GIMP in Uzbekistan?
The official page provides installers for Windows, macOS and Linux. Download only from gimp.org; the page lists no regional restrictions.

### Does GIMP open PSD files?
Usually yes, but complex layer effects may not be fully preserved. For an important layout, test a copy first.

### Does GIMP have Uzbek or Russian?
The official page does not list interface languages. Check the language list in the installed program's settings.

## Conclusion

GIMP suits a business that needs a free tool for retouching, backgrounds and banners and can set aside time to learn it. First build a 1080×1350 banner template and a background-removal routine, then give the team the list of steps. To see how many leads your banners bring, request Level Marketing's free audit.

## More on this topic

- [Adobe Photoshop explained: price, free options and PSD checklist](/en/blog/adobe-photoshop-for-business/)
- [Photopea explained: change a PSD banner price without Photoshop](/en/blog/photopea-for-business/)
- [Canva for business: Brand Kit, templates and team workflow](/en/blog/canva-for-business/)
