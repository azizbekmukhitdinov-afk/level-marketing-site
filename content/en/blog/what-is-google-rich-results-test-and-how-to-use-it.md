---
title: What is Google Rich Results Test and how to use it
description: Google Rich Results Test is a free structured data checker. Test by URL or code, read errors and warnings, and copy a JSON-LD example for a local business.
date: 2026-12-26
slug: what-is-google-rich-results-test-and-how-to-use-it
type: article
tags: seo, structured data, google, schema
key: google-rich-results-test-nima-va-qanday-ishlatiladi
rubric: target
cohort: biz2
---

Google Rich Results Test is a free Google tool that checks whether the structured data on a page can produce a rich result in search. You enter a page address or a code snippet, and it lists the types found, errors and warnings. A first check needs no setup at all, so start with your main page.

## What rich results are

They are search listings richer than a plain blue link: a product price, an article image or breadcrumbs, for example. Supported types are listed in [Google's structured data gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery). One important change: the FAQ rich result stopped appearing in Search on 7 May 2026, as noted in the [FAQ documentation](https://developers.google.com/search/docs/appearance/structured-data/faqpage).

## How to test a page

The [Search Console help page](https://support.google.com/webmasters/answer/7445569) gives this order:

1. Open [Rich Results Test](https://search.google.com/test/rich-results).
2. Choose URL or Code: a public page address or a snippet.
3. Pick the user agent — smartphone is the default.
4. Run the test.
5. Expand the detected items and view the line with the error.

A password-protected or local page cannot be tested directly. The tool reads JSON-LD, RDFa and Microdata.

## How to read the result

| Message | Meaning | What to do |
|---|---|---|
| Valid items | the item is correct | safe to publish |
| With warnings | a recommended field is missing | fill it if you can |
| Invalid | a required field or format is wrong | fix it |
| No items detected | no markup found | check the code is output |
| URL cannot be crawled | Google could not open the page | check robots.txt and noindex |

A valid result does not guarantee a rich appearance: Google decides whether to show it.

## A JSON-LD example for a local business

Replace the data with your own (name, address and number are placeholders):

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Sample Furniture",
  "telephone": "+998900000000",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Tashkent",
    "streetAddress": "1 Sample Street",
    "addressCountry": "UZ"
  },
  "openingHours": "Mo-Sa 09:00-19:00"
}
```

Do not mark up information that visitors cannot see on the page. Types and rules are covered in our [schema markup article](/en/blog/schema-markup/).

## From Level Marketing's experience: markup and business results

Level Marketing is a marketing agency in Tashkent; over three years more than 30 brands have trusted us. Technical checks are useful, but we do not treat them as the goal: a business needs calls and enquiries.

So we advise watching clicks and CTR in Search Console and website enquiries after you fix the markup. Note the date of the change, or you will not separate its effect from advertising or season. In our work we compare plan with actual results and present a monthly report in person at the client's office; make markup work a measurable task of the same kind. To review your site and advertising together, [request a free audit](/en/request/).

Set priorities sensibly: check the pages with the most visitors and those that collect enquiries first. Group the rest by template and test one from each group, since a template error usually repeats on every page built from it.

## The test versus Search Console reports

Rich Results Test checks one page as it is now. [Google Search Console](/en/blog/google-search-console-guide/) reports across indexed pages. Test before releasing a new template and read the report afterwards. Neither tool decides when a page appears in search.

## Which markup type fits which page

| Page | Type | What to check |
|---|---|---|
| Company home | Organization | name, logo, contacts |
| Branch or showroom | LocalBusiness | address, hours, phone |
| Product page | Product | price, currency, availability |
| Article | Article | headline, date, author, image |
| Category path | BreadcrumbList | order and links |
| Course catalogue | Course list | course name and provider |

For prices in soums the currency code is `UZS`. When a price changes the markup must change too, or the code will contradict what visitors see.

## Common errors and their causes

First, an empty required field, usually because the template does not pull data from the database. Second, syntax: an extra comma or unclosed bracket makes the whole block unreadable. Third, two conflicting blocks on one page, when a plugin and a theme each output markup. Fourth, ratings or reviews that are not on the page: this breaks Google's rules and can bring a penalty. After a fix, test the snippet in Code mode, then retest by URL once published.

## A sample brief for a developer

> Add Product markup to the product page template: name, image, description, price (UZS) and availability come from the database. Three pages must pass Rich Results Test without errors. If there are no reviews, output no rating field. Deliver with screenshots.

A brief this specific cuts back-and-forth and makes acceptance easy.

## Keeping a record

After each check, leave a short note: page address, date, types found, number of errors, owner and deadline for the fix. Repeat the test a few weeks later, especially after a theme, plugin or price database update, because such changes can silently break markup. If several people work on the site, the table shows who fixed what and stops anyone hunting the same error twice.

## Questions and answers

### Is the tool paid?

No, it is free.

### Do errors lower my rankings?

An item with errors is not eligible for the rich display. That alone says nothing about your position in ordinary results.

### Should I test if a plugin adds the markup?

Yes. A plugin can assign an unsuitable type or leave a field empty.

## Conclusion

Test each new template before publishing, fix errors in required fields and follow the Search Console reports. If the site brings few enquiries, start with a [free audit](/en/request/).

## More on this topic

- [Schema markup: structured data that still works in 2026](/en/blog/schema-markup/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [What is Rank Math and how to use it: setup step by step](/en/blog/what-is-rank-math-and-how-to-use-it/)
