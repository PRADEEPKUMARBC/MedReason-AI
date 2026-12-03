# Medical-CDSS Frontend

Next.js App Router frontend for the existing FastAPI Medical-CDSS backend.

## Prerequisites

- Node.js 24 or compatible
- npm 11 or compatible
- FastAPI backend running at `http://127.0.0.1:8000`

## Setup

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

Open `http://localhost:3000`.

## Environment

- `BACKEND_API_URL`: server-only FastAPI base URL
- `NEXT_PUBLIC_APP_NAME`: public application name
- `NEXT_PUBLIC_APP_VERSION`: public application version

Do not place secrets in `NEXT_PUBLIC_*` variables.

## Pages

- `/` dashboard
- `/assessment` clinical assessment form
- `/results` actual assessment response or unavailable/error state
- `/model-info` model metadata
- `/health` system health
- `/dataset` verified MedQA counts
- `/about` safety and limitations

## Verification

```bash
npm run typecheck
npm run lint
npm run build
```

## Safety

This project is an experimental research prototype. It does not provide a clinically validated diagnosis and must not replace professional medical judgment.
