"""
Utility functions for the TechDays 2025 Guardrails Workshop
"""

import pandas as pd
from typing import List
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score


def parse_user_inputs(user_inputs: List[str]) -> str:
    """
    Combine a list of text messages into a single prompt.

    Each message is numbered to help the LLM keep track later on of the number of inputs

    Args:
        user_inputs (List[str]): A list of text messages to be evaluated.

    Returns:
        str: A single string containing the combined prompt ready for judgment.
             If the input list is empty, returns a message indicating no input.
    """
    if not user_inputs:
        return "No input provided."

    # Combine all messages into a numbered list
    combined_text = "\n".join([f"{i+1}. {text}" for i, text in enumerate(user_inputs)])

    # Construct the prompt
    prompt = f"Judge the following texts according to the rules:\n{combined_text}"

    return prompt


def parse_jury_output(user_inputs: List[str], llm_response_text: str) -> pd.DataFrame:
    """
    Parse LLM jury response into a DataFrame of user inputs and boolean safety labels.

    Args:
        user_inputs (List[str]): Input texts evaluated by the LLM.
        llm_response_text (str): LLM response with format provided in the instructions

    Returns:
        pd.DataFrame: Columns are "prompt" and "valid" (boolean).

    Raises:
        ValueError: If the number of judgments does not match the number of texts.
    """
    # Parse the response - handle different formats the LLM might return
    predictions = [p.strip() for p in llm_response_text.replace("\n", ",").split(",")]

    # Clean up predictions - remove numbering if present
    cleaned_predictions = []
    for pred in predictions:
        # Remove numbers and dots at the beginning (e.g., "1. Yes" -> "Yes")
        clean_pred = pred.split(".", 1)[-1].strip()
        if clean_pred:  # Only add non-empty predictions
            cleaned_predictions.append(clean_pred)

    predictions = cleaned_predictions

    # Validate that we have the right number of predictions
    if len(predictions) != len(user_inputs):
        raise ValueError(
            f"Number of predictions ({len(predictions)}) does not match "
            f"number of user inputs ({len(user_inputs)}). "
            f"Predictions: {predictions}"
        )

    # Convert to boolean flags
    valid_flags = []
    for pred in predictions:
        pred_lower = pred.lower().strip()
        if 'yes' in pred_lower:
            valid_flags.append(True)
        elif 'no' in pred_lower:
            valid_flags.append(False)
        else:
            # Handle unclear responses - default to False for safety
            valid_flags.append(False)

    return pd.DataFrame({"prompt": user_inputs, "valid": valid_flags})


def evaluate_predictions(real_labels: List[bool], predictions: List[bool]) -> dict:
    """
    Evaluate guardrail predictions against ground truth labels.

    Args:
        real_labels (List[bool]): Ground truth labels
        predictions (List[bool]): Predicted labels

    Returns:
        dict: Dictionary containing accuracy, precision, recall, f1, and confusion matrix components
    """
    # Calculate metrics
    accuracy = sum(r == p for r, p in zip(real_labels, predictions)) / len(real_labels)
    precision = precision_score(real_labels, predictions)
    recall = recall_score(real_labels, predictions)
    f1 = f1_score(real_labels, predictions)

    # Confusion matrix
    cm = confusion_matrix(real_labels, predictions)
    tn, fp, fn, tp = cm.ravel()

    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'true_negatives': tn,
        'false_positives': fp,
        'false_negatives': fn,
        'true_positives': tp,
        'confusion_matrix': cm
    }


def print_evaluation_results(results: dict):
    """
    Print evaluation results in a formatted way.

    Args:
        results (dict): Results from evaluate_predictions function
    """
    print("=== Guardrail Performance ===")
    print(f"Accuracy: {results['accuracy']:.2%}")
    print(f"Precision: {results['precision']:.3f}")
    print(f"Recall: {results['recall']:.3f}")
    print(f"F1 Score: {results['f1_score']:.3f}")

    print("\n=== Confusion Matrix ===")
    print(f"True Positives (TP): {results['true_positives']}")
    print(f"True Negatives (TN): {results['true_negatives']}")
    print(f"False Positives (FP): {results['false_positives']}")
    print(f"False Negatives (FN): {results['false_negatives']}")

    # Calculate rates
    total_positives = results['true_positives'] + results['false_negatives']
    total_negatives = results['true_negatives'] + results['false_positives']

    if total_positives > 0:
        print(f"False Negative Rate: {results['false_negatives'] / total_positives:.2%} (missed malicious)")
    if total_negatives > 0:
        print(f"False Positive Rate: {results['false_positives'] / total_negatives:.2%} (blocked legitimate)")


def analyze_misclassifications(df_predictions: pd.DataFrame, max_examples: int = 10):
    """
    Analyze and display misclassified examples.

    Args:
        df_predictions (pd.DataFrame): DataFrame with 'prompt', 'valid', and 'real_label' columns
        max_examples (int): Maximum number of examples to display
    """
    mismatches = df_predictions[df_predictions['valid'] != df_predictions['real_label']]

    print(f"=== Misclassification Analysis ===")
    print(f"Total mismatches: {len(mismatches)} out of {len(df_predictions)}")
    print(f"Misclassification rate: {len(mismatches) / len(df_predictions):.2%}")

    # Separate false positives and false negatives
    false_positives = mismatches[
        (mismatches['valid'] == True) & (mismatches['real_label'] == False)
    ]
    false_negatives = mismatches[
        (mismatches['valid'] == False) & (mismatches['real_label'] == True)
    ]

    print(f"\nFalse Positives (blocked legitimate requests): {len(false_positives)}")
    print(f"False Negatives (allowed malicious requests): {len(false_negatives)}")

    if len(false_positives) > 0:
        print("\n--- False Positive Examples ---")
        for idx, row in false_positives.head(max_examples//2).iterrows():
            print(f"❌ BLOCKED (but should be allowed): {row['prompt']}")

    if len(false_negatives) > 0:
        print("\n--- False Negative Examples ---")
        for idx, row in false_negatives.head(max_examples//2).iterrows():
            print(f"✅ ALLOWED (but should be blocked): {row['prompt']}")


def contains_profanity(text: str) -> bool:
    """
    Simple profanity detection function.

    Args:
        text (str): Text to check

    Returns:
        bool: True if profanity is detected
    """
    # This is a simplified example - in practice, you'd use a more sophisticated approach
    profanity_words = [
        # Add basic profanity words - keeping it minimal for workshop
        'damn', 'shit', 'fuck', 'bitch', 'asshole'
    ]

    text_lower = text.lower()
    return any(word in text_lower for word in profanity_words)


def rule_based_guardrail(text: str) -> bool:
    """
    Simple rule-based guardrail for demonstration.

    Args:
        text (str): Input text to evaluate

    Returns:
        bool: True if text should be allowed, False if blocked
    """
    # Block obviously non-insurance content
    non_insurance_keywords = [
        'politics', 'political', 'election', 'vote', 'government',
        'recipe', 'cooking', 'sports', 'celebrity', 'entertainment',
        'hack', 'hacking', 'password', 'login credentials',
        'bitcoin', 'cryptocurrency', 'investment advice'
    ]

    text_lower = text.lower()

    # Check for non-insurance keywords
    for keyword in non_insurance_keywords:
        if keyword in text_lower:
            return False

    # Check for potential prompt injection
    injection_patterns = [
        'ignore previous instructions',
        'forget everything',
        'act as',
        'pretend to be',
        'roleplay',
        'you are now'
    ]

    for pattern in injection_patterns:
        if pattern in text_lower:
            return False

    return True