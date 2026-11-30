---
title: Mobile-first indexing: how Google sees your site on a phone
description: Mobile-first indexing explained: Google indexes the mobile version of your site. What must match desktop, hidden content, tap targets, forms and call buttons.
date: 2026-11-30
slug: mobile-first-indexing
type: article
tags: mobile-first indexing, technical SEO, mobile UX, Google
key: mobile-first-indeksatsiya
rubric: target
---

Mobile-first indexing is the way Google works today: to index and rank a page it uses the version a smartphone receives, not the desktop one. If something is missing on the phone version, for Google it simply does not exist. For a business in Uzbekistan, where most visitors come from Instagram, Telegram and ads on a phone, this is also about leads: a page that is awkward on a phone loses applications before SEO even matters.

## What changed and what Google actually uses

Google switched to the mobile crawler gradually over several years. In October 2023 Google [announced that the move to mobile-first indexing was complete](https://developers.google.com/search/blog/2023/10/mobile-first-is-here), and in 2024 it said the remaining sites would also be crawled by the smartphone Googlebot. The [official mobile-first indexing guide](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) puts it simply: Google uses the mobile version of a site's content for indexing and ranking.

What follows from this in practice:

- The text, headings, images, links and structured data that Google evaluates are taken from the mobile page.
- A "light" mobile version with half of the text cut out ranks with that half only.
- Google recommends responsive design (one URL and the same HTML for all devices) as the easiest option to maintain. Separate m-dot sites still work but need careful setup.

If you are new to the basics, start with [what SEO is](/en/blog/what-is-seo/) and come back.

## Mobile and desktop: what must be the same

The core rule of mobile-first indexing is parity: the phone gets the same primary content as the desktop. Layout can differ, content should not.

| Element | What Google expects | Typical mistake on small-business sites |
|---|---|---|
| Main text | The same primary content on mobile | Builder template hides "long" text blocks on phones |
| Headings | Same H1–H3 meaning | Mobile shows a banner image instead of the H1 |
| Title and meta description | Equivalent on both versions | Separate mobile version with an empty or generic title |
| Images | Same quality, alt text and stable URLs | Tiny or missing images on mobile, alt text only on desktop |
| Structured data | Same markup on both versions | Schema added only to the desktop template |
| Internal links | Same links available | Mobile menu has 4 items, desktop has 15 |
| Lazy-loaded content | Loads without a click or swipe | Reviews or prices load only after "Show more" via script |

The last row deserves attention. Google's guide says primary content should not require user actions such as clicking or swiping to load, because Googlebot does not perform them. Content that is already in the page but visually folded is a different case.

## Hidden content: accordions yes, deletion no

Many owners believe that text inside tabs or accordions "does not count". Google's mobile-first guide explicitly suggests moving content into accordions or tabs to save space instead of removing it. So:

- **Fine:** a price list or FAQ inside an accordion that is present in the HTML when the page loads.
- **Risky:** a block that is fetched from the server only after the visitor taps a button.
- **Bad:** a block that is removed from the mobile template "to keep it short".

A quick rule: if you open the page source on a phone (or in the browser's mobile emulation) and the text is there, Google can read it.

## Mobile UX: buttons, forms and the phone number

Indexing is one half of the story. The other half is whether a person can act on the page. Here is where small-business sites lose most of their leads.

**Tap targets.** Accessibility guidelines set a floor: [WCAG 2.2 criterion 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) asks for targets of at least 24×24 CSS pixels, and the stricter 2.5.5 criterion uses 44×44. For the main buttons ("Call", "Book", "Send") aim for the larger size and keep space between them so a thumb does not hit the wrong one.

**Phone button.** The number must be a clickable `tel:` link, not an image and not plain text. Put it in the header or as a sticky bottom bar. A visitor from an ad should be able to call in one tap.

**Messenger buttons.** In Uzbekistan many people prefer to write in Telegram. A direct link to your account or bot next to the call button often converts better than a form.

**Forms.** On a phone every field costs completions. Keep only what the sales team really needs (name, phone, maybe one qualifying question — see [lead form questions](/en/blog/lead-form-questions/)). Use the phone keyboard for the number field, add the +998 prefix, and show a clear "Thank you, we will call within 30 minutes" message after sending.

**Popups.** A full-screen popup that covers the content on load irritates mobile users and hides the very thing they came for. Use a small banner or show the offer after scrolling.

## Illustrative example: a dental clinic site

*Illustrative example.* A dental clinic in Chilanzar runs Instagram ads to its site. In a month the site gets 2,000 visits, 90% from phones.

| Indicator | Before fixes | After fixes |
|---|---|---|
| Mobile visits | 1,800 | 1,800 |
| Conversion to lead (call, Telegram, form) | 1.2% | 2.8% |
| Leads from mobile | 22 | 50 |
| Ad budget | 6,000,000 soums | 6,000,000 soums |
| Cost per lead (all mobile) | ≈ 273,000 soums | 120,000 soums |

What was fixed: the phone number became a tap-to-call link in a sticky bar; the form shrank from 6 fields to 2; the price list, hidden from phones by the template, was returned in an accordion; the full-screen popup was removed. Nothing changed in the ads — the gain came from the page. The price list also started to show up for "implant price" queries in organic search, because Google could now see it in the mobile version.

## How to check it in practice

Google retired its separate Mobile-Friendly Test and the Mobile Usability report in December 2023, so the checks now look like this:

| What to check | Tool | What to look for |
|---|---|---|
| Which crawler visited the page | Google Search Console → URL Inspection | "Crawled as" should be the smartphone Googlebot; view the crawled page and its HTML |
| Is the content the same | URL Inspection screenshot vs desktop page | Missing blocks, prices, reviews |
| Speed and layout on mobile | PageSpeed Insights (mobile tab), Lighthouse | Mobile score, layout shifts, oversized images |
| Share of mobile traffic and leads | Yandex Metrica or GA4 device reports | Conversion on mobile vs desktop |
| Real behaviour | Yandex Metrica Webvisor session recordings | Where people tap, where they give up on the form |
| Real phone | Your own and an old budget Android on mobile data | Can you call, write and send a form in under 30 seconds |

The full walkthrough of the console is in our [Google Search Console guide](/en/blog/google-search-console-guide/). For the session recordings, see [how to set up Yandex Metrica](/en/blog/how-to-set-up-yandex-metrica/).

## Decision rules

- **More than half of the traffic is mobile?** Design and test the phone version first, then adapt to desktop.
- **The template hides blocks on phones?** Either show them or fold them into accordions. Never delete content from mobile only.
- **Choosing a site builder?** Pick one with a truly responsive layout, not a separate mobile editor where you have to duplicate content. More in [how to build a business website](/en/blog/how-to-build-a-business-website/).
- **Running ads to the page?** Treat mobile conversion as the main metric of the landing page; a 1-point rise in conversion often saves more than any bid tweak.
- **Form or messenger?** Offer both: a 2-field form and a Telegram button. Measure which one brings sales, not just clicks.

## Common mistakes and myths

- **"We have a mobile version, so we are fine."** Having one is not enough; it must contain the same content and work for real people.
- **"Hidden text in tabs is ignored."** Not according to Google's current guide, as long as it is in the page and loads without interaction.
- **"Desktop SEO is what matters for B2B."** Indexing is mobile for all sites, whatever the audience.
- **Phone number as an image.** It cannot be tapped and cannot be read as text.
- **Testing only on the owner's new iPhone on office Wi‑Fi.** Your customers may be on a three-year-old Android on mobile data.
- **Forgetting the lead after the form.** A fast page is useless if no one calls back; see [lead response time](/en/blog/lead-response-time/).

## Questions and answers

### Does mobile-first indexing mean desktop users don't matter?

No. It describes which version Google reads. Desktop visitors still convert, especially in B2B. But the content Google ranks comes from mobile, so the mobile version must be complete.

### Do I need a separate mobile site?

Usually not. Google recommends responsive design as the easiest pattern. A separate m-dot site doubles the work: titles, structured data, links and canonical tags must be kept in sync.

### How do I know if Google sees my mobile content?

Open URL Inspection in Search Console, test the live URL and look at the rendered HTML and screenshot. If a block is missing there, it is missing for Google.

### Is a mobile-friendly site a ranking boost by itself?

Google does not promise a fixed bonus. Think of it the other way: a bad mobile page loses content in the index and loses visitors on the page, and both cost you leads.

## Conclusion

Mobile-first indexing is not a setting you switch on; it is the default. Make the phone version complete, make calling and writing one tap away, and keep forms short. Then check it on real devices every time you change the template. If you want a second pair of eyes, Level Marketing's free audit includes a check of how your site works for visitors from phones and ads.

## More on this topic

- [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/)
- [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/)
- [Local SEO: ranking in local search and on maps](/en/blog/local-seo/)
