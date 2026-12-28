---
title: What is a webhook: plain explanation, example and setup
description: What a webhook is, how it differs from an API request, and how to set up instant delivery of leads to your CRM and Telegram, with an example and common mistakes.
date: 2026-12-25
slug: what-is-a-webhook
type: article
tags: webhook, integration, automation, CRM, API
key: webhook-nima
rubric: biznes
cohort: biz
---

A webhook is an HTTP request that one application sends automatically to another application’s address when an event happens. You do not have to keep asking “any new enquiries?”: the service pushes the data the moment it appears. That makes webhooks one of the quickest ways to connect a website, ad platforms and a CRM.

## How a webhook works

A webhook has three parts: an event, an address and a payload. The receiving system gives you a unique link (URL), and you paste it into the sending service’s settings. When the event occurs (for example, a visitor submits a form), the sender calls that link, usually with JSON data.

A typical payload looks like this:

| Field | Example (illustrative) | Where it lands in the CRM |
|---|---|---|
| name | Dilnoza | Contact name |
| phone | +998 90 000 00 00 | Phone |
| source | meta_lead_form | Lead source |
| created_at | 2026-12-25T10:15:00 | Created time |

If the receiver answers with status 200, the sender treats the message as delivered.

## Webhook versus API request

The difference is who takes the initiative. With a normal API request you ask the service; with a webhook the service tells you.

| Feature | Polling the API | Webhook |
|---|---|---|
| Who starts | Your system | The source service |
| Delay | Until the next poll | Usually seconds |
| Load | Many empty requests | Only on events |
| Requirement | API key and schedule | Public HTTPS address |

For tokens, limits and cost control see [using AI through an API](/en/blog/ai-api-for-business/).

## Business examples of webhooks

The most common job is not losing an enquiry. A Meta lead form or a site form sends the contact to the CRM, and the CRM notifies the sales group in Telegram. Payment systems report successful payments the same way, and online shops report new orders. Telegram bots can receive messages by webhook too: according to the [Telegram Bot API documentation](https://core.telegram.org/bots/api#setwebhook), as of December 2026 the address must use HTTPS on port 443, 80, 88 or 8443, and getUpdates does not work while a webhook is set.

Connector tools can link services without code; for example [Albato](/en/blog/albato-for-business/) moves Meta leads into a CRM and Telegram.

## From Level Marketing's experience: speed of reply

We are a marketing agency in Tashkent, three years old, with more than 200 projects behind us. With Meta lead forms we follow one rule: answer a lead within 30 minutes. If contacts are copied into a CRM by hand, that deadline is usually the first thing to break, so automatic delivery matters as much as the ads themselves.

In education, the average lead-form cost across our ad accounts is 1.59 dollars, so every enquiry that nobody calls is money already spent. The AI assistant in our own CRM reminds the team about leads with no call. Our advice: after connecting a webhook, send a test enquiry every week and note how long it takes to reach a manager. To review the path from ad to phone call together, [request a free audit](/en/request/).

## Setting up a webhook and avoiding mistakes

Setup usually takes five steps:

1. Create a webhook address in the receiving system.
2. Paste it into the “webhook URL” field of the sending service.
3. Send a test record and check which fields arrive.
4. Map each field to a CRM column.
5. Turn on error logs and look for duplicates.

Most failures come from three causes: the address lacks HTTPS; a retried delivery creates a duplicate record; and the secret is never checked, so a stranger can post fake enquiries. If the service sends a secret token, verify it and keep the address private. When choosing a system, confirm webhook support using our guide to [choosing a CRM](/en/blog/crm-for-small-business/).

## Checklist before you launch a webhook

Write down the answers before connecting anything; it saves time when something breaks.

| Question | Why it matters |
|---|---|
| Which event fires the webhook? | Unneeded events clutter the CRM |
| Which fields are required? | A lead without a phone number is of little use |
| Who is told about a failure? | An outage can go unnoticed for days |
| How will you spot duplicates? | Usually by phone number |
| Is there a fallback? | During an outage leads should be collected by hand |

Also name one person who owns the integration and rechecks it after any change to the form or CRM fields.

## Questions and answers

### Do I need a developer to use webhooks?

Often not, if there is a ready integration or connector. Custom filtering or calculations usually need a developer.

### How do I know a webhook is failing?

Check the sender’s delivery log for the response code. Anything other than 200 points to a problem on the receiving side; confirm with a test record.

### Does a webhook store data?

No, it only delivers it. The receiving system has to save the record, otherwise an error can lose it.

## Conclusion

A webhook delivers information at the moment of the event, so nobody waits for it. Start with the one route that matters most, from form to CRM, and test it.

## More on this topic

- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [Albato explained: Meta lead form to CRM and Telegram, 2026 plans](/en/blog/albato-for-business/)
- [What a CRM is and which one suits a small business](/en/blog/crm-for-small-business/)
