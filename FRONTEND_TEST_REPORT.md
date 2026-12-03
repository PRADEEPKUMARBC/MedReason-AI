# Frontend Test Report

Report date: 2026-12-03

## Environment

- Node.js: 24.20.0
- npm: 11.19.0
- Next.js: 16.5.0
- React: 19.3.1
- Lucide React: 0.468.0
- Backend: FastAPI on `127.0.0.1:8000`

## Dependency Installation

`npm install` completed successfully with 351 installed packages. npm reported 0 vulnerabilities.

## TypeScript

Command:

```bash
npm run typecheck
```

Result: passed.

## ESLint

Command:

```bash
npm run lint
```

Result: passed.

## Production Build

Command:

```bash
npm run build
```

Result: passed. The build compiled, ran TypeScript, and generated all 13 configured routes/pages.

## Development Server

The Next.js development server was started on `http://127.0.0.1:3000`.

HTTP checks:

- `/`: 200
- `/assessment`: 200
- `/api/health`: 200
- `/api/model-info`: 200
- `/api/diagnose`: 503 for the missing model

Verified proxy health response:

```json
{"status":"degraded","model_loaded":false,"version":"1.0.0"}
```

Verified proxy 503 response reports that the model checkpoint is unavailable and does not include a diagnosis.

HTTP 422 verification also passed: a negative age request returned status 422 and Pydantic validation details through `/api/diagnose`.

## Backend Regression

Command:

```bash
py -m pytest tests/ -v
```

Result: 13 passed, 0 failed.

## Remaining Verification

- Automated mobile viewport visual testing was not performed.
- A visual browser screenshot test was not performed.
- `.venv311` regression tests remain blocked until dependencies are installed in that environment.
