# Test Report

Report date: 2026-12-03

## Environment

- Python: 3.14.7 in the available global environment
- PyTorch: 2.15.0+cpu
- Transformers: 5.25.1
- Datasets: 5.2.0
- CUDA: false
- Available RAM: approximately 0.63 GiB
- Test runner: pytest 9.1.1

## Full Unit/API Suite

Command:

```bash
py -m pytest tests/ -v
```

Result: **13 passed, 0 failed, 0 skipped**.

Coverage command:

```bash
py -m pytest tests/ -v --cov=src --cov-report=term-missing
```

Result: **13 passed**. Total measured source coverage: **31%**.

## Dataset Verification

Local MedQA dataset:

- Train: 10,178
- Validation: 1,272
- Test: 1,273

Processed JSON:

- Train: 3,672
- Validation: 408
- Test: 1,020

Processed text:

- `medical_train.txt`: 10,458,917 bytes
- `medical_val.txt`: 1,309,108 bytes

## API Runtime Verification

FastAPI started with Uvicorn on `127.0.0.1:8000`.

- `GET /health`: HTTP 200, `{"status":"degraded","model_loaded":false,"version":"1.0.0"}`
- `GET /model-info`: HTTP 200, `model_loaded:false`, `accuracy:"NOT EVALUATED"`
- `POST /diagnose`: HTTP 503, clear missing-model detail
- Invalid age and empty-symptom requests: HTTP 422

No `/diagnose` fabricated diagnosis was returned.

## Training Smoke Test

Command:

```bash
py src/models/train.py --smoke
```

Actual result: **BLOCKED**.

The resource guard detected:

- CPU-only execution
- 0.63 GiB available RAM

and stopped before loading or training the model.

No training loss, checkpoint, or final model was created.

## Inference

Command:

```bash
py src/models/test_inference.py
```

Actual result: **BLOCKED**.

Reason: `models/final/config.json` is missing. No model weights or tokenizer artifacts exist in `models/final`.

## Docker

Docker and Docker Compose: **NOT AVAILABLE** in the current shell.

No Docker build or container health claim is made.

## Remaining Required Actions

1. Install dependencies successfully in the Python 3.11 `.venv311`.
2. Provide at least 2 GiB available RAM or run GPT-2 training on a GPU-enabled host.
3. Train or place a real Hugging Face-compatible GPT-2 fine-tuned model under `models/final`.
4. Run training smoke, inference, API generation, and evaluation.
5. Install Docker and run the Compose build/start/health checks.
