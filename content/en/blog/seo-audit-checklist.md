---
title: SEO audit checklist: a step-by-step guide for small business
description: A step-by-step SEO audit for a small website: indexing, technical, on-page, content, links and local search, with a table of checks, tools and priorities.
date: 2026-12-01
slug: seo-audit-checklist
type: article
tags: seo, seo audit, checklist, search console
key: seo-audit-chek-list
rubric: target
---

An SEO audit is often pictured as an 80-page report with hundreds of "errors". For a clinic, learning centre or shop site with 20–200 pages, that's overkill: about twenty checks you can run in a day or two with free tools deliver 90% of the result. This article gives the audit order from most critical to least, a table of checks with tools and priorities, and how to turn the findings into a work plan.

## Why order matters more than the number of checks

The audit runs top-down on a simple logic: if a page isn't indexed, its title doesn't matter; if the title is poor, the number of links pointing to it doesn't matter much. So the steps go like this:

- **1. Indexing:** does the search engine see the pages that matter?
- **2. Technical:** speed, mobile version, redirects, duplicates.
- **3. On-page:** titles, headings, descriptions, structure.
- **4. Content:** does the site answer what customers search for?
- **5. Links:** internal and external.
- **6. Local search:** maps, reviews, business details.

Give every finding a priority: **P1** blocks indexing or loses enquiries right now; **P2** noticeably affects rankings; **P3** is an improvement for when you have time.

## What to prepare before the audit

- Access to [Google Search Console](/en/blog/google-search-console-guide/) and Yandex Webmaster. If the site isn't added yet, add it; data starts building up within a few days.
- Access to Yandex Metrica or GA4, to see which pages bring enquiries.
- A list of 10–20 main queries: services, categories, brand.
- A crawler to scan the site; the free version of any popular SEO crawler is usually enough for a small site.

## Step 1. Indexing

The most expensive mistakes live here. The classic case: after a redesign the developer leaves an indexing block in place and the site gets no traffic for a month.

- The Page indexing report in Search Console: how many pages are indexed and why the rest are excluded. The causes are covered in [Website indexing: why a page is not in Google](/en/blog/website-indexing/).
- The robots.txt file: are important sections, CSS or JS blocked? Typical dangerous mistakes are covered in [Robots.txt guide: syntax, dangerous mistakes and testing](/en/blog/robots-txt-guide/).
- A noindex meta tag on working pages.
- sitemap.xml: does it exist, has it been submitted, does it contain redirects or blocked pages?
- Compare the number of pages in the sitemap with the number indexed. A big gap is a signal to dig deeper.

## Step 2. Technical

- **Speed and Core Web Vitals.** According to [web.dev](https://web.dev/articles/vitals), good values are LCP up to 2.5 seconds, INP up to 200 ms and CLS up to 0.1, measured at the 75th percentile of visits. Check the Search Console report and PageSpeed Insights for 3–5 key pages.
- **Mobile version.** Google indexes the mobile version of a site, so everything important must be on the phone version too.
- **HTTPS and one site version.** http, https, with and without www should all 301-redirect to one version.
- **404 errors and redirect chains.** Especially links from the menu and ads that point to deleted pages.
- **Duplicates.** Pages with parameters, filters, print versions. Fix with canonical or by excluding them from indexing.
- **Language versions.** If the site has several languages, check hreflang; see [Multilingual website and hreflang: Uzbek, Russian, English](/en/blog/multilingual-website-hreflang/).

## Step 3. On-page

- **Title:** unique, with the main query and a clear benefit; more in [Meta title explained: length in pixels and a formula that works](/en/blog/meta-title/).
- **Description:** unique, with an offer and a call to action.
- **One H1** and a logical H2–H3 structure.
- **URLs:** readable and short.
- **Alt text** on meaningful images.
- **Structured data:** Organization, LocalBusiness, FAQ where it fits; test it with Google's Rich Results Test.

## Step 4. Content

This is usually where most of the money is found. The question isn't "how much text" but "is there a page for every kind of demand".

- Is there a separate page for every service or category people search for? A single "Services" page with a list of 15 items ranks for none of them.
- Do pages show prices or at least a "from" range, timelines, guarantees and answers to common questions?
- Are there empty or near-identical pages, such as templated city pages? How to do those properly is covered in [City landing pages: local SEO without doorway pages](/en/blog/city-landing-pages/).
- Is it clear who is behind the site: team, address, company details, reviews?

## Step 5. Links

- **Internal:** important pages are linked from the menu and the text; there are no orphan pages without a single incoming link.
- **External:** where links to the site come from, and whether there are bulk paid links from junk sites. How to earn links safely: [Backlinks explained: what counts and how to earn them safely](/en/blog/backlinks-explained/).
- **Broken outgoing links** to partners and sources.

## Step 6. Local search

- Google and Yandex Maps listings exist, are verified and use the right categories.
- Name, address and phone match across the site, maps and social media.
- Reviews: number, freshness, replies to negative ones.
- The site has a contact page with a map and opening hours.

## Checks table: tools and priority

| Check | Tool | Priority |
|---|---|---|
| Key pages are indexed | Search Console, Webmaster | P1 |
| No noindex or robots.txt blocks on working sections | Crawler, robots.txt | P1 |
| Lead form and phone work on mobile | Manual check | P1 |
| One site version (https, www) | Browser, crawler | P1 |
| sitemap.xml is current and submitted | Search Console, Webmaster | P2 |
| Core Web Vitals in the green | Search Console, PageSpeed Insights | P2 |
| Unique titles and descriptions | Crawler | P2 |
| A separate page for each service | Query list + site structure | P2 |
| No duplicates or redirect chains | Crawler | P2 |
| Map listings and matching details | Google and Yandex Maps | P2 |
| One H1, logical H2–H3 | Crawler | P3 |
| Alt text and structured data | Crawler, Rich Results Test | P3 |
| External link profile | Search Console (Links report) | P3 |

## Illustrative example: auditing a dental clinic site

Illustrative example. A dental clinic site with 45 pages gets about 400 search visits and 5 enquiries from search a month.

What the audit found:

- **P1:** the "Services" section (18 pages) was blocked in robots.txt after moving to a new CMS; on mobile, a banner covered the "Book" button.
- **P2:** 30 pages shared the same title, "Dentistry — home"; implants and braces were described on one page; mobile LCP was 4.8 seconds because of a huge photo.
- **P3:** no alt text, no LocalBusiness structured data.

The plan: P1 fixed in a day, P2 in three weeks, P3 along the way. Say that three months later traffic grew to 1,100 visits and search enquiries to 19 a month. At an assumed average of 1,500,000 soums of revenue from a patient's first visit, that's about 28.5 million soums a month against 7.5 million before the audit. The numbers are illustrative, but the ratio is telling: the biggest gain came from one line in robots.txt, not from hundreds of "improvements".

## How often to audit

| Situation | Frequency |
|---|---|
| Stable site with no changes | Full audit every 6–12 months |
| Monthly check | Indexing, errors, Core Web Vitals, search enquiries: 30 minutes |
| Redesign, new CMS or new domain | Audit before launch and right after |
| Sudden traffic drop | Unscheduled audit the same day |

## Questions and answers

### Can I do an SEO audit myself, without an agency?

Steps 1, 3 and 6, yes, with Search Console, Webmaster and this checklist. Technical checks and content conclusions take experience: the point is not only to find a problem but to understand which ones actually affect enquiries.

### How long does an audit of a small site take?

For a site with 20–200 pages, usually 1–3 working days. Most of the time goes not into finding errors but into prioritising them and planning the fixes.

### What if there are hundreds of errors?

Don't panic. Crawlers show hundreds of similar warnings that are often fixed by one change in a template. Group findings by cause, not by page.

### How soon will results show after the fixes?

P1 fixes (indexing) can pay off within 2–6 weeks after recrawling. Content and link improvements take 3–6 months.

## Conclusion

A good SEO audit is not a thick report but a short list of problems sorted by their impact on enquiries. Go top-down: indexing, technical, on-page, content, links, local search, and fix P1 first. If you'd like specialists to run this checklist on your site, order a free audit from Level Marketing.

## More on this topic

- [On-page SEO checklist: 25 points for a service page](/en/blog/on-page-seo-checklist/)
- [Website indexing: why a page is not in Google](/en/blog/website-indexing/)
- [Marketing audit: a checklist to find where your money leaks](/en/blog/marketing-audit-checklist/)
