---
title: What is OpenCode and how to use the open coding agent
description: OpenCode is an open source AI coding agent. Learn how to install it, connect a model, set permissions, what the Go plan costs and where it helps a small firm.
date: 2026-12-27
slug: what-is-opencode-and-how-to-use-it
type: article
tags: OpenCode, AI agent, coding, terminal
key: opencode-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz3
---

OpenCode is an open source AI coding agent: you describe a task in plain language and it reads your project files, edits them and runs commands. It comes as a terminal tool, a desktop app and a web interface. Its main difference is that it is not tied to one vendor's models; you connect the provider yourself.

## What is OpenCode used for

It helps developers, and people who occasionally fix a website or bot, hand off repetitive work. According to the [official docs](https://opencode.ai/docs/), it runs on macOS, Linux and Windows on ARM64 and x64 processors. Very old CPUs such as Intel Core 2 are not supported.

Typical jobs:

- find and fix a small bug on a site or in a bot;
- explain how an unfamiliar project is organised;
- repeat one change across many files;
- write tests and short scripts.

For an owner with no technical background it is not a replacement for a developer, because somebody still has to check the output. We cover that approach in our guide to [vibe coding](/en/blog/vibe-coding-for-business/).

## How to install OpenCode

One command is enough, and which one depends on your system. Options listed in the docs as of December 2026:

| Method | Command | Good for |
|---|---|---|
| Install script | `curl -fsSL https://opencode.ai/v2/install \| bash` | macOS and Linux |
| Homebrew | `brew install anomalyco/tap/opencode-v2` | macOS and Linux |
| npm | `npm install -g @opencode/cli` | if Node.js is installed |
| Standalone binary | downloaded from the official page | handy on Windows |

The docs say Windows package managers are not supported, so take builds from the official site only. The desktop app is a separate download.

## How to use OpenCode: first steps

Connect a model provider first, then give a task inside the project folder.

1. Open a terminal in the project folder and start OpenCode.
2. Run `/connect`, choose a provider and sign in.
3. Run `/models` and pick a model.
4. Begin with a question: “What does this project do and which files matter most?”
5. Then assign one small task and review the changes in Git.

The [providers page](https://opencode.ai/docs/providers) shows that you can sign in with a ChatGPT Plus or Pro plan, use a Claude plan through an installed Claude Code, or add an API key.

## OpenCode pricing

The program is open source, but model usage may cost money. As of December 2026, the [OpenCode Go](https://opencode.ai/go) subscription is $10 a month and Go Plus is $40, plus tax where it applies. You can also top up a balance in the Console and pay per request, or use selected free models.

We found no official confirmation that cards issued in Uzbekistan are accepted, so check the payment page. The list of free models changes.

## From Level Marketing's experience: define the task before the agent

Level Marketing is a three-year-old marketing agency in Tashkent with more than 25 specialists in ads, social media, video and analytics, and over 200 projects behind it.

We run projects in six steps: brief and point A, strategy with plan against actual, content, launch, optimisation, and a report on point B. Our advice is to copy that order with a coding agent: write down what exists and what the result should look like, then delegate a single stage. Our own CRM has an AI assistant that checks the quality of sales calls, so “a person reviews what the model produced” is a practical matter for us.

If the site works but enquiries are still scarce, the cause may lie in the ads or the offer and not in the code. We can look at that in a [free audit](/en/request/).

## Permissions: what to restrict before you start

The agent can execute commands, so configure permissions. The [permissions docs](https://opencode.ai/docs/permissions) define three effects: `allow` runs without asking, `deny` blocks and `ask` waits for your decision.

A starting point for a small project:

```json
{
  "permissions": [
    { "action": "read", "resource": "*", "effect": "allow" },
    { "action": "read", "resource": "*.env", "effect": "deny" },
    { "action": "edit", "resource": "*", "effect": "ask" },
    { "action": "shell", "resource": "*", "effect": "ask" }
  ]
}
```

Rules apply in order and the last match wins. Keep passwords, tokens and customer exports out of the project folder. Before choosing a cheap or free model, read whether the provider trains on your requests. See our rules for [AI security in business](/en/blog/ai-security-for-business/).

## Example: a small shop bot in Tashkent

The case below is an illustrative example. A shop's Telegram bot shows order totals without delivery. The task for the agent could read:

```text
Find where the order total is calculated. Delivery is not being added.
Add 25,000 soums inside Tashkent and 45,000 soums for the regions.
Write your plan first and wait for my approval.
After the change, show three test calculations.
```

The check is simple: a 100,000 soum order should come to 125,000 in Tashkent and 145,000 in a region. Try both in the bot yourself.

Alternatives are [Codex](/en/blog/openai-codex-for-business/) and [Claude Code](/en/blog/claude-code-for-business/), each built around its maker's plans.

## What to check before accepting the result

When the agent says it is done, the job is not finished. Go through this list every time:

| Question | How to check |
|---|---|
| Which files changed? | read the `git diff` output |
| Any edits you did not ask for? | revert the extra lines |
| Did a key or password land in the code? | review new lines and `.env` |
| Does the main function work? | submit a test order or form yourself |
| Can you roll back? | commit before the change |

Try changes on a copy, not on the live server. If the agent is fixing the same error for the fourth time, start a new conversation with a shorter task, the full error text and the files it must not touch.

## Questions and answers

### Can I use OpenCode without programming skills?

You can start it, but judging whether the result is correct will be hard. Code that touches customer data or payments should be reviewed by a developer.

### Which models does OpenCode support?

It supports many providers, including OpenAI, Anthropic and Google, as well as locally hosted models. The `/models` command shows what is available to you.

### Does OpenCode work on a phone?

The core tools are meant for computers. You can connect to the web interface with the link produced by `opencode pair`; the docs describe the setup.

## Conclusion

OpenCode suits people who want to choose their own model. Start with Git, restrictions and small tasks. If what you really need is more enquiries from your website, [book a free audit](/en/request/).

## More on this topic

- [Codex vs Claude Code: which coding agent should you pick](/en/blog/codex-vs-claude-code/)
- [What is Warp terminal and how to use it with AI agents](/en/blog/what-is-warp-terminal-and-how-to-use-it/)
- [AI for programmers: tools, tests, deadlines and code privacy](/en/blog/ai-for-programmers/)
