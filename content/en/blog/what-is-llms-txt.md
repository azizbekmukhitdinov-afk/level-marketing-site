---
title: What is llms.txt? Structure, sample and real value
description: What is llms.txt: a text file that guides AI agents around a website, its structure, a ready sample, how it differs from robots.txt and its effect on Google.
date: 2026-12-25
slug: what-is-llms-txt
type: article
tags: llms.txt, SEO, AI, website
key: llms-txt-nima
rubric: biznes
cohort: biz
---

llms.txt is a Markdown text file placed at the root of a website that gives AI agents a short, structured description of the site and a list of important pages. It is not an official standard but a proposal, published by Jeremy Howard in September 2024 ([llmstxt.org](https://llmstxt.org/)).

## Why it was proposed

Web pages are built for people, with menus, banners and scripts. The author wanted to give an agent a simple map saying what the site is about and where each document lives. It is especially handy for sites with a lot of technical documentation.

## File structure

According to the specification the only required element is the project or site name as an H1. Optional parts are a short summary in a blockquote, explanatory text and lists of links under H2 headings.

| Part | Required | Content |
|---|---|---|
| H1 title | yes | site or company name |
| Blockquote | no | one or two sentences |
| Free text | no | important notes |
| H2 lists | no | links with short notes |

## A ready sample

An illustrative example for a furniture shop. The file is `llms.txt` at `example.uz/llms.txt`:

```
# Example Furniture

> We make custom kitchens and wardrobes in Tashkent.

Prices are set after measuring.

## Main pages

- [Catalogue](https://example.uz/catalog): categories and materials
- [Delivery](https://example.uz/delivery): timing and terms
- [Contacts](https://example.uz/contacts): phone and address
```

Links should lead to real public pages; leave out prices that change often.

## llms.txt, robots.txt and sitemap

| File | Job |
|---|---|
| robots.txt | tells crawlers where they may go |
| sitemap.xml | lists pages |
| llms.txt | short explanation and chosen links for agents |

llms.txt does not block access or control bots. Use robots.txt and server protection for that.

## Effect on Google Search

Google's [guide to generative search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) says plainly that you do not need llms.txt or similar files to appear in Google Search, including its AI features; Google ignores them, so they neither help nor harm rankings. Whether other services read the file is for their documentation to say. On AI answers, see [Google AI Overviews](/en/blog/what-is-google-ai-overviews/).

## From Level Marketing's experience: basics first

We are a marketing agency in Tashkent with more than 25 specialists, trusted by over 30 brands. Our work runs in six steps: brief, strategy, content, launch, optimisation, report. Our advice: do not put new ideas such as llms.txt ahead of the main work.

First make sure pages answer customer questions, price and contacts are easy to find, the enquiry form works and replies come within 30 minutes. Add the file later as an extra hour of work. We can find where your site loses customers in a [free audit](/en/request/).

An easy check: open your site on a phone and, as a stranger, look for price, address and the enquiry button. If that takes more than a minute, the priority is the page, not a new file.

## Who needs it

| Site type | Advice |
|---|---|
| Documentation, API reference | a useful experiment |
| Large knowledge base | worth a try |
| Small business brochure site | no hurry |
| Online shop | product data and speed first |

If you add it, name an owner, because outdated links and prices do damage.

## Publishing and checking

1. Write the file in a text editor and save as UTF-8.
2. Upload it to the site root.
3. Open the address in a browser.
4. Check every link.
5. Do not list private pages: the file is public.
6. Update it each quarter.

For search visibility, work on [SEO basics](/en/blog/what-is-seo/) and [visibility in AI answers](/en/blog/geo-ai-search-visibility/).

## Writing the text

The text is a reference note, not a slogan. A good description says who you are, what you offer and where. Unsupported words such as "best" or "cheap" are unnecessary. Give each link a one-line note on what is there.

| Weak | Strong |
|---|---|
| "The best furniture!" | "Custom kitchens in Tashkent" |
| "Click here" | "Delivery: timing and terms" |
| 200 links | 10–15 key pages |

## Common mistakes

- Turning the file into a list of private pages.
- Linking to pages that do not exist.
- Writing things that contradict the site.
- Creating it once and forgetting it.
- Expecting rankings to rise.

## What to do first instead

With little time, check your most visited pages: titles, descriptions, contacts, opening hours, answers to customer questions and indexing. This helps people, search and any AI service that reads the site.

## What to look for in logs

After publishing, check server statistics for requests to the file. None means nobody reads it yet; if there are some, note that any program can claim any name. A month or two of observation shows whether updating it is worth your time.

## Questions and answers

### Is llms.txt mandatory?

No. It is a proposal, not a requirement.

### Will it raise my Google ranking?

No, Google states it does not use it.

### Who reads it?

Each service decides. Check your server logs for requests.

### Does it stop AI training on my site?

No. It explains rather than forbids. Access rules belong in robots.txt and service settings.

## In short

llms.txt is an optional simple map for agents. It does no harm but earns no place in Google. We can set site and ad priorities in a [free audit](/en/request/).

## More on this topic

- [What is Google AI Overviews and what should sites do](/en/blog/what-is-google-ai-overviews/)
- [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
