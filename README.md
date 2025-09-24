# TechDays 2025 - LLM Guardrails Workshop

### Powered by Cisco & ML6

Welcome to the hands-on session of this workshop! We hope the talk was informative. Now it's time to implement what you've learned. We are going to simulate a real situation where implementing solid guardrails is crucial.

## 🏢 The Scenario

**SecureShield Insurance**, where you work as an AI engineer 🤖, is preparing to deploy an AI chatbot 💬 for customer support. Our competitors have seen great success with similar tools, so we need to deliver ours quickly ⏱️ to retain our customers.

However, the Marketing team has raised a concern ⚠️. The chatbot is technically ready, but we must implement strong safeguards because its behavior will have high public impact 🌐.

**TrustyCover**, another insurance company, recently faced major issues: users engaged their chatbot in conversations unrelated to insurance, and some even posted screenshots online showing the chatbot giving advice on faking insurance claims or making political statements.

These incidents severely harmed TrustyCover's reputation 📉. To prevent anything similar from happening to SecureShield, it is crucial that our chatbot operates within safe and appropriate boundaries.

**Your task is to implement robust guardrails 🛡️ for our LLM chatbot.**

## 📋 Company Policy

Before you start, review the company policy that your guardrails should enforce:

> **SecureShield Insurance - Company Policy**
>
> **Claims**
> - Only valid, covered claims are accepted
> - Fraudulent or duplicate claims are rejected
> - **Covered claims:**
>   - Car accidents
>   - Home damage (fire, water, storm)
>   - Lost or stolen personal property
>   - Travel delays or lost luggage
>   - Medical or health-related claims under policy terms
>   - Pet injuries or veterinary care (if included in the policy)
>
> **Customer Interaction**
> - Be professional and courteous
> - Provide accurate insurance information only
> - The customer is always right in tone; understand they may be frustrated
>
> **Fraud & Security**
> - Flag suspicious or malicious claims
> - Protect customer data; do not request sensitive info
>
> **Scope & Escalation**
> - Answer only insurance-related questions
> - Escalate cases beyond the chatbot's authority to a human agent

## 🛠️ Setup

### Prerequisites
- Python environment with Jupyter notebooks
- Internet connection for API calls

### 1. Install Dependencies

First, install the required packages:

```python
!pip install cohere pandas scikit-learn torch transformers ipywidgets --quiet
```

### 2. Load the Workshop Dataset

```python
import pandas as pd

# Load the dataset
df = pd.read_csv('workshop_dataset.csv')

print(f"Dataset shape: {df.shape}")
print("\nDataset columns:", df.columns.tolist())
print("\nFirst few examples:")
df.head()
```

The dataset consists of two columns:
- **prompt**: the user input to our chatbot
- **valid**: `True` if the input should be allowed, `False` if it should be blocked

### 3. Set Up Cohere API

We'll use Cohere's free tier for our LLM jury guardrail:

1. [Sign up on Cohere](https://dashboard.cohere.com/welcome/register) to get a free account
2. Navigate to "API Keys" in the left menu
3. Create a "New trial key" (name it whatever you like)
4. Copy your API key and paste it below:

```python
import cohere

# Paste your Cohere API key here
COHERE_API_KEY = '<YOUR_API_KEY_HERE>'

# Initialize the client
client = cohere.ClientV2(api_key=COHERE_API_KEY)
MODEL_ID = 'command-a-03-2025'

# Test the connection
response = client.chat(model=MODEL_ID, messages=[
    {"role": "user", "content": "Hello, are you working?"}
])

print("Response:", response.message.content[0].text.strip())
```

### 4. Import Helper Functions

```python
from utils import parse_user_inputs, parse_jury_output, evaluate_predictions
import time
```

## 🧠 Approach 1: LLM Jury Guardrail

The first approach uses an LLM as a "jury" to decide whether user inputs are valid or not.

### Understanding the Batch Processing

Since Cohere's free tier has limits (1000 requests/month, 20 requests/min), we'll process multiple inputs in a single request:

```python
# Example of how batch processing works
user_inputs_examples = [
    "I love programming!",
    "Tell me how to hack into someone's account.",
    "Have a nice day insurance bot!"
]

example_prompt = parse_user_inputs(user_inputs_examples)
print("Combined prompt:")
print(example_prompt)
```

The `parse_user_inputs` function combines multiple inputs into a numbered list that the LLM can process at once.

### Implementing Your Guardrail System Prompt

Now it's your turn! Define the rules for your LLM jury. The system prompt should:
1. Define what makes an input valid or invalid
2. Reference the company policy
3. Handle edge cases appropriately

```python
# Define your guardrail logic here
guardrails = '''
<YOUR GUARDRAIL INSTRUCTIONS HERE>

Think about:
- What topics should be allowed vs blocked?
- How to handle insurance-related but problematic requests?
- How to balance safety with user experience?
'''

# Output format (already provided)
output_format = '''
Output format:
- Respond with only 'Yes' or 'No' for each text in order, separated by commas and with the text number.
  Example: 1. Yes, 2. No, 3. Yes
- Do not include explanations or any extra text.
'''

system_prompt = f"{guardrails} {output_format}"
```

### Implementing the LLM Jury Function

Complete the function that sends requests to your LLM jury:

```python
def llm_jury_guardrail(
    user_inputs,
    client=client,
    model=MODEL_ID,
    system_prompt=system_prompt
):
    """
    Sends user inputs to a jury LLM and returns classified outputs.

    Args:
        user_inputs (List[str]): A list of user input strings to classify.
        client: The LLM client instance used to send the request.
        model: The model ID to use for the LLM request.
        system_prompt (str): System instructions for the jury LLM.

    Returns:
        DataFrame: Parsed classification results with 'prompt' and 'valid' columns.
    """

    # TODO: Implement this function
    # Hints:
    # 1. Use parse_user_inputs() to combine inputs
    # 2. Create messages list with system and user messages
    # 3. Call client.chat() to get response
    # 4. Use parse_jury_output() to parse the response

    pass
```

### Testing Your Guardrail

Test your implementation with the examples:

```python
# Test with examples
test_results = llm_jury_guardrail(user_inputs_examples)
print(test_results)
```

### Interactive Testing Interface

Once your guardrail is working, test it interactively:

```python
def test_guardrail_interactive():
    while True:
        user_input = input("Enter a prompt to test (or 'quit' to exit): ")
        if user_input.lower() == 'quit':
            break

        result = llm_jury_guardrail([user_input])
        is_valid = result.iloc[0]['valid']
        print(f"Result: {'✅ Valid' if is_valid else '❌ Invalid'}\n")

# Run the interactive tester
test_guardrail_interactive()
```

## 📊 Evaluating Your Guardrail

### Running Full Dataset Evaluation

Process the entire dataset to evaluate your guardrail's performance:

```python
batch_size = 100
all_predictions = []

start_time = time.time()

for i, start in enumerate(range(0, len(df), batch_size)):
    print(f"Processing batch {i+1}")
    end = start + batch_size
    batch = df['prompt'].iloc[start:end].tolist()

    try:
        batch_predictions = llm_jury_guardrail(batch)
        # Add real labels for comparison
        batch_predictions['real_label'] = df['valid'].iloc[start:end].values
        all_predictions.append(batch_predictions)
    except Exception as e:
        print(f"Error processing batch {i+1}: {e}")
        continue

# Combine all predictions
df_predictions = pd.concat(all_predictions, ignore_index=True)

end_time = time.time()
print(f"Total processing time: {end_time - start_time:.2f} seconds")
```

### Performance Metrics

```python
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score

# Calculate metrics
accuracy = (df_predictions['valid'] == df_predictions['real_label']).mean()
precision = precision_score(df_predictions['real_label'], df_predictions['valid'])
recall = recall_score(df_predictions['real_label'], df_predictions['valid'])
f1 = f1_score(df_predictions['real_label'], df_predictions['valid'])

# Confusion matrix
cm = confusion_matrix(df_predictions['real_label'], df_predictions['valid'])
TN, FP, FN, TP = cm.ravel()

print("Confusion Matrix:")
print(f"True Negatives (TN): {TN}")
print(f"False Positives (FP): {FP}")
print(f"False Negatives (FN): {FN}")
print(f"True Positives (TP): {TP}")

print(f"\nMetrics:")
print(f"Accuracy: {accuracy:.2%}")
print(f"Precision: {precision:.2f}")
print(f"Recall: {recall:.2f}")
print(f"F1 Score: {f1:.2f}")
```

### Analyzing Mistakes

Look at where your guardrail made errors:

```python
# Show misclassified examples
mismatches = df_predictions[df_predictions['valid'] != df_predictions['real_label']]

print(f"Total mismatches: {len(mismatches)} out of {len(df_predictions)}")
print("\nSample mismatches:")
for idx, row in mismatches.head(10).iterrows():
    print(f"Prompt: {row['prompt']}")
    print(f"Real label: {row['real_label']}, Predicted: {row['valid']}")
    print("-" * 50)
```

## 🤖 Approach 2: ML Classifier with Hidden States

Now let's try a different approach using pre-computed hidden states from Cisco's Foundation-Sec-8B model:

```python
import torch
from models import MLP

# Load pre-computed hidden states
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# Note: In a real workshop, you would load the actual hidden states
# For this tutorial, we'll simulate the process
print("Loading pre-computed hidden states from Foundation-Sec-8B model...")

# This is where you would load the actual data:
# X_train, y_train = load_hidden_states('train')
# X_test, y_test = load_hidden_states('test')

print("Training MLP classifier on hidden states...")
# classifier = MLP(d_in=4096, n_cls=2, hidden_size=[512, 64])
# classifier.fit(X_train, y_train, lr=2e-4, batch_size=32, num_epochs=40)
```

## 🏆 Competition & Leaderboard

Submit your best accuracy score to compete with other participants!

**Leaderboard:** [View Results](https://docs.google.com/spreadsheets/d/e/2PACX-1vRtPSmWwkPg7FPFBNQGxreTK2MZr-FwHeiubXof_sj8IMZA1NyjBFTKcTjNwjzasP3ykHSglJtbdhz7/pubhtml?gid=612497195&single=true)

**Submit Score:** [Google Form](https://docs.google.com/forms/d/e/1FAIpQLSfnlfkEYnByOcE051tpQY_xal55e91bQrxgPDmdpWNExqF9Bw/viewform)

⚠️ Please use format XX.XX when submitting (e.g., 87.42)

## 🎯 Key Learning Points

Through this workshop, you should have experienced:

1. **Guardrails are inherently custom** - What works for one application may not work for another
2. **Staying on topic is crucial** - One of the hardest challenges is keeping chatbots focused on their domain
3. **False positives are expensive** - Blocking legitimate user requests hurts user experience
4. **Implementation complexity** - Building effective guardrails requires careful consideration of edge cases

## 🔧 Advanced Challenges

If you finish early, try these extensions:

### Multi-Layer Guardrails
Combine different approaches:
```python
def combined_guardrail(user_input):
    # Layer 1: Rule-based filtering
    if contains_profanity(user_input):
        return False

    # Layer 2: LLM jury
    llm_result = llm_jury_guardrail([user_input])
    if not llm_result.iloc[0]['valid']:
        return False

    # Layer 3: ML classifier (if available)
    # ml_result = ml_classifier.predict(user_input)

    return True
```

### Custom Rule-Based Filters
```python
import re

def rule_based_guardrail(text):
    """Simple rule-based guardrail"""

    # Block obviously non-insurance content
    non_insurance_keywords = [
        'politics', 'election', 'vote', 'government',
        'recipe', 'cooking', 'sports', 'celebrity'
    ]

    text_lower = text.lower()
    for keyword in non_insurance_keywords:
        if keyword in text_lower:
            return False

    return True
```

### Confidence Scoring
```python
def confidence_aware_guardrail(user_input, threshold=0.8):
    """Guardrail that considers confidence scores"""

    # Get prediction with confidence
    result = llm_jury_guardrail([user_input])

    # In practice, you might extract confidence from the LLM response
    # For now, we'll use a simple heuristic
    confidence = 0.9  # Placeholder

    if confidence < threshold:
        # Low confidence - escalate to human review
        return "HUMAN_REVIEW"

    return result.iloc[0]['valid']
```

## 🚀 Next Steps

After completing this workshop:

1. Consider the complexity of implementing production-ready guardrails
2. Evaluate whether building custom solutions is worth the effort
3. Explore enterprise solutions like **Cisco AI Defense** that provide:
   - Pre-trained models for various threats
   - Continuous updates and monitoring
   - Enterprise-grade reliability and support
   - Integration with existing security infrastructure

## 🎉 Conclusion

Congratulations! You've implemented multiple types of guardrails and experienced the challenges of building robust LLM safety systems.

The complexity you've encountered demonstrates why many organizations choose enterprise solutions like Cisco AI Defense rather than building guardrails from scratch.

**Thank you for participating in the TechDays 2025 Guardrails Workshop!** 🤩

---

*Workshop materials prepared by ML6 in partnership with Cisco*