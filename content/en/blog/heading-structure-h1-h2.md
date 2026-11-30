---
title: Heading structure H1–H3: page outline and common mistakes
description: What H1, H2 and H3 headings are, why one H1 per page is the sensible default, how to build a logical outline, site builder mistakes and how to check in a browser.
date: 2026-11-30
slug: heading-structure-h1-h2
type: article
tags: SEO, H1, headings, website
key: h1-sarlavha-tuzilmasi
rubric: target
---

Heading structure is the logical order of the `<h1>`–`<h6>` tags on a page: the H1 is the main topic, H2s are its sections and H3s are subsections inside a section. Think of it as a book's table of contents: people, search engines and screen readers all understand the page through it. Below: where the one-H1 rule comes from, how to build a proper outline, where site builders go wrong, and how to check it all in a browser in a minute.

## How headings work

HTML has six heading levels: `<h1>` is the most important, `<h6>` the least. The key point is that the tag signals meaning, not font size. Large text on screen may not be a heading, and vice versa.

Headings serve three readers:

- **People.** A customer scrolling the page on a phone finds what they need by headings: "Prices", "How to order", "Address".
- **Search engines.** According to [Google's documentation](https://developers.google.com/search/docs/appearance/title-link), besides `<title>`, Google looks at the main visible title on the page and `<h1>` when building the headline in results. If a page has several headings of similar size and no clear main one, Google may rewrite the title itself. More on titles in [Meta title explained](/en/blog/meta-title/).
- **Screen readers.** As [MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/Heading_Elements) notes, blind users often jump from heading to heading to understand a page, and screen readers can generate a list of all headings.

## The one-H1 rule: myth and reality

Plenty of SEO advice says "two H1s means a penalty". That is not true. Google's [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) says having headings in semantic order is great for screen readers, but from Google Search's point of view it does not matter if they are used out of order. It also says there is no ideal number of headings.

So why recommend one H1? Two reasons:

1. **Standards and usability.** MDN recommends one `<h1>` per page and not skipping levels: H1, then H2, then H3. That is clear for screen readers and for whoever edits the page later.
2. **A clear main topic.** One clear H1 tells the search engine more precisely what the page is about and reduces the chance the title gets rewritten.

Bottom line: one H1 is about clarity, not avoiding penalties. Fixing a second H1 is not urgent, but a missing H1, or the logo serving as the H1, is a mistake worth fixing.

## How to build a logical outline

A good outline is drafted before the page is written. First you set the main query (how to find it: [Keyword research](/en/blog/keyword-research/)), then the customer's questions become sections.

Illustrative example: an outline for a Tashkent clinic's "Dental implants" page:

| Level | Text | Why |
|---|---|---|
| H1 | Dental implants in Tashkent | Main query, same topic as the title |
| H2 | Who needs an implant and who should not get one | First question: "is this right for me?" |
| H2 | Implant treatment stages | Eases fear of the procedure |
| H3 | Consultation and 3D scan | Part of a stage |
| H3 | Placing the implant | Part of a stage |
| H3 | Fitting the crown | Part of a stage |
| H2 | Prices | The most sought-after section |
| H2 | Warranty and aftercare | Answers an objection |
| H2 | Questions | Short answers |
| H2 | Book a consultation | Lead form |

Note: "Prices" is an H2 because it is a standalone section. "Consultation" is an H3 because it sits inside "Stages". Each heading makes sense on its own: "Prices" is more useful than "Detailed information about us". Block order on a page is covered in [A landing page that converts](/en/blog/landing-page-that-converts/).

Rules:

- One H1, on the first screen, on the same topic as the title.
- H2s are standalone sections; each answers one customer question.
- H3s only inside an H2; do not use an H3 without an H2.
- Do not skip levels: don't jump from H1 straight to H3.
- A heading is short and meaningful — one idea.

## Site builder mistakes

In site builders and ready-made templates, headings are often set for design rather than meaning. The most common cases:

| Mistake | What it looks like | Fix |
|---|---|---|
| Logo as H1 | On every page H1 = company name | Make the logo a plain link, give the H1 to the page topic |
| Several H1s in a slider | Each slide's caption is an H1 | Make slide captions plain text or H2 |
| No H1 | The main headline is just large text | Change the block type to "H1" in the template |
| Heading for font size | "Call us!" as an H2 just to look big | Set size with CSS or builder settings |
| Headline in an image | The main headline is baked into a banner | Make it text placed over the image |
| H2/H3 in the footer | "Contacts", "Menu" as H2 on every page | Switch to plain text |
| Identical H1 | Every service page has H1 = "Our services" | A distinct H1 per page |

However the site was built (a builder, AI or a developer — compared in [How to build a business website](/en/blog/how-to-build-a-business-website/)), check the heading structure before launch.

## A worked example with numbers

Illustrative example. We checked a 20-page site for a renovation company:

| Problem | Pages | Time per page | Total |
|---|---|---|---|
| No H1 | 6 | 5 minutes | 30 minutes |
| Logo as H1 (template) | 20 | once in the template, 20 minutes | 20 minutes |
| Several H1s (slider) | 1 | 15 minutes | 15 minutes |
| Identical H1 on service pages | 8 | 10 minutes | 80 minutes |
| H3 without an H2 | 5 | 5 minutes | 25 minutes |

About 2.8 hours of work in total. On its own it does not guarantee higher rankings — headings are a small part of SEO (the big picture is in [What is SEO](/en/blog/what-is-seo/)). But the pages become clearer, and the next steps (copy, titles, internal links) get a clean foundation. Track the effect through impressions and clicks in Search Console over 4–8 weeks.

## How to check in a browser

No software needed:

1. **Page source.** Ctrl+U, then Ctrl+F and search for `<h1`. The number of matches is the number of H1s.
2. **Inspect element.** Right-click a heading → Inspect. You will see at once whether the large text is really an `h1`/`h2` or just a `div`.
3. **Outline via the console.** In Chrome press F12 → Console and paste: `document.querySelectorAll('h1,h2,h3').forEach(h => console.log(h.tagName, h.textContent.trim()))`. The whole outline prints out: level and text. You can copy it into Google Sheets and build a table per page.
4. **Mobile view.** Builders sometimes create separate blocks for mobile and desktop — if both have an H1, the code will contain two. Check in F12 device mode.

## Common mistakes and myths

- **"Two H1s get a Google penalty."** Per Google's guide, order does not matter for Search and there is no ideal number; the issue is clarity, not penalties.
- **"Repeat the keyword three times in the H1."** No, one natural phrase is enough. Repetition hurts readability.
- **"The more headings, the better."** Google's guide: if it feels like too many headings, it probably is.
- **Empty headings.** "About us" and "Our advantages" on every page tell the customer nothing.
- **Outlines matter for AI answers too.** A page split into clear sections makes it easier to extract the right answer — see [GEO: getting your business into ChatGPT and Google AI answers](/en/blog/geo-ai-search-visibility/).

## Questions and answers

### Should the H1 and title be the same?

Same topic, yes; word-for-word, not necessarily. The title is written short and clickable for the results page, the H1 clear and natural for the person on the page.

### Is a blog post's headline the H1?

Yes, on an article page the H1 is the article's name. On a listing page (the blog home), the H1 is "Blog" or the section name, and article names are H2s or plain links.

### Do I need H4–H6?

Almost never on a typical service page or article. If you need an H4, it is often a sign the page should be split in two.

### How long to wait after fixing headings?

The search engine needs to recrawl the page — days or weeks. For important pages you can request reindexing through URL inspection in Search Console.

## Conclusion

Heading structure is the page's table of contents. One clear H1, H2 sections that match customer questions and H3s only inside them make a page clear to both people and search engines. The work takes a few hours and can be checked right in the browser. If you want your headings, titles and descriptions reviewed together, book Level Marketing's free audit.

## More on this topic

- [Meta title explained: length in pixels and a formula that works](/en/blog/meta-title/)
- [Meta description explained: a formula with examples per page](/en/blog/meta-description/)
- [A landing page that converts: the structure, block by block](/en/blog/landing-page-that-converts/)
