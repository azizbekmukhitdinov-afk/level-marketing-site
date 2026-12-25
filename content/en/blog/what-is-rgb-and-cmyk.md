---
title: What is RGB and CMYK? Differences and uses
description: RGB and CMYK explained: how colour is made, why screen and print differ, a colour code table, a print order template and common mistakes when preparing files.
date: 2026-12-25
slug: what-is-rgb-and-cmyk
type: article
tags: RGB, CMYK, colour, printing
key: rgb-va-cmyk-nima
rubric: brend
cohort: biz
---

RGB and CMYK are two ways of describing colour. RGB (red, green, blue) is for screens, where colour is made by adding light. CMYK (cyan, magenta, yellow and key, meaning black) is for printing, where ink on paper absorbs part of the light. That is why a bright shade on a monitor can look calmer once printed.

## RGB versus CMYK

| Feature | RGB | CMYK |
|---|---|---|
| Principle | additive (light) | subtractive (ink) |
| Used for | phones, websites, ads | paper, packaging, booklets |
| Channels | 3, values 0–255 | 4, values 0–100 % |
| White | all channels at maximum | the paper itself |
| Black | channels at zero | black ink |
| Colour range | wider | narrower |

## What is a HEX code?

HEX is a short way of writing an RGB colour in base sixteen. #FF0000 is pure red, #000000 is black and #FFFFFF is white. Web and social media designers usually work with these codes.

## Example: a brand colour passport

To keep a colour consistent everywhere, write it down in several systems. An illustrative example:

| Name | HEX | RGB | CMYK (approximate) |
|---|---|---|---|
| Main blue | #1E4FD8 | 30, 79, 216 | 86, 63, 0, 15 |
| Accent yellow | #FFC400 | 255, 196, 0 | 0, 23, 100, 0 |
| Dark text | #101828 | 16, 24, 40 | 60, 40, 0, 84 |

The CMYK figures come from a simple formula and are only estimates. The final result depends on the print shop's profile, the paper and the ink, so approve them after a proof. Our guide to [choosing brand colours](/en/blog/choosing-brand-colors/) covers the palette itself.

## How conversion works

In simplified form, divide the RGB values by 255, then **K = 1 − the largest value** and **C = (1 − R − K) ÷ (1 − K)**, with M and Y calculated the same way. Design software does this more accurately with ICC colour profiles. Ask your printer which profile they use and preview the file in it before sending.

### Why the colours differ

Every device and material can show only a certain set of colours, called its gamut. A screen emits light and can display very bright greens, deep blues and neon tones. Paper only reflects light, and ink cannot reproduce all of them. The material matters too. Glossy stock gives richer colour, rough or recycled paper looks muted, and cardboard, fabric and plastic differ again.

## From Level Marketing's experience: colour in ads and on paper

Level Marketing is a marketing agency in Tashkent. We have managed more than 600,000 dollars in ad budgets and have over 25 specialists. Digital advertising lives on screens, which means RGB. But if a customer clicks, visits the shop and sees a different shade on the box or sign, the brand feels like two brands.

Our suggestion is to write the colour passport once and give the same file to your social media person, designer and printer. Check ad creatives on several phones, in dim and bright light, because each screen shows colour a little differently. Choose shades for contrast as well as taste, so the offer and price do not sink into the background.

To see how your brand looks across channels, ask for a [free audit](/en/request/).

Add the white and black logo versions, and the backgrounds where the logo must not appear, to the colour passport. Then nobody picks shades by eye and the campaign looks like one brand.

## A print order template

Copy and fill in:

1. Format and size: for example A5, 148 × 210 mm.
2. Colour mode: CMYK with the profile named by the print shop.
3. Bleed: as the print shop requires.
4. Image resolution: the required DPI.
5. Text converted to outlines.
6. A printed proof before a large run.

Labels and boxes have extra demands, see [retail packaging design](/en/blog/retail-packaging-design/). For file types, read about [vector and raster graphics](/en/blog/what-is-vector-and-raster-graphics/).

### Common mistakes

Sending a neon screen colour to print without converting it. Setting small black text in all four inks, which can leave coloured shadows around letters. Expecting paper to match a shade approved on a phone. A proof catches each of these cheaply.

### Which mode to choose

| Order | Mode | Note |
|---|---|---|
| Instagram or Telegram post | RGB | export PNG or JPG |
| Website banners | RGB and HEX | watch the file size |
| Flyer, booklet, menu | CMYK | order a proof |
| Packaging and labels | CMYK or spot ink | agree with the printer |
| Sign and vinyl film | the contractor's catalogue | look at a material sample |
| On-screen presentation | RGB | test on the projector |

If a design is needed for both screen and print, export it twice and put the mode in the file name, such as «menu_CMYK_print» and «menu_RGB_telegram».

## Questions for your print shop

Ask in writing which colour profile they use, what bleed they need, which file formats they accept, whether a proof costs extra, and what colour difference would justify a reprint. Keep the answers with the order so the next run can match it. Reuse the same paper and printer where you can.

## Questions and answers

### Can I upload a CMYK file to Instagram?
It may upload, but colours can shift. Export social media images in RGB.

### Is Pantone the same as CMYK?
No. Pantone is a catalogue of ready-mixed inks. It helps keep a brand colour exact, usually at a higher price.

### Why does printed blue turn purple?
A vivid screen blue often falls outside the CMYK range. Adjust it with your printer and check a proof.

### Does a small business need both codes?
Yes, if you have online pages as well as printed materials.

## Conclusion

Use RGB and HEX for screens and CMYK for print. Record your brand colour in codes and order a proof before a big run. A [free audit](/en/request/) can show whether your materials work together for the brand.

## More on this topic

- [Choosing brand colours: palette, contrast and print](/en/blog/choosing-brand-colors/)
- [Printing house marketing: corporate clients and repeat orders](/en/blog/printing-house-marketing/)
- [Retail packaging design: the 3-second shelf test and labels](/en/blog/retail-packaging-design/)
