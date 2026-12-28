---
title: What is Power Automate and how to use it: first flow
description: What is Power Automate and how to use it: flow types, official prices, the steps of a first automation and an example for a Tashkent business.
date: 2026-12-26
slug: what-is-power-automate-and-how-to-use-it
type: article
tags: Power Automate, automation, Microsoft, business
key: power-automate-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Power Automate is Microsoft’s service for automating repetitive work. It connects apps and runs actions when something happens: when a new form response arrives, for example, it writes a row to a spreadsheet and alerts the person responsible. You can start without code.

## Why use Power Automate

It removes the manual “copy, send, remind” routine. If a process follows a rule (when X, do Y), it can become a flow. Work that needs judgement or differs every time is better left to a person.

According to [Microsoft Learn](https://learn.microsoft.com/en-us/power-automate/flow-types), you start by signing up with a work or school Microsoft email. A personal address may give different options.

## Types of flows

| Type | What it does | When it fits |
|---|---|---|
| Cloud flow | runs on an event, a button or a schedule | mail, spreadsheets, messages, approvals |
| Desktop flow | repeats actions on a computer and in a browser | old programs without an API |
| Generative actions (preview) | you describe intent, the system picks actions | experiments |

“Preview” means the feature can still change, so do not rest a critical process on it.

## What Power Automate costs

From the [official pricing page](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing/), as of December 2026, billed yearly:

| Plan | Price | What you get |
|---|---|---|
| Free trial | 30 days | cloud flows and standard connectors |
| Premium | $15 per user per month | cloud and attended desktop flows |
| Process | $150 per bot per month | unattended desktop flows |
| Hosted Process | $215 per bot per month | with a Microsoft-hosted virtual machine |

Microsoft notes the prices are for information and the actual price may differ. Check at purchase whether your card from Uzbekistan is accepted. To see what your subscription includes, read [Microsoft 365 for business](/en/blog/microsoft-365-for-business/).

## Building your first flow

1. Describe the process in one sentence: “A form is filled, so notify the manager.”
2. Sign in to the Power Automate portal with your work email.
3. Choose a trigger, the event that starts it.
4. Add actions such as a spreadsheet row and a message.
5. Run it on test data.
6. Read the error history and name an owner.

A common chain is a form, Excel and Teams. Check connector names in the portal list.

## From Level Marketing's experience: automating the lead reply

Level Marketing is a marketing agency in Tashkent with more than 200 projects in 3 years, and replying to a lead within 30 minutes is our own rule. A late reply wastes the money spent on ads, so the first candidate for automation is usually “new enquiry, message to the owner, deadline”.

Across our ad accounts the average lead costs $1.59 in education and $4.39 in furniture and interiors. At those prices each missed lead is real money. We advise that the flow should not replace the manager: let it remind, and escalate to the head if there is no answer after 30 minutes. To check the path of your enquiries together, [book a free audit](/en/request/). After launch, log the average time to first reply for two weeks: that number shows whether the automation helped.

## An example for a Tashkent business

Illustrative case: a language centre receives 25 enquiries a day and an administrator copies them into a notebook. With a flow: form, then a row in Excel, then a Teams message to the branch administrator, then a reminder next day if the status is empty.

Estimate the saving (illustrative):

| Item | Value |
|---|---|
| Manual work per enquiry | 3 minutes |
| 25 enquiries a day | 75 minutes |
| Over 26 working days | 32.5 hours |
| Hour cost 25,000 soum | 812,500 soum a month |

Formula: saving = minutes × enquiries × working days ÷ 60 × hour cost. Subtract licences and setup time.

## What to prepare and avoid

- Draw the process first; the [business process template](/en/blog/what-is-a-business-process/) helps.
- Give each flow an owner and a backup, or it may stay under a departed employee’s account.
- Do not copy passport data or card numbers where they are not needed.
- Make sure the trigger does not call itself, or you get an endless loop.
- Open the error log once a week.

## Alternatives

Outside the Microsoft ecosystem, look at [Zapier AI](/en/blog/zapier-ai-for-business/) or Google Apps Script if you live in Google tools. No-code recipes are in [AI business automation](/en/blog/ai-business-automation/). The main test is which apps your team uses every day.

## A flow description template

Fill it in before building and agree it with the team:

> **Name:** new enquiry alert
> **Owner and backup:** …
> **Trigger:** form submitted
> **Actions:** add a spreadsheet row, message the administrator
> **On error:** who is notified
> **Data passed:** name, phone, branch
> **How we measure:** time to first reply

If you cannot fill it, the process is not defined yet, so settle it between people first.

## Common mistakes

- Packing everything into one huge flow, so the failing step is hard to find.
- Testing by messaging real customers.
- Skipping the connector tier and then meeting an unexpected licence requirement.
- Renaming a spreadsheet column and noticing too late that the flow broke.

## Questions and answers

### Is Power Automate free?

There is a 30-day trial. Ongoing use needs a plan or the rights in your Microsoft 365 subscription, depending on the connectors.

### Do I need to code?

Not for simple flows. Technical knowledge helps with complex conditions and API calls.

### Can it send Telegram messages?

Check the connector list and its tiers in the portal; otherwise an HTTP request to the Bot API is used, and a developer helps.

### What are desktop flows for?

For repeating clicks and typing in a program that has no API.

## Conclusion

Power Automate saves time on rule-based repetitive work. Start with one small process, name an owner and measure the result in hours. If ad enquiries get lost, a [free audit](/en/request/) reviews the path.

## More on this topic

- [AI business automation: 6 no-code recipes that pay back](/en/blog/ai-business-automation/)
- [Zapier AI explained: pricing, agents and lead automation](/en/blog/zapier-ai-for-business/)
- [Microsoft 365 for business: plans, free web apps and Copilot](/en/blog/microsoft-365-for-business/)
