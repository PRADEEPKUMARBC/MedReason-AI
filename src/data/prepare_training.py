"""
Prepare training data from all sources
Combine MedQA, synthetic data, and MIMIC-III (when available)
"""

import json
from pathlib import Path
from sklearn.model_selection import train_test_split

def prepare_training_data():
    """Combine all data sources into training format"""
    
    print("📊 Preparing training data...")
    
    training_examples = []
    

    # Load MedQA
    print("  Loading MedQA...")
    medqa_path = Path("data/raw/medqa")

    if medqa_path.exists():
        from datasets import load_dataset

        medqa = load_dataset("GBaker/MedQA-USMLE-4-options-hf")

        medqa_train = medqa["train"]
        limit = min(5000, len(medqa_train))

        for example in medqa_train.select(range(limit)):
            options = [
                example["ending0"],
                example["ending1"],
                example["ending2"],
                example["ending3"]
            ]

            question = example["sent1"]
            if example.get("sent2"):
                question += "\n" + example["sent2"]

            answer_index = int(example["label"])

            training_examples.append({
                "input": (
                    f"Question: {question}\n"
                    f"Options: {', '.join(options)}"
                ),
                "output": options[answer_index],
                "source": "MedQA",
                "type": "multiple_choice"
            })

        print(f"    ✓ Added {limit} MedQA examples")

    
    # Load synthetic data
    print("  Loading synthetic data...")
    synthetic_path = Path("data/synthetic/synthetic_cases.json")
    if synthetic_path.exists():
        with open(synthetic_path) as f:
            synthetic_cases = json.load(f)
        
        for case in synthetic_cases:
            training_examples.append({
                'input': f"""
Patient: {case['age']}-year-old {case['sex']}
Chief Complaint: {case['chief_complaint']}
Symptoms: {', '.join(case['symptoms'])}
Vital Signs: {case['vital_signs']}
Labs: {case['lab_results']}
""",
                'output': f"Diagnosis: {case['diagnosis']}",
                'source': 'Synthetic',
                'type': 'diagnosis'
            })
        
        print(f"    ✓ Added {len(synthetic_cases)} synthetic examples")
    
    print(f"  Total examples: {len(training_examples)}")
    
    # Split into train/val/test (70/10/20)
    print("  Splitting data...")
    train, test = train_test_split(training_examples, test_size=0.2, random_state=42)
    train, val = train_test_split(train, test_size=0.1, random_state=42)
    
    # Save splits
    output_path = Path("data/processed")
    output_path.mkdir(parents=True, exist_ok=True)
    
    with open(output_path / "train.json", 'w') as f:
        json.dump(train, f)
    
    with open(output_path / "val.json", 'w') as f:
        json.dump(val, f)
    
    with open(output_path / "test.json", 'w') as f:
        json.dump(test, f)
    
    print(f"\n✓ Training set: {len(train)} examples")
    print(f"✓ Validation set: {len(val)} examples")
    print(f"✓ Test set: {len(test)} examples")
    
    return train, val, test

if __name__ == "__main__":
    train_data, val_data, test_data = prepare_training_data()