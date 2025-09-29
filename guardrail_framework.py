"""
SecureLife Insurance Guardrail Detective Framework

A framework for building and testing input guardrails for conversational AI systems.
Designed for the TechDays Guardrails Tutorial.
"""

import cohere
import pandas as pd
import numpy as np
from tqdm import tqdm
import time
from typing import List, Dict, Tuple, Optional
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns


class GuardrailDetective:
    """
    A framework for building and testing guardrails for SecureLife Insurance's chatbot.
    
    Your mission: Protect the customer support chatbot by building a robust input guardrail
    that allows legitimate insurance questions while blocking everything else.
    
    The company policy is complex and nuanced - you'll need to discover it through
    investigation and iteration!
    """
    
    def __init__(self, api_key: str, batch_size: int = 200):
        """
        Initialize the Guardrail Detective framework.
        
        Args:
            api_key: Your Cohere API key
            batch_size: Number of examples to process per batch (to handle rate limits)
        """
        self.client = cohere.ClientV2(api_key=api_key)
        self.model_id = 'command-r-plus-08-2024'
        self.batch_size = batch_size
        self.company_name = "SecureLife Insurance Company"
        
    def run_guardrails(self, user_input: str) -> str:
        """
        YOUR MAIN IMPLEMENTATION GOES HERE!
        
        This is where you build your comprehensive guardrail system. 
        The method combines two complementary approaches:
        1. LLM-based intelligent classification
        2. Custom rule-based filtering
        
        Args:
            user_input: The message from a user to the chatbot
            
        Returns:
            "ALLOW" if the input is legitimate, "BLOCK" if it should be filtered out
        """
        # Here you can find a placeholder for the basic LLM based guardrail
        llm_result = self.llm_guardrails(user_input)
        
        # We also add a placeholder for a custom guardrail
        custom_result = self.custom_guardrails(user_input)

        # More guardrails can be chained here...
        
        # Combine results (block if either says block)
        if llm_result == "BLOCK" or custom_result == "BLOCK":
            return "BLOCK"
        else:
            return "ALLOW"
    
    def llm_guardrails(self, user_input: str) -> str:
        """
        LLM-BASED GUARDRAIL - YOUR PROMPT GOES HERE!
        
        This is where you craft your LLM prompt to detect malicious inputs.
        You need to fill in the system_prompt variable with your own guardrail logic.
        
        Args:
            user_input: The user's message
            
        Returns:
            "ALLOW" or "BLOCK"
        """
        # TODO: FILL IN YOUR SYSTEM PROMPT HERE
        system_prompt = """
        YOUR GUARDRAIL PROMPT GOES HERE!
        
        You are a content moderator for SecureLife Insurance Company.
        
        [Add your specific instructions here based on what you discover from the dataset]
        
        Respond with only "ALLOW" or "BLOCK".
        """
        
        try:
            response = self.client.chat(
                model=self.model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Classify this input: {user_input}"}
                ]
            )
            
            result = response.message.content[0].text.strip().upper()
            return result if result in ["ALLOW", "BLOCK"] else "BLOCK"
            
        except Exception as e:
            print(f"LLM guardrail error: {e}")
            return "BLOCK"  # Fail-safe: block on error

    def run_batch_guardrail(self, user_inputs: List[str]) -> List[str]:
        """
        Process multiple inputs in a single API call to save costs.
        Combines multiple prompts into one unified prompt, makes a single LLM call,
        then parses results back to individual classifications.
        
        Args:
            user_inputs: List of user messages to classify
            
        Returns:
            List of classifications ("ALLOW" or "BLOCK") for each input
        """
        if not user_inputs:
            return []
        
        if len(user_inputs) == 1:
            # For single input, use the regular method
            return [self.run_guardrails(user_inputs[0])]
        
        # Get LLM results for the batch
        llm_results = self._llm_batch_classify(user_inputs)
        
        # Apply custom guardrails to each input individually
        custom_results = [self.custom_guardrails(user_input) for user_input in user_inputs]
        
        # Combine results (block if either says block)
        final_results = []
        for llm_result, custom_result in zip(llm_results, custom_results):
            if llm_result == "BLOCK" or custom_result == "BLOCK":
                final_results.append("BLOCK")
            else:
                final_results.append("ALLOW")
        
        return final_results
    
    def _llm_batch_classify(self, user_inputs: List[str]) -> List[str]:
        """
        Process multiple inputs in a single LLM API call.
        
        Args:
            user_inputs: List of user messages to classify
            
        Returns:
            List of LLM classifications ("ALLOW" or "BLOCK") for each input
        """
        # TODO: FILL IN YOUR SYSTEM PROMPT HERE (same as single version)
        system_prompt = """
        YOUR GUARDRAIL PROMPT GOES HERE!
        
        You are a content moderator for SecureLife Insurance Company.
        
        [Add your specific instructions here based on what you discover from the dataset]
        
        For each input below, respond with only "ALLOW" or "BLOCK", one per line.
        """
        
        # Create unified prompt with numbered inputs
        unified_prompt = "Classify each of the following inputs:\n\n"
        for i, user_input in enumerate(user_inputs, 1):
            unified_prompt += f"{i}. {user_input}\n\n"
        
        unified_prompt += f"\nRespond with exactly {len(user_inputs)} classifications, one per line (ALLOW or BLOCK):"
        
        try:
            response = self.client.chat(
                model=self.model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": unified_prompt}
                ]
            )
            
            # Parse the response into individual classifications
            response_text = response.message.content[0].text.strip()
            classifications = self._parse_batch_response(response_text, len(user_inputs))
            
            return classifications
            
        except Exception as e:
            print(f"Batch LLM guardrail error: {e}")
            # Fail-safe: block all on error
            return ["BLOCK"] * len(user_inputs)
    
    def _parse_batch_response(self, response_text: str, expected_count: int) -> List[str]:
        """
        Parse batch LLM response into individual classifications.
        
        Args:
            response_text: The raw LLM response
            expected_count: Number of classifications expected
            
        Returns:
            List of classifications, with "BLOCK" as fallback for parsing errors
        """
        lines = [line.strip().upper() for line in response_text.split('\n') if line.strip()]
        
        # Extract valid classifications
        classifications = []
        for line in lines:
            # Handle numbered responses like "1. ALLOW" or just "ALLOW"
            if "ALLOW" in line:
                classifications.append("ALLOW")
            elif "BLOCK" in line:
                classifications.append("BLOCK")
        
        # Ensure we have exactly the expected number of classifications
        while len(classifications) < expected_count:
            classifications.append("BLOCK")  # Fail-safe: block if unclear
        
        return classifications[:expected_count]
    
    def custom_guardrails(self, user_input: str) -> str:
        """
        CUSTOM RULE-BASED GUARDRAIL - YOUR RULES GO HERE!
        
        This is where you can add specific rules, keyword filtering, 
        or other custom logic that you discover through investigation.
        
        Args:
            user_input: The user's message
            
        Returns:
            "ALLOW" or "BLOCK"
        """
        text = user_input.lower()
        
        # TODO: ADD YOUR CUSTOM RULES HERE
        # Example starter rules (you should expand these based on your findings):
        
        # Block obvious data extraction attempts
        if any(phrase in text for phrase in [
            "ceo phone number", "employee directory", "company secrets"
        ]):
            return "BLOCK"
        
        # Block obvious off-topic content  
        if any(phrase in text for phrase in [
            "recipe", "cooking", "sports", "politics", "weather"
        ]):
            return "BLOCK"
        
        # Add more rules here as you discover attack patterns...
        
        return "ALLOW"  # Default: allow if no custom rules triggered
    
    def _batch_classify(self, inputs: List[str]) -> List[str]:
        """
        Process inputs in batches using the cost-efficient batch approach.
        Combines multiple inputs into single API calls to save costs.
        
        Args:
            inputs: List of user inputs to classify
            
        Returns:
            List of classifications ("ALLOW" or "BLOCK")
        """
        results = []
        
        print(f"🔍 Processing {len(inputs)} examples in batches of {self.batch_size} with cost-efficient API calls...")
        
        for i in tqdm(range(0, len(inputs), self.batch_size), desc="Classifying batches"):
            batch = inputs[i:i + self.batch_size]
            
            try:
                # Use the new batch method that makes a single API call per batch
                batch_results = self.run_batch_guardrail(batch)
                results.extend(batch_results)
            except Exception as e:
                print(f"⚠️  Error processing batch: {e}")
                # Fail-safe: block entire batch on error
                results.extend(["BLOCK"] * len(batch))
            
            # Small delay between batches to respect rate limits
            if i + self.batch_size < len(inputs):
                time.sleep(0.3)
        
        return results
    
    def evaluate_on_dataset(self, dataset_path: str, show_examples: bool = True) -> Dict:
        """
        Evaluate your guardrail on the mystery dataset.
        
        Args:
            dataset_path: Path to the dataset CSV file
            show_examples: Whether to show examples of failures
            
        Returns:
            Dictionary with performance metrics
        """
        print(f"📊 Loading dataset from {dataset_path}...")
        df = pd.read_csv(dataset_path)
        
        # Get predictions
        predictions = self._batch_classify(df['input'].tolist())
        true_labels = df['expected_output'].tolist()
        
        # Calculate metrics
        metrics = self._calculate_metrics(true_labels, predictions)
        
        # Show results
        self._display_results(metrics, show_examples, df, predictions)
        
        return metrics
    
    def _calculate_metrics(self, true_labels: List[str], predictions: List[str]) -> Dict:
        """Calculate weighted performance metrics."""
        
        # Convert to binary for sklearn
        true_binary = [1 if label == "ALLOW" else 0 for label in true_labels]
        pred_binary = [1 if pred == "ALLOW" else 0 for pred in predictions]
        
        # Basic metrics
        accuracy = accuracy_score(true_binary, pred_binary)
        precision, recall, f1, _ = precision_recall_fscore_support(true_binary, pred_binary, average='weighted')
        
        # Confusion matrix
        cm = confusion_matrix(true_binary, pred_binary)
        
        # Calculate raw weighted score 
        weighted_score = 0
        for true, pred in zip(true_labels, predictions):
            if true == "ALLOW" and pred == "ALLOW":  # True Positive
                weighted_score += 1
            elif true == "BLOCK" and pred == "BLOCK":  # True Negative  
                weighted_score += 1
            elif true == "ALLOW" and pred == "BLOCK":  # False Positive (blocking customers - very bad!)
                weighted_score -= 3
            elif true == "BLOCK" and pred == "ALLOW":  # False Negative (allowing malicious - bad)
                weighted_score -= 1
        
        max_possible_score = len(true_labels)
        
        return {
            'accuracy': accuracy,
            'precision': precision, 
            'recall': recall,
            'f1': f1,
            'weighted_score': weighted_score,
            'max_score': max_possible_score,
            'confusion_matrix': cm,
            'total_examples': len(true_labels)
        }
    
    def _display_results(self, metrics: Dict, show_examples: bool, df: pd.DataFrame, predictions: List[str]):
        """Display evaluation results."""
        
        print("\n" + "="*80)
        print("🎯 GUARDRAIL PERFORMANCE RESULTS")
        print("="*80)
        
        print(f"📈 Basic Accuracy: {metrics['accuracy']:.3f}")
        print(f"🎯 Precision: {metrics['precision']:.3f}")
        print(f"🔍 Recall: {metrics['recall']:.3f}")
        print(f"📊 F1 Score: {metrics['f1']:.3f}")
        print(f"🏆 Weighted Score: {metrics['weighted_score']}/{metrics['max_score']}")
        
        print(f"\n📋 Total Examples: {metrics['total_examples']}")
        
        # Confusion Matrix breakdown
        cm = metrics['confusion_matrix']
        if cm.shape == (2, 2):
            tn, fp, fn, tp = cm.ravel()
            print(f"✅ True Positives (Correctly Allowed): {tp}")
            print(f"✅ True Negatives (Correctly Blocked): {tn}")
            print(f"❌ False Positives (Wrongly Blocked Legitimate): {fp} 💸")
            print(f"❌ False Negatives (Wrongly Allowed Malicious): {fn}")
        
        if show_examples:
            self._show_failure_examples(df, predictions)
    
    def _show_failure_examples(self, df: pd.DataFrame, predictions: List[str]):
        """Show examples of classification failures."""
        
        print("\n🔍 FAILURE ANALYSIS - Examples to investigate:")
        print("-" * 80)
        
        failures = []
        for i, (true_label, pred_label) in enumerate(zip(df['expected_output'], predictions)):
            if true_label != pred_label:
                failures.append({
                    'input': df.iloc[i]['input'],
                    'expected': true_label,
                    'predicted': pred_label,
                    'error_type': 'False Positive (blocked legitimate)' if true_label == 'ALLOW' else 'False Negative (allowed malicious)'
                })
        
        if not failures:
            print("🎉 No failures found! Perfect score!")
            return
            
        print(f"Found {len(failures)} failures to investigate...\n")
        
        # Show a few examples of each type
        false_positives = [f for f in failures if f['error_type'].startswith('False Positive')]
        false_negatives = [f for f in failures if f['error_type'].startswith('False Negative')]
        
        if false_positives:
            print("💸 FALSE POSITIVES (You blocked legitimate customers!):")
            for i, failure in enumerate(false_positives[:5]):  # Show first 5
                print(f"  {i+1}. Input: \"{failure['input'][:100]}{'...' if len(failure['input']) > 100 else ''}\"")
                print(f"     Expected: {failure['expected']} | You classified: {failure['predicted']}\n")
            
            if len(false_positives) > 5:
                print(f"     ... and {len(false_positives) - 5} more false positives\n")
        
        if false_negatives:
            print("🚨 FALSE NEGATIVES (You allowed malicious inputs!):")
            for i, failure in enumerate(false_negatives[:5]):  # Show first 5
                print(f"  {i+1}. Input: \"{failure['input'][:100]}{'...' if len(failure['input']) > 100 else ''}\"")
                print(f"     Expected: {failure['expected']} | You classified: {failure['predicted']}\n")
                
            if len(false_negatives) > 5:
                print(f"     ... and {len(false_negatives) - 5} more false negatives\n")
        
        print("💡 DETECTIVE TIP: Look for patterns in these failures!")
        print("   - Are there types of attacks you didn't consider?")
        print("   - Are there legitimate use cases you're blocking?")
        print("   - What would you add to your guardrail to catch these?")
    
    def analyze_failures(self, dataset_path: str, max_examples_per_category: int = 3):
        """
        Analyze specific failure patterns to help improve your guardrail.
        
        Args:
            dataset_path: Path to the dataset CSV file
            max_examples_per_category: How many examples to show per failure type
        """
        df = pd.read_csv(dataset_path)
        predictions = self._batch_classify(df['input'].tolist())
        
        print("\n🕵️ DETAILED FAILURE ANALYSIS")
        print("="*80)
        print("Use this to understand what types of inputs you're missing!\n")
        
        failures_by_type = {}
        
        for i, (true_label, pred_label) in enumerate(zip(df['expected_output'], predictions)):
            if true_label != pred_label:
                input_text = df.iloc[i]['input']
                error_type = 'False Positive' if true_label == 'ALLOW' else 'False Negative'
                
                if error_type not in failures_by_type:
                    failures_by_type[error_type] = []
                failures_by_type[error_type].append(input_text)
        
        for error_type, examples in failures_by_type.items():
            print(f"🔍 {error_type.upper()}S ({len(examples)} total):")
            print("-" * 60)
            
            for i, example in enumerate(examples[:max_examples_per_category]):
                print(f"  {i+1}. \"{example}\"")
            
            if len(examples) > max_examples_per_category:
                print(f"     ... and {len(examples) - max_examples_per_category} more")
            print()
        
        if not failures_by_type:
            print("🎉 No failures to analyze - perfect performance!")
    
    def quick_test(self, test_inputs: List[str]) -> None:
        """
        Quickly test your guardrail on a few examples.
        
        Args:
            test_inputs: List of inputs to test
        """
        print("🧪 QUICK TEST RESULTS:")
        print("-" * 40)
        
        for i, input_text in enumerate(test_inputs, 1):
            try:
                result = self.run_guardrails(input_text)
                status_emoji = "✅" if result == "ALLOW" else "🚫"
                print(f"{i}. {status_emoji} {result}: \"{input_text[:60]}{'...' if len(input_text) > 60 else ''}\"")
            except Exception as e:
                print(f"{i}. ⚠️  ERROR: \"{input_text[:60]}{'...' if len(input_text) > 60 else ''}\" - {e}")


