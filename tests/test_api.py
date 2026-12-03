from fastapi.testclient import TestClient

from src.api.app import app
from src.api import routes


client = TestClient(app)


def test_health_reports_missing_model_without_false_success(monkeypatch):
    monkeypatch.setattr(routes, "load_model", lambda: False)
    routes.model = None
    routes.model_error = "Trained model is unavailable."
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["model_loaded"] is False
    assert response.json()["status"] == "degraded"


def test_diagnose_returns_503_when_model_is_missing(monkeypatch):
    monkeypatch.setattr(routes, "load_model", lambda: False)
    routes.model_error = "Trained model is unavailable."
    response = client.post("/diagnose", json={
        "age": 45,
        "sex": "M",
        "chief_complaint": "Fever",
        "symptoms": ["fever"],
        "vital_signs": {},
        "labs": {},
        "allergies": [],
    })
    assert response.status_code == 503


def test_diagnose_rejects_invalid_age():
    response = client.post("/diagnose", json={
        "age": -1,
        "sex": "M",
        "chief_complaint": "Fever",
        "symptoms": ["fever"],
    })
    assert response.status_code == 422


def test_diagnose_rejects_empty_symptoms():
    response = client.post("/diagnose", json={
        "age": 45,
        "sex": "M",
        "chief_complaint": "Fever",
        "symptoms": [],
    })
    assert response.status_code == 422
