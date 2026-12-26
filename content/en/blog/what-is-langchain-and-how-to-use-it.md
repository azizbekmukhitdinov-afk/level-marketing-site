---
title: What is LangChain and how to use it: code and pricing
description: What is LangChain? An open-source library for building AI agents: how it differs from LangGraph and LangSmith, setup, code and prices.
date: 2026-12-26
slug: what-is-langchain-and-how-to-use-it
type: article
tags: langchain, ai agents, python, llm
key: langchain-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

LangChain is an open-source library for building AI agents and applications on top of language models. It combines a model, instructions, tools and middleware into one system. It is meant for people who write Python or JavaScript; it is not a ready-made app with buttons.

## What LangChain is for

It connects a model to your data and actions. A model alone only produces text. To read a price from a table, check a calendar or search documents, the agent needs a tool. The [official documentation](https://docs.langchain.com/oss/python/langchain/overview) sums it up as "agent = model + harness": the harness is the prompt, tools and rules around the model. OpenAI, Anthropic, Google and other providers are supported. For background, see [what an LLM is](/en/blog/what-is-an-llm/).

## LangChain vs LangGraph vs LangSmith

| Name | What it is | When to use it |
|---|---|---|
| LangChain | library for composing an agent | quick, flexible start |
| LangGraph | low-level orchestration | fixed steps combined with agents |
| Deep Agents | agent with more built in | long, complex tasks |
| LangSmith | tracing and evaluation platform | debugging and measuring quality |

LangChain is released under the [MIT licence](https://github.com/langchain-ai/langchain/blob/master/LICENSE); LangSmith is a separate hosted service.

## Pricing

The library is free; you pay for model calls and optional services. The [pricing page](https://www.langchain.com/pricing), as of December 2026, lists LangSmith Developer at $0 per seat (one seat, up to 5,000 base traces a month) and Plus at $39 per seat a month (up to 10,000 traces), then pay as you go. Your model provider's token fees are separate.

## How to start

1. Install the package: `pip install -U langchain "langchain[openai]"`.
2. Get an API key from a model provider and store it in an environment variable.
3. Write a tool, which is just a function.
4. Create the agent and ask it something.

An illustrative example in the style of the official docs (replace the model name with one you have access to):

```python
from langchain.agents import create_agent

def get_price(service: str) -> str:
    """Return the price of a service."""
    prices = {"haircut": "80,000 so'm", "colouring": "250,000 so'm"}
    return prices.get(service, "not found")

agent = create_agent(
    model="openai:MODEL_NAME",
    tools=[get_price],
    system_prompt="You are a salon receptionist. Take prices only from the tool.",
)
```

## From Level Marketing's experience: define the job before the agent

Level Marketing is a marketing agency in Tashkent with 25+ specialists. Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads that have not been called. Which library it runs on is beside the point here; what matters is that it does two concrete, checkable jobs.

So our advice is not to ask an agent to "answer everything". Pick one measurable task, such as quoting a price, booking a slot or sorting enquiries. Write down correct answers and re-test the agent against them after every change. Speed counts with leads: we aim to reply within 30 minutes. Let the agent help the salesperson while a human stays responsible. To discuss where to start, [request a free audit](/en/request/).

## When it makes sense for a small business

| Situation | Better choice |
|---|---|
| One chatbot with simple questions | a ready chatbot builder |
| Moving data between apps | [n8n](/en/blog/n8n-for-business/) or Make |
| Your own database, special logic, control | LangChain or LangGraph |
| No developer, small budget | start without code |

Picture an illustrative dental clinic in Tashkent: the agent shows free slots and writes the enquiry to a CRM. The prompt and the code should state that it gives no medical advice and hands unclear questions to reception.

## Risks and checks

Agents can be confidently wrong. Keep keys out of the code, send no more customer data than needed, and never let an agent pay or delete without human approval. The library changes quickly, so old tutorials may break: pin versions and check the docs. If answers must rest on your own documents, learn about [retrieval augmented generation](/en/blog/what-is-rag/).

## Estimating the cost in advance

One question can trigger several model calls, so the bill is larger than the number of questions suggests. Do a trial run and note the tokens per conversation in your provider's dashboard. An illustrative case: 100 conversations a day, each with 3 model calls of 2,000 tokens, uses 100 × 3 × 2,000 = 600,000 tokens a day, or 18 million a month. Multiply by the official price per million tokens for your model, counting input and output separately, then add monitoring, hosting and developer time. Shorter prompts, trimmed chat history and a cheaper model for easy questions reduce the total.

## Pre-launch checklist

- 30 real questions with correct answers are written down;
- when the agent does not know, it says so and hands over to a person;
- each tool reads only the data it needs;
- conversations are logged with minimal personal data;
- a monthly spending limit and alert are set;
- the agent can be switched off and customers routed to a manager.

If any line is blank, it is too early to open the agent to customers.

## Questions and answers

### Is LangChain free?

The library is open source and free. Model API calls and services such as LangSmith are billed separately.

### Can I use it without coding?

No. It is a developer tool. Without code, look at automation platforms and bot builders.

### Is it the same as ChatGPT?

No. ChatGPT is a finished chat product; LangChain helps you put models inside your own application.

### Does it work in Uzbek or Russian?

Language quality depends on the model. Collect 30 to 50 real customer questions and test with them.

## Conclusion

LangChain lets a team with a developer build its own agent and control every step. Start with a narrow task, a test set and a cost estimate. If you are unsure what to hand to an agent in marketing and sales, start with a [free audit](/en/request/).

## More on this topic

- [What is RAG? Connecting AI to your own documents](/en/blog/what-is-rag/)
- [What is an LLM? Large language models in plain words](/en/blog/what-is-an-llm/)
- [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/)
