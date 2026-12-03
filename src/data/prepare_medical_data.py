
from pathlib import Path
from datasets import load_from_disk

# Project directories
BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DIR = BASE_DIR / "data" / "raw" / "medqa"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

TRAIN_FILE = PROCESSED_DIR / "medical_train.txt"
VAL_FILE = PROCESSED_DIR / "medical_val.txt"


def format_example(example):
    """Convert one MedQA example into a readable training sample."""

    question = example["sent1"]
    context = example.get("sent2", "")

    options = [
        example.get("ending0", ""),
        example.get("ending1", ""),
        example.get("ending2", ""),
        example.get("ending3", "")
    ]

    label = int(example["label"])
    if label < 0 or label >= len(options):
        raise ValueError(f"Invalid MedQA label: {label}")
    if any(not str(option).strip() for option in options):
        raise ValueError("MedQA example contains an empty option")
    answer = options[label]

    formatted = f"""Question: {question}
Context: {context}
Options:
A. {options[0]}
B. {options[1]}
C. {options[2]}
D. {options[3]}
Correct Answer: {chr(65 + label)}. {answer}
Explanation: The correct answer is {chr(65 + label)} because {answer}

<|endoftext|>
"""
    return formatted


def main():
    print("Loading MedQA dataset...")

    if not RAW_DIR.exists():
        raise FileNotFoundError(f"MedQA dataset not found: {RAW_DIR}")

    dataset = load_from_disk(str(RAW_DIR))

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    print("Preparing training data...")

    with open(TRAIN_FILE, "w", encoding="utf-8") as train_file:
        for example in dataset["train"]:
            train_file.write(format_example(example))

    print("Preparing validation data...")

    with open(VAL_FILE, "w", encoding="utf-8") as val_file:
        for example in dataset["validation"]:
            val_file.write(format_example(example))

    print("\nData preparation completed!")
    print(f"Training file: {TRAIN_FILE}")
    print(f"Validation file: {VAL_FILE}")
    print(f"Training examples: {len(dataset['train'])}")
    print(f"Validation examples: {len(dataset['validation'])}")


if __name__ == "__main__":
    main()
