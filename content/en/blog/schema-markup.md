---
title: Schema markup: structured data that still works in 2026
description: What schema markup is, when you need LocalBusiness, Organization, Product and Article, which Google rich results remain in 2026, and how to test your structured data.
date: 2026-11-30
slug: schema-markup
type: article
tags: schema.org, structured data, SEO, rich results, JSON-LD
key: schema-markup
rubric: target
---

Schema markup is structured data added to a page's code that tells search engines, in precise terms, what the page contains: this is a company with this address and these opening hours; this is a product with this price; this is an article by this author. It is based on the schema.org vocabulary, and both Google and Yandex understand it. Markup does not raise rankings on its own, but it makes a page eligible to appear in a richer form in search (a rich result). The important part: in 2026 that list has changed, and some old tricks no longer work.

## How structured data works

A person sees "Open 9:00–20:00" on a page and understands it. To a crawler it is just text. Markup repeats that information in a machine-readable form through properties such as `openingHours`, `telephone` and `address`.

Google supports three formats: JSON-LD, Microdata and RDFa; JSON-LD is the recommended one, because it sits in a separate `script` block and is easy to manage. The main rules of Google's policy ([Google: structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)):

- do not mark up content that is not visible to readers;
- structured data must be a true representation of the page content;
- misleading markup is forbidden; violations lead to a manual action, and the page loses eligibility for rich results;
- even correct markup does not guarantee a rich result will be shown.

Yandex also understands the schema.org vocabulary and simply skips types it does not support; to test, Yandex Webmaster offers a "Structured data validator" ([Yandex Webmaster: Schema.org](https://yandex.ru/support/webmaster/ru/schema-org/intro-schema-org)).

## What is left in Google in 2026

Over the past two years Google has simplified its results pages and removed rarely used features. In June 2025 it announced the phase-out of seven types (including course info, estimated salary and special announcements) ([Google Search Central blog, June 2025](https://developers.google.com/search/blog/2025/06/simplifying-search-results)), and another group followed in November ([November 2025](https://developers.google.com/search/blog/2025/11/update-on-our-efforts)). The most visible change for businesses: according to Google's documentation, **the FAQ rich result is no longer shown in Search as of 7 May 2026** ([Google: FAQPage documentation](https://developers.google.com/search/docs/appearance/structured-data/faqpage)).

Among the types still listed as supported in Google's search gallery, these matter most to a business ([Google: search gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)):

| Type | Who needs it | What it does |
|---|---|---|
| Organization | Any company | Logo, official details, brand understanding |
| Local business | Office, clinic, shop, restaurant | Hours, address, phone — for knowledge panel and maps |
| Product | Online store | Price, availability, reviews in the snippet |
| Article | Blog, news | Headline, date, author, image |
| Breadcrumb | Site with sections | Where the page sits in the structure |
| Event | Events, workshops | Date and venue |
| Video | Pages with video | Eligibility for video results |
| Review snippet | Sites reviewing others | Stars (with limits) |

**An important limit on stars:** if the business being reviewed controls the reviews about itself (posting them on its own site, even through a Google or Facebook widget), pages with LocalBusiness or Organization markup are not eligible for star snippets ([Google: Review snippet](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)). In other words, a clinic will not get stars in search by giving itself five stars on its own site. The right place for reviews is covered in [Google Business Profile: how to add your company to Google Maps](/en/blog/google-business-profile-guide/).

## LocalBusiness: the minimum set for a business

According to Google's documentation, LocalBusiness has only two required properties: `name` and `address`. Recommended ones include `telephone`, `url`, `geo`, `openingHoursSpecification`, `priceRange` and others ([Google: Local business](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

| Property | Sample value | Check |
|---|---|---|
| `@type` | `Dentist` (a more specific LocalBusiness subtype) | The closest type on schema.org |
| `name` | Clinic name | Same as on the site and Google profile |
| `address` | Street, Tashkent, postcode, `UZ` | Matches the address on maps |
| `telephone` | `+998 71 000-00-00` (illustrative) | Matches the number on the site |
| `openingHoursSpecification` | Mon–Sat, 9:00–20:00 | Update for public holidays |
| `geo` | Latitude and longitude | Matches the map pin |
| `url`, `logo`, `sameAs` | Site, logo, Instagram and Telegram links | Working links |

The core rule: the name, address and phone number on the site, in Google's profile, on Yandex Maps and in the markup must all match. Conflicting data confuses search systems.

## Worked example: a dental clinic and an online store

*Illustrative example.* A dental clinic in Tashkent has a 12-page site: home, 8 services, prices, doctors and contacts. The site's SEO plugin had added FAQPage to every page and AggregateRating based on the clinic's own reviews, while there was no LocalBusiness markup at all.

| Problem | What was done | Approx. time |
|---|---|---|
| FAQPage on 12 pages, questions not visible on the page | Removed the invisible markup | 1 hour |
| AggregateRating from own reviews | Removed; reviews collected on the Google profile | 30 minutes |
| No LocalBusiness | Added `Dentist` to home and contacts | 2 hours |
| No Organization | Added with logo and `sameAs` | 30 minutes |
| Articles without dates | Article markup plus a visible date | 1 hour |

Five hours of work in total. Errors in the Rich Results Test fell from 14 to 0. To be honest: this clean-up does not guarantee traffic by itself — it removes the risk of a manual action and gives Google accurate data about the clinic.

The second case is a home appliance store with 300 products. Here Product markup brings the most value: price (`price`, `priceCurrency: UZS`), availability and visible reviews. *Illustrative maths:* with 20,000 impressions a month and a 2% CTR you get 400 clicks; if CTR rises to 2.5%, that becomes 500 clicks — 100 extra visits without paying for ads. But the lift is not guaranteed; track it in Search Console for 2–3 months.

## How to test it

- **Rich Results Test** (search.google.com/test/rich-results): whether the page is eligible for Google rich results, plus errors and warnings.
- **Schema Markup Validator** (validator.schema.org): a general schema.org syntax check, including types Google does not use.
- **Yandex Webmaster → Structured data validator:** what Yandex sees.
- **Search Console:** rich result reports (for example products and breadcrumbs) — how many pages are valid and how many have errors; the "Manual actions" section should be empty.
- **Google Sheets:** page type → required markup → status; update monthly.

If your sitemap and robots.txt are wrong, markup will not help: a crawler that never reaches a page never reads its markup either — see [XML sitemap: what to include and how to submit it](/en/blog/xml-sitemap/).

## Decision rules

- Every site: Organization (on the home page) plus LocalBusiness if you have a physical address.
- Stores: Product on every product page, with the price matching the price on the page.
- Blogs: Article with a visible date and author.
- FAQPage: do not expect a special look in Google; if the Q&A block helps people, keep it on the page.
- Never: invisible content, invented ratings, prices that are not on the page.

Clear structured data also helps visibility in AI answers, but there the content itself decides; more in [GEO: getting your business into ChatGPT and Google AI answers](/en/blog/geo-ai-search-visibility/) and [Google AI Mode and AI Overviews: what changes for business sites](/en/blog/google-ai-mode-for-business/).

## Myths

- **"Markup is a ranking factor."** Google uses it to understand and display pages; do not expect a direct ranking boost.
- **"FAQ markup makes the snippet bigger."** Since 2026, Google no longer shows that feature.
- **"More types is better."** Marking up what is not on the page breaks the policies.
- **"Let's add stars from our own reviews."** For LocalBusiness and Organization this is not eligible.

## Questions and answers

### Can I add markup without a developer?

Yes. Many CMSs and site builders have SEO plugins or dedicated fields, and you can also paste a JSON-LD block by hand. Test with the Rich Results Test after every change. For the bigger SEO picture, see [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/).

### Should I delete old FAQ markup?

It no longer produces a special result in Google. If the questions are visible on the page and accurate, the markup does no harm; if a plugin marked up invisible questions, remove it.

### When will I see the result?

After Google recrawls the page and processes the data. There is no guaranteed timeline; you can request reindexing through URL Inspection.

### Can one page have several types?

Yes — for example Organization and LocalBusiness on the home page, Product and Breadcrumb on a product page. What matters is that each type matches the visible content of the page.

## Conclusion

Schema markup is a way to state the facts about your site to search engines precisely. In 2026 its value lies in Organization, LocalBusiness, Product, Article and the other supported types, while FAQ snippets and self-awarded stars no longer work. Honest markup of visible content and regular testing are the core rules. If you would like us to review your site's structured data, request a free audit from Level Marketing.

## More on this topic

- [Google Business Profile: how to add your company to Google Maps](/en/blog/google-business-profile-guide/)
- [Robots.txt guide: syntax, dangerous mistakes and testing](/en/blog/robots-txt-guide/)
- [GEO: getting your business into ChatGPT and Google AI answers](/en/blog/geo-ai-search-visibility/)
