---
title: What is Google Forms: surveys, quizzes and Telegram alerts
description: What Google Forms is, how to build a survey and a quiz, 2026 limits, the Gemini features Google lists, and a ready script that sends form answers to Telegram.
date: 2026-12-12
slug: google-forms-for-business
type: article
tags: google forms, survey, quiz, google sheets, telegram
key: google-forms-biznes-uchun
rubric: biznes
---

Google Forms is Google's service for online forms, surveys and quizzes: you write the questions, send a link, and answers flow into charts and a Google spreadsheet in real time. Google's help says a form is created at forms.google.com with a Google Account. Below, as of December 2026, are the features, limits, 3 business scenarios and how to send answers to Telegram.

## What Google Forms is and what it is for

Google Forms fits a post-purchase customer survey, a job application, a quiz for a customer or an employee, event sign-up and an internal order form. The form is stored in Google Drive; answers live in the form itself or in a linked Google Sheet.

On price: we saw no separate price for Forms on Google's help pages; there are Google Workspace plans for business, and you can start with a personal account. Check current terms at workspace.google.com. If you search for "Google Forms download": no separate install is needed, the service runs in a browser and in Google's apps.

## How to create a Google Form: 5 steps

1. Open forms.google.com and choose "Blank form". Or create the form from Google Sheets via "Tools → Create a new form", so answers go straight into that spreadsheet.
2. Name the form and add questions.
3. Turn on "Required" for important questions.
4. On the "Responses" tab press "Link to Sheets" to connect answers to a spreadsheet.
5. Send the link and fill the form in once yourself.

Official guide: [How to use Google Forms](https://support.google.com/docs/answer/6281888).

## Question types and limits

According to Google's help, the types are: short answer, paragraph, multiple choice, checkboxes, dropdown, file upload, linear scale, rating (3 to 10), two kinds of grid, date and time. A form can hold up to 300 items (questions, descriptions, images, videos) and up to 75 sections ([Edit your form](https://support.google.com/docs/answer/2839737)).

Important limits:

| Limit | What it means |
|---|---|
| File upload question | the respondent must sign in to a Google Account; files go to a new folder in the owner's Drive |
| From September 2026 | every form has a limit of 1 GB in total and 500k responses (files uploaded by respondents do not count) |
| Response limit | you can set a close date or a number of responses |

The first limit matters in practice: if you ask for a CV or a photo of a receipt, not everyone will sign in to Google. In that case ask them to send the file on Telegram.

## Google Forms quiz: how to create a test

To make a quiz, create a form, click "Settings" and turn on "Make this a quiz". Then open "Answer key" on each question, mark the correct answer and set points ([Create and grade quizzes](https://support.google.com/docs/answer/7032287)).

An answer key works for short answer, multiple choice, checkboxes, dropdown and grids. You can release the result at once or after a manual review; if you collect email addresses, the score can be emailed. The "Responses" tab shows the most-missed questions, the average and the median score.

### Worked example (illustrative example)

Illustrative example: a product-knowledge quiz for new sales staff, 20 questions at 1 point each, pass mark 14 points (70 %). 12 people took it and 9 passed: 75 %. The summary shows a question that more than three people missed, and you go over it at the next team meeting. The pass mark and number of questions are illustrative; use your own.

## 3 business scenarios for Google Forms

### 1. A customer survey after purchase

5–7 questions: likelihood to recommend on a 0–10 scale (that is NPS), what they liked, what they did not, whether they will buy again, an optional phone number. How to calculate: [what is NPS](/en/blog/what-is-nps/); question template: [customer survey questions](/en/blog/customer-survey-questions/). Rule: at the top of the form say in one sentence why you are asking.

### 2. A job application form

Name, phone, position, experience (paragraph), start date (date type), a link to the CV (text, not file upload). Sections with branching help: the position decides which section appears next.

### 3. A quiz for staff or students

The quiz mode above: an entry test, a test at the end of a probation period, a mid-course check at a learning centre. Turn on email collection so the result can be tied to a person.

## How to send answers to Telegram or a CRM

Form answers must first land in Google Sheets (how to connect: [choose where to save responses](https://support.google.com/docs/answer/2917686)). Then there are two paths:

- **Simple:** in the form turn on "Get email notifications for new responses".
- **Telegram:** an Apps Script attached to the spreadsheet. Create a bot in @BotFather, add it to a group, open "Extensions → Apps Script" in the spreadsheet and paste the code:

```
function onFormSubmit(e) {
  var p = PropertiesService.getScriptProperties();
  var r = e.namedValues;
  var text = "New enquiry\nName: " + r["Name"][0] + "\nPhone: " + r["Phone"][0];
  UrlFetchApp.fetch("https://api.telegram.org/bot" + p.getProperty("TOKEN") + "/sendMessage", {
    method: "post",
    payload: { chat_id: p.getProperty("CHAT_ID"), text: text }
  });
}
```

"Name" and "Phone" must match your form's question titles exactly. Do not write the token into the code: store it in "Project settings → Script properties" as TOKEN and CHAT_ID. Then in the triggers section add a "From spreadsheet → On form submit" trigger for onFormSubmit. For a CRM the scheme is the same: the function sends a request to your CRM's API; the general logic is in [Telegram CRM integration](/en/blog/telegram-crm-integration/), spreadsheet work in [Google Sheets for marketers](/en/blog/google-sheets-for-marketers/).

## From Level Marketing's experience: a form manages the loss of a lead, not the lead

Level Marketing is a marketing agency in Tashkent, 3 years old: 25+ specialists, more than 200 projects, more than $700,000 of Meta ad budgets managed. We see a form as one part of an enquiry's path: every lead from an ad costs money.

Across our ad accounts (Meta lead-form ads, all periods to November 2026) the average lead cost depends on the niche:

| Niche | Average cost per lead |
|---|---|
| Electronics and tool stores | $0.39 |
| Clinics and medicine | $0.49 |
| Education | $1.59 |
| B2B and production | $1.89 |
| Furniture and interiors | $4.39 |

Practical rules:
- In furniture and interiors each lost lead is more than $4 gone, so the form must be short and the reply must come within 30 minutes. Replying to a lead in that time is our rule.
- In B2B a call button often works better than a form: too many questions and the person leaves.
- A free first step (a trial lesson, a consultation) makes leads several times cheaper; put that offer in the first line of a Google form too.
- Form questions can filter out junk leads: [lead form questions](/en/blog/lead-form-questions/).

To collect customer opinion systematically, [leave a request](/en/request/) for a free audit and we will look at the path from ad to enquiry together.

## Gemini and AI in Google Forms: what is confirmed

In Google's help, Gemini features for Forms ("Generate questions" to create questions on a topic, "Help me create a form" to build a form from a simple prompt, "Summarize responses" to group open answers by theme) are listed under Google Workspace Experiments. The programme is for personal Google Accounts, in some languages and in more than 170 countries and territories; it is not available for Google Workspace accounts ([about the programme](https://support.google.com/docs/answer/13447104)).

We cannot confirm that these features appear for you in Uzbekistan or in Uzbek: check in your own account. If not, give a prompt like this to ChatGPT, Claude or Gemini and copy the questions into the form by hand:

"Write a post-visit survey for a dental clinic in Tashkent: 6 questions, one 0–10 recommendation scale, one open question, in English, short and polite."

## When Google Forms is not enough

- A lead form on a website: the design of Google Forms is limited, and embedding it and measuring conversion is harder. An alternative: [What is Typeform](/en/blog/typeform-for-business/).
- Payment: Forms does not take payments.
- Meta lead form and CRM: [connect a lead form to your CRM](/en/blog/connect-meta-lead-form-to-crm/).
- Large volume: 500k responses per form.

## Personal data

In a form you collect phone numbers, names and CVs, which are personal data. Rules:

- At the top of the form say why you collect the data, and do not ask for anything extra.
- Give only the needed staff access to the response sheet: the permissions of a form and its linked sheet do not sync automatically.
- Responses are stored on Google's servers: check the personal-data law requirements on lex.uz or ask a lawyer.
- Download and delete old responses: deleted responses cannot be restored.

## Questions and answers

### What is Google Forms?

Google's service for building surveys, forms and quizzes; answers flow into charts and Google Sheets in real time.

### How do I create a quiz in Google Forms?

In Settings turn on "Make this a quiz", set an answer key and points on each question, and choose how results are shown.

### Can I send answers to Telegram?

Yes: connect the spreadsheet and send a request to the bot API through Apps Script (code above). Keep the token in script properties.

### Can I collect files through Google Forms?

Yes, but the respondent must sign in to a Google Account and files go to your Drive.

## Conclusion

Google Forms is a fast, simple tool for surveys, applications and quizzes; with Sheets and Apps Script it delivers enquiries to Telegram. Its limits are design, payment and the Google sign-in for file upload. To check an enquiry's path from ad to sale, [leave a request](/en/request/) for Level Marketing's free audit.

## More on this topic

- [Typeform for business: free plan, pricing and a lead quiz](/en/blog/typeform-for-business/)
- [Customer survey questions: a 7–10 question template](/en/blog/customer-survey-questions/)
- [What is NPS: how to calculate and improve customer loyalty](/en/blog/what-is-nps/)
