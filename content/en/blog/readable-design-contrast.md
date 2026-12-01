---
title: Readable design: contrast and text size that work on phones
description: Readable design for business: WCAG contrast ratios, text size on phones, text over photos, line length, colour-blind users and quick tools to check your layouts.
date: 2026-12-01
slug: readable-design-contrast
type: article
tags: design, contrast, readability, WCAG, social media design
key: dizayn-kontrasti-oqilishi
rubric: smm
---

A beautiful banner that nobody can read is decoration, not advertising. Many posts and website blocks fail for exactly this reason: white text on yellow, a thin font over a busy part of a photo, grey captions on a grey background. This article covers how to measure contrast, how large text should be on a phone, how to put text over photos and how to design for people who struggle to tell colours apart.

## Why readability is a conversion issue

In an Instagram feed, people look at a post for a second or two. If they cannot read the headline in that time, they never learn the offer, the price or the call to action. Websites work the same way: if a button label blends into the background, people spend time hunting for what to tap, and many simply leave.

Other factors make it worse. Outdoors, in the sun, a phone screen looks washed out. Many people keep brightness low to save battery. Budget phones show colours differently from a designer's calibrated monitor. Something that is "clearly visible" on a large screen in the studio can be invisible to a customer on a bus. That is why readability should be treated as a measurable parameter, not a matter of taste.

## Contrast ratio: what WCAG says

Judging contrast by eye is unreliable, but it can be measured as a number. The international reference for the web is the W3C's [WCAG 2.2](https://www.w3.org/TR/WCAG22/). It expresses the luminance ratio between text and background from 1:1 (identical colours) to 21:1 (black on white).

| Requirement | Normal text | Large text | Level |
|---|---|---|---|
| Contrast minimum (1.4.3) | at least 4.5:1 | at least 3:1 | AA |
| Contrast enhanced (1.4.6) | at least 7:1 | at least 4.5:1 | AAA |
| Non-text elements: icons, button borders (1.4.11) | — | at least 3:1 | AA |

In WCAG, "large-scale" text means at least 18 point, or 14 point bold. The practical rule for a business is simple: all main text passes at least AA, and key words in headlines and buttons aim for something close to 7:1 where possible.

The standard was written for websites, but it is a good benchmark for posts, banners and Reels covers too. Social images are shown scaled down, so you need even more margin there.

## A worked example: checking brand colours

Illustrative example. A cafe brand's main colour is bright yellow (#FFD400) and its secondary colour is orange (#FF6A00). The designer has made a promo banner with white text on yellow. Let's check:

| Pair | Contrast | Verdict |
|---|---|---|
| White text on yellow (#FFD400) | 1.43:1 | Almost unreadable |
| Black text on yellow (#FFD400) | 14.67:1 | Excellent |
| White text on orange (#FF6A00) | 2.87:1 | Not good enough for normal text |
| Dark (#1A1A1A) text on orange | 6.06:1 | Passes AA |
| Grey (#999999) text on white | 2.85:1 | Not for small captions |
| Grey (#767676) text on white | 4.54:1 | Just passes AA |

The conclusion: the brand colours stay, only the text rule changes. On yellow and orange backgrounds, text is always dark. Light grey small print goes. Write this rule into your [brand book](/en/blog/what-is-a-brand-book/) once and every new designer or social media manager will stop repeating the same mistake.

## Text size on phones

On a phone, a post occupies roughly 360–430 pixels of width. A 1080-pixel image shrinks almost three times. So text that is 30 pixels tall in your layout ends up around 10–11 pixels on screen, which is tiny.

Our working rules (not a standard, just a practical benchmark):

- On a 1080 px wide post or carousel, the main headline is at least 70–90 px and body text at least 40–48 px.
- No more than 25–30 words per slide. If you need more, split the slide in two.
- On a website, body text on mobile is around 16 px, captions no smaller than 14 px.
- Very thin weights (Thin, Light) only for large headlines. In small text on a light background they dissolve.
- Long passages in all caps read more slowly, so keep that style for short headlines.

The simplest test: send the layout to your phone, hold it at arm's length and see whether you can read the headline within 2 seconds. How images are cropped in the profile grid is covered in [Instagram 3:4 profile grid: sizes, crops and safe zones](/en/blog/instagram-profile-grid-3-4/).

## Text over photos

A photo is the hardest background because it mixes light and dark areas. Part of a line might sit on a white wall and part on a dark jacket. Four reliable fixes:

- **Plan empty space.** Leave a calm area for text when you shoot: sky, a wall, a tabletop. This is the cleanest solution.
- **Gradient or darkening.** Add a black gradient at 40–60% opacity over the part of the image where the text sits. The photo stays visible and the text gets a stable background.
- **A solid panel.** Put a brand-colour rectangle behind the text. Contrast is then measured between the panel and the text.
- **Blur.** Lightly blurring the area behind the text removes fine detail, and letters stand out more clearly.

"Rescuing" text with a drop shadow usually looks cheap and does not help much at small sizes. When you measure contrast on a photo, take the lightest point of the background, not the average colour. More on text for Reels covers in [Instagram Reels cover: grid crop, text and niche templates](/en/blog/instagram-reels-cover/).

## Line length and spacing

Text is read thanks to layout as well as contrast. In a very long line the eye loses the start of the next one; in a very short one it keeps jumping. WCAG success criterion 1.4.8 (level AAA) asks for a way to keep blocks of text to no more than 80 characters wide. A common typographic benchmark is roughly 45–75 characters per line.

In practice:

- An article column on a website should not stretch across the whole screen; on desktop about 680–760 px is comfortable.
- Line spacing around 1.4–1.6 times the font size.
- Paragraphs of no more than 3–4 lines, especially on mobile.
- Align text to the left. Justified text on a phone creates large gaps between words.

## Colour-blind users

According to [MedlinePlus](https://medlineplus.gov/genetics/condition/color-vision-deficiency/), red-green colour vision deficiency affects about 1 in 12 males and 1 in 200 females in populations of Northern European ancestry, with lower rates in most other populations. Even so, any large audience will include such people.

Their biggest problem is information carried by colour alone. WCAG criterion 1.4.1 says exactly this: colour should not be the only way to convey meaning. Examples:

- Do not rely on "red price is old, green is new". Make the old price smaller and add the word "was".
- In charts, tell lines apart with markers or direct labels, not only colour.
- Show form errors with a text message, not just a red border.
- Avoid red and green side by side as "yes/no".

## Quick tools to check

| Task | Tool | What you get |
|---|---|---|
| Contrast of two colours | [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | Ratio and AA/AAA result |
| Contrast on a website | Colour picker in Chrome DevTools | Ratio right on the element |
| Colour vision simulation | Chrome DevTools, Rendering panel | Shows the page as seen with different deficiencies |
| Layouts | Contrast plugins in Figma and Canva | Checks at the design stage |
| Real conditions | Your own phone, in the sun | The most honest test |

A simple process: measure every "text + background" pair in your brand palette once, make a table of allowed pairs and build it into your design templates. After that you no longer need to measure each post.

## The most common mistakes

- White text on a bright brand colour (yellow, lime, pink).
- Small text over a photo with no panel or gradient.
- Light grey captions "for elegance".
- A whole paragraph on a single slide.
- A button colour that does not stand out from the elements around it.
- Designs approved on a big monitor only; nobody checks on a phone.

## Questions and answers

### Is WCAG mandatory for social media posts?

No. WCAG is a guideline for web content, not a requirement for posts. But its contrast ratios are a good minimum benchmark for any screen design, and they matter even more in posts, because images are displayed scaled down.

### If our brand colour fails the contrast check, do we have to change it?

Usually not. Keep the colour for backgrounds, accents or decoration and pick a dark or light colour for text that works with it. Sometimes a slightly darker "text version" of the colour is added and listed separately in the brand book.

### Do we need to check dark mode?

If your site or app supports a dark theme, yes: measure each pair separately. Pure white text on a dark background can tire the eyes, so a slightly softer light tone is often used, but contrast should still not drop below AA.

### How many font sizes should one post have?

Two or three: a headline, body text and, if needed, a small caption. More sizes break the hierarchy and the eye does not know what to read first.

## Conclusion

Readable design is a set of rules you can check with numbers: contrast of at least 4.5:1, sizes made for phones, a panel or gradient on photos, short lines and information that does not depend on colour alone. Check your palette and templates once, and every post after that will be readable by default. If your posts or website are not delivering the results you expect, book a free audit with Level Marketing and we will review design, content and advertising together.

## More on this topic

- [Profile picture and cover design: fitting a logo into a circle](/en/blog/profile-picture-and-cover-design/)
- [Visual identity: the minimum a small business needs](/en/blog/visual-identity-for-small-business/)
- [Instagram 3:4 profile grid: sizes, crops and safe zones](/en/blog/instagram-profile-grid-3-4/)
