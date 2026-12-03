
"""
Fine-tune GPT-2 on complete MedQA medical question-answer samples.
"""

from pathlib import Path

import torch
from datasets import Dataset
from transformers import (
    GPT2Tokenizer,
    GPT2LMHeadModel,
    Trainer,
    TrainingArguments,
    DataCollatorForLanguageModeling
)


def train_model():

    print("\n🚀 Starting GPT-2 medical reasoning training...")

    # -----------------------------------------
    # 1. Project paths
    # -----------------------------------------

    project_root = Path(__file__).resolve().parents[2]

    data_path = (
        project_root / "data" / "processed" / "medical_train.txt"
    )

    output_path = project_root / "models" / "final"

    if not data_path.exists():
        raise FileNotFoundError(
            f"Training dataset not found: {data_path}"
        )

    # -----------------------------------------
    # 2. Load tokenizer
    # -----------------------------------------

    print("\n📥 Loading GPT-2 tokenizer...")

    tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
    tokenizer.pad_token = tokenizer.eos_token

    # -----------------------------------------
    # 3. Load GPT-2 model
    # -----------------------------------------

    print("\n📥 Loading GPT-2 model...")

    model = GPT2LMHeadModel.from_pretrained("gpt2")

    model.config.pad_token_id = tokenizer.pad_token_id

    # -----------------------------------------
    # 4. Load complete medical samples
    # -----------------------------------------

    print("\n📚 Loading medical dataset...")

    raw_text = data_path.read_text(encoding="utf-8")

    # Each complete example ends with <|endoftext|>.
    samples = [
        sample.strip()
        for sample in raw_text.split("<|endoftext|>")
        if sample.strip()
    ]

    if not samples:
        raise ValueError("No valid medical training samples found.")

    print(f"Complete training samples: {len(samples)}")

    dataset = Dataset.from_dict({
        "text": samples
    })

    # -----------------------------------------
    # 5. Tokenize complete samples
    # -----------------------------------------

    print("\n🔤 Tokenizing medical samples...")

    def tokenize_function(examples):

        return tokenizer(
            examples["text"],
            truncation=True,
            max_length=384,
            padding=False,
            add_special_tokens=True
        )

    tokenized_dataset = dataset.map(
        tokenize_function,
        batched=True,
        remove_columns=["text"]
    )

    # Remove any unexpectedly empty sequences.
    tokenized_dataset = tokenized_dataset.filter(
        lambda example: len(example["input_ids"]) > 0
    )

    if len(tokenized_dataset) == 0:
        raise ValueError("Tokenization produced no valid sequences.")

    print(f"Valid tokenized samples: {len(tokenized_dataset)}")

    # -----------------------------------------
    # 6. Data collator
    # -----------------------------------------

    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False
    )

    # -----------------------------------------
    # 7. Training configuration
    # -----------------------------------------

    training_args = TrainingArguments(
        output_dir=str(project_root / "models" / "checkpoints"),

        num_train_epochs=1,

        per_device_train_batch_size=1,

        gradient_accumulation_steps=4,

        learning_rate=5e-5,

        weight_decay=0.01,

        logging_steps=10,

        save_strategy="epoch",

        save_total_limit=2,

        report_to="none",

        fp16=torch.cuda.is_available(),

        use_cpu=not torch.cuda.is_available()
    )

    # -----------------------------------------
    # 8. Initialize trainer
    # -----------------------------------------

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_dataset,
        data_collator=data_collator
    )

    # -----------------------------------------
    # 9. Train model
    # -----------------------------------------

    print("\n🔥 Training started...")

    trainer.train()

    # -----------------------------------------
    # 10. Save fine-tuned model
    # -----------------------------------------

    print("\n💾 Saving trained model...")

    output_path.mkdir(
        parents=True,
        exist_ok=True
    )

    trainer.save_model(str(output_path))
    tokenizer.save_pretrained(str(output_path))

    print("\n✅ Model training and saving completed!")

    print("\nSaved model files:")

    for file in output_path.iterdir():
        print(f"📄 {file.name}")


if __name__ == "__main__":
    train_model()
