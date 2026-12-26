---
title: What is Gumloop and how to use it: agents and pricing
description: What is Gumloop? A no-code platform for AI agents and automation: Pro price, trial, your first agent, safety and alternatives.
date: 2026-12-26
slug: what-is-gumloop-and-how-to-use-it
type: article
tags: gumloop, ai agents, automation, no-code
key: gumloop-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Gumloop is a platform for building AI agents and automated processes without code. You give an agent a goal, access to apps and rules, and it carries out multi-step work. The company presents itself as an enterprise AI agent platform. There is a Pro plan for smaller teams and Enterprise for large organisations.

## What Gumloop is used for

It takes over repetitive work a person does by hand across apps. According to the [Gumloop documentation](https://docs.gumloop.com/getting-started/what_is_gumloop), agents read and act in business systems, access is scoped and important steps can require human approval. Examples:

- reading a new enquiry and adding it to a CRM;
- assembling a weekly report;
- preparing a client summary before a meeting;
- sorting support requests.

## Key terms

| Term | Meaning |
|---|---|
| Agent | a helper that chooses steps toward a goal |
| Connector | a link to an app |
| Credit | the unit of usage |
| Human-in-the-loop | a person approves important actions |
| Audit | what the agent did is logged |

See [AI agents for business](/en/blog/ai-agent-for-business/) for the concept.

## Pricing

According to the [credits documentation](https://docs.gumloop.com/core-concepts/credits), as of December 2026 Pro costs $37 a month with 20,000 credits. Eligible new subscribers get a 14-day Pro trial that needs a payment method and converts unless cancelled. Enterprise is priced individually. No permanent free plan is listed, and credits do not roll over except on Enterprise. The public [pricing page](https://www.gumloop.com/pricing) currently shows only Enterprise, so confirm the Pro terms when you sign up.

Illustratively, if one run uses 40 credits, 20,000 covers 500 runs. Real use depends on the task.

## How to start

1. Register at gumloop.com.
2. Pick one task and describe it plainly.
3. Create an agent with a goal and limits.
4. Connect only the apps needed.
5. Run it on test data and review each step.
6. Add approval to important actions before giving it to the team.

Note the trial cancellation date in your calendar.

## Instruction template

```
Task: read a new enquiry and write a short CRM note.
Fields: name, phone, service, urgency (low/medium/high).
Rule: if the phone is missing, do not invent it, write "none".
Forbidden: promising price or dates.
Output: a Telegram message to the manager.
```

## From Level Marketing's experience: look at the process first

Level Marketing is a marketing agency in Tashkent trusted by 30+ brands. The AI assistant in our CRM checks sales call quality and reminds the team about leads with no call. We are not saying we use Gumloop.

Our advice is to write down how a person does the job before building an agent. We aim to answer a lead within 30 minutes, and such a clear deadline also measures an agent. Across our ad accounts the average Meta lead-form cost is $0.49 for clinics and $1.71 in dentistry (a small sample). These are ad figures, not sales. Even a cheap lead is a loss if it vanishes. Find the step where an enquiry waits longest and start there. To examine your process, [request a free audit](/en/request/).

## Example: a weekly report

Illustratively, a social media team gathers figures for 5 clients on Mondays, 30 minutes each, 2.5 hours in total. An agent pulls data from a sheet and drafts, and a person checks each in 8 minutes, 40 minutes in all. The saving is 110 minutes a week, a plan until a trial confirms it.

## Safety

Do not give an agent access to everything. Payments, deletion and bulk messages need approval. Find out where personal data is processed, and disconnect departed staff's connections.

## Testing before handing it to the team

Agent answers can vary between runs, so one success is not enough. Prepare at least 20 different inputs: ordinary, incomplete, contradictory and in another language, with the expected result for each, such as writing "none" when a phone is missing, not promising a price and keeping spam out of the CRM. After fixing an instruction, run all of them again, and spot-check ten random actions in the log each month.

## Alternatives

For strict step chains use [n8n](/en/blog/n8n-for-business/); for many integrations and an easy start, [Zapier AI](/en/blog/zapier-ai-for-business/). Gumloop appeals to teams that want agent autonomy with control.

## When you do not need it

Not every process needs an agent. If steps never change, such as writing a form into a sheet, a simple chain is cheaper and clearer. A task done once or twice a month may not repay the setup time, and messy data should be cleaned first. Log for a week how often the task happens and how long each takes.

## Questions and answers

### Is Gumloop free?

The documentation lists no permanent free plan, only a 14-day Pro trial with a payment method.

### Do I need to code?

No, but you must describe processes precisely and analyse errors.

### Can I pay from Uzbekistan?

We found no official statement; test your card first.

### How is it different from Zapier?

Zapier centres on fixed chains, Gumloop on work driven by agents.

## Conclusion

Gumloop is meant for teams ready to delegate repetitive work to agents under control. Test one task, measure credits and allow no unapproved actions. A [free audit](/en/request/) can help choose the process.

## More on this topic

- [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/)
- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [Zapier AI explained: pricing, agents and lead automation](/en/blog/zapier-ai-for-business/)
