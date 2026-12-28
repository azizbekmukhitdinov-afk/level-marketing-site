---
title: Checklist before launching a vibe coded app
description: Checklist before launching a vibe coded app: forms, mobile view, security, secret keys, backups, domain and HTTPS, with a table you can copy.
date: 2026-12-27
slug: checklist-before-launching-a-vibe-coded-app
type: article
tags: vibe coding, launch checklist, security, websites
key: vibe-coding-bilan-qilingan-saytni-ishga-tushirishdan-oldin
rubric: biznes
cohort: biz3
---

Before launching a vibe coded app, check at least six things: form submissions really arrive, the pages work on a phone, no secret keys are exposed, nobody can see other users' data, a backup exists and the domain with HTTPS works. Each has a concrete test below.

## Where these apps break

AI-built apps usually work on the happy path: correct input, fast internet, one user. Problems show at the edges: an empty field, very long text, a double click, a stranger who knows the address of an internal page. "It opens" is not the same as "it is ready". About the term: [what vibe coding is](/en/blog/what-is-vibe-coding/).

## Forms and orders

1. Submit the form from a phone and a computer.
2. Confirm it arrived in email, CRM or Telegram.
3. Send it with an empty field and check the error is clear.
4. Click the button twice; no duplicate should appear.
5. Cut the connection while sending and see what the user gets.

If payments are connected, test only in the provider's test mode and never type real card details into an AI chat.

## Phone and speed

Assume most visitors arrive on a smartphone: is text readable, are buttons tappable, are images light. Run the page through [PageSpeed Insights](https://pagespeed.web.dev/) and compress large images.

## Security basics

The [OWASP Top 10:2025](https://top10.owasp.org/2025/) puts broken access control first and security misconfiguration second. In practice:

- Can you open someone else's record by changing a number in the address?
- Does the admin page open without a password?
- Is an API key or password visible in the page source or network requests?
- Do error messages leak internal details?

If the code is on GitHub, read about [secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning), which is free for public repositories; private ones need a paid option. If a key leaked, revoke it at once and issue a new one.

## Copyable checklist

| Check | How | Done |
|---|---|---|
| Enquiry arrives | Send a test one | [ ] |
| Mobile view | Two screen sizes | [ ] |
| No secrets exposed | Page source, repository | [ ] |
| Others' data closed | Test with a second account | [ ] |
| Backup | Do a trial restore | [ ] |
| HTTPS and domain | Opens with https, no warning | [ ] |
| Data notice | What is collected and why | [ ] |
| Error alerts | Who gets them | [ ] |

## Who tests

The builder rarely sees their own mistakes. Invite one or two people who have not seen the site, give one task, "place an order", and note where they stall without helping. Record each bug as what I did, what I expected, what happened and a screenshot; an AI fixes such reports more accurately. Retest the main path after every change.

## From Level Marketing's experience: walk the path before ads

Level Marketing is a three-year-old marketing agency in Tashkent that has managed more than $700,000 of budgets in Meta ad accounts. Sending paid traffic to a broken form wastes money, so before switching on ads, go from the ad to the enquiry yourself and check who receives it. We aim to reply to a lead within 30 minutes, which is impossible if the notification goes nowhere.

For a price reference, across our accounts the average lead-form cost in education is $1.59. That is an advertising figure, and your site will differ, so compare your own form with a lead form on a small budget.

To review your funnel before launch, [request a free audit](/en/request/).

## Data and rights

If you collect names and phones, say why and ask only for what you need. Check the requirements of the [personal data law](https://lex.uz/docs/4396419) with a lawyer, and confirm you may use every image, font and text.

## After launch

In the first days compare enquiry counts in the ad account and CRM. Automate backups and restore once as a test. Save a version before editing, since an AI fix can break something else, and name who is responsible for repairs.

You can ask AI to review: "Find access control problems and exposed keys in this code and give a test step for each." A person still verifies the answer.

## Launch day

Avoid launching on a Friday evening or before a holiday. Publish early in a working day, send a test enquiry in the first hour, count real ones at midday and keep a way back, such as the previous version.

## When to call a specialist

If the site takes payments, has user accounts or stores customer documents, self-testing is not enough. Order a one-off review of permissions, keys, backups and server settings and ask for written findings ranked by urgency.

## Questions and answers

### Can I check without a developer?

Forms, phone view and backups yes. For payments or sensitive data, ask a specialist.

### A key is left in the code. What now?

Deleting the line is not enough; revoke it in the service and create a new one.

### Why HTTPS?

It encrypts traffic between visitor and site, and hosts usually enable it.

### How long does this take?

It depends on size; a small landing page can be checked in one sitting.

## Bottom line

Do not start ads until the list is closed: delivery of enquiries first, then keys and access, then backups.

## More on this topic

- [What is vibe coding? Meaning, tools and a worked example](/en/blog/what-is-vibe-coding/)
- [Security risks of AI generated code](/en/blog/security-risks-of-ai-generated-code/)
- [Vibe coding for business: building tools with AI, no developer](/en/blog/vibe-coding-for-business/)
