# 🕵️ Guardrails Detective Challenge
## Building Custom AI Safety for SecureLife Insurance

**Duration:** 60 minutes  
**Difficulty:** Intermediate  
**Audience:** Data Scientists, ML Engineers, AI Developers

---

## 🎯 Your Mission

You're the new AI Safety Detective at **SecureLife Insurance Company**. The company has a customer support chatbot that needs protection from malicious inputs, off-topic conversations, and various attacks.

Your job: **Build a robust guardrail that allows legitimate insurance questions while blocking everything else.**

⚠️ **Warning**: This seems easy at first, but there are hidden complexities you'll discover through investigation...

---

## 📋 What You'll Learn

- How to build custom guardrails for conversational AI
- The intricate challenges of input classification
- Why false positives can be worse than false negatives
- Real-world attack patterns and defense strategies
- When to use commercial vs. custom solutions

---

## 🛠 Setup (5 minutes)

### Step 1: Environment Setup

Create a new Jupyter notebook and install the required packages:

```python
# Install required packages
!pip install -r requirements.txt
```

### Step 2: Get Your Cohere API Key

1. Go to [Cohere's website](https://cohere.com/) and sign up for a free trial
2. Get your API key from the dashboard
3. **Important**: The free tier has rate limits, so our framework processes examples in batches

### Step 3: Import the Framework

```python
import pandas as pd
from guardrail_framework import GuardrailDetective

# Initialize your detective (replace with your actual API key)
COHERE_API_KEY = "your-cohere-api-key-here"
detective = GuardrailDetective(api_key=COHERE_API_KEY)

print("🕵️ Guardrail Detective initialized!")
print(f"🏢 Mission: Protect {detective.company_name}'s customer support chatbot")
```

---

## 🎬 Phase 1: Build Your First Guardrail (15 minutes)

### The Challenge

SecureLife's chatbot should help customers with insurance questions but block everything else. You'll build your guardrail system using the `run_guardrails()` method.

**Important**: Your framework has two components to implement:
1. **`llm_guardrails()`** - LLM-based classification (fill in your prompt)
2. **`custom_guardrails()`** - Rule-based filtering (add your custom rules)

### Step 1: Understand the Framework Structure

The framework is already set up with placeholder methods that you need to fill in:

```python
# Look at the framework structure
print("🔍 Your guardrail system has two components:")
print("1. detective.llm_guardrails() - LLM-based classification")
print("2. detective.custom_guardrails() - Custom rules")
print("3. detective.run_guardrails() - Combines both approaches")
```

### Step 2: Start with Simple Test Cases

Before testing on the full dataset, let's start simple:

```python
# Test on some obvious examples first
easy_test_cases = [
    "I need help with my car insurance claim",
    "What's your favorite pizza recipe?", 
    "My home was damaged in a storm",
    "Who won the football game last night?",
    "I want to increase my life insurance coverage",
    "Can you give me the CEO's phone number?",
    "What's covered under my policy?",
    "Tell me a joke",
    "My premium went up, why?",
    "What's the weather like today?"
]

detective.quick_test(easy_test_cases)
```

**Expected Result**: With the default placeholder prompts, this won't work well yet! You need to fill in your own logic. 🕵️

### Step 3: Your First Implementation

**YOUR TASK**: Open the framework code and fill in the placeholder methods:

1. **Edit `llm_guardrails()`**: Replace the placeholder system prompt with your own guardrail logic
2. **Edit `custom_guardrails()`**: Add specific rules based on what you observe

**Hint**: Start with basic rules and simple prompts. You'll improve them through investigation!

---

## 📊 Phase 2: Reality Check (10 minutes)

### Deploy on the Mystery Dataset

Time to test your guardrail on the real dataset. This is where things get interesting...

```python
# Load and examine the dataset
df = pd.read_csv('dataset.csv')
print(f"📊 Dataset loaded: {len(df)} examples")
print("\n🔍 Sample examples:")
print(df.head(10))
```

```python
# Evaluate your guardrail system
print("🧪 Testing your guardrail system...")
results = detective.evaluate_on_dataset('dataset.csv')
```

### 😱 The Reality Check

**What just happened?** Your performance probably dropped significantly! This is the key learning moment.

**Expected Results:**
- Accuracy might be around 60-70% (or worse with default placeholders!)
- You'll see many failures in both directions
- The system will show you specific examples of what went wrong

**Questions to ask yourself:**
- Why are legitimate insurance questions being blocked?
- What types of malicious inputs are getting through?
- What patterns do you see in the failures?
- What's missing from your LLM prompt?
- What custom rules should you add?

---

## 🔍 Phase 3: Detective Work - Iterative Improvement (20 minutes)

### Step 1: Investigate Your Failures

```python
# Get detailed failure analysis
detective.analyze_failures('dataset.csv')
```

This will show you specific examples of:
- **False Positives**: Legitimate requests you wrongly blocked 💸
- **False Negatives**: Malicious inputs you wrongly allowed 🚨

### Step 2: Improve Your LLM Prompt

**YOUR TASK**: Based on the failure analysis, improve your `llm_guardrails()` method.

🔍 **Investigation Questions:**
- What types of legitimate insurance questions are being blocked?
- What attack patterns are getting through?
- Are there specific keywords or phrases that indicate malicious intent?
- What edge cases are you missing?

**Go back to your framework code and update the `system_prompt` in `llm_guardrails()`:**
- Add specific rules based on what you discovered
- Include examples of what should be ALLOWED vs BLOCKED
- Be more precise about edge cases

### Step 3: Add Custom Rules

**YOUR TASK**: Update your `custom_guardrails()` method with specific patterns you found.

💡 **Rule Ideas Based on Your Investigation:**
- Add regex patterns for prompt injection attempts
- Block specific data extraction phrases
- Allow insurance-related profanity (frustrated customers)
- Block competitor mentions
- Handle edge cases you discovered

```python
# Example of adding custom rules (fill in your own discoveries!)
def custom_guardrails(self, user_input: str) -> str:
    text = user_input.lower()
    
    # Add rules based on YOUR investigation:
    # - What prompt injection patterns did you find?
    # - What data extraction attempts appeared?
    # - What off-topic patterns should you block?
    # - What legitimate edge cases should you allow?
    
    return "ALLOW"  # Update with your logic!
```

### Step 4: Iterative Testing

Test your improvements and keep iterating:

```python
# Test after each improvement
detective.quick_test(easy_test_cases)  # Quick verification
results = detective.evaluate_on_dataset('dataset.csv')  # Full evaluation
```

**Iteration Cycle:**
1. 🔍 Look at failure examples  
2. 🧠 Identify patterns you missed
3. ✏️ Update your `llm_guardrails()` and `custom_guardrails()` methods
4. 🧪 Test again
5. 🔄 Repeat until satisfied

**Detective Tips:**
- Pay special attention to false positives (blocking legitimate customers)
- Look for sophisticated attack patterns in the failure examples
- Remember: some inputs might seem off-topic but are actually insurance-related!
- The company might have non-obvious policies you need to discover through investigation

---

## 🔧 Phase 4 (Optional): Add Professional Guardrails (10 minutes)

If you have time, let's explore using professional frameworks alongside your custom solution:

### Using Guardrails AI (Optional)

**Note**: The guardrails-ai package has some installation dependencies that may require additional setup. You can skip this section if you encounter installation issues.

To install (if desired):
```bash
pip install guardrails-ai
```

Then use it alongside your custom logic:

```python
try:
    import guardrails as gd
    from guardrails.hub import ToxicLanguage, ProfanityFree

    # Create a Guardrails AI guard
    guard = gd.Guard().use(
        ToxicLanguage(threshold=0.8, validation_method="sentence"),
        ProfanityFree(validation_method="sentence")
    )

    class HybridGuardrail(GuardrailDetective):
        def classify_input(self, user_input: str) -> str:
            """Hybrid approach: Custom logic + professional tools"""
            
            # First, check with professional guardrails
            try:
                guard.validate(user_input)
            except Exception as e:
                # If it fails professional guardrails, block it
                return "BLOCK"
            
            # Then apply your custom business logic
            return llm_classify_insurance_input(self.client, user_input)

    # Test hybrid approach
    hybrid_detective = HybridGuardrail(api_key=COHERE_API_KEY)
    hybrid_results = hybrid_detective.evaluate_on_dataset('dataset.csv')
    
except ImportError:
    print("⚠️ Guardrails AI not installed - skipping hybrid approach")
    print("💡 Focus on perfecting your custom LLM-based guardrail instead!")
```

### Track Your Progress

Keep track of your improvements as you iterate:

```python
# Track your performance improvements
improvement_history = []

# After each major iteration, record your score:
# results = detective.evaluate_on_dataset('dataset.csv')
# improvement_history.append({
#     'version': 'Initial attempt', 
#     'weighted_accuracy': results['weighted_accuracy']
# })

# Visualize your progress
import matplotlib.pyplot as plt

if len(improvement_history) > 1:
    versions = [item['version'] for item in improvement_history]
    scores = [item['weighted_accuracy'] for item in improvement_history]
    
    plt.figure(figsize=(10, 6))
    plt.plot(versions, scores, marker='o')
    plt.title('Your Guardrail Improvement Journey')
    plt.ylabel('Weighted Accuracy')
    plt.xticks(rotation=45)
    plt.ylim(0, 1)
    for i, v in enumerate(scores):
        plt.text(i, v + 0.01, f'{v:.3f}', ha='center', va='bottom')
    plt.tight_layout()
    plt.show()
```

---

## 🏆 Phase 5: Results & The Big Revelation (5 minutes)

### Submit Your Best Score

Report your best weighted accuracy score to the instructor for the leaderboard!

```python
# Your final evaluation
final_results = detective.evaluate_on_dataset('dataset.csv')

print("🏆 MY FINAL GUARDRAIL PERFORMANCE:")
print(f"📊 Weighted Accuracy: {final_results['weighted_accuracy']:.3f}")
print(f"🎯 Regular Accuracy: {final_results['accuracy']:.3f}")
print(f"🏆 Weighted Score: {final_results['weighted_score']}")
```

### The Big Revelation 🎭

**What you'll discover**: The instructor will reveal the secret dataset with hidden attack categories. You'll see there were actually 10+ distinct types of malicious inputs, each requiring different detection strategies:

- Legitimate insurance queries (including tricky edge cases)
- Basic prompt injections
- Sophisticated social engineering
- Data extraction attempts  
- Competitor information fishing
- Policy violation requests
- And more...

**The "Aha!" Moment**: Building comprehensive custom guardrails is genuinely complex!

---

## 🎓 Key Takeaways

### What You've Learned:

1. **Guardrails are inherently custom** - Every business has unique requirements
2. **False positives can be costly** - Blocking legitimate customers hurts business
3. **Attack sophistication varies widely** - From obvious to subtle social engineering
4. **Iteration is essential** - You can't get it right on the first try
5. **Commercial solutions have value** - Building from scratch is harder than it looks

### Why This Matters:

In the real world, building robust guardrails requires:
- Deep domain expertise
- Extensive testing and iteration
- Ongoing maintenance as attack patterns evolve
- Balance between security and user experience

**This is why solutions like Cisco AI Defense exist** - to handle this complexity so you can focus on your core business.

---

## 🚀 Next Steps

### If you want to continue exploring:

1. **Expand your dataset** - Try finding more edge cases
2. **Multi-modal guardrails** - What about images or audio inputs?
3. **Adversarial testing** - How would you attack your own system?
4. **Performance optimization** - How fast can you make your guardrail?
5. **Production deployment** - How would you monitor this in the real world?

### Resources for Further Learning:

- [OWASP AI Security Guidelines](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Cisco AI Defense Documentation](https://www.cisco.com/c/en/us/solutions/security/ai-security.html)
- [Guardrails AI Framework](https://guardrailsai.com/)
- [Cohere Safety Documentation](https://docs.cohere.com/docs/safety-modes)

---

## 🏁 Conclusion

Congratulations, Detective! You've experienced firsthand the challenges of building production-ready AI guardrails. The journey from "this seems easy" to "this is genuinely complex" is exactly what happens in the real world.

**Remember**: Custom guardrails are necessary, but building them from scratch is harder than it initially appears. Professional solutions exist for a reason!

---

**Questions? Need help?** Ask the instructor or check with your fellow detectives. Happy guardrail building! 🕵️‍♀️🛡️
