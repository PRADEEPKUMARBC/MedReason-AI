from .agent_schemas import Source
from .medical_safety import SAFETY_NOTICE


def generate_retrieval_answer(intent: str, answer: str, sources: list[Source]) -> str:
    prefix = {
        "MEDICAL_CONDITION_INFORMATION": "General condition information:",
        "SYMPTOM_EDUCATION": "General symptom information:",
        "MEDICAL_TEST_INFORMATION": "General test information:",
        "PREVENTIVE_HEALTHCARE": "General preventive-health information:",
        "GENERAL_HEALTH_EDUCATION": "General health education:",
    }.get(intent, "General information:")
    citations = ""
    if sources:
        citations = "\n\nVerified source links:\n" + "\n".join(
            f"- {source.publisher}: {source.title} - {source.url}"
            for source in sources
        )
    return f"{prefix}\n\n{answer}{citations}\n\n{SAFETY_NOTICE}"
