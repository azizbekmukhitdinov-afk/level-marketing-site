---
title: What does a QA tester do? Tasks, test cases and bug reports
description: What does a QA tester do: types of testing, a sample test case and bug report, key skills, how to learn the job and when your business needs a tester.
date: 2026-12-25
slug: what-does-a-qa-tester-do
type: article
tags: QA tester, software testing, IT careers, test case
key: qa-testirovshik-kim
rubric: biznes
cohort: biz
---

A QA tester finds faults in a website, app or system before users do and keeps an eye on product quality. They read the requirements, plan the checks, deliberately try to break the software and describe each defect so a developer can reproduce it. QA stands for quality assurance.

## What a tester actually does

The job is more than clicking buttons. The main tasks are:

- reading requirements and designs and querying unclear points early;
- writing test cases and checklists;
- checking new features and confirming old ones still work;
- logging bugs and retesting after fixes;
- trying different phones, browsers and connection speeds;
- giving a go or no-go view before release.

A good tester does not stop at "it works". They check what happens with a wrong number, a dropped connection or a double tap.

## Types of testing

| Type | What it checks | Example |
|---|---|---|
| Functional | behaviour against the requirement | is an order created |
| Regression | nothing old broke | sign-in after an update |
| Smoke | the main path | load, form, payment |
| Usability | whether people understand | button place and text |
| Load | stability under traffic | a promotion day |
| Security | other people's data | another order stays hidden |

Manual and automated testing do not replace each other. Automation quickly repeats known paths; a person notices the unexpected.

## A sample test case

An illustrative example: an order form for an online shop in Tashkent.

| Step | Data | Expected result |
|---|---|---|
| Leave phone empty | — | a clear hint appears |
| Enter too few digits | +998 90 123 | form is not sent |
| Correct number | +998 90 123 45 67 | confirmation page |
| Press the button twice | valid data | one order only |
| Cut the connection | valid data | message, data kept |

You can run a list like this before every update.

## From Level Marketing's experience: test the path of an ad lead

Level Marketing is a 3-year-old Tashkent agency that has managed more than $600,000 of ad budgets in Meta ad accounts. One broken step between an ad and your team wastes that spend, so we advise walking the whole path like a tester before a campaign goes live.

A practical list: open the ad on a phone, fill in the form, confirm the lead lands in the CRM or spreadsheet and that the person responsible is notified. We keep a rule of replying to a lead within 30 minutes, so a late notification counts as a fault too. The AI assistant in our own CRM reminds the team about leads with no call, but it does not replace a correctly built path.

To check that your leads are not getting lost, [ask for a free audit](/en/request/).

## How to write a bug report

Copy this template:

1. **Title:** "Double tap creates two orders".
2. **Environment:** phone model, browser, version.
3. **Steps:** numbered, one by one.
4. **Expected:** one order.
5. **Actual:** two orders.
6. **Evidence:** screenshot or video.
7. **Severity:** critical, medium or minor.

Set severity by business harm: a defect that breaks payment matters more than a typo.

## Skills and how to learn

You need attention, patience, clear writing and the habit of asking questions. Technically it helps to understand how the web works, browser developer tools, API requests, basic SQL and Git. Automation adds a programming language and a test tool.

A route: learn to write test cases, document bugs in an app you already use and build a portfolio. For helpers, see [AI for QA testers](/en/blog/ai-for-qa-testers/). Pay depends on experience, automation skills and the project; compare current vacancies with the same requirements.

## When a company should hire a tester

If customers complain after every update, the order or payment path changes often, and the developer has to check their own work, it is time for a separate person. In a small project the owner or manager can start with the checklist above. A sample vacancy: "Test website and app, maintain test cases, report bugs, give a release verdict."

## Working with a tester

Most time is lost to misunderstanding, so agree three things early: what "done" means (main paths checked, no critical faults left), where bugs are logged (one tracker, not a chat) and who decides what to fix now or later.

| Level | Example | When fixed |
|---|---|---|
| Critical | payment fails | at once |
| Medium | filter sorts wrongly | next release |
| Minor | button slightly off | in turn |

The product owner takes the final decision and records which known defects are being released.

## Questions and answers

### Do you need to code to become a tester?

Not for manual testing; yes for automation.

### Does a tester find every bug?

No. Testing reduces faults but cannot prove there are none.

### Is QA the same as testing?

Testing is the checking; QA is ensuring quality across the process.

### Will AI replace testers?

It speeds up draft test cases, but deciding what to test and judging results stays with people.

## Conclusion

A tester finds the fault before the customer does. Even a small business benefits from a checklist for its main path. We can review the path of your leads in a [free audit](/en/request/).

## More on this topic

- [What does a software developer do: tracks and how to hire](/en/blog/what-does-a-software-developer-do/)
- [AI for QA testers: test cases, bug reports and autotests](/en/blog/ai-for-qa-testers/)
- [What does a DevOps engineer do? CI/CD and when you need one](/en/blog/what-does-a-devops-engineer-do/)
