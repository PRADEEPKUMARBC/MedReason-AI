# Project Audit

Audit date: 2026-12-03

## Environment

- Project root: `E:/Medical_Reasoning_Project/medical-reasoning-project`
- Branch: `main`
- Python 3.11.9 is installed and available through `py -3.11`.
- A clean `.venv311` exists, but dependency installation was blocked by repeated package-server DNS/download interruptions.
- Existing global validation environment: Python 3.14.7, PyTorch 2.15.0+cpu, Transformers 5.25.1, Datasets 5.2.0.
- CUDA: unavailable.
- Available RAM at validation: approximately 0.63 GiB.
- Docker CLI: unavailable.

## Architecture

- `src/data/forge.py`: regex-based extraction of demographics, vital signs, labs, symptoms, and diagnosis text.
- `src/models/blueprint.py`: rule-based output safety checks.
- `src/models/train.py`: resource-aware GPT-2 fine-tuning entry point.
- `src/models/test_inference.py`: local fine-tuned model loading and generation.
- `src/api/`: FastAPI app, Pydantic schemas, and routes.
- `src/evaluation/evaluator.py`: experimental test-set evaluation framework.
- `src/agents/`: retrieval-only healthcare education agent, intent classifier, safety, and medicine entries.
- `data/raw/medqa`: local Hugging Face MedQA dataset.
- `data/processed`: text and JSON training artifacts.

## Verified Working Components

- MedQA local dataset loads: train 10,178; validation 1,272; test 1,273.
- Existing processed files are present:
  - `medical_train.txt`: 10,458,917 bytes
  - `medical_val.txt`: 1,309,108 bytes
  - `train.json`: 3,672 examples
  - `val.json`: 408 examples
  - `test.json`: 1,020 examples
- `medical_train.txt` and `medical_val.txt` contain no JSON-like schema to preserve.
- Forge extraction tests pass.
- Blueprint safety tests pass.
- Pydantic API validation tests pass.
- FastAPI `/health`, `/model-info`, and `/diagnose` were started and queried successfully.
- Missing model behavior is degraded/503, not a false load success.

## Key Resolved Issues

1. Replaced hardcoded diagnosis/treatment responses with model-generated text or a 503 unavailable-model response.
2. Replaced wildcard CORS configuration with configurable origins.
3. Added Pydantic age, sex, symptom, chief-complaint, and list validation.
4. Removed fabricated accuracy and performance values from API model metadata.
5. Added explicit local model loading, `torch.inference_mode()`, attention-mask use, and padding configuration.
6. Reworked training with resource checks, configurable sequence length/batch size/epochs, gradient accumulation/checkpointing, zero DataLoader workers, and resume support.
7. Added a clean Python 3.11 dependency manifest and development manifest.
8. Corrected Docker Compose project-relative context and volume paths.
9. Added `.env.example`, `examples/sample_patient.json`, and expanded API tests.
10. Fixed Blueprint percentage confidence recognition and MedQA label/option validation.
11. Removed emoji encoding hazards from inference console output.

## Remaining Blocked / Unresolved

- `models/final/config.json` and model weights are absent. No fake artifacts were created.
- Training smoke test is blocked by approximately 0.63 GiB available RAM, CPU-only execution, and the 124M-parameter GPT-2 workload.
- Full training was not started to avoid exceeding memory or creating partial results.
- Inference is blocked by missing final model artifacts.
- Evaluation: no measured accuracy, safety, fairness, latency, or ROUGE values are available.
- Docker: Docker/Docker Compose is not installed or exposed in this shell.
- Clean Python 3.11 package installation was interrupted by network/DNS failures.
- The Docker image uses the reconciled requirements, but a real build cannot be claimed.

## Severity Summary

- Critical resolved: fabricated API diagnosis and model status.
- High resolved: missing input validation and unsafe model fallback.
- High blocked: absent trained model and CPU/RAM training feasibility.
- Medium resolved: dependency and Docker configuration.
- Medium unresolved: evaluation and fairness benchmarks.
