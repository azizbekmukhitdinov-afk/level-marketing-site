---
title: Google Jules: what it is, limits and the 31 Dec 2026 shutdown
description: What Google Jules was: an asynchronous AI agent for GitHub. Plans and daily limits, why Google is shutting it on 31 Dec 2026, what to use instead, a PR checklist.
date: 2026-12-11
slug: google-jules-for-business
type: article
tags: Google Jules, AI agent, GitHub, code review, Antigravity
key: google-jules-biznes-uchun
rubric: biznes
---

Google Jules is an asynchronous AI agent for a project on GitHub: you write a task, it changes the code on a cloud virtual machine and leaves a ready pull request (PR). The key news: Google announced it will wind Jules down on 31 December 2026, and since 11 November it has been read-only. So this article covers two things: what Jules did, and what to use for that job now.

## What Google Jules is (google jules ai)

The official [jules.google](https://jules.google/) describes Jules as an "autonomous coding agent". It worked like this: you pick a GitHub repository and branch, write a task in plain language, Jules clones the project onto a cloud virtual machine and drafts a plan, you approve it, a diff of the changes is shown, and a PR is opened. You could also assign a task in GitHub by giving an issue the "jules" label.

The difference from ordinary AI editors such as [Cursor AI](/en/blog/cursor-ai-for-business/) is that you do not sit beside it. You hand over a task, do something else, and get a notification when it is ready. That is why it is called asynchronous.

## Jules is shutting down: what happened and what to do

The [Jules changelog](https://jules.google/docs/changelog/) carries a "Jules Turndown" notice dated 29 October 2026. From it:

- Jules will wind down on 31 December 2026;
- sessions could be finished until 11 November 2026, then it is read-only until the end of the year;
- the reason: Google is unifying its agentic coding efforts, and lessons from Jules shape products such as Antigravity;
- your code, branches and PRs stay in GitHub, while settings, environment variables, scheduled tasks, memories and session history can be exported: `npm install -g @google/jules`, then `jules login`.

Today, 11 December 2026, per the notice you cannot start a new task. If Jules holds settings or history you need, export them before 31 December. A search for "google jules download" will only lead to the CLI (Jules Tools) for export; Jules itself cannot be installed anew.

What to use instead: Google points people to [Google Antigravity](/en/blog/google-antigravity-for-business/). Other options are [OpenAI Codex](/en/blog/openai-codex-for-business/), [GitHub Copilot](/en/blog/github-copilot-for-business/) and [Devin](/en/blog/devin-ai-for-business/). For Google's terminal agent see [Gemini CLI](/en/blog/gemini-cli-for-business/).

## Jules plans and limits (google jules models, google jules argon)

Until the shutdown the plans page listed ([jules.google/docs/usage-limits](https://jules.google/docs/usage-limits/)):

| Plan | Tasks per day | Concurrent | Model |
|---|---|---|---|
| Jules (free) | 15 | 3 | Gemini 2.5 Pro |
| Jules in Pro | 100 | 15 | higher access to newer models (from Gemini 3 Pro) |
| Jules in Ultra | 300 | 60 | priority access to newer models |

Paid plans came through Google AI Pro and Ultra subscriptions and only for personal @gmail.com accounts. The daily limit was counted in a rolling 24-hour window.

About the "google jules argon" query: the Gemini 4 Argon model appears in Antigravity's list of models for enterprise customers, and we did not find it on Jules pages. So Argon is tied to Antigravity, not to Jules.

## Google Jules API key and API: what became of them

In October 2025 Jules gained a REST API and a command-line tool. With an API key you could call Jules from your own system, for example when an error report arrived. Since the shutdown is announced, building new integrations makes no sense: look at the Antigravity SDK or the API of whichever new agent you choose. Treat old integrations as dead after 31 December.

## 3 jobs to delegate to this kind of agent

These three suit any asynchronous agent (Jules and its successors): the result arrives as a PR that can be checked.

**1. A bug fix.** Prompt: "The lead form shows an error when the phone is entered as '+998 90 123 45 67'. Find the cause, fix it and add a test for this case. Do not touch other files."

**2. Writing tests.** Prompt: "Write tests for the parseQueryString function in utils.js: empty string, repeated key, special characters." This is one of the example tasks given in Jules's own documentation.

**3. A dependency update.** Prompt: "Update the project's packages to the latest stable versions, run the tests and describe in the PR what changed." This is the riskiest one: an update can break the site, so check the PR against the list below.

## How Jules was set up: environment, AGENTS.md and limits (google jules app)

To start you signed in at jules.google with a Google account, connected GitHub and chose repositories. Each task ran on a fresh virtual machine: the repo was cloned, dependencies installed, changes made. To make the project build you could supply a setup script ([docs](https://jules.google/docs/)). A mobile "google jules app" does not appear in the official documentation: it worked in the browser.

The limits were clear:

- long-running commands such as `npm run dev` were not supported in setup scripts, only separate install and test commands;
- the agent worked best with JavaScript/TypeScript, Python, Go, Java and Rust;
- an `AGENTS.md` file in the project root gave the agent rules: how to run the code and in what style to write.

The last point is useful today too: a one-page rules file for any agent is the same as a brief. Put in the project's purpose, the test command and a list of files that must not be touched. Without such a file every agent starts guessing.

## From Level Marketing's experience: how a form bug eats your leads

We are a marketing agency in Tashkent: 3 years old, more than 25 specialists, more than 200 projects and over $700,000 of ad budgets managed in Meta accounts.

Of all the bugs an agent fixes, the costliest is a bug in the lead form. Ads keep spending while leads vanish. A numeric illustration (illustrative example): at 10 leads a day and $1.50 per lead, ad spend is $15 a day. If the form is broken for 3 days, about 30 leads do not arrive and $45 of ad money is wasted, not counting lost sales. The ad specialist notices first: the lead count falls sharply.

Practical rules for you:

- After any developer or agent touches the site, send a test lead yourself and confirm it reaches the CRM or Telegram. Our rule is to reply to a client within 30 minutes, and it works only if the lead arrives.
- Do not take the agent's word that "it works"; check the result. The AI assistant in our CRM reminds the team about leads with no call: a lost lead is caught by exactly this kind of control layer.
- If the lead count in an ad report suddenly drops, the first thing to check is the form.

This is practitioner advice that holds for any coding agent. To check whether your ads and site collect leads correctly, [leave a request for a free audit](/en/request/).

## How to review an agent's PR: a checklist

Even if the agent wrote "done", you or your developer should check:

| Check | Why |
|---|---|
| Only the requested files changed | Agents sometimes touch extra things |
| Tests passed and a new one was added | "It works" is not evidence |
| No keys, passwords or tokens in the code | Jules's own docs ask you not to commit secrets |
| The site opens after package updates | An update can break the site |
| The form works on a test copy | It is the main income path |

Jules's official FAQ says code runs in a cloud virtual machine with internet access and should be treated like a public or shared compute surface. On secrets: [AI and data privacy](/en/blog/ai-data-privacy/).

## Who Jules was for and what to do now

Jules was meant for a company with a site or app on GitHub and one developer: routine to the agent, hard decisions to the person. In that situation now: pick a new tool, write an `AGENTS.md` (or the equivalent rules file of your chosen agent: check) and start with a small task. On replacing developers: [will AI replace programmers](/en/blog/will-ai-replace-programmers/).

## Questions and answers

### Does Google Jules still work?

Per the official notice, after 11 November 2026 it is read-only, and it shuts down completely on 31 December. Do not pick it for a new project.

### How do I keep my data from Jules?

Install Jules Tools (`npm install -g @google/jules`), sign in (`jules login`) and follow the official export instructions. Code, branches and PRs stay in GitHub.

### Was Jules free?

Yes, there was a free plan: 15 tasks a day, 3 at a time, Gemini 2.5 Pro. Paid plans came with Google AI Pro and Ultra.

### What should I try instead of Jules?

Google itself points to Antigravity. Other options are Codex, GitHub Copilot and Devin. Read the price and privacy terms before choosing.

## Conclusion

Jules was an experiment lasting about a year and a half, but the idea stays: give an agent a small, clear task and review the finished PR. The core rule does not change: the agent writes, a person reviews, and you yourself check that leads arrive. If you want to know whether your site and ads collect leads correctly, ask Level Marketing for a free audit.

## More on this topic

- [Gemini CLI: what it is, install steps and the Antigravity switch](/en/blog/gemini-cli-for-business/)
- [OpenAI Codex for business: what it is, pricing and risks](/en/blog/openai-codex-for-business/)
- [GitHub Copilot for business: plans, price, measuring benefit](/en/blog/github-copilot-for-business/)
