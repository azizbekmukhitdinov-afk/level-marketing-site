---
title: Tally Forms for business: free form builder, UTM fields, pricing
description: What Tally Forms is, what the free plan includes, Pro price as of December 2026, how to pass UTM tags into a hidden field and Google Sheets, and a form-length rule.
date: 2026-12-12
slug: tally-forms-for-business
type: article
tags: tally forms, form builder, utm, lead form, google forms alternative
key: tally-forms-biznes-uchun
rubric: sotuv
---

Tally Forms (tally.so) is a web service for forms, surveys and enquiries: unlimited forms and responses are free, and conditional logic, payments and file upload are on the free plan too. Pro starts at $24 a month (as of December 2026) and mainly buys a custom domain and removal of the Tally branding. Hidden fields that capture UTM tags are free.

## What Tally Forms is and why it is free

Tally is a form builder made by an independent team of 10 in Belgium; data is stored in Europe (statement on tally.so/pricing). A form is written like a document: you type text and press "/" to add a question type.

Why free? The company has no investors and earns from Pro and Business users, so the core features stay free. The limit is its fair use policy: it is not meant for mass spam.

People also search for a Tally Forms "app": there is nothing to install, it all runs in the browser. You can start building a form straight away without signing up, and you need an account to save it.

## Tally Forms pricing: free plan, Pro and Business (December 2026)

According to the official page ([tally.so/pricing](https://tally.so/pricing)):

| Feature | Free | Pro | Business |
|---|---|---|---|
| Price | $0 | $24 a month (two months cheaper when paid yearly) | $74 a month |
| Forms and responses | unlimited | unlimited | unlimited |
| Conditional logic, calculations, payments, signatures | yes | yes | yes |
| Google Sheets, Notion, Airtable, Zapier, Make, webhooks | yes | yes | yes |
| Hidden fields (UTM) | yes | yes | yes |
| File upload | up to 10 MB | unlimited | unlimited |
| Remove "Made with Tally" | no | yes | yes |
| Custom domain, drop-off analytics, Google Analytics and Meta Pixel | no | yes | yes |
| Automatic data deletion, email verification | no | no | yes |

Prices are in dollars, and the page has a monthly/yearly switch, so check which option is selected before paying. Check in advance whether a card from Uzbekistan is accepted.

For a small business the conclusion is that Free is usually enough. Pro matters in three cases: the form sits on your own domain, it carries no "Made with Tally" line, and you want to see where people abandon it (drop-off analytics).

## Tally Forms login, language and AI

Log in with the "Log in" button on tally.so; the interface is in English. The page says "45+ languages & RTL support", but we could not confirm that Uzbek is on the list. You write the questions your customers see in Russian or Uzbek yourself, so this is rarely a problem in practice; system labels (for example the "Submit" button) are set separately, so try editing them inside the form.

AI: Tally AI is free on all plans. It builds a form from a description ("lead form: name, phone, service type, budget") and sets up conditional logic. Tally also offers an MCP server, so you can edit a form through Claude or ChatGPT. Check the finished form yourself: AI sometimes adds needless questions.

## Tally Forms vs Google Forms, Typeform, Jotform: how to choose

| Criterion | Tally | Google Forms | Typeform | Jotform |
|---|---|---|---|---|
| Free plan (December 2026) | unlimited forms and responses | see their article | see their article | see their article |
| Hidden field for UTM | on the free plan | check it yourself | check it yourself | check it yourself |
| Form look | written like a document | simple and quick | one question at a time | many templates |
| Strongest point | free logic and integrations | a team with a Google account | an impressive quiz | wide feature set |

Competitors' plans change fast, so we did not put exact limits in the table. Their own articles: [What is Google Forms: surveys, quizzes and Telegram alerts](/en/blog/google-forms-for-business/), [Typeform for business: free plan, pricing and a lead quiz](/en/blog/typeform-for-business/), [Jotform for business: free plan limits, prices and AI agents](/en/blog/jotform-for-business/).

## From Level Marketing's experience: how the form changes lead cost

Level Marketing in Tashkent has 25+ specialists, and more than 200 projects and over $700,000 of ad budgets have passed through our Meta accounts. We deal with forms daily: the cost of a lead in a Meta lead-form ad depends directly on how the form is built.

Average cost per lead across our ad accounts (lead-form ads, all periods to November 2026):

| Niche | Average cost per lead |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |

These are ad numbers, not sales. A practical rule follows from them: if the first step is free (a trial lesson, a master class), leads cost several times less, so the first line of your form should say exactly that. In B2B a call button often works better than a form, because a wholesale buyer wants to talk straight away. An example: [TEH case: a power tools wholesaler goes online — 18,661 enquiries at $0.51 each](/en/blog/case-teh-power-tools/).

The second rule is reply speed: answer the customer within 30 minutes. In Tally, connect the form to Google Sheets and through Make to Telegram, so a message appears as soon as the enquiry arrives. The third is reporting: once a month we present the result in numbers at the client's office, so you must know where each enquiry came from. That is the job of UTM hidden fields. [Leave a request for a free audit](/en/request/) and we will go through your form and ad links together.

## UTM → hidden field → Google Sheets: step by step

For the general idea see [UTM tags: how to know where every customer came from](/en/blog/utm-tags/). In Tally:

1. Open the form, type **/hidden** and add a **Hidden field** block. Create three fields: `utm_source`, `utm_campaign`, `utm_content` (the names must match the parameters in the link).
2. Publish the form and copy its link, for example `https://tally.so/r/XXXXXX`.
3. Add the parameters to the ad link: `https://tally.so/r/XXXXXX?utm_source=instagram&utm_campaign=dec_sale&utm_content=video1`. A `?` goes before the first parameter and `&` between the rest.
4. In the integrations section connect **Google Sheets**: every enquiry becomes a new row, with the hidden fields in separate columns.
5. Fill in the form yourself through that link and check that the fields appear under Submissions.

Note: the name `_lang` is reserved for multilingual forms, so do not use it for a hidden field. The steps follow Tally's help page on [hidden fields](https://tally.so/help/hidden-fields).

## Sending an enquiry to Telegram

So that an enquiry does not sit in a sheet, you need an alert. Tally's own list has no direct Telegram integration, but it has Make, Zapier and webhooks: build a "Tally → Telegram" scenario in Make and put the name, phone and `utm_source` in the message text. Test: fill in the form yourself and check the message arrives within a minute. The price of a slow reply is plain: a cooled lead costs more.

## 3 ready forms

### 1. Lead or brief form

Fields: name, phone, service, budget range, a consent checkbox + hidden UTM. No more than 5–6 questions. Make the phone required and the rest optional. More on questions: [Lead form questions: using the form to filter out junk leads](/en/blog/lead-form-questions/).

### 2. Customer satisfaction (NPS) survey

In Tally ratings, NPS and matrix questions are free. Sample: "From 0 to 10, would you recommend us to a friend?" and an optional "why?". For a score below 6, conditional logic shows "What should we improve?". How to calculate: [What is NPS: how to calculate and improve customer loyalty](/en/blog/what-is-nps/).

### 3. Job application form

Name, phone, position, experience, a file (CV up to 10 MB on the free plan) and one open question.

## Form length and conversion: a decision rule

Rule: add a question if it raises the share of qualified leads more than it lowers completion. Formula: qualified leads = visitors × completion rate × qualified share.

Illustrative example: 1,000 visitors, ad spend $200.

| Option | Completion | Leads | Qualified share | Qualified leads | Cost per qualified lead |
|---|---|---|---|---|---|
| 3 questions | 12 % | 120 | 40 % | 48 | $4.17 |
| 7 questions | 7 % | 70 | 70 % | 49 | $4.08 |

The number of qualified leads is almost the same. But the 7-question form gives the manager 50 fewer enquiries to call, so when you are short of callers the longer form is easier to work with. The numbers are illustrative: test your own with a two-week A/B test. How to calculate: [What is conversion rate? How to calculate and improve it](/en/blog/what-is-conversion-rate/).

## Personal data consent checkbox

If you collect a name and phone number, add a checkbox: "I agree to the processing of my personal data" with a link to your privacy policy. Uzbekistan's personal data law ([lex.uz](https://lex.uz/docs/-4396419)) lists the data subject's consent as one of the grounds for processing; check the current text and any requirements on where data is stored with a lawyer. Tally stores data in Europe and states GDPR compliance.

## Questions and answers

### Is Tally Forms free?

Yes: unlimited forms and responses are free within the fair use policy. Pro starts at $24 a month (as of December 2026).

### How is Tally Forms different from Google Forms?

Tally's design is more modern, and hidden fields (UTM), payments and conditional logic are free. Google Forms is tied more deeply into a Google account; we have a separate article about it.

### How does Tally Forms save UTM tags?

Add a hidden field to the form and append `?utm_source=...` to the link: the value appears in the list of responses.

### What do I need for Tally Forms login?

Sign up on tally.so; the person filling in your form does not need an account.

## Conclusion

Tally is one of the cheapest ways for a small business to collect forms: free, fast, and it catches UTM tags in a hidden field. Build a first lead form of 5–6 questions, connect UTM to Google Sheets and watch it for two weeks. If you want to find out why a form brings no enquiries, ask for a free Level Marketing audit.

## More on this topic

- [What is Google Forms: surveys, quizzes and Telegram alerts](/en/blog/google-forms-for-business/)
- [Typeform for business: free plan, pricing and a lead quiz](/en/blog/typeform-for-business/)
- [Jotform for business: free plan limits, prices and AI agents](/en/blog/jotform-for-business/)
