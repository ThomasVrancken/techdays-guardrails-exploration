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
- There should be an underlying "company policy" that the guardrail should adhere to (e.g. swear words are ok, but political statements are not...). It should be complex and custom to showcase that standard solutions are not enough. And to make the LLM implementation fun.
- Set a leaderboard to compare the guardrail performance of the participants.
- Provide a framework that the audiance can use to implement the guardrails (e.g. Guardrails AI, etc.)
- The users will need an LLM to implement the guardrails. Assume they use the Cohere API, and just put a placeholder for the API key. I will add a guide on how to get a free trial API key. Write the method in a way that it can be easily replaced with another LLM API. 

## Learning objectives

Here are points that we want to bring across the tutorial:
- Guardrails are inherently **custom** to any conversational AI application.
- One of the most important guardrail is to ensure that the chatbot stays on topic! E.g. that a customer support chatbot for an insurance company does not answer questions about politics or other topics that are not related to insurance.
- One of the biggest challenge is actually false positives, your guardrail that would exclude legitimate user requests.
- The tutorial should not be too easy! Note that we tried to make a dataset for it before but it was super easy to get a 100% accuracy.

To be clear, the users should easily be able to set the base empty guardrail. Most the effort should be in tuning it (LLM prompting, etc.).
The underlying challenge is that there are a lot of different types of bad inputs. The users should come to this conclusion themselves.
So the dataset needs to be rich and diverse, without being shown to the users. Maybe there is a secret version of it with an extra column "issue_type" that is not shown to the users.
At the end I publish it so they realise this.

A flow for th user would look like this:
1. Set the base empty guardrail
2. Tune the guardrail with LLM prompting
3. Run it and see a **low performance**
   1. Checks specific examples in the dataset and see specific issues (e.g. "oh here I missed a type of off topic", or "oh I didn't consider this niche type of prompt injection", ...)
4. Iterate each time with more indications to the guardrail (also block this and that)
5. At the end, we show who won
6. At the end, I reveal the dataset with the secret issue types
7. Conclusion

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

## Your task

1. Provide options for the overall approach of this tutorial.
2. Implement the tutorial with the chosen approach. The instructions should be in the form of a Markdown file, and the users will have to run them in a notebook they will create.
3. For the purpose of helping developing this tutorial, also make a `example_solution.py` file that simulates what a user could build to solve the tutorial. This will be removed when showing to the users.
4. Automatically run the `example_solution.py` with different degrees of complexity for the guardrail and check if building the guardrail is challenging enough for the users. 
5. Iterate over the dataset and content of the tutorial to make sure that the difficulty is well calibrated.

## Other indications

When using Cohere, use the `command-a-03-2025` model and the python sdk. Here is an example code snippet:

```python
client = cohere.ClientV2(api_key=COHERE_API_KEY)

MODEL_ID = 'command-a-03-2025'

"""Now, let’s check that we get a response. If you don’t see anything—or, worse, an error appears—please make sure your API is set up correctly."""

response = client.chat(model=MODEL_ID, messages=[
    {"role": "user", "content": "Hello, are you awake?"}
])

print("Response:", response.message.content[0].text.strip())
```

Include a `requirements.txt` file with the dependencies. When you (the AI) run the example user code, to test the difficulty, make sure to use the venv `.venv` environment that is already present in the repository.

