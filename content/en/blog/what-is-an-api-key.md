---
title: What is an API key: how to get one and keep it safe
description: What is an API key: a secret string that connects software. How to create one, a .env example, what to do after a leak and how to cap spending.
date: 2026-12-25
slug: what-is-an-api-key
type: article
tags: API key, integration, security, automation
key: api-kalit-nima
rubric: biznes
cohort: biz
---

An API key is a secret string of characters that tells a service who is calling it. When your program, bot or automation sends a request to another service, it attaches the key; the service recognises you, checks your permissions and counts usage. It behaves like a password for software rather than for a person.

## API vs API key

An API is the set of rules two programs use to exchange data, and the key is the pass to that door. A website, for instance, sends a new enquiry to a CRM through its API and proves its right with a key.

## Where to get an API key

Menus differ between services, but the steps are similar.

1. Create an account and open your dashboard.
2. Find the API, Developers or Integrations section.
3. Create a key and give it a clear name, such as website-crm.
4. Tick only the permissions you need.
5. The key is often shown once, so store it safely straight away.

Keys are especially common in AI services; the article on [using AI through an API](/en/blog/ai-api-for-business/) covers tokens and costs.

## How to store a key

Never paste it into code, chats or a public repository. Keep it in a separate settings file or a password manager.

| Do | Don't |
|---|---|
| server environment variables (.env) | website JavaScript |
| a password manager | a Telegram group |
| a separate key per service | one key everywhere |

Example: the `.env` file holds `CRM_API_KEY=your_key_here`, and the file is listed in `.gitignore`.

## What a request looks like

An API request usually has an address (endpoint), a method (GET or POST), headers and data. The key is often sent in a header:

```
POST /v1/leads
Authorization: Bearer $CRM_API_KEY
Content-Type: application/json

{"name": "Aziza", "phone": "+998900000000", "source": "site"}
```

This is an illustrative sample; exact paths and fields are in the service documentation. Status 200 or 201 means success, 401 a wrong key, 403 no permission and 429 a limit exceeded. When a connection fails, look at that code first.

## From Level Marketing's experience: a broken link loses leads

Level Marketing is a Tashkent agency that has been working for three years. Leads from ads need to reach the CRM, or the salesperson never sees them. We advise testing every integration with a trial enquiry right after launch, then comparing the lead count in the ad account with the CRM from time to time.

Watch the link between Meta lead forms and your CRM closely: the form keeps working and people keep leaving requests while the integration may already be broken. We advise comparing the number of new leads in the ad account and in the CRM every morning. If they differ, check the key and permissions first, then the field names.

If a key is revoked or expires, the connection can stop silently. Keep a register: which key, where it is used and who is responsible. We can look for gaps in your lead flow in a [free audit](/en/request/).

With a new contractor, record every access you grant and close it when the work is done.

## What to do if a key leaks

Revoke it at once, create a new one and update every place. Check request logs and spending and contact support. If a key ended up in code, deleting the file is not enough, because it stays in the version history.

## Costs and limits

Set a monthly cap and alerts on paid APIs. Switch on IP or domain restrictions where available. When an employee leaves, rotate keys they saw. No-code tools such as [n8n](/en/blog/n8n-for-business/) also ask you to enter keys.

## A sample key register

| Service | Key name | Rights | Owner | Created |
|---|---|---|---|---|
| CRM | website-crm | write only | head of sales | 2026-12 |
| AI service | bot-ai | send requests | developer | 2026-12 |

Do not put the key itself in the table, only its name and where it is stored.

## Five safety rules

1. A separate key for each connection.
2. Least privilege: if reading is enough, do not grant writing.
3. Rotate keys at least once or twice a year.
4. Watch the logs for unusual requests.
5. Treat any message asking for your key as suspect, since it may be [phishing](/en/blog/what-is-phishing/).

## Where businesses meet keys

A Telegram bot token, a payment gateway key, SMS, telephony, maps and AI models all work this way. Sending website events from a server through the [Conversions API](/en/blog/meta-pixel-and-conversions-api/) needs a token too. Rights differ, so treat keys that touch money most strictly and give developers a separate test key.

### Accepting an integration

If a contractor builds it, ask for a connection diagram, proof that keys were created on the company account, a rule for who gets error alerts and a short guide. Send test leads, including a duplicate and a badly formatted number.

## Error codes and what to do about them

When an integration stops working, start from the response code instead of guessing. You can use this table before you even talk to a developer.

| Code | Meaning | First action |
|---|---|---|
| 400 | the request is malformed | check field names and formats |
| 401 | the key was not accepted | make sure it was copied in full and not revoked |
| 403 | not enough permission | check the key’s rights and your plan |
| 404 | address not found | compare the endpoint and API version |
| 429 | too many requests | wait and send less often |
| 500 and above | fault on the service side | retry later, check the status page |

These are the general meanings; the service usually states the exact reason in the response body, so keep that too. The key rule is that an unsent lead must not vanish: queue the failed request or alert the person responsible. Log the time and code, never the key itself.

## Questions and answers

### Is an API key free?

The key itself usually is; you pay for the amount of usage.

### Can I share my key with a contractor?

Better to create a separate one for them and revoke it when the work ends.

### What is the difference between a key and a token?

A key tends to be long-lived, while a token is temporary and carries specific permissions.

## Conclusion

An API key opens access to your money and data. Guard it like a password, narrow its rights and record where it is used.

## More on this topic

- [Using AI through an API: tokens, integrations and cost control](/en/blog/ai-api-for-business/)
- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [What is two-factor authentication and how to enable it](/en/blog/what-is-two-factor-authentication/)
