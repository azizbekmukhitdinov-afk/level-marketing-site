---
title: What is web scraping? Data collection, example and rules
description: What is web scraping: a program that extracts needed data from websites or files automatically. Types, a price-monitoring example, legal limits and a plan.
date: 2026-12-25
slug: what-is-web-scraping
type: article
tags: web scraping, data collection, price monitoring, automation
key: parsing-nima
rubric: biznes
cohort: biz
---

Web scraping, often called parsing, is when a program automatically reads data from a web page, file or other source, extracts the needed part and puts it in order. An example is writing hundreds of product names and prices into a spreadsheet instead of copying them by hand.

## How scraping works

There are four steps: load the page, find the needed element in the HTML structure, clean the value and save it. For instance, a program locates the name and price tags on a product card, removes the currency word and writes the number to a table. Some sites load data later with JavaScript, so the program has to drive a browser.

## Types of data extraction

| Type | Source | Example task |
|---|---|---|
| Web scraping | site pages | price and stock monitoring |
| File parsing | CSV, Excel, PDF | merging reports |
| API access | official interface | orders and statistics |
| Text analysis | messages and comments | grouping questions by topic |

An API is the cleanest route because the data owner offers it in a permitted format. Start there when you can.

## Example: price monitoring (illustrative)

Suppose a tool shop in Tashkent wants to follow 200 products. Once a week a program records prices from public pages and adds them to a table with the date. A manager sees changes above 5 percent and decides about the price. If each item takes a minute by hand, 200 items are over 3 hours a week, about 170 hours a year. The figures are illustrative.

## Legal and ethical limits

Even public data should not be gathered carelessly. Read the site's terms and its `robots.txt` file, avoid overloading the server and do not collect password-protected or personal data without permission. Personal data is protected by [law](https://lex.uz/docs/-4396419). Republishing copyrighted text or images is a separate problem.

## Cleaning and checking the result

A collected table is not ready at once. One product may appear under different names, a price in another currency or cells left empty. Unify names, move currency and units to separate columns, remove duplicates and compare twenty random rows with the source. A source link and date on each row make errors easy to trace. Acting on wrong data can be worse than having none.

## From Level Marketing's experience: data must lead to a decision

Level Marketing is a Tashkent marketing agency with three years of work and more than 25 specialists. We transcribed about 3,000 of our own ad videos and compared how well openings caught and held viewers and what a lead cost, and our rules grew from that. The lesson is that collecting data is not enough: first write down which decision it serves.

Our advice is to answer who looks at the table, when and what they change before building a scraper. Without that, automation only piles up files. We can go through your ad data in a [free audit](/en/request/).

Compare monitoring figures over equal periods and mark holiday and promotion weeks separately, or a random swing will look like a trend.

A simple table set up well is often more useful than a complex system nobody opens.

## Tools

Without code there are ready services, spreadsheet formulas and browser extensions. With code, Python and its libraries are common. For large volumes there are cloud services such as [Apify](/en/blog/apify-for-business/). For writing scripts with AI, see [AI for web scraping](/en/blog/ai-web-scraping/).

## Common problems

A redesign breaks the scraper. Requests sent too fast lead to blocking. Duplicates and empty values spoil reports. Add a simple check so that a zero price or a sudden jump raises an alert.

## A starting plan

1. Write down the question and the measure.
2. Check for an API or official export.
3. Read the terms and permissions.
4. Test on 10 records and compare by hand.
5. Add date and source to the table.
6. Review errors weekly.

## When you do not need scraping

If data changes monthly and fits in twenty rows, copying by hand is cheaper. If the owner offers an official report or export, a scraper is unnecessary. If the information is confidential or personal, automated collection raises risk. In these cases write down which decision the number serves and get it the simplest way.

## Presenting the result

The bigger the table, the less it is read. Give a manager a one-page summary: which prices changed, which items sold out and what action you propose. Keep the rest on a separate sheet and send it the same day each week.

Working with collected data in a sheet: [Google Sheets for marketers: 6 tools around one leads table](/en/blog/google-sheets-for-marketers/).

Data on your own site visitors: [Meta website custom audiences: pages, events and time on site](/en/blog/meta-website-custom-audiences/).

## Questions and answers

### Is scraping legal?

It depends on the source, the data type and the use. Read the terms and ask a lawyer when in doubt.

### Do you need to program?

Not for simple tasks, yes for complex ones.

### How does an API differ?

An API is the official door, while scraping reads the page itself.

### Why does a scraper suddenly stop?

Usually because the site structure changed.

## Conclusion

Scraping automates repeated data collection. Respect the rules, be careful with personal data and tie each dataset to a decision. For help with advertising numbers, request a free audit.

## More on this topic

- [AI for web scraping: rules, a script and price monitoring](/en/blog/ai-web-scraping/)
- [Apify explained: pricing, Actors and is web scraping legal](/en/blog/apify-for-business/)
- [What is a browser? How it works, types and safety tips](/en/blog/what-is-a-browser/)
