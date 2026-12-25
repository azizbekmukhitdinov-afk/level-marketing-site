---
title: What is mixture of experts (MoE)? A plain explanation
description: Mixture of experts is a model design where only some blocks work on each piece of text. How it works, real figures from a paper and what it means for business.
date: 2026-12-25
slug: what-is-mixture-of-experts
type: article
tags: mixture of experts, MoE, language model, artificial intelligence
key: moe-ekspertlar-aralashmasi-nima
rubric: biznes
cohort: biz
---

Mixture of experts (MoE) is a neural network design made of several separate blocks called experts, where only some of them work on each piece of text. A small router decides which blocks are needed. The model can be large while spending less computation on each reply.

## How MoE works

A model processes text in small pieces called tokens. In each layer a router looks at the token and picks a few suitable experts. The others sit that step out. The results of the chosen blocks are combined and passed to the next layer.

An “expert” is not a lawyer or a doctor. It is a mathematical block whose specialisation forms during training and does not map neatly to human categories.

## Example: the Mixtral figures

The Mistral team’s paper [Mixtral of Experts](https://arxiv.org/abs/2401.04088) describes Mixtral 8x7B: each layer has 8 experts and the router picks 2 for every token. According to the paper, each token can reach 47 billion parameters, yet only 13 billion are active during computation.

| Measure | Value (from the paper) |
|---|---|
| Experts per layer | 8 |
| Chosen per token | 2 |
| Reachable parameters | 47 billion |
| Active per token | 13 billion |

Dividing 13 by 47 gives about 28 per cent, so slightly over a quarter of the parameters work at each step.

## MoE versus a dense model

In a dense model every parameter works on every token; in MoE only the chosen part does.

| Aspect | Dense model | MoE |
|---|---|---|
| Computation per reply | all | part |
| Memory | for all parameters | all experts must be loaded too |
| Training | simpler | routing must be balanced |
| Quality | depends on size | size and router quality |

A common mistake is to think “13 billion active” means it runs on a weak computer. All the weights must sit in memory. We covered running models yourself in [local AI models](/en/blog/local-ai-models/).

## What it means for a business

If a product page says MoE, do not infer quality from it. Other things matter more: quality in your language, speed, price and where data is stored.

| Question | What to check |
|---|---|
| Quality in Uzbek and Russian | 20 real examples |
| Speed | reply time for the same request |
| Price | rough cost per task |
| Privacy | data use terms |
| Stability | ask one question three times |

## From Level Marketing's experience: results, not architecture

We are a three-year-old Tashkent marketing agency trusted by more than 30 brands, with over 25 specialists. In advertising and in AI tools we take the same view: measured results matter, not the name of a technology. When we studied about 3,000 of our own ad videos, we drew conclusions from hook rate, hold rate and lead cost, not from labels.

Our advice: collect 20 examples from your own task, try them in two or three services and record the scores in one table. MoE then becomes an interesting detail while the decision rests on your table. We can discuss where AI fits your marketing in a [free audit](/en/request/).

Keep a log too: date, service, request and score. When the model is updated a month later, compare against the old table and you will see whether quality improved. Advertising works the same way: conclusions should rest on figures gathered under equal conditions.

## A simple analogy: a clinic reception

Picture a large clinic with dozens of specialists. If every patient saw all of them, the queue would never end. Reception sends a person to the two or three doctors needed. The router in MoE is similar. The analogy has a limit: the model routes afresh for every token and every layer, not once per question, so different pieces of one sentence may go to different experts.

## Illustrative calculation: how much computation is saved

These figures are only for explanation. Suppose a model has 16 equal experts and 2 work on each token. In the expert part 2 blocks are computed instead of 16, one eighth. For the whole model the saving is smaller, since shared layers and the router also run. All 16 blocks still sit in memory.

| Active | Expert computation | Memory |
|---|---|---|
| 2 of 16 | one eighth | all 16 loaded |
| 16 of 16 | full | all 16 loaded |

## Why MoE exists

Large models hold more knowledge and skill, but computation per reply grows too. MoE is a compromise: large total capacity, small working part. Users may get a faster or cheaper service, though nothing guarantees it, since companies set their own prices.

It has drawbacks. If the router overloads some experts and barely uses others, resources are wasted. Training gets harder. Fitting all the weights on a small device can be difficult.

## Glossary

| Term | Meaning |
|---|---|
| Parameter | a learned numerical value in the model |
| Token | a piece of text the model handles |
| Router | the part that picks an expert for a token |
| Active parameter | one used at this step |
| Inference | getting an answer from a finished model |

An overview of other technologies: [Artificial intelligence technologies: 9 types with examples](/en/blog/artificial-intelligence-technologies/). On one particular service: [DeepSeek for business: API prices, privacy and 3 uses](/en/blog/deepseek-for-business/).

## Questions and answers

### Is MoE always faster?

No. Speed also depends on hardware, service load and model size.

### Are experts divided by topic?

Not necessarily. Specialisation emerges in training and may not match categories people understand.

### Will MoE run on a small computer?

Only if memory is enough. Few active parameters do not remove the memory requirement.

### Do business owners need to know this?

Not for daily use. It helps if you plan to host a model yourself.

## Talking to a vendor

If a developer proposes an MoE model, ask to see it on your examples and ask where it will run, how much memory it needs and what happens when load grows. Also ask who handles updates and wrong answers. These questions help more than debating architecture.

## Conclusion

MoE is a way to use a large model more economically. The practical lesson is to trust your own examples rather than the label. A [free audit](/en/request/) can help review your tasks.

## More on this topic

- [Local AI models: when a business needs them and what they cost](/en/blog/local-ai-models/)
- [How artificial intelligence works: plain words and 7 rules](/en/blog/how-artificial-intelligence-works/)
- [Types of artificial intelligence: 8 kinds and business examples](/en/blog/types-of-artificial-intelligence/)
