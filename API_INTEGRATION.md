# API Integration

The frontend communicates with FastAPI through server-side Next.js Route Handlers.

## Routes

| Frontend route | Backend route | Method |
|---|---|---|
| `/api/health` | `/health` | GET |
| `/api/model-info` | `/model-info` | GET |
| `/api/diagnose` | `/diagnose` | POST |

## Health

`GET /health` returns:

- `status`
- `model_loaded`
- `version`

The live backend reports `status: degraded` and `model_loaded: false` when the final model checkpoint is absent.

## Diagnosis Request

The request uses the existing Pydantic schema:

- `age`
- `sex`
- `chief_complaint`
- `symptoms`
- `vital_signs`
- `labs`
- `allergies`

Unsupported fields such as clinical notes are not sent.

## Error Handling

- HTTP 503: required model checkpoint unavailable
- HTTP 422: request validation failure
- Connection failure: backend unavailable
- HTTP 502: model returned an empty response
- HTTP 500: backend inference failure

No error state is converted into a successful diagnosis.
