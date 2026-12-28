---
title: Joomla CMS explained: what to do with an old Joomla site
description: What Joomla is, which versions are supported as of December 2026, a decision table for an old Joomla site, questions for a developer and an SEO checklist.
date: 2026-12-13
slug: joomla-for-business
type: article
tags: Joomla, CMS, website, SEO, site migration
key: joomla-biznes-uchun
rubric: biznes
---

Joomla is a free, open-source content management system (CMS) used to run company sites, catalogues and multilingual websites without writing code from scratch. It is downloaded from joomla.org and has no licence fee. As of December 2026 the current version is Joomla 6.2. The real costs are hosting, design and the specialist who maintains it, not the software.

This guide serves two readers: an owner choosing a platform for a new site, and an owner whose site is "already on Joomla" and who does not know what to do with it. It ends with questions to put to a developer and an SEO checklist.

## What Joomla is and who makes it

Joomla is developed by a community; the official site is joomla.org and the organisation behind it is Open Source Matters. The software is installed on your own hosting, so the site and its data sit on your server.

The official benefits list names search-engine-friendly structure, mobile friendliness, multilingual support, user permission levels and extensibility. The official list does not mention built-in artificial intelligence. If you need AI, prepare texts and translations separately in ChatGPT, Claude or Gemini and paste them into the site; third-party Joomla extensions with AI may exist, but each one has to be checked on its own.

## Which Joomla versions are supported (December 2026)

This is the key question for the owner of an old site. According to official documents:

| Version | Status (December 2026) | What it means |
|---|---|---|
| Joomla 6.2 | current | released 13 October 2026, updates keep coming |
| Joomla 5.4 | "legacy" (older but supported) | regular bug fixes ended 13 October 2026, security fixes continue until 12 October 2027 |
| Joomla 4.4 | archived | marked as archived in the manual; project documentation says support ended in October 2025 |
| Joomla 3.x and older | no updates | security holes are not patched |

Sources: the [Joomla roadmap](https://developer.joomla.org/roadmap.html) and the [developer manual](https://manual.joomla.org/docs/get-started/technical-requirements/). Check the exact dates on those pages before you plan.

Another sign of a living project: on 1 December 2026 Joomla published the 6.2.2 and 5.4.12 security release and asked sites to update immediately ([joomla.org release news](https://www.joomla.org/announcements/release-news.html)). A site that skips such releases stays exposed.

## Joomla download: where from, and what hosting must offer

Download only from downloads.joomla.org. Sites offering "free premium templates" and cracked archives are a common way to infect a website.

Requirements for Joomla 6.x on the official page: PHP 8.3 at minimum (8.4 recommended); MySQL 8.0.13 or newer, MariaDB 10.6 or newer, or PostgreSQL 14; a PHP memory limit of at least 256 MB. If your hosting plan is stuck on an old PHP, Joomla 6 will not run. Ask this before buying hosting; the difference between a domain and hosting is covered in [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/).

## What Joomla does well

- **Multilingual sites.** Uzbek, Russian and English versions can be managed from one panel; language management is part of the core, whereas other CMSs often add it through a plugin. On connecting the language versions: [Multilingual website and hreflang: Uzbek, Russian, English](/en/blog/multilingual-website-hreflang/).
- **Permission levels.** An editor changes only their own section, a director sees everything. Useful when a team works on content.
- **Complex structures.** Categories, custom fields and catalogues are handled with extensions.

The honest flip side: the Joomla ecosystem is smaller than WordPress. There are fewer templates and extensions, finding "your" developer is harder, and some extensions stop being updated. An abandoned extension puts the whole site at risk, which is why joomla.org keeps a separate "Vulnerable Extensions List"; compare everything you have installed against it.

For other routes see [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/) and [Tilda AI explained: limits and price](/en/blog/tilda-ai-for-business/).

## Joomla templates: what to check

A search for "joomla templates" returns thousands of options. Selection criteria:

| Criterion | What to check |
|---|---|
| Updates | date of the last update, whether Joomla 6 compatibility is stated |
| Mobile | open the demo on a phone, not just look at a screenshot |
| Speed | run the demo through PageSpeed |
| Licence | who sells it, on what terms, how long updates last |
| Fonts | Uzbek letters (o‘, g‘, sh, ch) display without distortion |

The last row is the one people forget: if Uzbek letters break in headings, the template is not usable. On how speed affects leads: [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/).

## From Level Marketing's experience: the site is where ad clicks land

Level Marketing is a marketing agency in Tashkent, three years in business, with 25+ specialists (targeting, SMM, video, analytics), more than 200 projects and over $700,000 of ad budgets managed in Meta ad accounts.

One rule follows from those numbers for a site owner: ad budget ends up on a page. Our process has six steps: brief and point A, strategy, content, launch, optimisation, report and point B. An old Joomla site is part of point A: does the page open, does the enquiry form work, does the enquiry reach sales. If the form throws an error or the page loads slowly on a phone, the ad money is wasted.

So the advice: put the enquiry form and the main pages first in any update or migration plan, and only then start advertising or SEO work. We reply to a lead within 30 minutes, but if the enquiry never leaves the site there is nobody to answer. We present the report in person once a month at the client's office, and specialists' bonuses depend on the client renewing. Treat the site the same way: check it before the campaign, not after.

Averages across our ad accounts (lead-form ads):

| Niche | Average cost per lead |
|---|---|
| Education | $1.59 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |

These are ad numbers, not sales. How many visitors your site loses today can be seen in a free audit: [leave a request](/en/request/).

## An old Joomla site: update, migrate or rebuild

Decide with a chain of questions. First find the version, at the bottom of the admin panel or under System Information.

| Situation | Recommendation | Why |
|---|---|---|
| Joomla 5.4 or 6.x, extensions current | keep updating | everything works, just follow releases |
| Joomla 4.4, extensions compatible with 5/6 | move up to 5.4 or 6.2 | 4.4 is archived, no security fixes |
| Joomla 3.x or 2.5 | do not jump directly; new site plus content migration | many extensions are incompatible |
| Design 5+ years old, extensions abandoned | rebuild | the update cost approaches the cost of a new site |
| Only 5–10 pages and a form | a site builder is an option | cheaper to maintain |

### Illustrative example: a 120-page site

The numbers below are an illustrative example, not a real client. The site has 120 URLs. In Search Console, 38 pages got traffic over the last year and 12 brought enquiries. Decision: move the 38 pages to the new site, rewrite those 12, and merge or remove the other 82 with a 301 redirect to the relevant section. The redirect table is simple: old URL, new URL. A site moved without it usually loses its search positions.

After a migration, check indexing: [Website indexing: why a page is not in Google](/en/blog/website-indexing/) and [Robots.txt guide: syntax, dangerous mistakes and testing](/en/blog/robots-txt-guide/). For budget orientation: [Website cost in Uzbekistan: landing page, corporate site, store](/en/blog/website-cost/).

## Joomla login: the admin panel and security

By default the admin panel opens at your site address plus /administrator, which is exactly why bots attack that address. Protective measures:

- use a long, unique password; check the two-step verification options in your version's settings;
- avoid a shared "admin" login, give every employee a separate account;
- delete a leaver's account at once;
- take a backup (files and database) every month and keep it elsewhere;
- do not postpone security releases.

One more point: make sure the domain and hosting are registered to the company. If the account sits on a developer's personal email, you lose access when they leave.

## 10 questions for the developer

1. Which Joomla and PHP versions does the site run now?
2. Which extensions are installed, and when was each last updated?
3. Where is the backup and when was it last restored?
4. Is a test copy (staging) made before updating?
5. Will there be a table of old and new URLs, and who checks the 301 redirects?
6. Is the enquiry form tested after the update?
7. Whose names are the admin accounts under?
8. Whose account holds the hosting and the domain?
9. Is documentation handed over when the work ends?
10. Who installs security releases, and within what time?

## SEO checklist for Joomla

| Setting | What to do |
|---|---|
| SEF URLs | "Search Engine Friendly URLs" on, readable links (/services/...) |
| URL rewriting | mod_rewrite (Apache) or an equivalent enabled on the server |
| Title and description | a unique title and meta description for each page |
| Languages and hreflang | each language version has its own page, versions are linked |
| Sitemap | sitemap.xml exists and is submitted to Search Console |
| robots.txt | admin closed, needed pages open |
| Images | small file size, alt text written |
| Canonical URL | one page does not open at several addresses |

For a full review: [SEO audit checklist: a step-by-step guide for small business](/en/blog/seo-audit-checklist/).

## Joomla or WordPress

Short answer: for a small business site a site builder is often enough. If you need a CMS, Joomla fits projects with several languages and different access levels. If finding developers, templates and plugins matters, WordPress is easier because of its larger ecosystem. Whichever you pick, someone must update it regularly. On WordPress: [WordPress AI explained: WordPress.com, Jetpack AI and 7.0](/en/blog/wordpress-ai-for-business/).

## Questions and answers

### Is Joomla free?

The software itself is free and open source (joomla.org). You pay for hosting, a domain, a premium template or extension, and specialist work.

### Is Joomla still updated?

Yes. As of December 2026 the current version is Joomla 6.2, and a security release came out on 1 December 2026. Check exact dates on the official roadmap.

### Can an old Joomla site be hacked?

An unpatched CMS and outdated extensions are the most common cause. Timely security releases, backups and removing unused extensions reduce the risk but do not guarantee safety.

### Can I use AI with Joomla?

The official feature list does not mention built-in AI. Texts, translations and meta descriptions can be drafted in ChatGPT, Claude or Gemini, checked by you and then published. Read the privacy terms before sending customer data to any AI.

## Conclusion

Joomla is a free and serious CMS, but it does not update itself. The essentials: know your version, install security releases, keep backups and make sure the enquiry form works. If you cannot decide what to do with an old site, leave a request for Level Marketing's free audit and we will look at the site and the enquiry path together.

## More on this topic

- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [Tilda AI explained: limits and price](/en/blog/tilda-ai-for-business/)
- [WordPress AI explained: WordPress.com, Jetpack AI and 7.0](/en/blog/wordpress-ai-for-business/)
