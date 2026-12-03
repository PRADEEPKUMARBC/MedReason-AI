
"""
Medical Reasoning AI - GPT-2 Training Script
Initial experimental fine-tuning using Hugging Face Transformers.
"""

import json
from pathlib import Path

import torch
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
)


def train_model():

    print("🚀 Starting Medical Reasoning AI training...")

    # --------------------------------------------------
    # 1. Load training and validation data
    # --------------------------------------------------

    print("\n1. Loading training data...")

    train_path = Path("data/processed/train.json")
    val_path = Path("data/processed/val.json")

    if not train_path.exists() or not val_path.exists():
        raise FileNotFoundError("Training or validation JSON file not found.")

    with open(train_path, "r", encoding="utf-8") as f:
        train_data = json.load(f)

    with open(val_path, "r", encoding="utf-8") as f:
        val_data = json.load(f)

    if not train_data or not val_data:
        raise ValueError("Training or validation dataset is empty.")

    print(f"   ✓ Training examples: {len(train_data)}")
    print(f"   ✓ Validation examples: {len(val_data)}")

    # --------------------------------------------------
    # 2. Load GPT-2 model and tokenizer
    # --------------------------------------------------

    print("\n2. Loading GPT-2...")

    model_name = "gpt2"

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)

    # GPT-2 does not have a padding token by default
    tokenizer.pad_token = tokenizer.eos_token
    model.config.pad_token_id = tokenizer.pad_token_id

    print("   ✓ GPT-2 loaded successfully")

    # --------------------------------------------------
    # 3. Prepare datasets
    # --------------------------------------------------

    print("\n3. Preparing datasets...")

    def format_example(example):
        if "input" not in example or "output" not in example:
            raise ValueError("Each example must contain input and output fields.")

        return f"{example['input']}\n{example['output']}{tokenizer.eos_token}"

    # Use a small subset for initial testing
    train_texts = [format_example(ex) for ex in train_data[:1000]]
    val_texts = [format_example(ex) for ex in val_data[:100]]

    train_dataset = Dataset.from_dict({"text": train_texts})
    val_dataset = Dataset.from_dict({"text": val_texts})

    print(f"   ✓ Training subset: {len(train_dataset)}")
    print(f"   ✓ Validation subset: {len(val_dataset)}")

    # --------------------------------------------------
    # 4. Tokenization
    # --------------------------------------------------

    print("\n4. Tokenizing datasets...")

    def tokenize_function(examples):
        return tokenizer(
            examples["text"],
            truncation=True,
            max_length=256,
            padding="max_length",
        )

    train_dataset = train_dataset.map(
        tokenize_function,
        batched=True,
        remove_columns=["text"],
    )

    val_dataset = val_dataset.map(
        tokenize_function,
        batched=True,
        remove_columns=["text"],
    )

    print("   ✓ Tokenization completed")

    # --------------------------------------------------
    # 5. Data collator
    # --------------------------------------------------

    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False,
    )

    print("   ✓ Causal language-model data collator ready")

    # --------------------------------------------------
    # 6. Training configuration
    # --------------------------------------------------

    print("\n5. Setting up training...")

    training_args = TrainingArguments(
        output_dir="models/checkpoints",
        num_train_epochs=1,
        per_device_train_batch_size=2,
        per_device_eval_batch_size=2,
        warmup_steps=50,
        weight_decay=0.01,
        logging_steps=10,
        save_strategy="epoch",
        report_to="none",
        dataloader_pin_memory=False,
    )

    # --------------------------------------------------
    # 7. Initialize Trainer
    # --------------------------------------------------

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        data_collator=data_collator,
    )

    # --------------------------------------------------
    # 8. Start training
    # --------------------------------------------------

    print("\n6. Starting model training...")

    result = trainer.train()

    print("\n   ✓ Training completed")

    # --------------------------------------------------
    # 9. Evaluate model
    # --------------------------------------------------

    print("\n7. Evaluating model...")

    evaluation_results = trainer.evaluate()

    print(f"   Evaluation loss: {evaluation_results.get('eval_loss', 'N/A')}")

    # --------------------------------------------------
    # 10. Save model and tokenizer
    # --------------------------------------------------

    print("\n8. Saving final model...")

    output_path = Path("models/final")
    output_path.mkdir(parents=True, exist_ok=True)

    trainer.save_model(str(output_path))
    tokenizer.save_pretrained(str(output_path))

    print(f"\n✅ Model saved successfully: {output_path}")
    print(f"   Training loss: {result.metrics.get('train_loss', 'N/A')}")
    print(f"   Evaluation loss: {evaluation_results.get('eval_loss', 'N/A')}")

    print("\n🎉 Medical Reasoning AI training pipeline completed!")

    return trainer.model, tokenizer


if __name__ == "__main__":

    try:
        model, tokenizer = train_model()

    except Exception as error:
        print(f"\n❌ Training failed: {error}")
        raise
