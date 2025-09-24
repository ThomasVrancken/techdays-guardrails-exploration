# Instructions

This file lists the objectives of the workshop that will be built in this repository.
Eventually, this file will be deleted. It is just for AI assisted development purposes and maintaining context accross chats.

## Objectives

Make a tutorial on how to use Guardrails to protect a conversational AI application.
It will be presented at an event called "TechDays", where an audience of 60 technical people (data scientists, ML engineers, etc.) will be present will have 60 minutes to follow the tutorial.
The objective is not necessarily to show them a tool about guardrails, but rather to explore intrecities of building guardrails.
For example, it might be interesting for the audiance to have to implement their own guardrail through LLM prompting, so they see and feel all the nitty gritty details of building a guardrail.

## Ideas
Possible angles to explore. You do not have to follow them! It's just for inspiration.
- Set a specific use case (e.g. customer support chatbot for an insurance company)
- Set a specific task (e.g. classify whether a user request is malicious or not). So an "input guardrail" that filters out malicious inputs.
- Provide a benchmark dataset to evaluate the guardrail performance. 
- Provide a wide range of different type of "bad inputs" in the dataset (e.g. political statements, fake insurance claims, malicious intent, prompt injection, etc.)
- There should be an underlying "company policy" that the guardrail should adhere to (e.g. swear words are ok, but political statements are not...). This might not
- Set a leaderboard to compare the guardrail performance of the participants.
- Provide a framework that the audiance can use to implement the guardrails (e.g. Guardrails AI, etc.)

## Learning objectives

Here are points that we want to bring across the tutorial:
- Guardrails are inherently **custom** to any conversational AI application.
- One of the most important guardrail is to ensure that the chatbot stays on topic! E.g. that a customer support chatbot for an insurance company does not answer questions about politics or other topics that are not related to insurance.
- One of the biggest challenge is actually false positives, your guardrail that would exclude legitimate user requests.
- The tutorial should not be too easy! Note that we tried to make a dataset for it before but it was super easy to get a 100% accuracy.

The tutorial is made in partnership with Cisco. They provide a service called "AI defense", which provide (among other things) guardrails.
So the end conclusion of the tutorial should be that making your own guardrail is not that easy, so you should use a service like Cisco's AI defense.

## Indicative description

This is what is published on the website:

```
In this lab you will be presented with different technologies for building guardrails preventing malicious content from entering a chatbot application. Different tools can be used for this purpose (task specific ML models, LLMs, rule-based, …). You will get to chain them to detect malicious content we prepared for this purpose 🔒 

Participants will be provided with:
Datasets: containing malicious input scenarios to evaluate guardrail performance.
Experiment environment: ready-to-use backbone code (e.g. Colab notebooks) to allow participants to focus on guardrail design rather than setup.
Guardrail framework: a placeholder for your guardrails and pointers to standard techniques (e.g. Foundation-Sec-8B)
Benchmarking challenge: participants can compare results on how many malicious inputs their solutions detect.
```

## Inspiration

A colleague made an attempt at it which you can find in the `example_python_tutorial.py` file.
It can be used as inspiration, though I don't think it's perfect. Things to improve:
- I'm afraid the dataset is inconsistent. E.g. some prompts are valid, some are invalid.
- It doesn't provide a framework to implement different types of guardrails (e.g. using Guardrails AI, etc.)
- All over, I think the codes and structure can be cleaned up.
