---
title: Image alt text: how to write it for your site and Instagram
description: What alt text is and why it matters: accessibility, Google image search, a writing formula, file names, product photos and the alt text feature on Instagram.
date: 2026-11-30
slug: alt-text
type: article
tags: alt text, image SEO, website optimisation, Instagram, accessibility
key: alt-matn
rubric: target
---

Alt text (alternative text) is a short written description of an image, placed in the `alt` attribute in the page code. Screen readers read it aloud, browsers show it when the image fails to load, and search engines use it to understand what the picture shows. For a business site this small field does two jobs: it makes pages usable for everyone, and it helps images bring extra traffic from Google image search.

## How alt text works

In the code an image looks roughly like this: `<img src="grey-3-seater-sofa.jpg" alt="Grey three-seater sofa with fabric upholstery">`. A regular visitor never sees the description, but it kicks in in three situations:

- **Accessibility.** A visually impaired person reads the page with a screen reader. Without alt, the software reads the file name or just "image", and the meaning is lost.
- **Slow connection or error.** If the image does not load, the alt text appears in its place.
- **Search engines.** Google's [image SEO best practices](https://developers.google.com/search/docs/appearance/google-images) call alt text the most important attribute for giving more information about an image. Google uses it together with computer vision and the page's content. If the image is a link, its alt text also works as the link's anchor text.

So alt text is not "a place to put keywords". It is a translation of the image for the person and the robot who cannot see it. For the wider picture of how a site ranks, see [what is SEO](/en/blog/what-is-seo/).

## How to write good alt text

A simple rule: describe the picture as if you were telling a friend about it on the phone. They cannot see it, but they need to understand what the page is about.

**Formula:** what it is + a key detail (colour, material, size, place) + context, if the page needs it.

Here are the options, following the logic of Google's own examples (the examples are ours):

| Option | Verdict | Why |
|---|---|---|
| No alt | Bad | Neither robot nor person knows what the image shows |
| `alt="sofa sofas sofa Tashkent cheap sofa"` | Bad | A keyword list, which Google may treat as spam |
| `alt="sofa"` | So-so | Correct, but tells one sofa from no other |
| `alt="Grey three-seater velour sofa with wooden legs"` | Good | Specific, useful and on-topic for the page |

Google is explicit about keyword stuffing: it creates a negative user experience and may cause the site to be seen as spam.

### Which images need which alt

A summary of the [W3C alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/):

- **Decorative images** (background patterns, dividers, icons that carry no meaning) get an empty alt: `alt=""`, so screen readers skip them.
- **Functional images** (an image that is a link or button, such as a Telegram logo linking to your chat) describe the action: "Message us on Telegram".
- **Images of text** (a banner with promo terms): if that text is not elsewhere on the page, put it in the alt.
- **Complex images** (charts, a screenshot of a price table): a short alt, with the full information in the page text.

### Length

There is no hard limit. A practical rule is one sentence of roughly 5–15 words. If you need a long description, it belongs in a caption or the body text, not the alt. There is no need to start with "image of" or "photo of", because the screen reader already announces that it is an image.

## File names and surrounding text

Alt text does not work alone. According to Google's guide, the file name also gives "very light clues" about the subject: a short descriptive name such as `my-new-black-kitten.jpg` beats `IMG00023.JPG`. Non-Latin characters must follow URL encoding rules, so for Uzbek and Russian products it is simplest to name files in Latin letters with hyphens: `white-kids-bed.jpg`.

Google also takes the subject from the text around the image: headings, captions and nearby paragraphs. So place images on pages about the same topic, close to relevant text. If the same image appears in several places on the site, use the same URL each time.

On Uzbek and Russian pages the alt text should be in the page's language. For how search treats Latin and Cyrillic, see [Uzbek search: Latin, Cyrillic and Russian-language queries](/en/blog/uzbek-search-latin-cyrillic/).

## Alt text for product photos

An online store has many images that look alike. Here alt text has to tell products apart.

**Illustrative example.** A Tashkent furniture store's site has 120 products with 4–6 photos each, about 600 images in total. All of them have `alt="furniture"` or no alt at all. A fix plan:

- **1.** Main photo on the product page: "model + type + colour + material", for example "Oslo grey three-seater sofa, velour".
- **2.** Extra photos describe the angle or detail: "Oslo sofa, side view", "Oslo sofa wooden leg, close-up".
- **3.** Interior photo: "Oslo sofa in a bright living room".
- **4.** Template: have the CMS fill alt automatically from the name and colour fields, then check the 30 key products by hand.

Time estimate (illustrative): 2–3 hours to set up the template and about 2 more hours for the 30 key products. In one working day the whole catalogue gets alt text. After 2–3 months you can compare image search clicks in Search Console; how to do that is below.

AI-generated product photos need the same descriptions: [AI product photos: a catalogue without a studio](/en/blog/ai-product-photos/). On marketplaces, photo and description rules are set by the platform itself: [Uzum Market product listings with AI](/en/blog/ai-product-listing-uzum/).

## Alt text on Instagram

Instagram has alt text too. According to the [Instagram Help Center](https://help.instagram.com/503708446705527), when you publish a post you can open Advanced settings after the filter step and choose the option to write alt text. If you do not write it, Instagram generates an automatic description using object recognition, which you can replace with your own. Menu names change between app versions, so check the current path in the Help Center.

Practical rules for a business account:

- Automatic descriptions are often generic, like "1 person, indoor". For product posts write your own: "Red satin dress with long sleeves, on a mannequin".
- In a carousel you can describe each image, not just the first.
- Do not turn alt text into a hashtag or keyword list. It should describe the picture.
- If the image contains text (a price, promo terms), repeat that text in the alt, because a screen reader cannot "read" the picture.

There is no official confirmation that alt text directly increases reach on Instagram. Treat it as part of accessibility and content description, not as a reach hack.

## How to check it in practice

| Tool | What you see |
|---|---|
| Browser (right click → Inspect) | Whether each image has an `alt` attribute and what it says |
| PageSpeed Insights, Accessibility section | Images missing an alt attribute |
| Google Search Console, Performance report, search type "Image" | Impressions and clicks from image search |
| Yandex Webmaster | Page indexing and search queries |
| Google Sheets | An "image URL, page, alt, status" table for the audit |

For a walkthrough of Search Console, see [Google Search Console guide for business owners](/en/blog/google-search-console-guide/).

### Decision rules

- Does the image carry information? Yes: a meaningful alt. No (decoration): `alt=""`.
- Is the image a link or button? The alt states the action or destination.
- Does the image contain text that is not on the page? Put that text in the alt.
- Read the alt out loud. If it sounds like a normal sentence, good; if it sounds like a keyword list, rewrite it.

## Common mistakes and myths

- **"Alt is where keywords go."** No. A keyword is fine if it fits naturally; stuffing hurts.
- **The same alt on every image.** "Our product" on 40 product pages is almost the same as having none.
- **Long descriptions for decorative images.** Screen reader users have to sit through every line and background.
- **The site builder uses the file name.** Alt text like "IMG_4587" is common on builder sites. Check for it when you accept a new site: [How to build a business website](/en/blog/how-to-build-a-business-website/).
- **"Alt text will put the site at the top."** Alt is one signal among many. It does not replace page content, speed or links.

## Questions and answers

### Is alt text the same as the title attribute?

No. `title` is the tooltip that appears on mouse hover; few people see it and screen readers do not always read it. The main description goes in `alt`.

### What alt should a logo have?

The company name: "Level Marketing". If the logo links to the home page, "Level Marketing home page" works. Adding the word "logo" is not necessary.

### Which language should alt text be in?

The page's language. On a three-language site, each language version describes its images in that language.

### What should we do with 1,000 old images?

Not everything at once. Start with pages that bring traffic and your key products, then cover the rest with a template. Setting `alt=""` on decorative images is part of the job too.

## Conclusion

Alt text is a small, free opportunity: the site becomes usable for visually impaired people, search engines understand your images better, and product photos can earn extra traffic from image search. The formula is simple: what, what kind, where, with no keyword lists. If you want to know the state of your site's images and SEO and where to start, book a free audit with Level Marketing.

## More on this topic

- [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [AI product photos: a catalogue without a studio](/en/blog/ai-product-photos/)
