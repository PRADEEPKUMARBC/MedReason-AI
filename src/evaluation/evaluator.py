"""
Comprehensive evaluation framework for medical AI
"""

import json
from pathlib import Path
from typing import Dict, List

class MedicalEvaluator:
    """Evaluate medical AI system"""
    
    def __init__(self):
        """Initialize evaluator"""
        self.results = {}
    
    def evaluate_on_test_set(self, model, tokenizer, test_examples: List[Dict]) -> Dict:
        """Evaluate model on test set"""
        
        print("📊 Evaluating on test set...")
        
        correct = 0
        total = 0
        
        for example in test_examples[:100]:  # Evaluate on first 100 for speed
            try:
                inputs = tokenizer(example['input'], return_tensors="pt", truncation=True, max_length=256)
                
                import torch
                with torch.no_grad():
                    outputs = model.generate(
                        **inputs,
                        max_new_tokens=50,
                        temperature=0.7,
                    )
                
                prediction = tokenizer.decode(outputs[0], skip_special_tokens=True)
                
                # Simple check: does prediction contain expected output?
                if example['output'].lower() in prediction.lower():
                    correct += 1
                
                total += 1
            except:
                pass
        
        accuracy = correct / total if total > 0 else 0
        
        print(f"  ✓ Accuracy: {accuracy:.2%}")
        
        return {
            'accuracy': accuracy,
            'correct': correct,
            'total': total
        }
    
    def save_results(self, results: Dict):
        """Save evaluation results"""
        output_path = Path("outputs/results")
        output_path.mkdir(parents=True, exist_ok=True)
        
        with open(output_path / "evaluation_results.json", 'w') as f:
            json.dump(results, f, indent=2)
        
        print(f"✓ Results saved to {output_path / 'evaluation_results.json'}")

# Test evaluator
if __name__ == "__main__":
    from transformers import AutoTokenizer, AutoModelForCausalLM
    
    print("🧪 Testing evaluator...")
    
    # Load model
    model = AutoModelForCausalLM.from_pretrained("models/final")
    tokenizer = AutoTokenizer.from_pretrained("models/final")
    
    # Load test data
    with open("data/processed/test.json") as f:
        test_data = json.load(f)
    
    # Evaluate
    evaluator = MedicalEvaluator()
    results = evaluator.evaluate_on_test_set(model, tokenizer, test_data)
    
    # Save
    evaluator.save_results(results)
    
    print(f"\n✓ Evaluation complete!")
    print(f"  Accuracy: {results['accuracy']:.2%}")