---
title: How to test if your website is mobile friendly: 4 ways
description: How to test if your website is mobile friendly: real phone test, Chrome device mode, Lighthouse, Search Console and a 12-point checklist with fixes.
date: 2026-12-27
slug: how-to-test-if-your-website-is-mobile-friendly
type: article
tags: responsive design, mobile website, SEO, Lighthouse, testing
key: adaptiv-dizayn-nima-va-uni-qanday-tekshirish
rubric: biznes
cohort: biz3
---

To test if your website is mobile friendly, open it on a real phone and complete the path to an enquiry, then check several widths in Chrome's device mode, run a Lighthouse report and look in Search Console at how Google sees the page. Responsive design means one page that reads and taps comfortably on any screen.

Note that Google's old Mobile-Friendly Test and the Mobile Usability report in Search Console [were retired from 1 December 2023](https://developers.google.com/search/blog/2023/04/page-experience-in-search). Mobile usability still matters.

## Why it matters

Google indexes sites mainly through their mobile version, as its [mobile-first indexing guide](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) explains. Many people arriving from ads also open the page on a phone. Tiny text, a button off the edge or a form hidden under the keyboard sends them away without enquiring.

## Way 1: a real phone

This is the most reliable check. Use at least two devices: an inexpensive Android with a small screen and an iPhone. Open the site on mobile data, not Wi-Fi, and walk the whole path from the home page to a sent form. Someone who knows the site may not notice the friction, so hand the phone to an acquaintance with the task "find the price and leave an enquiry" and watch without helping.

## Way 2: Chrome DevTools device mode

On a computer, open the site in Chrome, start the developer tools and click the device icon. Switch widths and preset phone models. The [official documentation](https://developer.chrome.com/docs/devtools/device-mode) calls it an approximation, since the processor and browser behaviour of a real device are not fully reproduced. It is a quick check, not a verdict.

## Way 3: a Lighthouse report

In the Lighthouse panel inside DevTools, generate a report with "Mobile" selected. It lists issues with speed, accessibility and SEO. Do not chase the score: read each warning and fix first what gets in a customer's way.

## Way 4: URL inspection in Search Console

If you have verified the site, check the page with the [URL Inspection tool](https://support.google.com/webmasters/answer/9012289). The live test gives a screenshot of what Google sees. Cut-off text, a missing button or a white screen means there is work to do.

## A 12-point checklist

| No. | What to look at | Healthy state |
|---|---|---|
| 1 | Sideways scrolling | none |
| 2 | Body text | readable without zoom |
| 3 | Menu | opens and closes |
| 4 | Buttons | tappable without misses |
| 5 | Phone number | tapping starts a call |
| 6 | Form fields | the right keyboard appears |
| 7 | Form submission | confirmation is shown |
| 8 | Images | stay within the screen |
| 9 | Tables | readable or scroll inside |
| 10 | Pop-ups | close button visible |
| 11 | Price and address | found within 2–3 scrolls |
| 12 | Landscape mode | layout holds |

## From Level Marketing's experience: ads are seen on phones

Level Marketing is a three-year-old marketing agency in Tashkent; over 30 brands trust us and we have managed more than $600,000 in Meta ad accounts. With lead forms, one lead in furniture and interiors has averaged $4.39, and in B2B and manufacturing $1.89.

At that price it hurts to lose a visitor to a cramped button. Our advice: before launching each new ad, tap its link on a phone and send the form all the way, then confirm the enquiry arrived where it should. It takes five minutes and protects the budget.

Give the check to one person and log each result with a date: which phone, which page, what broke. If ad enquiries drop later, that log shows quickly what changed on the page.

To find breaks between advert and page together, [book a free audit](/en/request/).

## Common faults and fixes

- **The page opens shrunken.** Usually the viewport meta tag is missing; width should equal the device width.
- **Sideways scroll.** A block or image has a fixed pixel width; set a maximum of 100 per cent.
- **Slow loading.** Large uncompressed images.
- **Awkward form.** The numeric keyboard is not set for phone fields, or too many fields are required.

Even with a site builder, do not rely on automatic adaptation. Options for making pages are covered in [building a website with AI](/en/blog/ai-website-builder-guide/).

## A bug report for your developer (template)

> Device: [model], browser: [name]. Page: [link]. What I did: filled in the form in "Prices". What happened: the "Send" button sat under the keyboard. Expected: the button stays visible. Screenshot attached.

A report like this is fixed much faster than "it does not work on my phone".

## Setting priorities (illustrative example)

You cannot fix everything at once, so sort findings by their effect on enquiries:

| Fault | Effect | When to fix |
|---|---|---|
| Form does not send | the enquiry is lost entirely | same day |
| Phone number not tappable | calling is harder | this week |
| Slow image | some people do not wait | this month |
| Footer decoration shifted | minor nuisance | later |

Suppose 200 people a day open the page on a phone and 4 per cent enquire, which is 8 enquiries. If a broken form cuts the rate to 2 per cent, 4 remain, about 120 fewer a month. The figures are illustrative, but they show why the form comes first. Take your own rate from analytics and compare the week before the fix with the week after.

## Questions and answers

### Responsive site or separate mobile site?

A responsive site has one address and one set of content that adapts to the screen. A separate mobile site means maintaining a second version.

### How often should I test?

The main path after every change, the full list monthly.

### Is a Lighthouse score of 100 required?

No. A page customers can use matters more.

### Should I test inside Instagram's browser?

Yes. A link tapped in a social app opens inside it, and forms sometimes behave differently there.

## Conclusion

Walk the customer's path on a real phone, find the rest with tools and repeat after updates.

## More on this topic

- [Build a website with AI: 3 routes and a pre-launch checklist](/en/blog/ai-website-builder-guide/)
- [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/)
- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
