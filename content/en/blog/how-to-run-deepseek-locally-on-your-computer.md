---
title: How to run DeepSeek locally on your computer
description: How to run DeepSeek locally on your computer: Ollama and LM Studio, model sizes, hardware needs, commands and a check that it works offline.
date: 2026-12-27
slug: how-to-run-deepseek-locally-on-your-computer
type: article
tags: DeepSeek, Ollama, local AI, LM Studio
key: deepseek-ni-kompyuterda-internetsiz-ishga-tushirish
rubric: biznes
cohort: biz3
---

To run DeepSeek locally on your computer, install Ollama or LM Studio and download a DeepSeek-R1 model of a suitable size once. After that it answers without the internet and what you type stays on the device. You only need a connection to install the program and fetch the model.

## Will your computer cope

Bigger models need more memory. [LM Studio's requirements](https://lmstudio.ai/docs/app/system-requirements) recommend at least 16 GB of RAM and 4 GB of video memory on Windows, and on a Mac an Apple Silicon chip, macOS 14.0 or newer and 16 GB or more. File sizes from the [Ollama library](https://ollama.com/library/deepseek-r1/tags):

| Model | Download size | Suits (our rough advice) |
|---|---|---|
| deepseek-r1:1.5b | 1.1 GB | Trying it on an old laptop |
| deepseek-r1:8b | 5.2 GB | A machine with 16 GB of memory |
| deepseek-r1:14b | 9 GB | A good graphics card |
| deepseek-r1:32b | 20 GB | A powerful workstation |
| deepseek-r1:70b | 43 GB | Server-class hardware |

The last column is not a guarantee: speed depends on processor, graphics card and open programs. Start small and measure.

## With Ollama

[Ollama](https://ollama.com/download) exists for Windows, macOS and Linux.

1. Download it from the official site and install.
2. Open a terminal or PowerShell.
3. Run `ollama run deepseek-r1:8b`
4. Once the model has downloaded, type your question.
5. Type `/bye` to leave.

The [Ollama FAQ](https://docs.ollama.com/faq) says it does not see your prompts or data when you run locally. Cloud models are processed on servers, so avoid variants with cloud in the name. Cloud features can be disabled with `"disable_ollama_cloud": true` in `~/.ollama/server.json` or the variable `OLLAMA_NO_CLOUD=1`.

## With LM Studio

If you prefer windows to a terminal, search for DeepSeek in the Discover tab, download a suitable version and open it in chat. According to the [documentation](https://lmstudio.ai/docs/app/offline), once a model is on your machine chatting, working with documents and the local server need no internet, and nothing you enter leaves the device.

## Which size for which task

A small model handles clearly instructed work such as sorting, shortening and simple drafts. Long documents, multi-step reasoning and code need a bigger one and stronger hardware. DeepSeek-R1 also writes its reasoning before the answer, so replies look longer and slower.

| Task | Start with | Check |
|---|---|---|
| Sorting reviews | 1.5b or 8b | Read 2 of every 10 |
| Letter draft | 8b | Compare dates and amounts |
| Document summary | 8b or 14b | Compare with the original |
| Code help | 14b and up | Run on a test copy |

## From Level Marketing's experience: not every job needs a local model

Level Marketing is a marketing agency in Tashkent. We studied about 3,000 of our own ad videos, transcribed them and compared hook rate, hold rate and lead cost. In work like that the value is tidy data, with the video, its numbers and the conclusion kept together, more than the model itself. Before installing, write down what the model will actually do: sort texts, draft replies or summarise internal documents.

Files with customer details are better handled locally because the text does not travel. Protect the computer too with a password, disk encryption and a backup, and compare any figure in an answer with its source.

Keep a short list of 10 questions of your own and test each new model with it.

To discuss how to organise ad and CRM data, [request a free audit](/en/request/).

## Check that it really works offline

1. Run the model once.
2. Disconnect Wi-Fi and cable.
3. Ask a new question; if it answers, the computation is local.
4. Confirm by the name that it is not a cloud model.

A small local model is weaker than a large cloud service, with more mistakes in long reasoning and possibly in Uzbek. Test it on your own questions first.

## Prompts to try

1. "Sort these customer reviews into positive, negative and questions."
2. "Shorten this internal instruction to 5 points."
3. "Draft a formal reply to this letter without adding dates or amounts."

Illustrative example: given 10 reviews, the model groups them into three sets and you verify each one.

## If the computer struggles

Choose a smaller model, close heavy programs and shorten the context. When video memory is short, Ollama uses system memory and answers slow down. Free disk space with `ollama rm deepseek-r1:8b`.

## Sharing it in an office

By default Ollama accepts connections only from the same computer (127.0.0.1, port 11434). Opening it to a network lets others send requests, so leave that to someone who understands network security and never expose it to the internet.

## Questions and answers

### Is it completely free?

You pay no per-token fee for local runs in Ollama; the costs are hardware, electricity and time. DeepSeek-R1 weights are released under the MIT licence, and distilled variants carry extra terms.

### Will it run with 8 GB of memory?

You can try the smallest model, with limited comfort and quality.

### Can I install it on a phone?

This guide covers computers. Be careful with third-party phone apps.

### Does it answer in Uzbek?

Test it; small models may make grammar mistakes.

## Bottom line

A local DeepSeek is a good way to handle confidential text. Start small, confirm it works offline and judge whether the quality is enough. Background: [open-source AI models](/en/blog/what-is-an-open-source-ai-model/).

## More on this topic

- [What is an open-source AI model? Types, licences, choosing](/en/blog/what-is-an-open-source-ai-model/)
- [Is DeepSeek safe to use for business?](/en/blog/is-deepseek-safe-to-use-for-business/)
- [What is open source: licences, examples and business use](/en/blog/what-is-open-source/)
