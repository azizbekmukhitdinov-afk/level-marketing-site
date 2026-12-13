---
title: What is IFTTT: free plan, AI and 3 Telegram automations
description: What IFTTT is, how many credits the free plan gives, what its AI and MCP do, 3 simple automations with Telegram and Sheets, and a table against Zapier, Make and n8n.
date: 2026-12-13
slug: ifttt-for-business
type: article
tags: ifttt, automation, telegram, google sheets, ai
key: ifttt-biznes-uchun
rubric: biznes
---

IFTTT ("If This Then That") is an automation platform that connects services: an event in one app triggers an action in another. Such a link is called an applet. As of December 2026 the official site offers a free plan with 1,000 credits a month, unlimited applets and more than 1,000 services.

## What IFTTT is and how it works

An applet has two parts: a trigger (what starts it) and an action (what is done). For example: "when a row is added to a Google Sheet, send a message in Telegram". You set it up once, and it keeps running.

The official [plans page](https://ifttt.com/plans) says credits power everything: applet runs, MCP usage and AI features all draw on the monthly allowance. Your job is to estimate in advance whether your volume fits.

It is a no-code tool: no developer is needed, but you still have to design the logic of the chain yourself. For complex chains (conditions, filters, data processing) specialised tools are usually used; they are covered below.

## IFTTT free plan and paid plans

According to the official page the Free plan costs $0, gives 1,000 credits a month, has all features unlocked, unlimited applets and all services. The paid plans (as of December 2026, in dollars):

| Plan | Per month | Billed annually | Credits / month | Polling speed |
|---|---|---|---|---|
| Free | 0 | 0 | 1,000 | every hour |
| Starter | 4.99 | 41.88 | 5,000 | every 15 minutes |
| Pro | 7.99 | 65.88 | 20,000 | every 5 minutes |
| Pro+ | 19.99 | 167.88 | from 100,000 | every 5 minutes |

"Polling speed" is how often IFTTT checks whether your service has a new event. Pro+ allows several accounts per service. Prices change, and payment from Uzbekistan is not guaranteed to work: open the official page before signing up.

## AI in IFTTT: what is confirmed

The official page mentions: AI inside applets (AI Agent, Summarizer, Translator), applets built from a plain-language description (AI-generated Applets) and IFTTT.ai MCP. Which plan includes what is shown in the plans table, and that table changes.

### What IFTTT MCP is

MCP is a standard for connecting AI assistants to outside services. According to the official page, IFTTT.ai MCP connects assistants such as Claude, Cursor and ChatGPT to IFTTT so they can run your applets and use your connected services. It also spends credits.

In practice you tell ChatGPT "send a reminder for tomorrow to my Telegram channel" and it does so through IFTTT. Take care with this link: give the AI access only to the applets it needs, and do not connect customer data.

## IFTTT interface language and the app

"IFTTT in Russian" is a common search. The official pages are in English; the site does not list a Russian or Uzbek interface. Your team has to be ready to work in English, and if that is inconvenient, choose another tool.

About the mobile app ("ifttt app"): check on your own device whether it is in the app store and available for Uzbekistan; the main setup is still done in the applet editor (Applet composer) in the browser.

## Which services connect: Telegram, Sheets, Instagram

From the official service pages:

- [Telegram](https://ifttt.com/telegram): send messages and photos to chats and channels.
- [Google Sheets](https://ifttt.com/google_sheets): watch for changes in a spreadsheet, add or update rows.
- [Instagram](https://ifttt.com/instagram): save and share photos and videos across other platforms. The page notes that Instagram now requires a business account.
- [Webhooks](https://ifttt.com/maker_webhooks): connect any app or device that sends or receives a web request to 1,000+ services on IFTTT.

Exact trigger and action names appear in the applet editor and may change. Passing Meta lead-form enquiries to a CRM and Telegram is not confirmed on the IFTTT pages; for that job see [Albato explained: Meta lead form to CRM and Telegram, 2026 plans](/en/blog/albato-for-business/).

## 3 simple automations for a small business

In IFTTT an applet is built like this: the "Create" button, pick a trigger, pick an action. Or you describe the task in plain words and IFTTT builds the applet (an AI-generated applet).

### 1. New row with an enquiry → Telegram message

Task: an enquiry from a Google Form or Sheet appears for the manager in Telegram. Trigger: a new row in Google Sheets; action: a message in Telegram. Text template:

> New enquiry: {{name}}, {{phone}}, {{service}}. Call within 30 minutes.

For the Google Forms side see [What is Google Forms: surveys, quizzes and Telegram alerts](/en/blog/google-forms-for-business/). The free plan has a drawback here: polling happens every hour, so the message can arrive up to 60 minutes late.

### 2. New post → another network

Task: a post from Instagram is copied to a Telegram channel. Trigger: a new Instagram post (a business account is needed); action: photo and text to the Telegram channel. The gain: you post once and it appears in two places. Check: on the first post make sure the text and photo arrive correctly; sometimes they get cut.

### 3. Calendar reminder

Task: every Monday at 9:00 a reminder about the weekly plan for the team. The IFTTT page gives an example: "Every Monday at 9am, email me a reminder to plan my week", so you can create an applet by writing in plain words. Move it to Telegram:

> Every Monday at 9:00 post in our Telegram group: "Weekly plan: 3 main tasks and who owns what".

## From Level Marketing's experience: automation does not replace an owner

We are Level Marketing, a Tashkent agency trusted by 30+ brands, with more than 25 specialists. One rule is worth applying to any automation of enquiries: an automation should shorten the delay, not replace a person.

Our standard is to reply to a client within 30 minutes of an enquiry. On the free IFTTT plan polling runs once an hour, so the notification itself can be 60 minutes late: not enough for a 30-minute standard. The nearest options are Starter (every 15 minutes), Pro (every 5 minutes) or a tool built for lead forms.

Across our ad accounts the cost of a lead depends heavily on the niche, so the price of a delay differs too:

| Niche | Average cost per lead (lead forms, up to November 2026) |
|---|---|
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |

These are ad numbers, not sales. The rule: where an enquiry is more expensive (real estate, for example), every late reply costs real money, so choose a plan that polls every 5 minutes or a direct integration.

Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. The takeaway for you: if an automation sends a message but nobody is assigned to call, the enquiry will still be lost. When planning a chain, write the responsible person into it. For a free audit [leave a request](/en/request/) and we will go through the path of an enquiry together.

## IFTTT against Zapier, Make and n8n: a neutral comparison

The table uses verified criteria only. For the other tools, see their own articles.

| Criterion | IFTTT | Zapier, Make, n8n |
|---|---|---|
| Unit of billing | monthly credits (Free 1,000) | each has its own: see the articles |
| Polling on the free plan | every hour | check the pricing page |
| Interface language | English (no other listed on the site) | check the pricing and language pages |
| Self-hosting | not mentioned on the official pages | for n8n see [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/) |
| AI | AI Agent, translation, MCP | [Zapier AI explained: pricing, agents and lead automation](/en/blog/zapier-ai-for-business/), [Make AI agents explained: credits, lead routing and n8n](/en/blog/make-ai-agents-for-business/) |

A general rule: IFTTT is convenient for simple "one event, one action" chains. If you need several steps in a row, data processing and lead-form to CRM transfer, look at one of the tools above. More recipes are in [AI business automation: 6 no-code recipes that pay back](/en/blog/ai-business-automation/).

## When IFTTT is not enough

Time to look elsewhere if:

- one enquiry needs several linked actions (a CRM card, a sheet entry, a task for a manager);
- credits run out quickly and the plan you need does not suit you;
- even 5-minute polling is too slow;
- the team struggles with an English interface;
- customer data goes to a third-party service and you are not comfortable with that.

On customer data: a name and a phone number are personal data. Before passing them through a foreign service, read its privacy terms and send only the fields you need.

## Illustrative example: credit count

Illustrative example (the official page does not state how many credits one applet run uses, so we assume "one run is 1 credit"; check the real usage in your account).

- 25 new enquiries a day → a Telegram message: 25 × 30 = 750 runs.
- Weekly reminder: 4 runs.
- Instagram post copy, 12 posts a month: 12 runs.
- Total 766 runs: this fits the free 1,000 credits, with 234 to spare.

If each enquiry makes 2 actions (Telegram plus a sheet entry) and each is counted separately, it becomes 25 × 30 × 2 = 1,500 and the free plan is not enough. So during the trial month watch your credit use, then choose a plan.

## Questions and answers

### What is IFTTT?

IFTTT is an automation platform that connects services: an event in one app triggers an action in another.

### Is IFTTT free?

There is a free plan: 1,000 credits a month, unlimited applets and all services. Polling runs every hour. Paid plans start at $4.99 (as of December 2026).

### Does IFTTT work with Telegram?

Telegram is among the official services: you can send messages and photos to chats and channels. Check the exact triggers in the applet editor.

### What is IFTTT MCP?

IFTTT.ai MCP is a way to connect AI assistants such as Claude, Cursor and ChatGPT to IFTTT: they can run your applets, and this spends credits.

## Conclusion

IFTTT is a light tool that suits "one event, one action" jobs: the free plan lets you test 3 simple chains. But if the speed of answering enquiries matters, take the polling frequency into account. To go through automation and advertising together, ask for Level Marketing's [free audit](/en/request/).

## More on this topic

- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [Zapier AI explained: pricing, agents and lead automation](/en/blog/zapier-ai-for-business/)
- [Albato explained: Meta lead form to CRM and Telegram, 2026 plans](/en/blog/albato-for-business/)
