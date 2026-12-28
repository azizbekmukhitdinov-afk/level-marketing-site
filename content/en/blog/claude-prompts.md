---
title: Claude prompts: the official guide and 30 copy-paste prompts
description: Claude prompts: what Anthropic's official guide recommends (clarity, examples, XML tags, roles) plus 30 ready prompts for documents, tables, letters, ads and Claude Code.
date: 2026-12-13
slug: claude-prompts
type: article
tags: claude prompts, claude prompt generator, xml tags, claude code, prompting guide
key: claude-uchun-promptlar
rubric: biznes
---

A Claude prompt is the text that tells an Anthropic model what to do. The company's official guide stresses four things: clear and direct instructions, context, 3-5 examples and structure through XML tags. Below are those recommendations, 30 copy-paste prompts built on them, and rules for working with Claude Code, Projects and Artifacts.

## Claude prompting guide: what Anthropic recommends

The "Prompting best practices" page in Anthropic's documentation is the main reference for current Claude models ([Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), as of December 2026). The core of its general-principles section:

| Technique | Official advice | What it looks like |
|---|---|---|
| Be clear and direct | Treat Claude as a new employee without context; state format and constraints | "5 items, each under 15 words" |
| Add context | Explain why, so Claude can generalise | "The text will be read aloud, so no ellipses" |
| Examples | 3-5 examples: relevant, diverse, wrapped in `<example>` tags | 3 samples of a good answer |
| XML tags | Separate instructions, context, examples and input with tags | `<instructions>`, `<context>`, `<input>` |
| Role | Even one sentence in the system prompt changes the result | "You are a B2B sales analyst" |
| Long documents | Documents at the top of the prompt, the question at the end | `<documents>` above, request below |

The guide also offers a test: show your prompt to a colleague who does not know the task; if they would be confused, Claude will be too. For long, multi-document inputs, putting the query at the end can improve answer quality (up to 30% in tests, according to the page).

The general formula is similar for Claude and ChatGPT: [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/). For comparison: [ChatGPT prompts: a formula and 40 copy-paste prompts](/en/blog/chatgpt-prompts/).

## A Claude prompt template with XML tags

This template combines the recommendations. Replace the bracketed parts:

```
<role>You are a [role, e.g. B2B sales analyst].</role>
<context>[Situation: who, where, why. Who will read the result.]</context>
<documents>
  <document index="1"><source>[name]</source><document_content>[text]</document_content></document>
</documents>
<instructions>
1. [step 1]
2. [step 2]
If the data is not enough, do not guess; say what you need to know.
</instructions>
<format>[Table / 5 items / 150 words]</format>
<example>[A sample of a good answer]</example>
```

Rule: the long document goes on top, the task below.

## Claude prompt generator and the prompt library

If you have no first draft, Anthropic's official documentation points to a notebook with the metaprompt recipe from the Claude Cookbook as its prompt generator ([Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)). For everyday tasks it is enough to ask Claude itself:

```
I want to [task]. [Who] will read the result. Write a prompt for this task using XML tags.
First ask me the 5 questions you are missing.
```

On the prompt library: Anthropic's old prompt-library address now redirects to the "Prompting best practices" page, so do not count on a separate library and check the current state in the documentation at docs.claude.com.

## 30 copy-paste prompts for Claude

Do not enter personal data of customers and staff: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/). Check Claude's availability in Uzbekistan and its Uzbek-language support on Anthropic's official help pages; always proofread Uzbek output.

### Long documents (1-6)

1. `<document>[contract text]</document> Put payment terms, penalties and unilateral-termination clauses into a table: clause number, what it says, risk. End with a list of questions for a lawyer.`
2. `<document>[report]</document> Write a 10-sentence summary, then the 5 key numbers and 3 risks. Do not add anything that is not in the document.`
3. `Compare these 3 documents: <documents>[..]</documents> Table of differences: topic, document 1, document 2, document 3. Mark contradictions separately.`
4. `<document>[correspondence with a client]</document> List the client's real requirements, objections and our promises. With dates.`
5. `<document>[call transcript]</document> What did the salesperson do right and what did they miss? 3 strengths and 3 weaknesses, with quotes.`
6. `Extract only [the data needed, e.g. prices and deadlines] from the document. If not found, write "none". Quote the source line.`

### Tables and reports (7-12)

7. `Turn this raw data into a table: columns [..]. Merge duplicates, fill empty cells with "-".`
8. `Monthly report: <data>[numbers]</data> Structure: 1) result, 2) change from last month, 3) causes (mark as assumptions), 4) next month's plan. Up to 250 words.`
9. `Analyse the ad campaign table: the 3 best and 3 worst campaigns, and for each the number the conclusion rests on. Call guesses guesses.`
10. `Build a weekly KPI table for the position [..]. Columns: indicator, target, actual, gap, comment.`
11. `Turn the data into a one-page note for the director. First line the decision, then the reason, then the risk.`
12. `Recalculate the figures and find errors: <data>[..]</data> Show every calculation step by step.`

### Texts and letters (13-18)

13. `Write the client a formal but warm letter: situation <context>[..]</context>. My position: [..]. Up to 120 words, one concrete next step at the end.`
14. `Simplify this text: <input>[..]</input> Use language an 8th-grader understands and keep the meaning.`
15. `A reply to a review: <review>[..]</review> Respectful tone. Apologise only if there was a mistake. 50 words.`
16. `An Instagram post from the facts <facts>[..]</facts> Use only those. 100 words, end with a question.`
17. `Change the tone of this text to [confident, warm] without changing the meaning: <input>[..]</input> List in 3 points what changed.`
18. `Commercial proposal: client [..], problem [..], solution [..], price [..]. Structure: problem, solution, price, next step. One page.`

### Analysis and decisions (19-24)

19. `Compare options [A] and [B]. Criteria: price, time, risk. A table and a recommendation; list assumptions separately.`
20. `Give the 5 strongest objections to this idea: [idea]. For each, say how it could be answered.`
21. `<reviews>[10 reviews]</reviews> Group by theme, with the number of reviews and one quote per theme. Then 3 recommendations.`
22. `Run a pre-mortem: imagine the project failed after 3 months. 7 likely causes and how to prevent each.`
23. `My business idea: [..]. 8 hypotheses to test and a cheap way to test each. Output as a table.`
24. `Re-read your previous answer and mark the places where you cannot confirm a fact.`

### Marketing and ads (25-27)

25. `<product>[..]</product><audience>[..]</audience> 10 Instagram ad headlines: up to 8 words, no promises. For each, name in one word the fear or desire it relies on.`
26. `Reels script: topic [..], 30 seconds. Table: time, speech, picture. Speech in a spoken register, not bookish. Call to action: a lead form.`
27. `Below is public text from a competitor's website: <input>[..]</input> Give 5 conclusions about its promises and how we could differ. Do not copy the text.`

### For Claude Code (28-30)

28. `Explain in plain words what [file] in this folder does. Change nothing.`
29. `Write a Google Sheets script for: [task]. First give a plan and write only after I confirm. Never put passwords or keys in the code.`
30. `Test the code you wrote and list what does not work. Do not hard-code values to pass the test.`

More on Claude Code: [Claude Code: what it is and what a non-coder can build](/en/blog/claude-code-for-business/). Never paste passwords, tokens or a customer database into a prompt.

## From Level Marketing's experience: a prompt is a brief

We are a marketing agency in Tashkent, three years in business, with more than 25 specialists (targeting, SMM, video, analytics), more than 200 projects and 30+ brands. Our work runs in six steps: brief and point A, strategy (plan versus actual), content, launch, optimisation, report and point B. The same order fits a prompt: a prompt is a brief. Without point A (the situation and the document), the goal (point B) and a measure of success, neither a person nor a model can do precise work.

Our portfolio holds more than 10 B2B and production projects, where long documents are common. Across our ad accounts the average cost per lead there is about $1.89 (Tashkent about $2.18, regions about $1.33). For B2B a call button often beats a form. These are ad numbers, not sales.

| B2B figure | Value (our ad accounts) |
|---|---|
| Average cost per lead | ≈ $1.89 |
| Tashkent | ≈ $2.18 |
| Regions | ≈ $1.33 |

The rule for you: in prompts 1-6 (contract, report, correspondence) ask Claude to analyse, not to decide; the decision is yours and your lawyer's. If you want a second pair of eyes on your ads and sales process, [leave a request for a free audit](/en/request/).

## Claude Projects and Artifacts: keeping your prompts

Projects are workspaces with their own chat history and knowledge base. According to Anthropic's help page they are available to free users too (up to five on the free plan), each project can have its own custom instructions, and the extended RAG knowledge base is on paid plans ([What are Projects](https://support.claude.com/en/articles/9517075-what-are-projects), as of December 2026; check the current terms on that page). How it works in practice: [Claude Artifacts and Projects: calculators and team assistants](/en/blog/claude-artifacts-and-projects/).

Write into the project instructions who you are (niche, city), the language and script of replies, the format, "if data is missing, ask" and "give numbers with a source". Then you need not repeat those parts in every prompt. A general starting point: [How to use Claude for business: plans, Projects and 10 tasks](/en/blog/claude-for-business/).

## 6 mistakes in Claude prompts

- **Document last, question first.** Put the long document on top and the question below.
- **Everything in one heap.** When instructions, data and examples are mixed, the model gets confused; use tags.
- **One example.** The advice is 3-5 varied ones; a single example gets copied.
- **No reason given.** Instead of "do not do this", write why it is unwanted.
- **No checking.** Compare quotes and numbers with the source: [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).
- **Confidential data.** Read the plan's terms before uploading contracts and customer lists.

## Questions and answers

### How do I write the best prompt for Claude?

With a clear instruction, context, 3-5 examples and XML tags; the long document on top, the question below. These are the main recommendations of Anthropic's official guide.

### How do Claude Code prompts differ?

The principle is the same, but the work involves code: ask for a plan first, work in small steps, never put passwords and keys in the code, and verify the result with a test.

### Does Claude have a prompt library?

Anthropic's old library address now leads to the best-practices page. Check the current state in the official documentation.

### Can I write Claude prompts in Uzbek?

Yes, but the answer may contain suffix and apostrophe errors; have someone who knows the language proofread the final text.

## Conclusion

Quality in Claude depends on structure (tags), examples and an exact format. Pick the three or four prompts you need from the 30 and put them into a Project's instructions. If you need help analysing your ads or sales process, [book a free audit](/en/request/).

## More on this topic

- [How to use Claude for business: plans, Projects and 10 tasks](/en/blog/claude-for-business/)
- [Claude Artifacts and Projects: calculators and team assistants](/en/blog/claude-artifacts-and-projects/)
- [Claude Code: what it is and what a non-coder can build](/en/blog/claude-code-for-business/)
