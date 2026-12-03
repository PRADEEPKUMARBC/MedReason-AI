# Local Setup

## Backend

From the repository root:

```bash
.venv311/Scripts/python.exe -m pip install -r requirements-dev.txt
.venv311/Scripts/python.exe -m uvicorn src.api.app:app --host 127.0.0.1 --port 8000
```

API documentation:

- `http://127.0.0.1:8000/docs`

## Frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open:

- `http://localhost:3000`

## Environment

Copy `frontend/.env.example` to `frontend/.env.local` if custom backend configuration is required. The default backend URL is `http://127.0.0.1:8000`.
