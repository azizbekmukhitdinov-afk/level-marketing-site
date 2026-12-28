---
title: AI for web scraping: rules, a script and price monitoring
description: AI for web scraping explained: what a chatbot can do, which data you may collect in Uzbekistan and which not, a 7-step plan, copyable prompts and a price example.
date: 2026-12-13
slug: ai-web-scraping
type: article
tags: web scraping, ai, data collection, price monitoring, script
key: parsing-uchun-neyroset
rubric: target
---

AI for web scraping is a chat assistant that helps you collect data from websites (prices, names, reviews) into a spreadsheet: it writes the script, explains errors and turns messy text into clean columns. It does not give you permission to scrape. Public data is usually fair game; personal data and anything a site forbids is not. This guide shows what to do, how, and where to stop.

## What scraping is and what AI adds

Scraping (parsing) means splitting a page's raw text (HTML) into the fields you need and saving them in a table. Instead of copying the name, price and stock of 400 supplier products by hand, a program does it in minutes.

AI helps in four places:

- **Writes the script.** You describe the task in plain words and a chat assistant gives you code for Python or Google Sheets.
- **Finds the bug.** If the script fails, paste the error message and the assistant explains the cause.
- **Cleans data.** "1 250 000 so‘m", "1.250.000 sum" and "price on request" become one format.
- **Adds structure.** A free-form listing ("3-room, 5th of 9 floors, 78 m², renovated") turns into separate columns.

AI **does not open sites by itself, does not ask permission and does not check the law**; a person does. So "AI will scrape everything for you" is a half-truth: AI writes the code, a human makes the decision.

If you first need the code itself, the article [AI for programmers: tools, tests, deadlines and code privacy](/en/blog/ai-for-programmers/) covers working with AI-written code and testing it.

## AI for data collection: which tool type fits which task

There is no single magic program. Product names and prices change monthly, so this section lists tool types; check any specific service on its own official site.

| Task | Tool type | When it fits |
|---|---|---|
| A table from 1–2 pages | Browser table features or a Google Sheets formula | One-off, no code |
| A catalogue of 50–5,000 rows | A Python script written by a chat assistant | Repeated work, you have your own computer |
| Prices refreshed daily | Script + spreadsheet + scheduled run | Monitoring the same site |
| Complex site (JavaScript, login) | A developer or a ready service | A simple script cannot see such a page |
| Raw text into columns | Chat assistant | Collected listings and reviews |
| Chain "collect → sheet → message" | No-code automation service | A team with little technical skill; see [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/) |

A simple rule: if the data is visible on the page and looks like a table, you do not need code. A script pays off only for repeated or large jobs.

## What you may collect and what you may not

This is the most important part of the topic: what is technically possible is not always legal or ethical. There are no verdicts here, only a checking routine.

**1. The site's terms.** Many sites have terms of use that may forbid automated collection. Read that clause before scraping.

**2. The robots.txt file.** Add `/robots.txt` to the site address to see which sections the owner closed to robots. The standard is described in [RFC 9309 (Robots Exclusion Protocol)](https://www.rfc-editor.org/rfc/rfc9309.html). It is a courtesy convention, not an access system, but bypassing a closed section is a bad sign.

**3. Personal data.** Names, phone numbers, photos and anything that identifies a person are regulated in Uzbekistan by the [Law "On Personal Data" (No. O‘RQ-547 of 2 July 2019)](https://lex.uz/docs/-4396419). Read the current text on lex.uz yourself and ask a lawyer about your specific case; this article is not legal advice.

**4. Collecting for spam: no.** Harvesting phone numbers from sites and sending ads to them breaks the rules and hurts your reputation. An ad account or a Telegram account can be blocked over such a list.

**5. Load.** Hundreds of requests per second slow another site down. Put a pause between requests in your script.

What is usually acceptable:

- watching public prices and assortment for your own market analysis;
- by agreement with a supplier, pulling its catalogue into your own spreadsheet;
- exporting data from your own site, your own ad account and your own CRM.

There is also an easier way to study competitors: the articles [Competitor analysis: what you can learn in one day](/en/blog/competitor-analysis/) and [Competitor and market analysis with AI: a one-day plan](/en/blog/ai-competitor-analysis/) give a one-day plan by hand and with AI, and often scraping is not needed at all.

## AI for scraping websites: 7 steps and copyable prompts

The order below is for an owner or marketer who does not know Python. In the prompts, replace the text in brackets with your own.

1. **Write the goal.** "Why do I need this data and which decision will it change?" Scraping without an answer wastes time.
2. **Define the fields.** For example: name, price, availability, link, collection date.
3. **Check permission** (the five points above).
4. **Give a page sample.** Copy the HTML of one product card and paste it into the chat (no personal data).
5. **Ask for a script.**
6. **Check the result by hand on 10 rows.**
7. **Load it into a spreadsheet and analyse it there.**

Prompts:

- **For the script:** "You are a Python helper. Below is the HTML of one product card. Write a simple script that extracts the name, price and link: requests and BeautifulSoup, a 2-second pause between requests, output to CSV. Explain the code step by step, I am not a programmer. HTML: (…)"
- **For an error:** "The script produced this message: (error text). Explain the cause in plain words and give the corrected code. Change nothing else."
- **For cleaning:** "Convert these 30 price entries to one format: a number only, in soums. If it says 'price on request', leave it empty. Output a table: original text | clean price."
- **For structure:** "From each listing extract number of rooms, area (m²), floor, renovation and price. If a field is not in the text, write 'none' and invent nothing."
- **For checking:** "Mark suspicious rows in the result (price 0, too low or too high, duplicates) and give the reason."

How to phrase tasks precisely is covered in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/). For spreadsheet formulas, see [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/) and [Google Sheets for marketers: 6 tools around one leads table](/en/blog/google-sheets-for-marketers/).

## From Level Marketing's experience: competitor prices and B2B leads

Level Marketing is a marketing agency in Tashkent, 3 years old: 25+ specialists, 30+ brands, 200+ projects and more than $700,000 of ad budgets managed in Meta accounts. Below are the numbers closest to the topic of data collection and the rules that follow from them.

Across our ad accounts (lead-form ads, all periods to November 2026) the average lead cost in the B2B and production niche is $1.89: $2.18 in Tashkent and $1.33 in the regions. Two rules follow:

- **Know your own numbers before you look at competitors' prices.** The lead cost and call outcome in your own CRM matter more than prices scraped from someone else's site: scraping shows what others do, not where you lose.
- **Keep data next to the result.** In B2B a call button often works better than a form, so collected figures should sit in one table together with call outcomes.

One more fact: we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost; our rules on hooks and video length come from that analysis. The most useful "scraping" often starts with putting your own data in order. And the AI assistant in our CRM checks the quality of sales calls and reminds the team about leads with no call: internal data tends to pay more than an outside site.

| Niche | Average lead cost (across our accounts) |
|---|---|
| B2B and production | $1.89 |
| Electronics and tool stores | $0.39 |
| Real estate and construction | $2.02 |

If you want to connect data collection with ad results, [request a free audit](/en/request/).

## Worked example: monitoring 40 products weekly (illustrative example)

Say the owner of a building-materials shop wants to compare 40 items at 3 suppliers with public prices every Monday. The numbers below are an illustrative example, not a real result.

| Metric | By hand | With a script |
|---|---|---|
| One collection | 40 items × 3 sites × 1.5 min = 3 hours | 5 minutes (run + check) |
| Per month (4 weeks) | 12 hours | 20 minutes + one-time setup |
| Initial setup | 0 | 2–3 hours (with an assistant) |
| Error risk | higher from fatigue | breaks if the site changes |

The calculation: if a manager's hour is 25,000 soums, manual collection costs 12 × 25,000 = 300,000 soums a month; with a script, about 3 hours × 25,000 = 75,000 soums in the first month (including setup) and around 10,000 soums later. The saving looks small, but the main benefit is different: you see a price change in time and can set a discount on the right day.

Important: a script depends on the site's structure. If the site changes its design, columns come out empty. After every run, check 10 rows by hand.

## Table: step, tool type and what a human checks

| Step | Tool type | What a human checks |
|---|---|---|
| Goal and fields | Chat assistant (discussion) | Which decision this data changes |
| Permission | None (human) | Site terms, robots.txt, personal data |
| Script | Chat assistant | That the code sends nothing extra and contains no keys or passwords |
| Collection | Script or spreadsheet | Compare 10 rows with the source page |
| Cleaning | Chat assistant | No invented values, correct units |
| Analysis | Spreadsheet + assistant | Whether the conclusion matches the data ([AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/)) |

## Where AI goes wrong in scraping

- **It does not "see" the page.** If you give only a link, some assistants cannot open it or invent data. Always paste the text or HTML yourself.
- **It guesses selectors.** A script written without HTML often fails because class names are made up.
- **JavaScript pages.** If the price loads after the page opens, a simple script will not find it.
- **Blocking.** Too many fast requests can get your IP address temporarily blocked.
- **Volume.** Instead of pasting 200 pages into a chat, it is more reliable to have a script written and check its output.

Do not paste secrets into an assistant: passwords, API keys, a client database. Details are in [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).

## When to hire a specialist

- the page is behind a login, a captcha or heavy JavaScript;
- you need thousands of pages daily and the result affects sales;
- the data contains personal information about customers or staff (a lawyer first, then a developer);
- the collected figures steer an ad budget.

In the last case it is more useful to fix the data connection than the collection: when ads, CRM and calls live in one place, outside scraping is hardly needed.

## Questions and answers

### Will AI scrape a site for me?

Usually not directly. A chat assistant writes and fixes code, but you open the page, you (or a developer) run the script, and you check the result. "One button, ready database" is usually an advertising promise.

### Is web scraping legal?

It depends on the source and purpose. Watching public prices and assortment is one thing; collecting personal data is another. Check the site's terms, robots.txt and the [personal data law](https://lex.uz/docs/-4396419); if in doubt, ask a lawyer.

### Can I collect phone numbers and send a mailing?

No, we do not recommend such a list: it is personal data, there is no consent and the blocking risk is high. Build your database from your own leads and people who agreed ([Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)).

### Can I scrape without knowing code?

For simple jobs yes: copying into a sheet, a Google Sheets formula or a small script from an assistant. A large daily system needs a developer.

## Conclusion

AI helps well with code and cleaning, but the decision and the responsibility stay with you. Write the goal, check permission, start with a trial on 40 products and verify the result by hand. If you need to connect data with ad and sales results, use Level Marketing's free audit.

## More on this topic

- [AI for programmers: tools, tests, deadlines and code privacy](/en/blog/ai-for-programmers/)
- [Competitor and market analysis with AI: a one-day plan](/en/blog/ai-competitor-analysis/)
- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
