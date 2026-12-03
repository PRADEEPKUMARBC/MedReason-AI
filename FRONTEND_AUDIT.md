# Frontend Audit

Audit date: 2026-12-03

## Repository State

- Branch: `main`
- Existing backend: FastAPI in `src/api/app.py`
- Existing request/response schemas: `src/api/schemas.py`
- Existing API routes: `src/api/routes.py`
- Frontend directory: absent
- Existing root package manifest: absent
- Node.js: `v24.20.0`
- npm: `11.19.0`
- Existing backend tests: 13 passed, 0 failed

## Live FastAPI Inspection

The backend entry point is `src.api.app:app`.

Live OpenAPI routes:

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | API identity and documentation links |
| GET | `/health` | Backend and model availability |
| GET | `/model-info` | Actual model metadata |
| POST | `/diagnose` | Clinical assessment request |

No additional endpoints were found in the live OpenAPI document.

## Actual Schemas

### HealthResponse

- `status: string`
- `model_loaded: boolean`
- `version: string`

The verified live result is status `degraded`, model loaded `false`, and version `1.0.0`.

### PatientContextRequest

- `age: integer`, minimum 0, maximum 120
- `sex: string`; the backend normalizes to `M`, `F`, or `X`
- `chief_complaint: string`, minimum length 1
- `symptoms: string[]`, minimum 1 item
- `vital_signs: object`, optional fields
- `labs: object`, optional fields
- `allergies: string[]`, default empty

Supported vital signs:

- `temperature`
- `blood_pressure`
- `heart_rate`
- `respiratory_rate`
- `oxygen_saturation`

Supported labs:

- `WBC`
- `Hemoglobin`
- `Creatinine`
- `Glucose`
- `CRP`

No `clinical_notes` or unsupported free-text field will be sent.

### DiagnosisResponse

- `diagnosis`
- `confidence`
- `differential_diagnoses`
- `reasoning`
- `treatment_plan`
- `safety_checks`
- `citations`

The frontend must render these fields generically and must not turn an unavailable model into a diagnosis.

## Live Error Behavior

- Missing model: HTTP 503 with `{"detail":"Trained model is unavailable: models/final/config.json was not found."}`
- Invalid request: HTTP 422 with Pydantic validation details
- Backend unavailable: connection failure is a frontend/network state

## CORS

The backend allows configured origins and defaults to `http://localhost:8000` and `http://127.0.0.1:8000`.

The frontend should use server-side Next.js Route Handlers as a proxy, avoiding direct browser CORS dependence.

## Model and Dataset Status

- Final model checkpoint is unavailable.
- GPT-2 fine-tuning has not been completed.
- MedQA counts are verified: 10,178 training, 1,272 validation, 1,273 test examples.

## UI Implications

- The dashboard must show degraded backend/model status accurately.
- Assessment submission must preserve data and handle 503/422/network failures.
- Results must have an unavailable-model state.
- The model-info page must show `NOT EVALUATED` rather than fabricated metrics.
- Dataset data must be clearly labeled as medical multiple-choice questions, not real patient records.
