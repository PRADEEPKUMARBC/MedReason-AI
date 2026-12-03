
"""Resource-aware GPT-2 fine-tuning for MedQA."""

import argparse
import psutil
from pathlib import Path

import torch
from datasets import Dataset
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    DataCollatorForLanguageModeling,
    Trainer,
    TrainingArguments,
)


def train_model(
    max_samples: int = 0,
    max_length: int = 256,
    batch_size: int = 1,
    gradient_accumulation: int = 4,
    epochs: int = 1,
    resume_from_checkpoint: str | None = None,
) -> dict:
    project_root = Path(__file__).resolve().parents[2]
    data_path = project_root / "data" / "processed" / "medical_train.txt"
    output_path = project_root / "models" / "final"
    checkpoint_path = project_root / "models" / "checkpoints"

    if not data_path.is_file():
        raise FileNotFoundError(f"Training dataset not found: {data_path}")

    available_gib = psutil.virtual_memory().available / (1024 ** 3)
    print(f"CPU: {not torch.cuda.is_available()}; available RAM: {available_gib:.2f} GiB")
    if not torch.cuda.is_available() and available_gib < 2.0:
        raise RuntimeError("Insufficient available RAM for GPT-2 CPU training.")

    tokenizer = AutoTokenizer.from_pretrained("gpt2", local_files_only=True)
    tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained("gpt2", local_files_only=True)
    model.config.pad_token_id = tokenizer.pad_token_id
    if hasattr(model, "gradient_checkpointing_enable"):
        model.gradient_checkpointing_enable()

    raw_text = data_path.read_text(encoding="utf-8")
    samples = [sample.strip() for sample in raw_text.split("<|endoftext|>") if sample.strip()]
    if max_samples > 0:
        samples = samples[:max_samples]
    if not samples:
        raise ValueError("No valid medical training samples found.")

    dataset = Dataset.from_dict({"text": samples})

    def tokenize_function(examples):
        return tokenizer(
            examples["text"],
            truncation=True,
            max_length=max_length,
            padding=False,
            add_special_tokens=True,
        )

    tokenized = dataset.map(tokenize_function, batched=True, remove_columns=["text"], num_proc=1)
    tokenized = tokenized.filter(lambda example: len(example["input_ids"]) > 0, num_proc=1)
    if len(tokenized) == 0:
        raise ValueError("Tokenization produced no valid sequences.")

    args = TrainingArguments(
        output_dir=str(checkpoint_path),
        num_train_epochs=epochs,
        per_device_train_batch_size=batch_size,
        per_device_eval_batch_size=batch_size,
        gradient_accumulation_steps=gradient_accumulation,
        learning_rate=5e-5,
        weight_decay=0.01,
        logging_steps=10,
        save_strategy="steps",
        save_steps=max(10, len(tokenized) // (batch_size * gradient_accumulation)),
        save_total_limit=2,
        report_to="none",
        fp16=torch.cuda.is_available(),
        use_cpu=not torch.cuda.is_available(),
        dataloader_num_workers=0,
        dataloader_pin_memory=False,
        remove_unused_columns=False,
    )
    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=tokenized,
        data_collator=DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False),
    )
    result = trainer.train(resume_from_checkpoint=resume_from_checkpoint)
    output_path.mkdir(parents=True, exist_ok=True)
    trainer.save_model(str(output_path))
    tokenizer.save_pretrained(str(output_path))
    return result.metrics


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--max-samples", type=int, default=0)
    parser.add_argument("--max-length", type=int, default=256)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--gradient-accumulation", type=int, default=4)
    parser.add_argument("--epochs", type=int, default=1)
    parser.add_argument("--resume-from-checkpoint")
    args = parser.parse_args()
    if args.smoke:
        args.max_samples = 8
        args.max_length = 128
        args.epochs = 1
    metrics = train_model(
        max_samples=args.max_samples,
        max_length=args.max_length,
        batch_size=args.batch_size,
        gradient_accumulation=args.gradient_accumulation,
        epochs=args.epochs,
        resume_from_checkpoint=args.resume_from_checkpoint,
    )
    print(metrics)


if __name__ == "__main__":
    main()
