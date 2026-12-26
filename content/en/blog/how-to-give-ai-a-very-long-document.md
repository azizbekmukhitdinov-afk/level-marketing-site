---
title: How to give AI a very long document, part by part
description: How to give AI a very long document: split by sections, number the parts, collect same-format summaries, use ready prompts and check that nothing was lost.
date: 2026-12-27
slug: how-to-give-ai-a-very-long-document
type: article
tags: AI documents, prompts, context window, productivity
key: ai-ga-katta-hujjatni-bolib-yuborish-usullari
rubric: biznes
cohort: biz3
---

How to give AI a very long document: split the text into meaningful sections, number each part, ask for a summary of every part in one fixed format, and merge only those summaries at the end. The beginning of the file is then not lost, and any conclusion can be traced back to a clause number.

## Why a long document needs splitting

An assistant can take only a limited amount of text into account at once. This limit is called the [context window](/en/blog/what-is-a-context-window/) and is measured in [tokens](/en/blog/what-is-an-ai-token/). When a file is large or a chat has grown long, some details drop out of the answer, although it sounds just as confident.

Uploading a file has limits too. According to OpenAI's [file help page](https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt), as of December 2026 a document can be up to 512 MB, a text file up to 2 million tokens, and spreadsheets about 50 MB. An accepted file does not mean every line was read.

## Ways to split a document

The method depends on how the file is built. Cutting blindly by page count is the worst option, because a clause or sentence breaks in the middle.

| Method | When it fits | Example |
|---|---|---|
| By section | The file has headings | Tender terms, internal regulation |
| By theme | Mixed text | A set of customer reviews |
| By time | Sequential records | A month of messages, a meeting transcript |
| By question | You need one answer | Only the payment clauses of a contract |
| With overlap | Long text without headings | Each part opens with the last paragraph of the previous one |

If you need one specific answer, do not send everything: search for the relevant pages and provide only those.

## The sending routine in 5 steps

State the rules first and send the text afterwards. Otherwise the model writes a long analysis after the very first part.

1. Write down the table of contents and list the parts.
2. In the first message set the goal and the answer format.
3. Label each part: "part 3 of 8, chapters 4–6".
4. Get the same kind of summary for every part.
5. Gather the summaries in a new chat and ask for the final document.

Opening prompt:

> I will send a document in 8 parts. My goal is to find obligations, deadlines and amounts. Do not draw overall conclusions until the last part arrives. For each part return only a table: clause number, meaning in one sentence, deadline, amount, unclear point. If something is not in the text, write "not stated".

Final prompt:

> Below are the tables for all 8 parts. Merge them: remove repeats, list contradicting clauses separately and keep the clause number in every row.

## From Level Marketing's experience: read large volumes in one format

We met the problem of sheer volume in our own material: at Level Marketing we transcribed roughly 3,000 of our ad videos and set hook rate, hold rate and lead cost side by side. Our rules on hooks and video length grew out of that work.

It suggests a useful habit for documents too: decide on the comparison columns before you start. If each part is summarised differently, you cannot put them side by side at the end. Keep clause number, deadline and amount named the same way from the first part to the eighth, and sorting becomes simple routine work.

If you would like your ad materials and content reviewed this way, [request a free audit](/en/request/).

## How to check the result

Ask control questions about the beginning, the middle and the end. Open the clause the answer refers to in the original. Then search the file and compare every amount and date.

Illustrative example: a 64-page tender file was split into 8 parts. The final table listed 23 obligations, while a search for "must" and "shall" found 27 places. The four differences need a manual look: they may be repeats or a clause that was missed. Twenty minutes of this is cheaper than a wrongly submitted bid.

## What not to upload

Remove passport data, bank accounts, passwords, customer lists and anything that is a trade secret. Replace party names with "Party A" and "Party B". Check personal data requirements in the [law text on lex.uz](https://lex.uz/docs/-4396419), and write down which documents your company may send to which services.

## Common mistakes

Results usually suffer because of the sending order, not the model. Parts without numbers hide which fragment went missing. A goal stated at the end means the first parts were read from the wrong angle. Tables pasted into running text can shift amounts into other rows, so send them separately and compare the totals. Summarising a summary loses exact figures: ask for deadlines, amounts and penalties to be copied word for word, and merge the part tables at the end. If the file has two language versions, find out which one prevails and send that one.

## Questions and answers

### How many parts should a document be split into?

There is no fixed number: a part should be a complete section, and the answer should show all of its clauses. If the summary turns shallow, make the parts smaller.

### Can everything go into one chat?

For a medium document, yes. With a very long one, save each summary and merge them in a fresh conversation.

### What about a scanned PDF?

Run text recognition first and compare a few pages with the original. Stamps, handwriting and tables are often misread.

### Is a separate PDF service needed?

It can be handy if you often question documents. See our note on [chatting with a PDF](/en/blog/chatpdf-for-business/).

## Conclusion

With a long document the routine matters more than model power: meaningful parts, one summary format and a check against the original. Treat the final answer as a map of the document, not a replacement for it.

## More on this topic

- [What is a context window? Limits, tokens and documents](/en/blog/what-is-a-context-window/)
- [Reviewing contracts with AI: risky clauses and lawyer questions](/en/blog/ai-contract-review/)
- [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/)
