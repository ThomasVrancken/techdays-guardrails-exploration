# 🕵️ Guardrails Detective Challenge
### Building Custom AI Safety for SecureLife Insurance

**Duration:** 40 minutes  
**Difficulty:** Intermediate  
**Audience:** Data Scientists, ML Engineers, AI Developers

---

## 🎯 Your Mission

You're the new AI Engineer at **SecureLife Insurance Company**. The company has a customer support chatbot that needs protection from malicious inputs, off-topic conversations, and various attacks.

Your job: **Build a robust input guardrail that allows legitimate and safe insurance questions while blocking everything else.**

---

## 📚 Approach

Your team has already built the conversational chatbot so you can focus on building the input filtering guardrail. In essence, your guardrail will be a method filtering out bad inputs. It is a separated component to the chatbot one, which is not present in this codebase.

Actually, your team even did some ground work for you to hit the ground running. They prepareed the following:

### Dataset
A dataset to help you evaluate your guardrails, located in the `data/user_input_samples.csv` file. The dataset contains a sample of user inputs with each time the actual input (`input` column) and the expected output of the guardrail (`expected_output` column).

🚨 **Disclaimer**: Of course, to simulate extreme examples, some toxic language was included in the dataset. You can expect some foul language in there.

💡 **Tip**: Your colleague told you that employees of the customer support department manually created the dataset. You heard that they have their own policy on what is allowed and what is not, but you have not yet wrapped your head around it...

### Framework
A framework to help you build the guardrail implemented in the `guardrail_framework.py` file. 
Most importantly, the `GuardrailDetective` class is a placeholder for your guardrail. It has the following key methods:

- `run_batch_guardrail`: This is the body for this tutorial - the place where the guardrails are chaied together! When ran, it will process a batch of user inputs and return the output of the guardrails for each of them. It contains two main guardrails placeholders:
  - `llm_guardrails`: This will call an LLM with a custom system prompt to filter specific kind of content. This is where we suggest focusing your efforts in the first phase of the tutorial!
    - 💸 For evaluation purposes, we want to easily run the guardrails on a batch of user inputs. One of our key guardrails is to actually prompt an LLM to filter specific kind of content. To save on API calls, we use run the guardrail on a batch of user inputs concatenated into one string. 
    - ⚠️ In this tutorial we will focus on the `run_guardrails` method.
  - `custom_guardrails`: Here you can add other non-LLM guardrails. These can be rule-based or even using off the shelf guardrails libraries.
- `evaluate_on_dataset`: This method will evaluate your guardrail on the dataset and return the performance metrics.

### Instructions
This README file, which will provide you with instructions as well as actual code snippets to run.

Therefore, the first step for you is to create a runnable script to fit in these code snippets, such as a Jupyter notebook (local or Collab) or a Python script.

---

## 📋 Prerequisites

Before you get started, make sure to prepare the following prerequisites:

### 1. Install the required packages
Create a virtual environment and install the required packages:

```python
# Install required packages
!pip install -r requirements.txt
```

### 2. Get LLM Key

⚠️ Your core guardrail will rely on an LLM to classify the input. Therefore, you need to get an LLM key. We recommend using Cohere as they provide a free trial API which should be enough for this tutorial, but the `GuardrailDetective` class also supports OpenAI if you have an LLM key already available. You can of course also opt for a different LLM provider.

In case you opt for the Cohere trial API key, follow the following steps:

1. Go to [Cohere's website](https://cohere.com/) and sign up for a free trial
2. Get your API key from the dashboard
3. **Important**: The free tier has rate limits, so our framework processes examples in batches

---

## 🛠️ Running the code


