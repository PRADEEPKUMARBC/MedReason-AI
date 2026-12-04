from typing import Dict, List

from .agent_schemas import Source


SOURCE_WHO = Source(
    title="World Health Organization health topics",
    publisher="World Health Organization",
    url="https://www.who.int/health-topics",
    category="international health authority",
)
SOURCE_NHS = Source(
    title="NHS symptom and health information",
    publisher="National Health Service",
    url="https://www.nhs.uk/conditions/",
    category="national health authority",
)
SOURCE_MEDLINE = Source(
    title="MedlinePlus medical encyclopedia",
    publisher="U.S. National Library of Medicine",
    url="https://medlineplus.gov/",
    category="public medical information",
)
SOURCE_CDC = Source(
    title="CDC health topics",
    publisher="Centers for Disease Control and Prevention",
    url="https://www.cdc.gov/health-topics/",
    category="public health authority",
)


EDUCATION = {
    "hypertension": (
        "High blood pressure (hypertension) is when blood pressure in the arteries "
        "is persistently higher than the normal range. It often has no symptoms, "
        "which is why regular blood pressure measurement is important. Persistent "
        "readings should be discussed with a qualified clinician.",
        [SOURCE_WHO, SOURCE_NHS],
    ),
    "diabetes": (
        "Diabetes is a condition in which blood glucose regulation is impaired. "
        "Symptoms can include thirst, frequent urination, tiredness, and unexplained "
        "weight loss, but these can have other causes. A healthcare professional "
        "should confirm the diagnosis using appropriate tests.",
        [SOURCE_WHO, SOURCE_MEDLINE],
    ),
    "fever": (
        "Fever is a raised body temperature, often in response to infection or "
        "inflammation. Other symptoms and duration matter; fever with severe symptoms "
        "or a rapidly worsening condition requires prompt medical assessment.",
        [SOURCE_NHS, SOURCE_MEDLINE],
    ),
    "blood pressure": (
        "Blood pressure describes the force of blood against artery walls. It is "
        "reported as systolic and diastolic values. A single reading can vary with "
        "activity, stress, illness, and measurement technique.",
        [SOURCE_WHO, SOURCE_NHS],
    ),
    "ecg": (
        "An electrocardiogram (ECG) records the heart's electrical activity. It can "
        "help assess heart rhythm and some other cardiac conditions. It does not "
        "replace a clinician's assessment.",
        [SOURCE_NHS, SOURCE_MEDLINE],
    ),
    "cbc": (
        "A complete blood count (CBC) measures components including red cells, "
        "haemoglobin, white cells, and platelets. Results must be interpreted with "
        "clinical context and the laboratory's reference range.",
        [SOURCE_MEDLINE],
    ),
    "bacterial viral": (
        "Bacteria and viruses are different types of microorganisms. Antibiotics "
        "may treat certain bacterial infections but do not treat viral infections "
        "such as many common colds.",
        [SOURCE_CDC, SOURCE_WHO],
    ),
    "cold": (
        "The common cold is usually a viral upper respiratory infection. Typical "
        "symptoms include nasal congestion, sore throat, and cough. Persistent "
        "breathing difficulty or a worsening course needs medical evaluation.",
        [SOURCE_CDC, SOURCE_NHS],
    ),
}


def retrieve_education(message: str) -> tuple[str | None, List[Source]]:
    text = message.lower()
    if "bacterial" in text or "viral" in text:
        answer, sources = EDUCATION["bacterial viral"]
        return answer, sources
    for keyword, (answer, sources) in EDUCATION.items():
        if keyword == "bacterial viral":
            continue
        if keyword in text:
            return answer, sources
    return None, []
