---
title: Codex vs Claude Code: which coding agent should you pick
description: Codex vs Claude Code compared: pricing, where each one runs, project rule files, permissions and three situations showing which agent fits your work.
date: 2026-12-27
slug: codex-vs-claude-code
type: article
tags: Codex, Claude Code, AI agent, comparison
key: codex-yoki-claude-code-farqi
rubric: biznes
cohort: biz3
---

Codex is OpenAI's coding agent and Claude Code is Anthropic's. Both work in the terminal, in an IDE, in a desktop app and in the browser. If you already pay for ChatGPT, start with Codex; if you pay for Claude, start with Claude Code. For a limited free trial, Codex is the one available.

## The main differences between Codex and Claude Code

They differ mostly in the models and subscriptions behind them and in the project instruction files. The table follows official pages as of December 2026.

| Criterion | Codex | Claude Code |
|---|---|---|
| Maker | OpenAI | Anthropic |
| Models | GPT family | Claude family |
| Where it runs | terminal, IDE, desktop, web, iOS | terminal, IDE, desktop, web |
| Project rules file | `AGENTS.md` | `CLAUDE.md`; reads `AGENTS.md` if there is none |
| Free plan | limited, in the desktop app | not included |
| Paid tier with terminal and web | ChatGPT Plus, $20 a month | Claude Pro, $20 a month ($17 billed yearly) |
| API key use | yes, at API rates | yes, through a Console account |

Sources: [Codex pricing](https://learn.chatgpt.com/docs/pricing), [Claude plans](https://claude.com/pricing) and the [Claude Code docs](https://code.claude.com/docs/en/overview).

## Pricing: which is cheaper

The entry paid tier is nearly identical at $20 a month before tax. Above it, ChatGPT Pro starts at $100, Claude Max is $100 and Ultra $200. ChatGPT also sells a cheaper Go plan, where Codex is meant for light tasks.

The real difference is in limits: how much work the same money buys depends on the model and task size. Pay for one month and measure on your own project. Uzbekistan appears in both companies' supported lists ([OpenAI](https://developers.openai.com/api/docs/supported-countries), [Anthropic](https://www.anthropic.com/legal/supported-regions)), though whether a local card goes through is a separate question.

## Safety and permissions

Both let you control edits and commands. The [Codex docs](https://learn.chatgpt.com/docs/agent-approvals-security) say network access is off by default and an operating system level sandbox limits file access locally. Claude Code has [permission rules](https://code.claude.com/docs/en/permissions) and permission modes, so you decide what is asked and what is blocked.

With either one, keep passwords and customer databases out of the project folder.

## From Level Marketing's experience: pick the tool for the job

Level Marketing is a marketing agency in Tashkent that has operated for three years, with over 25 specialists and more than $600,000 of ad budgets managed in Meta accounts.

In advertising we judge a tool by results, not popularity: plan is compared with actual and then optimised. Do the same with agents. Give both three identical tasks and note the time, the number of mistakes and how much rework followed. The AI assistant in our own CRM checks sales call quality, and the lesson carries over: a model's verdict supports human judgement without replacing it.

Write the comparison on one page: task, agent, time, errors and decision. When you return to it a month later, you can decide about renewing the plan without guessing.

If you need more customers rather than more software, ask for a [free audit](/en/request/).

## Three situations: which one to take

The deciding factors are the subscription you already have and who checks the output.

| Situation | Suggestion |
|---|---|
| Team already works in ChatGPT | start with Codex, no new plan needed |
| Team writes documents in Claude | Claude Code, one subscription covers both |
| Small Tashkent shop, site kept by a freelancer | use what the freelancer knows; Git and a backup matter more |

**Using both** also works: one writes code, the other reviews the changes. Both read shared rules in `AGENTS.md` if the project has no `CLAUDE.md`. It does mean two subscriptions, and a small project usually needs one.

## A test task for a fair comparison

Give each agent the same text:

```text
Study the project and explain it in 5 lines. Then make the enquiry form show
a clear message if the phone number is not in +998 format.
Show your plan first. After the change, give 3 test numbers and expected results.
```

Score whether the plan was clear, whether unrelated files stayed untouched and whether the test numbers really behaved that way. Use a 1 to 5 scale.

## Moving from one agent to the other

Switching is easy because both work on an ordinary project folder. The code stays, only instructions and permissions move.

1. Put project rules in `AGENTS.md`: stack, test command, folders that are off limits. [Codex reads it before working](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and Claude Code reads it when there is no `CLAUDE.md`.
2. Set permissions again in the new agent; they do not carry over.
3. In week one give only small tasks and commit after each.
4. Cancel the old plan after comparing results.

## Common mistakes when choosing

- Buying a plan because of a demo video, which usually shows a simple project.
- Giving the two agents different tasks and comparing outcomes.
- Forgetting limits: reading a large project uses them quickly.
- Working without a backup.
- Sharing one account across a team, which hides who did what.

## Questions and answers

### Which is easier for a business owner who cannot code?

Both take plain language instructions. The one whose chat you already know will feel easier, but have a specialist review the result.

### Can I use both on one project?

Yes. Just do not let them edit the same files at once: let one finish and commit before the other starts.

### Is there a free option?

Codex can be tried on the free ChatGPT plan with limits. Claude Code needs a paid plan or an API account.

## Conclusion

There is no universal winner: your subscription, limits and team habits decide. Test both on the same tasks for a week. If lead quality from your website is the real issue, [request an audit](/en/request/).

## More on this topic

- [OpenAI Codex for business: what it is, pricing and risks](/en/blog/openai-codex-for-business/)
- [Claude Code: what it is and what a non-coder can build](/en/blog/claude-code-for-business/)
- [What is OpenCode and how to use the open coding agent](/en/blog/what-is-opencode-and-how-to-use-it/)
