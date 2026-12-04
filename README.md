# 🏥 Medical Decision Support System (Medical-CDSS)

An AI-assisted Medical Decision Support System designed to explore clinical information extraction, medical question answering, differential diagnosis, and evidence-based clinical reasoning.

**Project Status:** Development / Testing  
**Version:** 1.0.0  
**License:** Not verified; no license claim should be made until a LICENSE file is present.

---

## 🎯 Project Overview

Medical-CDSS is a research and development project that combines natural language processing, machine learning, and clinical information extraction to assist with medical reasoning.

The system processes unstructured clinical notes, extracts relevant patient information, and aims to generate structured clinical decision-support outputs.

It is intended as a research and educational prototype, not a replacement for qualified healthcare professionals.

## ✨ Features

### Implemented
- Clinical demographic extraction (age and sex).
- Vital-sign extraction.
- Laboratory-result extraction.
- Symptom extraction.
- Diagnosis and assessment text extraction.
- Basic safety and confidence validation.
- Automated tests using Pytest.
- FastAPI application foundation.
- Next.js 16 clinical research dashboard.
- Retrieval-only AI Healthcare Assistant with intent and emergency safety checks.
- Educational medicine lookup for supported local entries.
- Verified system-health, model-registry, dataset, and API integration pages.

### Planned / In Development
- GPT-2 fine-tuning for medical question answering.
- Differential diagnosis generation.
- Medical literature retrieval using Retrieval-Augmented Generation (RAG).
- Evidence-grounded reasoning.
- Allergy and missing-information checks.
- Structured clinical decision-support responses.
- Docker-based deployment.
- Model performance and fairness evaluation.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Machine Learning | PyTorch |
| NLP | Hugging Face Transformers |
| Base Model | GPT-2 |
| Dataset | MedQA |
| Data Processing | Pandas, NumPy |
| API | FastAPI |
| API Server | Uvicorn |
| Testing | Pytest |
| Frontend | Next.js, React, TypeScript, Tailwind CSS |
| Evidence Retrieval | PMC / RAG (planned) |
| Deployment | Docker (planned) |

## 📁 Project Structure

```text
medical-reasoning-project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── final/
│
├── src/
│   ├── api/
│   │   └── app.py
│   │
│   ├── data/
│   │   ├── forge.py
│   │   ├── schema.py
│   │   ├── blueprint.py
│   │   ├── download_medqa.py
│   │   ├── download_pmc.py
│   │   └── synthetic_generator.py
│   │
│   └── models/
│       ├── train.py
│       ├── train_simple.py
│       └── test_inference.py
│
├── tests/
│   ├── test_forge.py
│   └── test_blueprint.py
│
├── requirements.txt
├── README.md
└── LICENSE
```

*The structure above describes the intended project layout; adjust it to match the files actually present in your repository.*

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/medical-reasoning-project.git
cd medical-reasoning-project
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a virtual environment

Windows Git Bash:

```bash
python -m venv venv
source venv/Scripts/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Download and prepare datasets

Run the following scripts only if they are present and configured in your project:

```bash
python src/data/download_medqa.py
python src/data/download_pmc.py
python src/data/synthetic_generator.py
python src/data/prepare_training.py
```

### 5. Train the model

```bash
python src/models/train_simple.py
```

Training requires sufficient available memory. The training configuration may need adjustment based on your hardware.

### 6. Run the API

```bash
python -m uvicorn src.api.app:app --host 127.0.0.1 --port 8000 --reload --reload-dir src
```

Open the API documentation:

http://127.0.0.1:8000/docs

Health endpoint:

http://127.0.0.1:8000/health

## 🧪 Testing

Run all tests:

```bash
python -m pytest tests/ -v
```

Run individual test files:

```bash
python -m pytest tests/test_forge.py -v
python -m pytest tests/test_blueprint.py -v
```

## Verified Windows Commands

Python 3.11 setup in PowerShell or Git Bash:

```powershell
py -3.11 -m venv .venv311
.\.venv311\Scripts\python.exe -m pip install --upgrade pip
.\.venv311\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv311\Scripts\python.exe -m pytest tests/ -v
```

Git Bash equivalent:

```bash
py -3.11 -m venv .venv311
source .venv311/Scripts/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
python -m pytest tests/ -v
```

API:

```bash
python -m uvicorn src.api.app:app --host 127.0.0.1 --port 8000
curl.exe http://127.0.0.1:8000/health
curl.exe -X POST http://127.0.0.1:8000/diagnose \
  -H "Content-Type: application/json" \
  --data-binary "@examples/sample_patient.json"
```

Generate a test coverage report (requires pytest-cov):

```bash
python -m pip install pytest-cov
python -m pytest tests/ -v --cov=src --cov-report=term-missing
```

## 🧠 Model Information

- **Base Architecture:** GPT-2
- **Model Parameters:** Approximately 124 million
- **Training Approach:** Supervised fine-tuning (planned / experimental)
- **Medical Dataset:** MedQA
- **Additional Data:** Synthetic clinical examples (planned / experimental)

Final training results, dataset sizes, evaluation metrics, and model checkpoints will be documented after successful verification.

## 📊 Evaluation

The following metrics are intended for evaluation:

- Medical question-answering accuracy.
- Differential diagnosis quality.
- Evidence relevance and grounding.
- Clinical information extraction accuracy.
- Safety-rule compliance.
- Response consistency.
- Performance across demographic groups.

No clinical performance or safety claims should be inferred until these evaluations have been completed.

## ⚠️ Limitations and Medical Disclaimer

- This project is an experimental research prototype.
- It is not a certified medical device.
- It must not be used as an autonomous diagnostic system.
- AI-generated information may be incomplete or incorrect.
- Treatment decisions require assessment by qualified healthcare professionals.
- Emergency medical situations require immediate professional care.
- Patient information must be handled securely and in accordance with applicable privacy requirements.

**This software is not intended to replace professional medical judgment, diagnosis, or treatment.**

## 🗺️ Future Improvements

- Complete and evaluate GPT-2 fine-tuning.
- Improve memory-efficient model training.
- Integrate verified medical literature through RAG.
- Improve differential diagnosis generation.
- Add structured clinical safety validation.
- Develop a clinician-facing dashboard.
- Add monitoring and reproducible evaluation.
- Containerize the application with Docker.

## 🖥️ Next.js Frontend

The professional frontend is located in [`frontend/`](frontend/).

Start it in a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:3000`

Backend: `http://127.0.0.1:8000`

The frontend uses Next.js server-side Route Handlers to proxy backend requests and accurately shows unavailable-model states. It does not fabricate diagnoses.

## 🤝 Contributing

Contributions, bug reports, and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement and test your changes.
4. Submit a pull request with a clear description.

## 📄 License

No license is currently verified for this repository.

---

**Maintainer:** Project contributor  
**Version:** 1.0.0  
**Status:** Development / Testing