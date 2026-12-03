
"""
Test fine-tuned GPT-2 model inference on a sample patient case.

Tokenizer: Original GPT-2 tokenizer
Model: Fine-tuned model saved in models/final
"""

import torch
from pathlib import Path
from transformers import GPT2Tokenizer, AutoModelForCausalLM

def test_inference():

    print("\n🧪 Testing medical reasoning model inference...")

    # -------------------------------------------------
    # 1. Locate project and model
    # -------------------------------------------------

    project_root = Path(__file__).resolve().parents[2]
    model_path = project_root / "models" / "final"

    if not model_path.exists():
        raise FileNotFoundError(
            f"Model directory not found: {model_path}"
        )

    if not (model_path / "config.json").exists():
        raise FileNotFoundError(
            "config.json is missing from models/final. "
            "Save the trained model using model.save_pretrained()."
        )

    # -------------------------------------------------
    # 2. Select CPU or GPU
    # -------------------------------------------------

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    print(f"  Device: {device}")

    # -------------------------------------------------
    # 3. Load GPT-2 tokenizer
    # -------------------------------------------------

    print("\n  Loading GPT-2 tokenizer...")

    tokenizer = GPT2Tokenizer.from_pretrained(
        str(model_path),
        use_fast=False,
        local_files_only=True,
    )

    # GPT-2 does not have a separate padding token
    tokenizer.pad_token = tokenizer.eos_token

    print("  ✓ GPT-2 tokenizer loaded")

    # -------------------------------------------------
    # 4. Load fine-tuned model
    # -------------------------------------------------

    print("\n  Loading fine-tuned model...")

    model = AutoModelForCausalLM.from_pretrained(
        str(model_path)
    )

    model.config.pad_token_id = tokenizer.pad_token_id

    model.to(device)
    model.eval()

    print("  ✓ Fine-tuned model loaded successfully")

    # -------------------------------------------------
    # 5. Sample patient case
    # -------------------------------------------------

    patient_input = """
Patient: 45-year-old male

Chief Complaint:
Fever and cough for 5 days.

Symptoms:
Fever, cough, dyspnea.

Vital Signs:
Temperature: 39.2 C
Blood Pressure: 130/85 mmHg
Heart Rate: 102 bpm

Laboratory Results:
WBC: 14.2
CRP: 8.5

Clinical Assessment:
"""

    print("\n========== PATIENT INPUT ==========")
    print(patient_input)

    # -------------------------------------------------
    # 6. Tokenize patient information
    # -------------------------------------------------

    inputs = tokenizer(
        patient_input,
        return_tensors="pt",
        truncation=True,
        max_length=256,
        padding=True
    )

    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }

    print(f"  Input tokens: {inputs['input_ids'].shape[1]}")

    # -------------------------------------------------
    # 7. Generate model response
    # -------------------------------------------------

    print("\n  Generating clinical assessment...")

    with torch.inference_mode():

        outputs = model.generate(
            input_ids=inputs["input_ids"],
            attention_mask=inputs["attention_mask"],

            max_new_tokens=150,

            do_sample=True,
            temperature=0.7,
            top_p=0.9,

            repetition_penalty=1.2,

            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=tokenizer.eos_token_id
        )

    # -------------------------------------------------
    # 8. Extract only generated response
    # -------------------------------------------------

    input_length = inputs["input_ids"].shape[1]

    generated_tokens = outputs[0][input_length:]

    response = tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True
    ).strip()

    # -------------------------------------------------
    # 9. Display output
    # -------------------------------------------------

    print("\n========== MODEL OUTPUT ==========")

    if response:
        print(response)
    else:
        print("No response generated.")

    print("==================================")

    print("\n✅ Inference test completed.")

    print(
        "\n⚠️ Research prototype only. "
        "Not validated for clinical diagnosis or treatment."
    )

    return response

# -----------------------------------------------------
# Main execution
# -----------------------------------------------------

if __name__ == "__main__":

    try:
        result = test_inference()

    except Exception as error:
        print(f"\n❌ Inference failed: {error}")
        raise