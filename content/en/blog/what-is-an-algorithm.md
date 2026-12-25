---
title: What is an algorithm: properties, types and examples
description: What is an algorithm: a clear sequence of steps to a result. Properties, linear, branching and looping types, and a sales process written as one.
date: 2026-12-25
slug: what-is-an-algorithm
type: article
tags: algorithm, programming, computer science, process
key: algoritm-nima
rubric: biznes
cohort: biz
---

An algorithm is a clear sequence of steps carried out in a set order to solve a problem or reach a result. A recipe for plov, withdrawing cash from an ATM and a search engine ranking results are all algorithms. What matters is that each step is understandable and that the work eventually ends.

## Properties of an algorithm

Computer science usually lists five properties. They are handy for testing company procedures too.

| Property | Meaning |
|---|---|
| Discreteness | the work is split into separate steps |
| Definiteness | each step has one meaning |
| Effectiveness | there is a result at the end |
| Generality | it works for a class of similar problems |
| Finiteness | the steps do not go on for ever |

## Types of algorithms

There are three basic structures.

**Linear:** steps follow one another: open the lead, read the name, call.

**Branching:** the path depends on a condition. If the customer answers, talk; otherwise call again in an hour.

**Looping:** an action repeats until a condition is met: call each number on the list.

Complex processes are built from combinations of these.

## Ways to write one down

People use a numbered list in words, a flowchart or program code. In a flowchart an oval marks start and end, a rectangle an action and a diamond a decision. A non-specialist finds the chart easiest; a developer prefers code or pseudocode.

A simple sample:

```
if answer == "yes":
    book_meeting()
else:
    call_back(in_one_hour)
```

## Where algorithms appear

Algorithms are not only for programmers. Giving change at a till, receiving goods into a warehouse, handling a complaint and sorting ad leads are all ordered steps. A computer follows them literally, so whatever a person would work out for themselves must be written down.

## A business algorithm: a new enquiry

An illustrative order you can adapt.

1. The lead lands in the CRM and is assigned to a manager.
2. First call within 30 minutes.
3. If answered, find out the need and book a meeting.
4. If not, send a message and call again after two hours.
5. After three failed attempts mark it as no contact.
6. Review these cases in a weekly report.

With this written down, a new employee works the same way from day one, and weak steps are easy to spot.

## From Level Marketing's experience: breaking work into steps

At Level Marketing we have been running projects from Tashkent for three years. Every project passes six stages: brief and starting point, strategy, content, launch, optimisation and report. That is really a branching algorithm: if results fall short of plan, you go back and change the hypothesis.

Order helps with ad videos too. We transcribed about 3,000 of our own ads and compared hook rate, hold rate and lead cost. We suggest writing the same steps for each new video: the hypothesis, the test period, the figure you will watch and the result at which the video is switched off.

We advise writing the sales desk's routine the same way: a lead arrives, reply within 30 minutes, no answer means another attempt, then a message. An unwritten routine differs from one salesperson to the next. We can map your process together in a [free audit](/en/request/).

## Algorithms and artificial intelligence

In an ordinary algorithm a person writes the rules. In machine learning a model finds patterns in data itself, and its output is a probability. Social media recommendations work like that: the [Instagram algorithm](/en/blog/how-the-instagram-algorithm-works/) decides who sees a video from many signals.

## Efficiency

One problem can be solved in different ways. Checking a list item by item is fine while it is short; in a large sorted list, halving it each time is far quicker. Business is the same: find the step that eats most time and shorten it.

## How to write a good algorithm

First state the result: when is the job done. Then define the inputs. List simple steps in order and show both paths at every condition. Finally give it to someone else to follow from the text alone: wherever they ask a question, the step is unclear.

## Common mistakes

- No stopping condition, so a loop never ends.
- A forgotten branch, such as what to do if the customer stays silent.
- A step that is too big: closing the sale is several actions.
- Ignored exceptions such as holidays or wrong numbers.

## An everyday example: a bakery order

Illustrative example: orders before 8 pm are baked the next day. When one arrives, check the time. Before 8 pm it goes on the morning list; later it moves a day and the customer gets the date. If payment is not confirmed, the order waits and a reminder goes out after an hour. All three structures appear here, and once written down the routine is easy to automate.

## A sample flowchart: the calling algorithm

A flowchart needs no special software; paper or plain text will do. The illustrative scheme below also names the shape of each block.

| No. | Shape | Action | Next step |
|---|---|---|---|
| 1 | oval | start: new enquiry | 2 |
| 2 | rectangle | call the number | 3 |
| 3 | diamond | answered? | yes → 4, no → 5 |
| 4 | rectangle | book a meeting | 7 |
| 5 | diamond | 3 attempts made? | yes → 6, no → 2 |
| 6 | rectangle | status “no contact” | 7 |
| 7 | oval | end | — |

The return from step 5 to step 2 is a loop, and the diamond at step 3 is a branch. The attempt counter stops the loop from running forever.

To test the scheme, walk three customers through it: one who answers at once, one who answers on the second try and one who never does. If all three reach the end, the logic is complete. Where one gets stuck, add a condition.

## Questions and answers

### Where does the word come from?

From the name of Muhammad al-Khwarizmi, a scholar from Khorezm.

### How is an algorithm different from a program?

The algorithm is the idea and the steps; a program is their expression in a computer language.

### Can I code without knowing algorithms?

You can start, but hard problems need algorithmic thinking.

### How do I explain it to a child?

Use a daily task: have them write in order how they brush their teeth or make tea.

## Summary

An algorithm is orderly thinking. In computers and in business, results rest on clear steps, clear conditions and a point where it ends.

## More on this topic

- [The Instagram algorithm in 2026: what drives reach](/en/blog/how-the-instagram-algorithm-works/)
- [What is frontend and backend: difference and tools](/en/blog/what-is-frontend-and-backend/)
- [Marketing automation: what to hand to software and what not](/en/blog/marketing-automation/)
