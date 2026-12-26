---
title: What is Activepieces and how to use it: pricing and example
description: What is Activepieces? A no-code automation and AI agent platform: free plan, self-hosting option, setup steps and a lead-handling flow.
date: 2026-12-26
slug: what-is-activepieces-and-how-to-use-it
type: article
tags: activepieces, automation, ai agents, no-code
key: activepieces-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Activepieces is a platform that connects apps and runs repetitive work automatically: you pick a trigger, then add steps. It includes flows, AI agents and built-in tables. You can start free in the cloud or host it on your own server, and simple automations require no programming at all.

## What Activepieces is used for

It moves data that a person would otherwise copy by hand. According to the [official documentation](https://www.activepieces.com/docs), there are three building blocks:

- **Flows**: a trigger followed by the steps you choose;
- **Agents**: AI helpers that complete tasks using your apps;
- **Tables**: your data in rows and columns.

The vendor lists more than 760 apps. You can build a flow by hand or describe it in chat and let AI draft it; chat building is marked beta. For the general idea behind such chains, read [what an AI workflow is](/en/blog/what-is-an-ai-workflow/).

## Pricing: free and paid plans

The free plan needs no card. Figures from the [pricing page](https://www.activepieces.com/pricing) as of December 2026:

| Plan | Monthly price | Credits a month | Users | Over the limit |
|---|---|---|---|---|
| Free | $0 | 1,000 | up to 5 | waits for next month |
| Plus | $20 | 10,000 | up to 5 | $0.007 per credit |
| Team | $200 | 50,000 | 25 | $0.007 per credit |
| Ultimate | custom | custom | unlimited | volume rates |

The pricing page says one flow run costs 1 credit however many steps it has, while AI steps and agent tool calls are charged on top, so watch the counter during your first week. The core code is published under the [MIT licence](https://github.com/activepieces/activepieces/blob/main/LICENSE), while enterprise folders have separate terms. A self-hosted copy still costs server rent and maintenance time.

## How to start: six steps

1. Create an account on activepieces.com.
2. Write down one manual task, such as "a form is submitted, the manager gets a message".
3. Create a flow and choose a trigger: a form, a new table row or a webhook.
4. Add actions and authorise each app.
5. Run it with test data and check every step.
6. Publish and review the run log for a week.

Webhooks and connections rely on APIs; if that is new to you, see [what an API is](/en/blog/what-is-an-api/).

## From Level Marketing's experience: automate for response speed

Level Marketing is a marketing agency in Tashkent with 25+ specialists, and 30+ brands trust us. Our working standard is to reply to a lead within 30 minutes, and the AI assistant in our own CRM reminds the team about leads that have not been called.

The practical lesson for anyone testing Activepieces is to make the first flow about money. A form or Instagram enquiry should reach a table and the responsible manager at once. Across our ad accounts the average Meta lead-form cost is $1.59 in education and $1.89 in B2B and production. These are advertising figures, not sales. An unseen enquiry at that price is wasted budget. We advise sending a test enquiry yourself after setup and timing how long the message takes to arrive. If you want an outside look at your funnel, [request a free audit](/en/request/).

## Example: from lead form to manager

This is an illustrative example: a learning centre in Tashkent collects sign-ups for an open lesson.

| Step | What happens | Check |
|---|---|---|
| Trigger | the site form sends a webhook | is the phone filled in |
| 1 | the number is normalised | does it start with +998 |
| 2 | a row is added to a table | are duplicates flagged |
| 3 | the manager gets a Telegram message | name, course and source present |
| 4 | a reminder arrives after 30 minutes | is the status "called" |

A rough load estimate, also illustrative: 20 enquiries a day makes 20 × 30 = 600 runs a month, which is 600 credits without AI steps and fits the free 1,000. An AI step raises the total, and a test week will show by how much.

## Alternatives: when to choose something else

| Tool | Best when |
|---|---|
| Activepieces | you want agents and flows together, maybe self-hosted |
| n8n | a developer is available and logic is complex |
| Make | a visual canvas with ready modules suits you |
| Zapier | you want the simplest setup and many apps |

See our notes on [n8n](/en/blog/n8n-for-business/) and [Zapier AI](/en/blog/zapier-ai-for-business/).

## Limits and safety

Automation multiplies mistakes as quickly as good work. Do not send passport numbers, card details or medical data to an AI step, give each connection only the permissions it needs, and remove access for people who leave. Test any customer-facing message on your own number first. We found no specific statement about payment from Uzbekistan on the official page, so check that your card works before choosing a paid plan.

## Questions and answers

### Is Activepieces free?

Yes. The Free plan includes 1,000 credits a month, unlimited flows and up to 5 users. When credits run out, work waits for the next month.

### Do I need a developer?

Not for a form, table and message chain. Self-hosting or a custom API connection does need technical help.

### How is it different from n8n?

Both build flows and can be self-hosted. Pricing units, interface and ready connectors differ, so compare them on one real task.

### Can it handle Uzbek or Russian text?

Text passes through flows as ordinary data. The quality of an AI step depends on the model you choose, so test with your own messages.

## Conclusion

Activepieces is a sensible way to test enquiry handling and notifications on a free plan. Build one flow, measure usage, then decide about paying. If you are not sure where leads get lost, start with a [free audit](/en/request/).

## More on this topic

- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [Make vs n8n: which automation tool to choose](/en/blog/make-vs-n8n/)
- [AI business automation: 6 no-code recipes that pay back](/en/blog/ai-business-automation/)
