---
title: What are meta tags? Types, a code sample and SEO role
description: What are meta tags: lines in a page's code that give search engines and browsers information. Main types, a code sample to copy, SEO value and how to check.
date: 2026-12-25
slug: what-is-meta-tags
type: article
tags: meta tags, SEO, website, HTML, Google
key: meta-teglar-nima
rubric: biznes
cohort: biz
---

Meta tags are lines in the `<head>` section of a page's HTML that give search engines and browsers information about the page. Visitors do not see them on the page itself, yet they can affect the description shown in search results, whether the page is indexed and how it looks on a phone.

## Why meta tags matter

They do three jobs: describe the page, give instructions to search crawlers and tell the browser how to display it. A meta tag does not push a page up the results by itself, but a wrong one can remove a page from search altogether.

## Types of meta tags

Google lists the tags it supports in its [Search Central documentation](https://developers.google.com/search/docs/crawling-indexing/special-tags). The main ones:

| Tag | What it does | Where you need it |
|---|---|---|
| description | Describes the page, may appear in the snippet | Every important page |
| robots | Indexing and link instructions | Pages you want to restrict |
| viewport | Correct display on phones | Every page |
| charset | Character encoding (UTF-8) | Every page |
| google-site-verification | Proves ownership for Search Console | Home page |

The `<title>` element is technically not a meta tag but a separate HTML element. SEO work usually treats it alongside them because it is an important source for the [title link](https://developers.google.com/search/docs/appearance/title-link).

## Do you need a keywords tag?

No. Google does not use it for ranking and [said so back in 2009](https://developers.google.com/search/blog/2009/09/google-does-not-use-keywords-meta-tag). Work your phrases naturally into the text and headings instead.

## Meta tags example

Copy the code and replace the details. This illustrative example is for a furniture workshop in Tashkent.

- `<meta charset="utf-8">`
- `<meta name="viewport" content="width=device-width, initial-scale=1">`
- `<title>Made-to-measure kitchens in Tashkent | Workshop name</title>`
- `<meta name="description" content="Kitchens built to your measurements. Free measuring, prices in so‘m, installation across Tashkent.">`
- `<meta property="og:title" content="Made-to-measure kitchens">`
- `<meta property="og:image" content="https://site.uz/photo.jpg">`

Tags starting with `og:` (Open Graph) set the image and text shown when a link is shared on Telegram or Facebook. For writing descriptions, see [meta description explained](/en/blog/meta-description/).

## From Level Marketing's experience: the promise matters more than the code

We are a Tashkent marketing agency, three years old, trusted by more than 30 brands, and we run projects in six steps from brief to final report. Our practical advice on meta tags is to write them like ad copy.

A title and description in search behave like an advert: the reader chooses one option among several. So put first what customers actually ask about: the service, the city, a price range or a timeline. Do not promise anything the page does not contain, or visitors will leave at once. Try reusing the phrases and questions that drew responses in your ads. When a request arrives, reply within 30 minutes, otherwise even a great description earns nothing. If you want a second look at how your pages appear in search, [request a free audit](/en/request/).

## How to add and check meta tags

In a CMS or site builder such as WordPress, Tilda or Wix, fill in the title and description in the page's SEO settings. For an online store, set templates for categories and products. For a hand-coded site, give the developer a table of URL, title and description.

Then open the page, view the source (Ctrl+U) and check that:

- every page has a unique title;
- the description matches the content;
- no page you want found carries `noindex`;
- the viewport tag is present;
- a shared link shows the right image and text.

More checks are in our [on-page SEO checklist](/en/blog/on-page-seo-checklist/).

## Common mistakes

The most dangerous is a `<meta name="robots" content="noindex">` tag added during development and left in after launch, which makes pages disappear from search. Others are one description copied across all pages, repeated keywords and overlong titles that get cut off. Google may also rewrite a title or snippet to suit a query, which is not necessarily an error.

## Title and description patterns by page type

A pattern per page type makes writing faster and cuts repetition. Adapt these illustrative ones.

| Page | Title pattern | What the description should say |
|---|---|---|
| Home | main service, city, brand | who it is for, benefit, next step |
| Service | service name and city | timing, price range, request |
| Product | product name and price in so‘m | delivery, instalments, warranty |
| Article | the customer's question | a short version of the answer |

Start with the most visited pages and those that bring requests, visible in Search Console impressions. Note the date of each change so you can compare click-through rates a few weeks later.

## Questions and answers

### Do meta tags affect rankings?
The description is not a ranking factor, though a clear one can help clicks. The title and page content matter more.

### Must every page have them?
Write them for services, categories and articles. Elsewhere the search engine takes a fragment of your text.

### Does an Instagram profile have meta tags?
You do not control them there; on your own website you control them fully.

## Conclusion

Meta tags are a small but important setting. Check noindex and viewport first, then write clear titles and descriptions for your ten most important pages.

## More on this topic
- [Meta description explained: a formula with examples per page](/en/blog/meta-description/)
- [On-page SEO checklist: 25 points for a service page](/en/blog/on-page-seo-checklist/)
- [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/)
