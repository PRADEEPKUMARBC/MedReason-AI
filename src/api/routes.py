"""FastAPI routes for clinical decision support."""

from pathlib import Path

import torch
from fastapi import APIRouter, HTTPException, status
from transformers import AutoModelForCausalLM, AutoTokenizer

from src.api.schemas import DiagnosisResponse, HealthResponse, PatientContextRequest

router = APIRouter()
MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "final"
model = None
tokenizer = None
model_error = None


def load_model() -> bool:
    global model, tokenizer, model_error
    if model is not None and tokenizer is not None:
        return True
    if not (MODEL_PATH / "config.json").is_file():
        model_error = "Trained model is unavailable: models/final/config.json was not found."
        return False
    try:
        tokenizer = AutoTokenizer.from_pretrained(str(MODEL_PATH), local_files_only=True)
        model = AutoModelForCausalLM.from_pretrained(str(MODEL_PATH), local_files_only=True)
        if tokenizer.pad_token_id is None:
            tokenizer.pad_token = tokenizer.eos_token
        model.config.pad_token_id = tokenizer.pad_token_id
        model.eval()
        model_error = None
        return True
    except Exception as exc:
        model_error = f"Model loading failed: {type(exc).__name__}"
        return False


load_model()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    loaded = load_model()
    return HealthResponse(
        status="healthy" if loaded else "degraded",
        model_loaded=loaded,
        version="1.0.0",
    )


@router.post("/diagnose", response_model=DiagnosisResponse)
async def diagnose(patient: PatientContextRequest):
    if not load_model():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=model_error or "Trained model is unavailable.",
        )

    input_text = (
        f"Patient: {patient.age}-year-old {patient.sex}\n"
        f"Chief Complaint: {patient.chief_complaint}\n"
        f"Symptoms: {', '.join(patient.symptoms)}\n"
        f"Allergies: {', '.join(patient.allergies) if patient.allergies else 'None'}\n\n"
        "Experimental clinical assessment:\n"
    )
    try:
        inputs = tokenizer(
            input_text,
            return_tensors="pt",
            truncation=True,
            max_length=256,
            padding=True,
        )
        with torch.inference_mode():
            outputs = model.generate(
                **inputs,
                max_new_tokens=150,
                do_sample=True,
                temperature=0.7,
                top_p=0.9,
                pad_token_id=tokenizer.pad_token_id,
                eos_token_id=tokenizer.eos_token_id,
            )
        input_length = inputs["input_ids"].shape[1]
        diagnosis_text = tokenizer.decode(
            outputs[0][input_length:], skip_special_tokens=True
        ).strip()
        if not diagnosis_text:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="The model produced an empty response.",
            )
        return DiagnosisResponse(
            diagnosis=diagnosis_text,
            confidence="low",
            differential_diagnoses=[],
            reasoning="Experimental generated text; no clinical evidence set was verified.",
            treatment_plan="No automated treatment recommendation. Consult a qualified clinician.",
            safety_checks={
                "disclaimer": True,
                "evidence": False,
                "research_only": True,
            },
            citations=[],
        )
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Inference failed.",
        )


@router.get("/model-info")
async def model_info():
    return {
        "model_name": "Medical-Decision-Support-v1",
        "base_model": "gpt2",
        "version": "1.0.0",
        "model_loaded": model is not None,
        "training_data": "Not evaluated",
        "accuracy": "NOT EVALUATED",
        "status": "research-only",
    }