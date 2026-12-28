---
title: Google Fonts explained: licence, Uzbek letters and a font pair
description: What Google Fonts is, whether it is free for commercial use and whether Inter, Roboto and Poppins show Uzbek letters: a tested table, a brand font pair and a test string.
date: 2026-12-13
slug: google-fonts-for-business
type: article
tags: google fonts, fonts, branding, uzbek letters, font pairing
key: google-fonts-biznes-uchun
rubric: brend
---

Google Fonts is Google's open font library: you can download the fonts free or link them to a website, including in commercial projects. The real question is not "is it free" but "does the font show the letters you need": the font files served by the Google Fonts API in December 2026 were checked character by character, and the result is in the table below. For a brand, two fonts usually do the job: one for headings, one for text.

## Is Google Fonts free for commercial use

Yes. According to the [official Google Fonts FAQ](https://fonts.google.com/faq), the fonts can be used in commercial projects, including products that are sold. Most families come under the SIL Open Font License, some under the Apache or Ubuntu Font License, so the exact terms sit in the licence of each font.

Practical rule: before building a font into a brand, read the licence type on the font's page and do not sell the font itself as a product. If a font goes into a logo, convert the text to outlines and keep the files as listed in [logo file formats](/en/blog/logo-file-formats/).

## Google Fonts and Uzbek letters: a tested table

A "Cyrillic" or "Latin" tag on a font does not settle it. Uzbek Latin needs apostrophe marks in o‘ and g‘; Uzbek Cyrillic needs extra letters. The font files served by the Google Fonts API on 13 December 2026 were checked symbol by symbol (code points: ʻ U+02BB, ʼ U+02BC, ‘ U+2018, ’ U+2019, and the Cyrillic letters U+040E, U+049A, U+0492, U+04B2).

| Font | ‘ ’ (U+2018/2019) | ʻ U+02BB | ʼ U+02BC | Uzbek Cyrillic extras |
|---|---|---|---|---|
| Inter | yes | yes | yes | yes |
| Montserrat | yes | yes | yes | yes |
| Source Sans 3 | yes | yes | yes | yes |
| Golos Text | yes | no | yes | yes |
| Roboto | yes | no | yes | yes |
| Open Sans | yes | no | yes | yes |
| Manrope | yes | no | no | U+049A, U+0492, U+04B2 missing; U+040E present |
| Playfair Display | yes | yes | yes | U+04B2 missing |
| Poppins | yes | no | yes | no Cyrillic at all |

Conclusion: if your text uses the ordinary ‘ and ’ (as this site does), almost any font in the list works. If you need the dedicated modifier letters ʻ and ʼ, then in Roboto, Golos Text and Manrope the browser takes that mark from another font and it will look slightly different. Fonts get updated, so check for yourself: the test string is below.

## Google Fonts Poppins: skip it if you need Cyrillic

Poppins is attractive, but on Google Fonts it offers only Latin, Latin Extended and Devanagari: there is no Cyrillic. If your site or deck will also exist in Russian, the Russian text falls back to another font and the pair breaks. For a bilingual brand, check Cyrillic first.

## A test string for Uzbek and Russian

Before choosing, paste a string into the "Type something" field on Google Fonts:

`O‘zbekiston, g‘isht, to‘y, ma’lumot, 1 234 567 so‘m, 15% off, ʻ ʼ`

For Cyrillic, copy the test line from the Russian version of this article or type the letters with these code points: U+040E, U+045E, U+049A, U+049B, U+0492, U+0493, U+04B2, U+04B3. Check that the apostrophe sits on the baseline like in a heading, that digits are even or "jumping", and that the Cyrillic letters do not switch to another font.

One more fact about Cyrillic: the Google API serves a font in subsets. U+040E and U+045E are in the "cyrillic" subset, while U+049A, U+0492 and U+04B2 are in "cyrillic-ext" (U+0460–052F). The browser picks the needed subset itself, but if you link a font by hand, take both.

## How to pick a two-font brand pair

Rule: one font for headings, one for text; or one font in two weights. A third font is almost never needed.

| Pair | Heading / text | When it fits | Note |
|---|---|---|---|
| Montserrat + Inter | geometric / neutral | clinic, education, services | both have all the Uzbek letters |
| Inter + Inter | 700 / 400 | retail, B2B, one-page site | lightest option: one family |
| Golos Text + Golos Text | 600 / 400 | lots of Russian content | no ʻ U+02BB |
| Lora + Source Sans 3 | serif / sans | premium segment, consulting | serifs read well on large screens |
| Manrope + Inter | soft / neutral | technology, app | Manrope lacks ʻ ʼ and the Uzbek Cyrillic extras U+049A, U+0492, U+04B2 |

Order of choice: (1) pick the text font first, since it appears most; (2) take a contrasting heading font, not from the same family; (3) write down a table of weights and sizes (for example H1 700 / 40 px, body 400 / 17 px); (4) run the test string on both. More options: [brand typography](/en/blog/brand-typography/) and [AI for fonts](/en/blog/ai-font-finder-generator/).

### Illustrative example: a clinic in Tashkent

A clinic has a site in Uzbek and Russian and Uzbek Reels on Instagram. The choice: Montserrat 700 for headings and Inter 400 for text. Both carry every Uzbek letter in Latin and Cyrillic, so the test string passed everywhere. Heading 40 px, body 17 px, line height 1.5. The decision is written on one page and repeated in ad creatives, on the site and in the deck.

## Google Fonts CSS: how to link to a site and download

The simplest route is the API. For example, Inter 400 and 700: `https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap`. The `display=swap` parameter keeps text visible in a system font while the font loads. Then in CSS you write `font-family: 'Inter', sans-serif;`, where the last `sans-serif` is the fallback.

For a variable font, give a weight range: `family=Inter:wght@400..700`. In our measurement, asking for Inter 400 and 700 made the API return a single variable file, so a third weight (say 600) adds nothing.

To download, press the download button on the font's page (the button name changes from time to time): the ZIP holds the font files and the licence. You need this for Word, PowerPoint, Photoshop or Figma, where the font is installed on the computer. For a website you can also put the files on your own server (self-hosting): Google's FAQ allows it but lists drawbacks, for instance that browser compatibility becomes your job.

## Google Fonts API or your own server: speed and privacy

According to the privacy section, the Fonts API is unauthenticated and does not set or log cookies, but the request goes to Google's servers, so they see the IP address and headers such as user agent ([Google Fonts privacy FAQ](https://developers.google.com/fonts/faq/privacy)). Serving from your own server keeps everything on your domain and removes an external connection, though caching and updates become your task.

Recommendation: for a small site the API is enough. If speed and privacy matter, download the weights you need and place the woff2 files on your server. On speed in general: [website speed](/en/blog/website-speed/).

## Example: how many kilobytes fonts add to a page

On 13 December 2026 the woff2 files the API returned to a Chrome request were measured (weight 400, approximate):

| Font | Latin | Cyrillic | Cyrillic-ext |
|---|---|---|---|
| Inter 400 | 23.1 KB | 7.5 KB | 10.0 KB |
| Montserrat 400 | 18.3 KB | 10.7 KB | 11.7 KB |
| Roboto 400 | 21.4 KB | 11.8 KB | 17.0 KB |
| Golos Text 400 | 11.7 KB | 6.8 KB | 5.0 KB |

An illustrative calculation: Montserrat 700 (18.4 KB) + Inter 400 (23.1 KB) is about 41.5 KB on a Latin-only page; add Russian text and it is roughly 18 KB more. For comparison, a site with four families in three weights each means 12 files, often above 200 KB (an illustrative estimate). Files change with each version, so the numbers show direction, not a guarantee.

## From Level Marketing's experience: type in ad video and documents

Level Marketing is a marketing agency in Tashkent: 25+ specialists (target, SMM, video, analytics) and more than 30 brands that trust us. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost; our rules on hooks and video length come from that. A practical conclusion for fonts: the text in the first seconds of a video must be readable on a phone screen, otherwise viewing drops right at the start.

So the rule for ads and Reels is simple:

- Use a heavy weight (600 and above) for on-video text; do not set small text in a thin 300.
- The same two fonts everywhere: site, ad creatives, presentation, report. When a Reel is produced within 48 hours there is no time to debate fonts: decide once and lock it into a template.
- Keep the test result for Uzbek Latin and Russian Cyrillic in the brand's font list.

A simple test: hold the ad creative on a phone screen at arm's length. If the heading does not read, the problem is usually not the font itself but weight and contrast. With more than 200 projects and over $700,000 of ad budgets in Meta accounts, the practical rule is this: a scattered look makes a brand harder to remember, while consistent fonts make even a plain creative familiar.

| Where | What to check |
|---|---|
| Website | Uzbek letters, subsets, `font-display` |
| Ad video | heavy weight, readable at phone size |
| Presentation, report | font installed on the computer or embedded in the PDF |
| Instagram covers | one pair, contrast |

If you want a view on fonts and the visual system of your project, [request a free audit](/en/request/): we will look at your current creatives and suggest what can be unified.

## 6 typical mistakes with Google Fonts

- Three or four families: the site gets heavy and the brand looks patched together.
- Linking weights you never use: each one is an extra file.
- Choosing without a test: o‘ and g‘ get replaced by another font.
- Linking only on the site and not installing for Word and PowerPoint: documents open in another font. Check the font in your [PowerPoint deck](/en/blog/powerpoint-for-business/) too.
- No fallback font (`sans-serif`).
- Skipping the licence: even inside Google Fonts every font has its own terms.

## Questions and answers

### Are Google Fonts free for commercial projects?

Yes, the official FAQ allows commercial use; the terms are in the licence of each font (most often the SIL Open Font License).

### How do I download a font from Google Fonts?

Press the download button on the font's page: the ZIP holds the font files and the licence. Then install them on your computer or link them to the site.

### Do Inter and Roboto support Uzbek letters?

In our check Inter showed every symbol; Roboto showed ‘ ’ and ʼ but not ʻ (U+02BB). Fonts are updated, so run the test string yourself.

### Which fonts should I take for Cyrillic?

Inter, Montserrat, Source Sans 3 and Golos Text include Cyrillic. Poppins has none.

## Conclusion

Google Fonts is free and fine for commercial work, but Uzbek letters are not guaranteed: every font needs a test string. Pick two fonts, limit the weights and use the same pair everywhere. If you want the visual system of your brand reviewed, ask Level Marketing for a free audit.

## More on this topic

- [Brand typography: fonts for Uzbek Latin, Cyrillic and screens](/en/blog/brand-typography/)
- [AI for fonts: finding, pairing and checking Uzbek letters](/en/blog/ai-font-finder-generator/)
- [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/)
