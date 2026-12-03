# Frontend Implementation Plan

## Technology

- Next.js App Router
- React
- TypeScript
- Tailwind CSS
- Lucide React
- Server-side Route Handlers for backend proxying

## Milestone 1: Foundation

- Create `frontend/`
- Add stable package and TypeScript configuration
- Configure Tailwind CSS and global styles
- Add environment configuration
- Create application layout and navigation

## Milestone 2: API Integration

- Define types for actual OpenAPI response shapes
- Add typed server-side API service
- Add Route Handlers for `/api/health`, `/api/model-info`, `/api/diagnose`, and `/api/root`
- Preserve backend status codes and validation details
- Set a request timeout

## Milestone 3: Pages

- `/`: dashboard with live backend/model status
- `/assessment`: validated form for supported Pydantic fields
- `/results`: actual response or explicit unavailable/error state
- `/model-info`: actual model metadata
- `/health`: backend health and developer-safe error details
- `/dataset`: verified MedQA counts
- `/about`: research limitations and medical disclaimer

## Milestone 4: Verification

- Run frontend lint and TypeScript checks
- Run production build
- Start backend and frontend and verify route proxy behavior
- Run existing Python pytest suite
- Verify 503 and 422 handling
- Document responsive verification and remaining blockers

## Safety Constraints

- No fake diagnosis response
- No fabricated treatment recommendation
- No fabricated model metrics
- No patient data persistence or external transmission
- No direct browser-to-backend calls
- No automatic model download or training
