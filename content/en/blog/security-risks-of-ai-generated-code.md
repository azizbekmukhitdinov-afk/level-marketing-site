---
title: Security risks of AI generated code
description: Security risks of AI generated code: exposed keys, access control, injection, fake packages, examples, a review routine and questions for a contractor.
date: 2026-12-27
slug: security-risks-of-ai-generated-code
type: article
tags: AI code, cybersecurity, vibe coding, development
key: ai-yozgan-kodda-qanday-xavflar-boladi
rubric: biznes
cohort: biz3
---

The main security risks of AI generated code are keys and passwords written into files, missing permission checks, unfiltered input that allows injection, outdated or non-existent libraries and wrong server settings. Code can work and still be unsafe, so each item needs its own check.

## Why it happens

A model writes code that fulfils your request and may never ask what a stranger could do. The answer sounds confident and the flaw is invisible. Someone who cannot code judges the result by how it looks. The [OWASP Top 10:2025](https://top10.owasp.org/2025/) groups exactly these weaknesses: access control, misconfiguration, supply chain, injection and more.

## The main risks

| Risk | Sign | What to do |
|---|---|---|
| Key in the code | `apiKey = "..."` in plain text | Move it to a server variable and replace the key |
| No access control | Change a number in the address and see others' data | Check ownership on the server for every request |
| Injection | Input is glued into a query | Parameterised queries and input validation |
| Suspicious package | Unknown or lookalike name | Check author and downloads in the official registry |
| Excess rights | Database open to all | Least privilege and tested rules |
| Verbose errors | Users see internals | Generic message, details in logs |

## A simple example: an exposed key

Illustrative case: AI put the key of an AI service for a chatbot into a file that runs in the browser. Once published, anyone can view the source, take the key and send requests at your expense. Fix: keep the key on the server only, let the browser call your server and limit requests there. More: [what an API key is](/en/blog/what-is-an-api-key/).

## Fake and outdated packages

AI may suggest a library that does not exist or has not been updated for years, and someone could have published a malicious package under that name. Before installing, check the name in the official registry, find its documentation and note the version.

## An access control example (illustrative)

A customer sees their order at `/order/1042`. If changing the number to 1041 reveals another person's name, phone and address, the code checked that the user was signed in but not that the order was theirs. The fix is on the server: compare the owner on every request. Hiding a button is not enough. Test it yourself with two trial accounts and made-up records.

## From Level Marketing's experience: customer data raises the bar

Level Marketing is a marketing agency in Tashkent. Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. A CRM holds people's names and numbers, so security there is not decoration. If you build an internal tool with AI, test it with made-up data first and load the real database only after permissions have been verified.

Give access by role: a manager sees their own customers and few people can delete. Close a leaver's account the same day. It is not marketing in the narrow sense, but the leads from your ads live there.

To discuss how to organise your enquiry flow, [request a free audit](/en/request/).

## Review routine

1. Search the code and repository for keys, using tools such as [secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning) (free for public repositories).
2. Create two accounts and see whether one can open the other's data.
3. Type odd characters and very long text into fields.
4. Review and update dependencies.
5. Test backup and restore.
6. Show important systems to a developer.

AI can also act as a reviewer: "Check this code for access control, injection and secrets; for each finding give file, line and fix." It will not catch everything.

## Questions for a contractor

Ask where keys are stored, how permissions are checked, how often backups run, who owns the code and who fixes bugs, and get the answers in writing. For payments or personal data, plan an independent review.

## When not to rely on it

Do not launch systems handling money transfers, medical records, passport data or a large customer base without a specialist. A small prototype or internal calculator is a fine place to learn. Where personal data is involved, check [the law](https://lex.uz/docs/4396419).

## If you find a problem

Stop the damage first: revoke the key and close the page. Work out what may have leaked and when, ask a lawyer about next steps if personal data is involved, fix, retest and write a short note that becomes a checklist item next time.

## Questions and answers

### Is AI code worse than human code?

Any unreviewed code is risky. With AI, much more appears quickly and less of it is read.

### Is antivirus enough?

No, it will not find a permission flaw in your logic.

### How do I know a key leaked?

Watch for odd spending and requests in the service account; replace the key if unsure.

### Are small sites at risk?

Yes, automated bots probe them too.

## Bottom line

Working code is no proof of safety. Check keys, permissions, input, packages and backups every time, and hire a developer for important systems.

## More on this topic

- [Checklist before launching a vibe coded app](/en/blog/checklist-before-launching-a-vibe-coded-app/)
- [What is an API key: how to get one and keep it safe](/en/blog/what-is-an-api-key/)
- [What is vibe coding? Meaning, tools and a worked example](/en/blog/what-is-vibe-coding/)
