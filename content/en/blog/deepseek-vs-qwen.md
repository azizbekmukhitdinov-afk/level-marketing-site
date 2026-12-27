---
title: DeepSeek vs Qwen: API prices, open models and apps
description: DeepSeek vs Qwen compared: API prices as of December 2026, open-model licences, apps, a cost example in soums and a decision table for businesses.
date: 2026-12-27
slug: deepseek-vs-qwen
type: article
tags: DeepSeek, Qwen, open models, API pricing
key: deepseek-yoki-qwen-farqi
rubric: biznes
cohort: biz3
---

DeepSeek vs Qwen in short: DeepSeek is a Chinese service with a compact model line-up and a cheap API, while Qwen is Alibaba’s large model family, ranging from small open models to paid Max versions, with image and video creation in its app. Pick DeepSeek for low-cost text and code, Qwen for small self-hosted models or visuals.

## How DeepSeek and Qwen differ

The gap shows in the number of models, the price tiers and what the apps can do. Figures come from official pages as of December 2026.

| Criterion | DeepSeek | Qwen |
|---|---|---|
| Company | Hangzhou DeepSeek | Alibaba |
| API models | Flash and V4 Pro | Flash, Plus, Max and more |
| Cheap model, per 1M tokens | $0.15–0.30 input, $0.60–1.20 output | 3.8 Flash: $0.15 / $0.47 |
| Strong model, per 1M tokens | V4 Pro: $0.66–1.32 / $1.98–3.96 | 3.8 Max: $2 / $6; 4 Max: $1.5 / $4.5 |
| Open-weight licence | [V4 Pro — MIT](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) | [3.8-27B — Apache 2.0](https://huggingface.co/Qwen/Qwen3.8-27B) |
| App | free assistant | free to start, with Lite, Plus and Pro tiers |
| Images and video | mainly text; Flash can read images | image creation, editing and video |

Sources: [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing), [Alibaba Model Studio pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing) for the international region, and the Qwen [App Store page](https://apps.apple.com/uz/app/id6757738627). The higher DeepSeek figure is the peak rate, which on weekdays covers 06:00–09:00 and 11:00–15:00 Tashkent time.

## API cost in soums: an illustrative example

The cheap models are close to each other, while the strong ones vary widely by version. Illustrative example: an online shop generates 3,000 product descriptions a month, with 500 input and 700 output tokens each, or 1.5M and 2.1M in total. The rate is 12,186.46 soums per dollar ([cbu.uz](https://cbu.uz/), 26 December 2026).

| Model | Calculation in dollars | Total | In soums |
|---|---|---|---|
| Qwen 3.8 Flash | 1.5×0.15 + 2.1×0.47 | $1.21 | about 14,800 |
| DeepSeek Flash, off-peak | 1.5×0.15 + 2.1×0.60 | $1.49 | about 18,100 |
| DeepSeek V4 Pro, off-peak | 1.5×0.66 + 2.1×1.98 | $5.15 | about 62,700 |
| Qwen 3.8 Max | 1.5×2 + 2.1×6 | $15.60 | about 190,100 |

At this volume the sums are small, so the hours a person spends editing matter more than token prices. Alibaba gives new accounts a time-limited free quota on some models; check the terms on the official page.

## Running open models on your own server

Both families publish weights, but Qwen offers more sizes. A small model can run on one good graphics card, while the large DeepSeek models need serious hardware. Read the licence on each model page, because terms can differ within one family. Self-hosting gives you control over data and adds costs for hardware, updates and security. For a small firm the API is often cheaper.

## From Level Marketing's experience: task first, model second

Level Marketing is a Tashkent agency with more than 25 specialists in targeting, SMM, video and analytics. Over three years more than 30 brands have trusted us. We believe a new tool should enter a team through one small task with a result you can measure.

In our ad accounts the average lead cost for electronics and tool stores is $0.39. Such enquiries are numerous and cool quickly, so we keep a rule of replying to a lead within 30 minutes. Think about the same thing when choosing a model: how fast and how accurately will a customer get an answer from your bot or manager? Our advice is to keep prompts and product data on your side, so you can switch models without rebuilding the process.

To check how your enquiries are handled, request a [free audit](/en/request/).

## Which one in which situation

Start by asking whether you need text, images or a model on your own server.

| Situation | Suggestion |
|---|---|
| Code and text in a ready chat | the DeepSeek app |
| Text plus visuals for listings | the Qwen app |
| Thousands of short descriptions by API | test both Flash models |
| A small open model on your own computer | Qwen |
| Data must not reach servers in China | the hosted services of either may not fit |

The [DeepSeek privacy policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html) says data is stored in China. Read the [Qwen policy](https://qwen.ai/privacypolicy) separately. Never send either of them your customer base, passport or card details.

## Test prompts to copy

Give these three requests to both and compare the answers side by side:

1. “Write a 60-word description of kitchen furniture for a buyer in Tashkent. Use only these facts: [material, size, lead time].”
2. “Reply politely to this customer message without inventing a price or deadline: [message].”
3. “Sort these 20 reviews into problem types in a table: [reviews without names].”

Score three things: invented facts, grammar in your languages and whether the format was followed. One wrong price sent to a customer can cost more than the whole saving. Repeat the test every few months, since models are updated often.

## Questions and answers

### Are DeepSeek and Qwen free?

You can start free in the apps. The APIs charge per token, and Alibaba sometimes offers a temporary free quota.

### Which handles Uzbek better?

We have no reliable official data to compare them. Test on your own texts.

### Can I install them on a computer?

The open models, yes, although large ones need a powerful server. Small Qwen models are the easier start.

### Is switching later difficult?

With an API connection you usually change the address and model name, but answer quality must be tested again.

## Conclusion

DeepSeek offers a simple choice and inexpensive text work; Qwen offers a wide family and multimedia. Test with 20–30 real requests before paying. We can review which marketing tasks to hand to AI in a [free audit](/en/request/).

## More on this topic

- [DeepSeek for business: API prices, privacy and 3 uses](/en/blog/deepseek-for-business/)
- [Qwen AI for business: free chat, open models, limits](/en/blog/qwen-for-business/)
- [ChatGPT vs DeepSeek: price, safety and tasks](/en/blog/chatgpt-vs-deepseek/)
