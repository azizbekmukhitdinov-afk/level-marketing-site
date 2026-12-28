---
title: AI for writing code: what a non-programmer can build
description: AI for writing code, explained for owners and marketers: a Google Sheets script, a formula, a Telegram bot draft. Prompts, testing steps and an illustrative example.
date: 2026-12-13
slug: ai-for-writing-code
type: article
tags: AI for code, Google Sheets, Apps Script, Telegram bot, prompts
key: kod-yozish-uchun-neyroset
rubric: biznes
---

AI for writing code is a chat assistant that turns a task described in plain words into program text. A business owner or marketer with no programming background can use it to get a Google Sheets script, a tricky formula, a simple HTML block and a Telegram bot draft. Testing the result and keeping it safe still falls to a human.

## AI for writing code online and free: which types exist

There are four types of tool for code, and they should not be mixed up. Each has its own job, strength and risk.

- **Chat assistant.** You type a task, get the code text and paste it in yourself. The cheapest and clearest route. Free plans and limits change often, so check the current terms on the product's official page.
- **Editor or agent.** Works with files itself: writes and runs code. We covered it in [Claude Code: what it is and what a non-coder can build](/en/blog/claude-code-for-business/).
- **No-code builder.** You never see the code: an app, form or automation is assembled from a table. Where a ready solution exists, this is the safest route.
- **AI inside the spreadsheet.** Suggests a formula right in the sheet; see [AI for Excel and Google Sheets: formulas, cleaning, pivots](/en/blog/ai-for-spreadsheets/).

Programmers' own tasks (code review, tests, repositories) are in [AI for programmers: tools, tests, deadlines and code privacy](/en/blog/ai-for-programmers/). This article is about what a person without a technical background can realistically get.

## What a business owner can get from AI for writing code

Small, precise tasks give real results: one table, one form, one repeated action. The table shows how safe each task is.

| Task | Difficulty | Risk | Who checks |
|---|---|---|---|
| Google Sheets formula | low | low | you, on 5 test rows |
| Apps Script: highlight a row, build a report | medium | medium | you, on a copy of the sheet |
| HTML/CSS block (price table, button) | low | low | you, in a browser |
| Telegram bot draft | high | high | a developer, before launch |
| Code that touches payments or a client database | high | very high | only a developer |

The rule is simple: what do you lose if the code is wrong? A wrongly coloured row costs nothing. A script that wiped your client base is a serious loss. The higher the price of a mistake, the more you need a developer.

## How to describe the task so the code works

A good request is half the result. A code prompt has four parts: what you have (input), what you need (output), an example, the environment. The general scheme is in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/); for code it shrinks like this.

**Prompt 1 — task description.** "I have a Google Sheet. Column A: date and time the enquiry arrived, B: client name, C: phone, D: time of the call (may be empty). I need an Apps Script: if more than 30 minutes have passed since the enquiry and D is empty, colour the row red. Write the full code and explain in plain words where to paste it and how to run it."

**Prompt 2 — explanation.** "Explain the code line by line, I am not a programmer. Say which line changes what."

**Prompt 3 — formula.** "I need a Google Sheets formula: sum the values in B only for rows where C says 'Tashkent'. Example: B2=100, C2=Tashkent; B3=50, C3=Samarkand; the result must be 100."

**Prompt 4 — error.** "The code gave this message: [paste the error text]. What is the cause and what should change? Show only the changed part."

**Prompt 5 — HTML.** "Write HTML and CSS for a pricing table with 3 plans for my website, good on a phone, with a 'Leave a request' button under each plan. No external libraries."

**Prompt 6 — risk check.** "Does this code delete data, send it outside, or ask for access to anything else? List the dangerous lines."

**Prompt 7 — simplify.** "Simplify the code: fewer lines, clear variable names. The result must not change."

## From Level Marketing's experience: reply speed to a lead, in a sheet and in code

Level Marketing is a marketing agency in Tashkent: we are 3 years old, have done more than 200 projects and managed over $700,000 of ad budgets in Meta ad accounts. For the topic of code, one conclusion follows from those numbers: once ads bring a lead, money is lost on reply speed.

That is why our rule is to reply to a lead within 30 minutes. In a big team it is hard to watch this by hand, so our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. The logic you need is simple: "lead arrived, no call, time is up — mark it". It is simple enough to repeat in an ordinary sheet.

A small business can do the same without a CRM, in Google Sheets with a script of about 15 lines; Prompt 1 above is exactly that. The rule that follows: automate the most expensive hole first. If you pay for ads and answer the lead the next day, no program will save you.

| What we control | Simple method | When a CRM is needed |
|---|---|---|
| Lead without a reply | coloured row in a sheet | 30+ leads a day |
| Call quality | listening to a sample | 3+ salespeople |
| Ad results | weekly sheet | several channels |

If ads bring leads but it is unclear what happens to them next, [leave a request](/en/request/) for a free audit: we will walk through the lead's path from start to finish. What a lead is, exactly, is explained in [What is a lead? Enquiries, qualified leads and lead generation](/en/blog/what-is-a-lead/).

## Illustrative example: how much time a lead-sheet script saves

The numbers below are an illustrative example, not measured statistics. Suppose a small centre receives 20 enquiries a day. The manager scans the sheet every day for unanswered ones: 20 minutes a day, about 7 hours 20 minutes a month over 22 working days.

The AI gives a script draft in 20 minutes, testing on a copy and fixing takes another 40, about an hour in total. The script colours the rows itself and the manager only calls the red ones. One hour of one-off work removes about 7 hours of manual work a month. The gain is bigger than the time: you get a control that does not depend on memory.

Here is how such a script might look (it must be adapted to your columns):

```
function oldLeads() {
  const sheet = SpreadsheetApp.getActiveSheet();
  const rows = sheet.getDataRange().getValues();
  const now = new Date();
  for (let i = 1; i < rows.length; i++) {
    const created = rows[i][0];  // A: enquiry time
    const called = rows[i][3];   // D: call time
    if (!called && (now - created) / 60000 > 30) {
      sheet.getRange(i + 1, 1, 1, 5).setBackground('#ffd6d6');
    }
  }
}
```

How such functions are wired in is described in Google's official docs: [the custom functions page](https://developers.google.com/apps-script/guides/sheets/functions). It states an important limit: a custom function must return within 30 seconds, otherwise the cell shows an error. Under the [Apps Script quotas](https://developers.google.com/apps-script/guides/services/quotas) an ordinary script can run up to 6 minutes per execution (as of December 2026; check the page for the current value).

## How to test code written by AI

Do not run code without testing. Three steps are enough.

1. **Work on a copy.** Make a copy of the sheet (File → Make a copy). Put the script into the real sheet only after the test.
2. **5 test rows.** Write the expected result in advance: this row must turn red, this one must not. Add edge cases: an empty cell, a number instead of text, a duplicated row.
3. **Read the permissions.** When Apps Script runs, Google asks for permission. If the script only reads and edits the sheet, that is normal. If it asks for Gmail, Drive or an outside address and you never asked for that, stop and check it with Prompt 6.

AI can confidently write wrong code: invent a function that does not exist or use an outdated method. More in [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/). In code a hallucination usually gives itself away with an error message; the worse case is code that runs without errors but calculates wrongly. That is why step 2 is mandatory.

## AI for writing code in Python: a short answer

AI knows Python very well because there are plenty of open examples. For a business owner Python is usually for cleaning data, merging files or assembling a report. If Python is not installed on your computer, first ask the chat for a "step-by-step installation guide" and test every command on dummy files. For small table jobs Google Sheets and Apps Script cause fewer problems: nothing to install.

## AI for writing code for Arduino: a short answer

With Arduino you can make a light, a sensor or a simple device, and AI writes such short programs. But here a mistake is physical: a wrongly connected pin can burn a board or a part. State the board exactly (Uno, Nano, ESP32), the connected parts and their pins, and leave devices with mains voltage to a specialist. Do not trust AI on electrical safety.

## A Telegram bot draft: what is possible and what is not

AI can write the code of a simple bot: greeting, buttons, collecting a request. How a bot is created is described on [Telegram's official page](https://core.telegram.org/bots/features): through BotFather, which issues the bot's token. The page also says the token must be kept secure because whoever has it controls the bot. So never paste the token into a chat, a prompt or a screenshot: write "TOKEN_HERE" in the code and add the real one yourself. The road from a draft to a live bot is long: a server, an error log, client data. For the choices see [AI for a Telegram bot: code, builder or AI replies](/en/blog/ai-for-telegram-bot/).

## Safety when writing code: what not to give to AI

- **Passwords, API keys, tokens.** Never type them into a chat. If you sent one by mistake, replace the key at once.
- **Client data.** Phones, names, payments: do not paste the real list even for a test; 5 invented rows are enough. The rules are in [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
- **Do not run code you do not understand.** Ask for an explanation with Prompt 2 first.

For a team it helps to put these rules on one page; there is a template in [A company AI policy: a one-page template and rules](/en/blog/company-ai-policy/).

## When you need a developer

Call a developer if at least one of these is true:

- the code works with money, payments or clients' personal data;
- many people use it at once (a site, a bot, an app);
- the script must run every day and not break;
- you do not understand it and do not know who will fix it in 3 months.

A good route: get a draft from AI and show it to a developer: "here is the finished idea, make it reliable". That saves their time and your money.

## Questions and answers

### Is there a free AI for writing code?

Many chat assistants have a free plan, but limits and features change often. Check the current terms on the product's own official page. For a small script a free plan is usually enough.

### Can I run AI-written code without experience?

Yes, if the task is small: a formula, a sheet script, an HTML block. Test on a copy, check with test rows and ask the AI to explain what you do not understand. For code that touches money and a client database you need a developer.

### Is AI-written code safe?

It is neither safe nor dangerous in itself: AI just writes text. The risk appears when you run it untested. Read the permissions requested and never add passwords or keys to a prompt.

### Will AI replace a programmer?

Partly in small tasks, not in large systems. AI gives a draft; architecture, security and maintenance remain human work.

## Conclusion

AI for writing code gives a business owner three things: a formula, a small script and a simple draft. Start with tasks that touch neither money nor client data and can be tested on a copy. If you want to find the hole in your ads and lead path, ask Level Marketing for a free audit.

## More on this topic

- [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/)
- [What not to delegate to AI: 7 costly business mistakes](/en/blog/what-not-to-delegate-to-ai/)
- [AI business automation: 6 no-code recipes that pay back](/en/blog/ai-business-automation/)
