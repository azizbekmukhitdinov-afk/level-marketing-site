---
title: OpenClaw explained: personal AI agent, security and 3 safe uses
description: What OpenClaw is, who it suits, how it installs and why it is risky. A security checklist for owners, 3 safe tasks, a cost estimate and alternatives that need no self-hosting.
date: 2026-12-11
slug: openclaw-for-business
type: article
tags: openclaw, ai agent, security, automation, open source
key: openclaw-biznes-uchun
rubric: biznes
---

OpenClaw is an open-source (MIT licence) personal AI agent: it runs on your own computer, takes commands through messengers such as WhatsApp and Telegram, and acts on files, the browser and other tools. It is not an ordinary chatbot: the agent acts on your behalf, so it brings both benefit and risk. For most business owners the right answer is "test it in isolation first and never hand it your main accounts".

## What OpenClaw is and who makes it

According to its official GitHub page (github.com/openclaw/openclaw), OpenClaw is an open-source AI assistant that runs on your computer and connects to the chat apps you already use. The core is a local "Gateway" that manages sessions, tools, events and channel connections. Extensions (plugins and skills) are shared through ClawHub.

The project is stewarded by an independent OpenClaw Foundation; the page says there is no paid tier, hosted service or token. State, memory and credentials stay on your hardware. One important detail: the project has been renamed. Security write-ups describe it as Clawdbot, then Moltbot, then OpenClaw. The name changes gave scammers room to publish fake packages with similar names, so install only from the official page.

## What OpenClaw can do

According to the official page:

- channels: WhatsApp, Telegram, Slack, Discord, Google Chat, Signal, iMessage, Teams and 20+ more;
- models: cloud and local; the page names Claude, Codex and local models as swappable plugins;
- apps: macOS, iOS, Android, Windows and Linux;
- extended through tools and skills.

An agent is not the model itself but **the model plus the actions it is allowed to take**. The general concept: [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/).

## OpenClaw install: the short version

Per the official page the installer supports macOS, Linux, WSL2 and Windows and sets up Node.js if needed; an npm install requires a recent Node version, and there are Docker and Nix paths too. Exact commands change often, so take them only from the official documentation (docs.openclaw.ai). We do not give commands here: if you search "openclaw android" or "openclaw apk" you will land on unknown files.

The software is free, but if it needs an API key for a cloud model you pay for requests separately; a local model needs a powerful computer: [Local AI models: when a business needs them and what they cost](/en/blog/local-ai-models/). Check separately whether model payments and services work from Uzbekistan: we cannot guarantee it.

## Security: why this agent is a "dangerous toy"

An agent that can reach files, email and accounts is a very valuable target. In early 2026 security researchers (Palo Alto Networks, Kaspersky, Cisco and others) discussed this openly. The main risks:

- **Prompt injection.** An instruction hidden in an email, a website or a message the agent reads can push it into unwanted actions. The official documentation too asks you to treat outside content as untrusted.
- **Malicious skills.** Researchers reported hundreds of malicious extensions on ClawHub (counts differ by source); uploads later began to be scanned with VirusTotal, but the maintainers themselves said it is not a silver bullet.
- **Broad permissions.** In the main session tools run directly on your computer unless a sandbox is configured.
- **Fake names.** The renames created ground for fraud.

Sources: [Kaspersky analysis](https://www.kaspersky.com/blog/openclaw-vulnerabilities-exposed/55263/), [The Hacker News: VirusTotal scanning](https://thehackernews.com/2026/02/openclaw-integrates-virustotal-scanning.html), the official [security docs](https://docs.openclaw.ai/security).

### Security checklist for an owner

| Rule | Why |
|---|---|
| Separate computer, virtual machine or separate user | if breached, main data stays out of reach |
| Grant no payment, banking, admin or Meta Business rights | one mistake costs a lot |
| Start in read-only mode | you get recommendations, not actions |
| Do not install unfamiliar skills | risk of a malicious extension |
| Limit the incoming channel to an allowlist | strangers cannot give commands |
| Run `openclaw security audit` | recommended in the official documentation |
| Separate API key and a spending limit | the bill will not grow unexpectedly |

One gateway is one trust boundary: according to the official documentation the project is not designed to separate mutually hostile users inside one agent.

## From Level Marketing's experience: practical rules for working with agents

Level Marketing is a marketing agency in Tashkent, 3 years old: 25+ specialists (targeting, SMM, video, analytics), more than 200 projects and over $700,000 of ad budgets in Meta accounts. Below is a practitioner's advice to an owner who is thinking about a self-hosted agent.

First: **describe the process, then automate it.** Our process has 6 steps: brief and point A, strategy (plan versus actual), content, launch, optimisation, report and point B. An agent helps only a well-described process; if the process is chaotic, the agent will speed up the chaos.

Second: **hand the agent the cheapest mistakes first.** Across our ad accounts, average cost per Meta lead-form lead: electronics and tool stores about $0.39, clinics $0.49, education $1.59, furniture and interior $4.39. These are ad numbers, not sales. When a lead costs $0.39 there is no sense risking an account for an agent; and even in an expensive niche, access to the ad account, payments and CRM should not go to an autonomous agent.

Third: reply speed to a lead is critical. We answer leads within 30 minutes, and the AI assistant in our own CRM checks the quality of sales calls and reminds the team about leads with no call. The takeaway for you: let the agent propose, and keep the **decision and the sending** with a person.

For a free audit of your ads and process, [leave a request](/en/request/). On connecting data and safety: [What is an MCP server: connecting AI to your CRM and Sheets](/en/blog/what-is-mcp-server/).

## Who it suits and who it does not

**Fine to try:** a technically confident owner, a team with a spare computer, a marketer who wants to experiment.

**Not yet:** an accountant or sales department that works with banking, payments or the customer base; a company with no IT person; anyone who does not control what is installed on work computers.

## 3 safe uses

1. **A daily digest from open sources.** The agent only reads: news in your own niche, not competitors. The result is a 5-line message in Telegram. No accounts needed.
2. **Questions about a price list.** Not an internal document but an open price file: "which category is this product in?". A person checks the result.
3. **Reply drafts.** The agent writes a draft answer to a customer question and you press send. Template: "Customer question: …; our price: …; write a 3-sentence reply, do not change the price".

## A 7-day trial plan

If you still decide to try it, the order is:

- **Day 1:** a separate device or virtual machine, a separate user; signed out of your main accounts.
- **Day 2:** install per the official documentation, run the security audit command, restrict the channel to yourself.
- **Days 3–4:** read-only tasks (digest, answers from an open price list).
- **Day 5:** tasks with actions — drafts only; send by hand.
- **Day 6:** write down the model spend and the number of wrong answers.
- **Day 7:** decide: continue, restrict or remove. When removing, revoke the API keys too.

The plan answers at least one question: how many hours a week the agent saves and how many go into supervising it.

## Alternatives without your own server

If you want an agent as a service, there are cloud options such as [Manus AI explained: business agent, credits and checks](/en/blog/manus-ai-for-business/): no installation or server, but your data goes to a third party. A route to a first agent with no code: [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/). The difference between the two routes is a trade-off between control and convenience.

## Illustrative example: monthly cost

Illustrative example (prices depend on the plan). A spare old laptop and a cloud model via API.

| Item | Approximate price |
|---|---|
| Software | 0 (MIT) |
| Laptop | owned, 0 extra |
| Model requests | $10–30 a month (with a limit) |
| Setup time | 4–8 hours |

$10–30 ≈ 125,000 – 375,000 soums (illustrative rate of 12,500 soums per dollar), so the main cost is not money but **setup and supervision time**. If the agent does not save 3 hours a week, the project does not pay back.

## Questions and answers

### What is OpenClaw and does it cost money?
An open-source (MIT) personal AI agent; per the official page there is no paid tier. But the model API and a computer can still cost money.

### Is OpenClaw safe?
Not by itself: it can reach files and tools, and prompt injection and malicious skills are real risks. You need isolation, minimal permissions and the official security documentation.

### Where is OpenClaw on GitHub and how do I install it?
Only github.com/openclaw/openclaw and docs.openclaw.ai. Avoid other sites and APKs.

### Does a business need it?
Most small businesses do not need it right now. Trying it is reasonable on a separate device, with no payment or admin rights.

## Conclusion

OpenClaw is an interesting but risky tool: to be useful it needs isolation, minimal permissions and human supervision. Describe the process first, then give the agent the cheapest task. If you want your ads and funnel reviewed before automating, ask for Level Marketing's free audit.

## More on this topic

- [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/)
- [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/)
- [Manus AI explained: business agent, credits and checks](/en/blog/manus-ai-for-business/)
