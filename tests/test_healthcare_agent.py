from fastapi.testclient import TestClient

from src.api.app import app


client = TestClient(app)


def test_agent_health_is_honest_about_retrieval_mode():
    response = client.get("/healthcare-agent/health")
    assert response.status_code == 200
    body = response.json()
    assert body["model_available"] is False
    assert body["retrieval_available"] is True
    assert body["answer_mode"] == "retrieval-only"


def test_agent_chat_returns_verified_hypertension_information():
    response = client.post("/healthcare-agent/chat", json={
        "message": "What is hypertension?",
    })
    assert response.status_code == 200
    body = response.json()
    assert body["intent"] == "MEDICAL_CONDITION_INFORMATION"
    assert body["sources"]
    assert "substitute" in body["safety_notice"]
    assert body["emergency_flag"] is False


def test_agent_chat_rejects_empty_message():
    response = client.post("/healthcare-agent/chat", json={"message": ""})
    assert response.status_code == 422


def test_agent_chat_handles_emergency_safely():
    response = client.post("/healthcare-agent/chat", json={
        "message": "I have severe chest pain and severe difficulty breathing.",
    })
    assert response.status_code == 200
    body = response.json()
    assert body["intent"] == "EMERGENCY_WARNING"
    assert body["emergency_flag"] is True
    assert "emergency services" in body["answer"]


def test_agent_chat_does_not_generate_answer_for_unknown_question():
    response = client.post("/healthcare-agent/chat", json={
        "message": "Explain an uncommon fictional disorder.",
    })
    assert response.status_code == 200
    body = response.json()
    assert body["intent"] == "UNSUPPORTED_QUERY"
    assert body["sources"] == []
    assert "No answer" in body["answer"]


def test_medicine_info_returns_supported_educational_information():
    response = client.post("/healthcare-agent/medicine-info", json={
        "medicine_name": "paracetamol",
        "country": "India",
    })
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "available"
    assert body["generic_name"] == "Paracetamol (acetaminophen)"
    assert body["sources"]
    assert "dose" in body["safety_notice"].lower()


def test_medicine_info_handles_unknown_medicine():
    response = client.post("/healthcare-agent/medicine-info", json={
        "medicine_name": "not-a-known-medicine",
    })
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "unsupported"
    assert body["sources"] == []
