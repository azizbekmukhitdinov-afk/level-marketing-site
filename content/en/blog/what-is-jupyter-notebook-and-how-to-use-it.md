---
title: What is Jupyter Notebook and how to use it: setup
description: Jupyter Notebook keeps code, results and notes in one document: installation, first cells, a sales analysis example and how JupyterLab and Colab differ.
date: 2026-12-26
slug: what-is-jupyter-notebook-and-how-to-use-it
type: article
tags: Jupyter Notebook, Python, data analysis, Colab
key: jupyter-notebook-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Jupyter Notebook is an open source tool that runs in a browser: you write code in cells, the result, table or chart appears right there, and you can add text explanations beside it. People use it for data analysis, learning and reports, most often with Python.

## What it is for

It lets you run code in pieces and see the result of each step. An ordinary program runs whole, while in a notebook you test cell by cell. An analyst loads a file, cleans it, draws a chart and writes the conclusion, so the document becomes the report. [Project Jupyter](https://jupyter.org/) says it supports over 40 languages, Python being the most popular.

## Installation

The [official page](https://jupyter.org/install) shows installing with pip. You need Python first (see [what Python is](/en/blog/what-is-python/)).

```
pip install notebook
jupyter notebook
```

The command opens a file list in your browser, where you create a new notebook. You can try it without installing at [jupyter.org/try](https://jupyter.org/try). A virtual environment keeps libraries of different projects apart.

## First cells

The two main cell types are code and Markdown. Run a code cell with Shift+Enter:

```
prices = [120000, 95000, 180000]
total = sum(prices)
print(total)
```

The output is 395000. Running cells out of order can leave a variable with an old value, so restart and run everything before trusting results.

## A sales analysis example

Illustrative example: a shop's `sales.csv` has columns `sana`, `mahsulot`, `summa` (date, product, amount). With pandas:

```
import pandas as pd
df = pd.read_csv("sales.csv", parse_dates=["sana"])
by_product = df.groupby("mahsulot")["summa"].sum().sort_values(ascending=False)
by_product.head(5)
```

You get the five products with the most revenue. Write your conclusion in a Markdown cell, only if the numbers support it.

## Libraries and errors

The notebook only runs code; libraries do the work: pandas reads and groups tables, matplotlib draws charts, openpyxl reads Excel and requests calls APIs. Install with `pip install pandas matplotlib`, and add `by_product.head(5).plot(kind="bar")` to the sales example for a chart. Read an error from the bottom, where the cause is named; check column types with `df.dtypes` and the first rows with `df.head()`. For a weekly report, keep the file name in a variable in the first cell and check the total against the till report before sending it.

## From Level Marketing's experience: numbers in one place

At Level Marketing in Tashkent the team is more than 25 specialists strong. We transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost, which is where our rules on hooks and video length come from. Analysis like that must be repeatable, and notebooks suit it.

Keep the same columns in every ad review and write the conclusion beside the code. In our ad accounts the average lead cost was about $4.39 in furniture and interiors and $0.39 in electronics stores, so add an industry column rather than using one yardstick. For help reading your numbers, [request a free audit](/en/request/).

End each notebook with three lines: what was checked, what was found and what to change next week.

## Notebook, JupyterLab and Google Colab

| Tool | Runs | Handy when |
|---|---|---|
| Jupyter Notebook | On your computer | One simple notebook |
| JupyterLab | On your computer | Several files and panes |
| Google Colab | In the cloud | No install, easy sharing |

The [Colab FAQ](https://research.google.com/colaboratory/faq.html) describes it as a hosted Jupyter service with no setup and free use; resources are limited. Check permission and company rules before uploading customer data to the cloud.

## Sharing and tidiness

Notebooks are saved as `.ipynb` files. Before sending one, make sure no passwords, API keys or phone numbers remain in cells or outputs. Clear large outputs, and state the goal, data source and date at the top.

## When Excel is better

For a small one-off calculation a spreadsheet is quicker. For repeating reports, large files or several sources, a notebook wins. A [data analyst](/en/blog/what-does-a-data-analyst-do/) uses such tools; learning [SQL](/en/blog/what-is-sql/) alongside helps.

## Teamwork and safety

Name notebooks with date and topic, put the author and source file in the first cell, and avoid two people editing one file at once. Move repeating code into a script for daily automated jobs. Never run a notebook from the internet without understanding it, since its code can reach your files, and do not expose a Jupyter server to an outside network without a password.

## Questions and answers

### Is Jupyter free?

Yes, Project Jupyter is open source.

### Can a non-programmer use it?

You need Python basics, though a few weeks take you to simple analysis.

### Does it work on a phone?

A cloud service opens in a browser, but a computer is far more comfortable.

### Can AI help?

It can explain code; verify the results yourself.

## Conclusion

Jupyter Notebook keeps code, results and notes together. Install it, start with a small CSV and strip secrets before sharing.

## More on this topic

- [What is Python? Uses, sample code and how to start learning](/en/blog/what-is-python/)
- [What does a data analyst do: tasks, SQL example, study plan](/en/blog/what-does-a-data-analyst-do/)
- [What is SQL: commands, query examples and who needs it](/en/blog/what-is-sql/)
