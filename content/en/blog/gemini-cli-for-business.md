---
title: Gemini CLI: what it is, install steps and the Antigravity switch
description: What Gemini CLI is, how to install it, why free access moved to Antigravity CLI in June 2026, plus prompts for files and CSV reports and safety rules.
date: 2026-12-11
slug: gemini-cli-for-business
type: article
tags: Gemini CLI, Antigravity CLI, Google AI, terminal, AI agent
key: gemini-cli-biznes-uchun
rubric: biznes
---

Gemini CLI is Google's open-source terminal AI agent: a text window where you give plain-language commands and it reads and changes files in a folder and runs commands. As of December 2026 it remains mainly for enterprise users (Google Cloud, Code Assist), while free users and Google AI Pro subscribers were moved to Antigravity CLI.

## What Gemini CLI is (gemini cli github)

Gemini CLI is a program started with the `gemini` command. You write a task ("rename every file in this folder by date"), it shows a plan and runs it with your permission. The code is open on GitHub: [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli).

Older articles may be out of date. The official README now says at the top:

- Gemini CLI is designed for Gemini Code Assist Standard/Enterprise licences and Google Cloud;
- free individual access and Google AI Pro/Ultra plans moved to Antigravity CLI (`agy`) on 18 June 2026;
- it is not tuned for the new Gemini 4 series.

Google [announced this on 19 May 2026](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/). So for an ordinary business owner the question is no longer "should I install Gemini CLI?" but "should I try Google's terminal agent called Antigravity CLI?".

## Gemini CLI vs Antigravity CLI: the difference (gemini cli vs antigravity)

| Feature | Gemini CLI (`gemini`) | Antigravity CLI (`agy`) |
|---|---|---|
| For whom | Code Assist Standard/Enterprise, Google Cloud | free and Google AI Pro/Ultra accounts, Google Cloud |
| Free access | ended 18 June 2026 | per Google, moved here |
| Newer models | not tuned for Gemini 4+ | built for Gemini 4 |
| Built on | Node.js (npm) | Go, said to be faster |
| Where to get it | GitHub, npm | [antigravity.google](https://antigravity.google/product/antigravity-cli) |

There is also a separate "Gemini API CLI" (`gemini-api`): not an agent but a set of simple commands for scripts. A business owner does not need it.

On price and limits: we could not confirm the current free limit of Antigravity CLI or the price of a Pro plan, and we do not invent numbers. Check plans on the [Antigravity site](https://antigravity.google/). Google also gives no guarantee of sign-in from Uzbekistan or of Uzbek-language quality: try Uzbek commands, but important tasks in English or Russian often come out more precisely.

## How to install Gemini CLI: 3 steps (gemini cli install, gemini cli download)

If you have a corporate licence or want to try with an API key, the README route is:

1. Install Node.js (nodejs.org) and open a terminal.
2. Run one of these:

```
npx @google/gemini-cli
npm install -g @google/gemini-cli
brew install gemini-cli
```

3. Go into a folder, type `gemini` and sign in.

The first runs it once without installing; the second and third install it permanently (brew is for macOS and Linux only). Download only from the official GitHub, npm or Google pages: other sites that appear for "gemini cli download" may be fake. The Antigravity CLI download page is antigravity.google/download.

## What a non-programmer can do with it

A terminal agent is built for developers, but for file work it helps an accountant, marketer or manager too. Real tasks:

- **Sorting files**: split hundreds of screenshots and documents into folders by month and type.
- **Bulk renaming**: turn `IMG_4821.jpg` into `product-red-001.jpg`.
- **A CSV report**: turn a leads export from Meta into a table by source.

Ready prompts (in English, agents are more precise in it):

```
Look only at the folder ./hisobot. Do not delete or overwrite anything.
List what you see, then propose a plan to rename photos to
product-color-number.jpg. Wait for my OK before running.
```

```
Read leads.csv (columns: date, source, phone, status).
Make a new file summary.csv: leads per source and share of status "sold".
Do not change leads.csv. Explain every step in plain language.
```

## Example: 240 files and a 1,200-row CSV

Illustrative example (numbers are not from a real client): you have 240 unnamed product photos and a leads file of 1,200 rows. By hand: renaming and sorting into folders takes about 2 hours, grouping leads in a table another hour. That is 3 hours, at 40,000 soums an hour 120,000 soums. With an agent you write the plan once in 10 minutes and check for 10–15 minutes, about 30 minutes in total. But checking time is still needed: verify 20–30 of the 1,200 rows yourself, because the agent may misread a column name.

## A first session: the safe order

If this is your first time with a terminal agent:

1. Create an empty folder and put 10–20 copies of files in it; keep the originals elsewhere.
2. Make the first prompt "read and describe" only, with no changes.
3. When the agent shows a plan, read it to the end: which file, which command, where the output is written.
4. Allow one type of work (for example renaming) and do not allow deletion.
5. Afterwards compare 5–10 files by hand.
6. If all is right, repeat on a copy of the real folder.

This keeps you out of the "I broke everything with one command" situation. Agent errors usually come not from bad intent but from a vague task: "tidy up" means something different to everyone, while "move files into month folders, do not rename" means one thing. So in every prompt state three things: which folder, what is allowed, what is not.

## From Level Marketing's experience: file automation and leads

Level Marketing has worked in Tashkent for 3 years. Over 25 specialists (targeting, SMM, video, analytics) handle more than 200 projects, and across Meta ad accounts we have managed over $700,000 of ad budgets. These are advertising metrics, not sales results.

A "report from CSV" is everyday work for us. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost: that kind of analysis only works on tidy files in one format. The conclusion applies to an AI agent too: sort out the file structure (columns, date format, source names) before the agent, otherwise a sped-up mistake multiplies faster.

A second rule is about leads. Reply speed to an ad lead decides the sale, so we answer clients' leads within 30 minutes. Even if an agent builds a report in seconds, the question "who was not called" must be closed by a person or a CRM. In our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads with no call; that is, we close the process with a ready system, not a terminal.

| Task | Where we solve it |
|---|---|
| One-off file cleanup | terminal agent (on a copy) |
| Regular lead report | ready system or a spreadsheet |
| Call control on leads | CRM and a person |

If you do not know what to do with ad leads or your reports are chaotic, leave a [request for a free audit](/en/request/). On building reports in a spreadsheet with AI: [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/).

## Safety: what the agent can change on your computer

A chatbot only answers; a terminal agent acts: it creates and deletes files and runs commands. So the rules differ.

| Risk | Rule |
|---|---|
| Lost files | work only on a copy of the folder, originals separate |
| A wrong command | do not turn off confirmation of each action; do not enable automatic mode on originals |
| Data leak | file contents go to Google's servers: do not hand over passwords, contracts, the client base |
| A fake installer | only the official GitHub/npm/Google page |
| Passwords and keys | do not work in a folder with `.env`, API keys or bank files |

Privacy rules in detail: [AI and data privacy](/en/blog/ai-data-privacy/). Settings change between versions, so check the confirmation mode in the official documentation.

## Which to choose: Gemini CLI, Claude Code or Codex

| Tool | Who it suits |
|---|---|
| Antigravity CLI / Gemini CLI | Google ecosystem, a team with Cloud |
| [Claude Code](/en/blog/claude-code-for-business/) | an owner without a developer, a site or automation |
| [OpenAI Codex](/en/blog/openai-codex-for-business/) | a ChatGPT subscriber, code tasks |
| [Google AI Studio](/en/blog/google-ai-studio-for-business/) | no terminal, a prototype in the browser |

If a terminal feels alien, start with Google AI Studio or a normal chat. Overall subscription cost: [what AI costs a small business](/en/blog/ai-costs-for-business/).

## Questions and answers

### What is Gemini CLI for?

It is a terminal agent for files and code: it reads a folder, builds a plan and runs commands. For a business owner the main use is sorting files, renaming and reports from CSV.

### Is Gemini CLI free?

On 18 June 2026 Google moved free individual access to Antigravity CLI. Gemini CLI itself now works mainly with a paid enterprise licence or a paid API key. Check Antigravity's current limit on the official page.

### How do I install Gemini CLI?

With Node.js: `npm install -g @google/gemini-cli`, or on macOS `brew install gemini-cli`. Use only the official GitHub and Google pages.

### Can I use it without programming skills?

Yes, for file and report tasks, but only in a copy of the folder and reading the confirmation before each action. Do not give it folders with banking, the client base or passwords.

## Conclusion

Today Gemini CLI is mostly an enterprise tool, and for an ordinary user Google points to Antigravity CLI. A terminal agent speeds up work with files and CSV, but without a folder copy, confirmations and checking it is risky. We will go through the order in your ad reports and leads at Level Marketing's free audit.

## More on this topic

- [Claude Code: what it is and what a non-coder can build](/en/blog/claude-code-for-business/)
- [OpenAI Codex for business: what it is, pricing and risks](/en/blog/openai-codex-for-business/)
- [Google AI Studio: what it is and how to use it for business](/en/blog/google-ai-studio-for-business/)
