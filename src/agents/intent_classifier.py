import re


EMERGENCY_PATTERNS = (
    r"\b(chest pain|severe difficulty breathing|cannot breathe|unconscious|"
    r"stroke|severe bleeding|uncontrolled bleeding|severe allergic reaction|"
    r"anaphylaxis|suspected poisoning|sudden weakness)\b"
)


def classify_intent(message: str) -> str:
    text = message.lower()
    if re.search(EMERGENCY_PATTERNS, text):
        return "EMERGENCY_WARNING"
    if re.search(r"\b(paracetamol|acetaminophen|ibuprofen|amoxicillin|medicine|drug|medication|antihistamine)\b", text):
        return "MEDICINE_INFORMATION"
    if re.search(r"\b(ecg|cbc|test|blood test|haemoglobin|hemoglobin)\b", text):
        return "MEDICAL_TEST_INFORMATION"
    if re.search(r"\b(symptom|symptoms|fever|cough|headache|cause)\b", text):
        return "SYMPTOM_EDUCATION"
    if re.search(r"\b(blood pressure|hypertension|diabetes|infection|cold|asthma)\b", text):
        return "MEDICAL_CONDITION_INFORMATION"
    if re.search(r"\b(prevent|prevention|exercise|diet|lifestyle|vaccin)\b", text):
        return "PREVENTIVE_HEALTHCARE"
    if re.search(r"\b(first aid|bleeding|burn|choking)\b", text):
        return "FIRST_AID_EDUCATION"
    if re.search(r"\b(what is|explain|what are|difference|general)\b", text):
        return "GENERAL_HEALTH_EDUCATION"
    return "UNSUPPORTED_QUERY"

