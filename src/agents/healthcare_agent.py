from .intent_classifier import classify_intent
from .medical_retriever import retrieve_education
from .medical_safety import SAFETY_NOTICE, emergency_response
from .response_generator import generate_retrieval_answer


MEDICINES = {
    "paracetamol": {
        "generic_name": "Paracetamol (acetaminophen)",
        "category": "Analgesic and antipyretic",
        "general_uses": [
            "Commonly used for mild-to-moderate pain.",
            "Commonly used to reduce fever.",
        ],
        "mechanism": (
            "The exact mechanism is complex, but it is understood to affect central "
            "pain and temperature regulation."
        ),
        "common_side_effects": [
            "Usually has few effects when used as directed.",
            "Severe or accidental overdose can cause liver injury.",
        ],
        "precautions": [
            "Follow the product label and a pharmacist or clinician's advice.",
            "Do not exceed the recommended amount or combine products containing paracetamol.",
            "People with liver disease or heavy alcohol use should seek professional advice.",
            "This information does not establish an individualized dose.",
        ],
        "interactions": [
            "Check for other products containing paracetamol.",
            "Discuss regular medicines and liver disease with a pharmacist or clinician.",
        ],
        "prescription_status": "Availability varies by country and product.",
    },
    "ibuprofen": {
        "generic_name": "Ibuprofen",
        "category": "Non-steroidal anti-inflammatory drug (NSAID)",
        "general_uses": ["Used for pain, fever, and inflammation."],
        "mechanism": "Reduces prostaglandin production involved in pain and inflammation.",
        "common_side_effects": [
            "Stomach upset, heartburn, or nausea.",
            "NSAIDs can cause serious kidney, gastrointestinal, or cardiovascular adverse effects.",
        ],
        "precautions": [
            "Check with a pharmacist or clinician before use, especially with kidney disease, ulcers, bleeding risk, pregnancy, or anticoagulant medicines.",
            "Do not use as an individualized dose recommendation.",
        ],
        "interactions": [
            "Can interact with anticoagulants, some blood pressure medicines, and other NSAIDs.",
        ],
        "prescription_status": "Some strengths/products are OTC while stronger forms may require a prescription; rules vary by country.",
    },
    "amoxicillin": {
        "generic_name": "Amoxicillin",
        "category": "Prescription antibiotic",
        "general_uses": [
            "Used to treat certain bacterial infections when prescribed by a qualified clinician.",
        ],
        "mechanism": "Inhibits bacterial cell-wall synthesis.",
        "common_side_effects": [
            "Diarrhoea, nausea, and rash can occur.",
            "Severe allergic reactions require emergency care.",
        ],
        "precautions": [
            "Antibiotics do not treat viral infections.",
            "Use only when prescribed and finish or stop exactly as directed by the prescriber.",
            "Do not share antibiotics or use leftovers.",
        ],
        "interactions": [
            "A clinician or pharmacist should review allergies and current medicines.",
        ],
        "prescription_status": "Prescription-only in many countries; verify with the relevant national regulator.",
    },
}


MEDICINE_SOURCES = [
    {
        "title": "Medicines and vaccines",
        "publisher": "U.S. National Library of Medicine",
        "url": "https://medlineplus.gov/druginformation.html",
        "category": "medicine information",
    },
    {
        "title": "Paracetamol: NHS information",
        "publisher": "National Health Service",
        "url": "https://www.nhs.uk/medicines/paracetamol-for-adults/",
        "category": "official medicine information",
    },
]


def chat(message: str) -> dict:
    intent = classify_intent(message)
    if intent == "EMERGENCY_WARNING":
        return {
            "answer": emergency_response(),
            "intent": intent,
            "sources": [],
            "safety_notice": SAFETY_NOTICE,
            "emergency_flag": True,
            "agent_status": "limited",
        }
    answer, sources = retrieve_education(message)
    if answer:
        return {
            "answer": generate_retrieval_answer(intent, answer, sources),
            "intent": intent,
            "sources": sources,
            "safety_notice": SAFETY_NOTICE,
            "emergency_flag": False,
            "agent_status": "available",
        }
    if intent == "MEDICINE_INFORMATION":
        medicine = next(
            (item for name, item in MEDICINES.items() if name in message.lower()),
            None,
        )
        if medicine:
            answer = (
                f"{medicine['generic_name']} is a {medicine['category'].lower()}. "
                "General educational purpose: " + " ".join(medicine["general_uses"])
            )
            return {
                "answer": answer
                + "\n\nThis is educational information, not an individualized prescription or dose.",
                "intent": intent,
                "sources": MEDICINE_SOURCES,
                "safety_notice": SAFETY_NOTICE,
                "emergency_flag": False,
                "agent_status": "limited",
            }
    return {
        "answer": (
            "I do not have a verified local source for that question. "
            "No answer has been generated from an unverified model. "
            "Consult an official health authority or qualified clinician."
        ),
        "intent": "UNSUPPORTED_QUERY",
        "sources": [],
        "safety_notice": SAFETY_NOTICE,
        "emergency_flag": False,
        "agent_status": "limited",
    }


def medicine_info(medicine_name: str, country: str | None = None) -> dict:
    name = medicine_name.lower().strip()
    medicine = MEDICINES.get(name)
    if not medicine:
        return {
            "generic_name": medicine_name.strip(),
            "category": "Unknown",
            "general_uses": [],
            "mechanism": "No verified local entry is available.",
            "common_side_effects": [],
            "precautions": [
                "Do not self-prescribe; ask a pharmacist or clinician.",
                "Verify medicine information with a country's official regulator.",
            ],
            "interactions": [],
            "prescription_status": "Not verified.",
            "sources": [],
            "safety_notice": SAFETY_NOTICE,
            "status": "unsupported",
        }
    sources = []
    for item in MEDICINE_SOURCES:
        sources.append({
            "title": item["title"],
            "publisher": item["publisher"],
            "url": item["url"],
            "category": item["category"],
        })
    return {
        **medicine,
        "sources": sources,
        "safety_notice": SAFETY_NOTICE
        + " No individualized dose or treatment selection is provided."
        + (" Country-specific availability was not verified." if country else ""),
        "status": "available",
    }
