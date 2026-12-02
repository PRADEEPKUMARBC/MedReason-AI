
#!/usr/bin/env python3
"""
Download and process MedQA dataset
No registration required!
"""

from datasets import load_dataset, load_from_disk
from pathlib import Path


def download_medqa():
    """Download MedQA from Hugging Face"""

    output_path = Path("data/raw/medqa")

    print("📥 Downloading MedQA dataset...")

    # Load existing dataset if already downloaded
    if output_path.exists() and any(output_path.iterdir()):
        print("Dataset already exists. Loading from disk...")
        medqa = load_from_disk(str(output_path))
    else:
        medqa = load_dataset("GBaker/MedQA-USMLE-4-options-hf")

        # Save dataset
        output_path.mkdir(parents=True, exist_ok=True)
        medqa.save_to_disk(str(output_path))
        print(f"✓ Saved to {output_path}")

    # Display dataset information
    print(f"✓ Training examples: {len(medqa['train'])}")
    print(f"✓ Validation examples: {len(medqa['validation'])}")
    print(f"✓ Test examples: {len(medqa['test'])}")

    # Print sample question
    print("\n📋 Sample question:")

    sample = medqa["train"][0]

    print(f"\nQuestion: {sample['sent1']}")

    if sample["sent2"]:
        print(f"\nAdditional context: {sample['sent2']}")

    print("\nOptions:")
    for i in range(4):
        print(f"{i}. {sample[f'ending{i}']}")

    correct_answer = sample[f"ending{sample['label']}"]
    print(f"\nCorrect answer: {correct_answer}")

    print("\n✅ MedQA dataset ready!")

    return medqa


if __name__ == "__main__":
    medqa = download_medqa()
