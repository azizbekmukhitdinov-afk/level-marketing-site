---
title: What are Claude Skills and how to create one
description: What are Claude Skills and how to create one: a SKILL.md example, upload and testing steps, plans, which tasks suit them and safety rules.
date: 2026-12-27
slug: what-are-claude-skills-and-how-to-create-one
type: article
tags: Claude, Skills, automation, AI
key: claude-ga-skills-qoshib-bir-xil-ishni-takrorlash
rubric: biznes
cohort: biz3
---

What are Claude Skills and how to create one: a skill is a folder of instructions, examples and optionally files that Claude loads by itself when a task matches its description. The core file is SKILL.md, holding the name, description and rules, so the same job is done the same way without re-explaining.

## How a skill differs from a prompt

According to [Claude's help centre](https://support.claude.com/en/articles/12512180-use-skills-in-claude), skills are available on Free, Pro, Max, Ultra, Team and Enterprise plans, with code execution and file creation enabled (as of December 2026). You retype a prompt each time, while a skill is stored and chosen by its description.

| Aspect | Prompt | Skill |
|---|---|---|
| Where it lives | in the chat | in your account |
| When it works | when you write it | when the description matches |
| Files | uploaded by hand | kept in the folder |
| Team use | send the text | sharing on Team and Enterprise |

## A SKILL.md example

The [guide to creating skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) lists two required fields: name (up to 64 characters) and description (up to 1,024). Adapt this:

```
---
name: weekly-report
description: Prepares the weekly marketing report from a template. Use when the user asks for a report or weekly results.
---

# Weekly report
1. Calculate spend, leads and cost per lead from the table.
2. Compare with last week.
3. Write three findings and two next steps.
If numbers are missing, do not invent them, ask.
```

Say clearly when to use it, since the model decides from the description.

## Upload and test

1. Turn on code execution and file creation under Settings → Capabilities (the label varies by version).
2. Name the folder like the skill and zip it so the folder is at the root of the archive.
3. The help article uploads through Plugins in the sidebar: Add → Upload plugin. Menus may change.
4. Enable it and test with several requests.

A quick route is to ask Claude to help draft the skill and edit the result. Common upload failures are an oversized ZIP, a mismatched folder name and a missing SKILL.md.

## From Level Marketing's experience: a repeatable process

Level Marketing is a three-year-old Tashkent agency whose work runs in six steps: brief, strategy, content, launch, optimisation and report. A repeated step is a good candidate for a skill, because inputs, output form and checks are known. Before writing one, run the process by hand a few times, or you automate the wrong order. In our reports plan and actual sit side by side, so ask the skill for both. We can discuss your marketing processes [in a free audit](/en/request/).

At the content stage, for instance, a skill can draft a post while someone who knows the brand approves the final text. Update the instruction monthly by noting which drafts passed almost unchanged and which were rewritten.

Write who approves into the instruction itself so no draft goes out unchecked.

## Which tasks suit it

| Task | Suits | Note |
|---|---|---|
| Weekly report | yes | fixed form |
| Post draft in brand voice | yes | add examples |
| Proposal template | yes | a person confirms price |
| One-off research | no | a prompt is enough |
| Legal opinion | no | needs a professional |

For prompt basics see [What is a prompt? Structure, examples and mistakes](/en/blog/what-is-a-prompt/), for standing instructions [What is a system prompt: meaning, example and template](/en/blog/what-is-a-system-prompt/). A similar feature in Google's assistant is covered in [Gemini Gems: the move to Skills and 3 ready instructions](/en/blog/gemini-gems-for-business/).

## Safety

The help centre advises installing skills only from trusted sources, as third-party packages bring prompt injection and data leak risks. Read every file of someone else's skill before enabling it. Never put passwords, API keys or customer data in SKILL.md.

## Keeping quality

Test on three real cases: a simple one, a messy one and one with missing data. Add a rule when it fails and date the version. A very long file confuses the model, so move long reference material into separate files. Update the skill when the process changes.

## Example: a proposal skill

Illustrative case: a small building materials firm writes similar offers daily. The skill folder holds SKILL.md, a sample price table and an offer template. The instruction: ask for item, quantity, address and date; take prices only from the table, otherwise write "a manager will confirm"; show delivery separately; state how long the offer is valid; list missing data. Test three requests: complete, missing quantity and an item not in the table. If a price is invented in the third, tighten the rule.

Worth turning into a skill: work that repeats often, has one output form and is easy to check. Illustratively, 40 offers at 20 minutes is 800 minutes a month; at 8 minutes the saving is 480. Measure it for a month. Let one person own the skill and log changes.

## Do not confuse a skill with other tools

A skill supplies knowledge and a procedure but does not itself connect to external systems; pulling data from a CRM or sheet needs a separate connection. It does not replace standing project instructions either. Check that several skills do not give conflicting rules, and give colleagues a short note on what each does and whom to tell about errors.

## Questions and answers

### Do skills work on the free plan?
Yes, Free is listed, with code execution enabled.

### Can I share with my team?
Sharing exists on Team and Enterprise; group sharing is Enterprise.

### Claude does not use my skill?
Sharpen the description and include the words people use for the task.

## Conclusion

Start with one repeated job, write a short SKILL.md, test it on three cases and use only trusted skills.

## More on this topic

- [What is a prompt? Structure, examples and mistakes](/en/blog/what-is-a-prompt/)
- [What is a system prompt: meaning, example and template](/en/blog/what-is-a-system-prompt/)
- [Gemini Gems: the move to Skills and 3 ready instructions](/en/blog/gemini-gems-for-business/)
