
"""
Medical Forge: Extract structured data from unstructured clinical notes.
Simulates Adaption's Forge feature.
"""

import re
from typing import Dict, List

from src.data.schema import (
    PatientRecord,
    VitalSign,
    LabResult,
    ImagingFinding,
    Symptom,
)


class MedicalForge:
    """Extract structured data from unstructured medical notes."""

    def __init__(self):
        """Initialize extraction patterns."""

        self.vital_sign_patterns = {
            "temperature": r"(?:temp|temperature)[\s:]*(\d+\.?\d*)\s*(?:°?C|°?F|celsius|fahrenheit)",
            "blood_pressure": r"(?:BP|blood pressure)[\s:]*(\d+)\s*/\s*(\d+)",
            "heart_rate": r"(?:HR|heart rate|pulse)[\s:]*(\d+)",
            "respiratory_rate": r"(?:RR|respiratory rate)[\s:]*(\d+)",
            "oxygen_saturation": r"(?:O2|O₂|oxygen saturation|SpO2|O2 sat)[\s:]*(\d+\.?\d*)\s*%",
        }

        self.lab_patterns = {
            "WBC": (r"WBC[\s:]*(\d+\.?\d*)", "K/uL", "4.5-11.0"),
            "Hemoglobin": (
                r"(?:Hgb|hemoglobin)[\s:]*(\d+\.?\d*)",
                "g/dL",
                "12.0-17.5",
            ),
            "Hematocrit": (
                r"(?:Hct|hematocrit)[\s:]*(\d+\.?\d*)",
                "%",
                "36-46",
            ),
            "Platelets": (
                r"(?:PLT|platelets)[\s:]*(\d+\.?\d*)",
                "K/uL",
                "150-400",
            ),
            "Creatinine": (
                r"(?:Cr|creatinine)[\s:]*(\d+\.?\d*)",
                "mg/dL",
                "0.7-1.3",
            ),
            "BUN": (r"BUN[\s:]*(\d+\.?\d*)", "mg/dL", "7-20"),
            "Glucose": (
                r"(?:glucose|blood sugar)[\s:]*(\d+\.?\d*)",
                "mg/dL",
                "70-100",
            ),
            "CRP": (r"CRP[\s:]*(\d+\.?\d*)", "mg/dL", "<3.0"),
        }

        self.symptom_keywords = {
            "fever": ["fever", "febrile", "temperature"],
            "cough": ["cough", "coughing"],
            "dyspnea": ["dyspnea", "shortness of breath", "SOB"],
            "chest pain": ["chest pain", "chest discomfort"],
            "headache": ["headache", "head pain"],
            "nausea": ["nausea", "nauseated"],
            "vomiting": ["vomiting", "vomit"],
            "diarrhea": ["diarrhea", "diarrheal"],
        }

    def extract_demographics(self, text: str) -> Dict:
        """Extract patient age and sex."""

        demographics = {}

        age_pattern = (
            r"\b(\d{1,3})\s*(?:-?\s*year\s*-?\s*old|yo|yrs?|years?)\b"
        )

        age_match = re.search(age_pattern, text, re.IGNORECASE)

        if age_match:
            age = int(age_match.group(1))

            if 0 <= age <= 120:
                demographics["age"] = age

        if re.search(r"\b(male|man)\b", text, re.IGNORECASE):
            demographics["sex"] = "M"

        elif re.search(r"\b(female|woman)\b", text, re.IGNORECASE):
            demographics["sex"] = "F"

        return demographics

    def extract_vital_signs(self, text: str) -> List[VitalSign]:
        """Extract vital signs."""

        vital_signs = []

        for sign_name, pattern in self.vital_sign_patterns.items():

            for match in re.finditer(pattern, text, re.IGNORECASE):

                if sign_name == "blood_pressure":
                    value = f"{match.group(1)}/{match.group(2)}"
                    unit = "mmHg"

                else:
                    value = float(match.group(1))

                    if sign_name == "temperature":
                        unit = (
                            "F"
                            if re.search(r"°?\s*F|fahrenheit", match.group(0), re.IGNORECASE)
                            else "C"
                        )

                    elif sign_name == "heart_rate":
                        unit = "bpm"

                    elif sign_name == "respiratory_rate":
                        unit = "breaths/min"

                    else:
                        unit = "%"

                vital_signs.append(
                    VitalSign(
                        sign_name=sign_name.replace("_", " ").title(),
                        value=value,
                        unit=unit,
                    )
                )

        return vital_signs

    def extract_lab_results(self, text: str) -> List[LabResult]:
        """Extract laboratory results."""

        lab_results = []

        for test_name, (pattern, unit, ref_range) in self.lab_patterns.items():

            for match in re.finditer(pattern, text, re.IGNORECASE):

                value = float(match.group(1))

                lab_results.append(
                    LabResult(
                        test_name=test_name,
                        value=value,
                        unit=unit,
                        reference_range=ref_range,
                    )
                )

        return lab_results

    def extract_symptoms(self, text: str) -> List[Symptom]:
        """Extract symptoms and their duration."""

        symptoms = []

        for symptom_name, keywords in self.symptom_keywords.items():

            for keyword in keywords:

                if re.search(
                    rf"\b{re.escape(keyword)}\b",
                    text,
                    re.IGNORECASE,
                ):

                    duration_pattern = (
                        rf"{re.escape(keyword)}[^.]*?"
                        rf"(?:for|lasting|duration)[\s:]*([^,\.]+)"
                    )

                    duration_match = re.search(
                        duration_pattern,
                        text,
                        re.IGNORECASE,
                    )

                    duration = (
                        duration_match.group(1).strip()
                        if duration_match
                        else "unknown"
                    )

                    symptoms.append(
                        Symptom(
                            symptom_name=symptom_name,
                            duration=duration,
                            severity="unknown",
                        )
                    )

                    break

        return symptoms

    def extract_diagnosis(self, text: str) -> str:
        """Extract the assessment or diagnosis."""

        diagnosis_pattern = (
            r"(?:diagnosis|assessment|impression)\s*:\s*([^\r\n]+)"
        )

        match = re.search(
            diagnosis_pattern,
            text,
            re.IGNORECASE,
        )

        if match:
            return match.group(1).strip().rstrip(".")

        return "Unknown"

    def process_clinical_note(self, note: str) -> Dict:
        """Process a complete clinical note."""

        return {
            "demographics": self.extract_demographics(note),
            "vital_signs": self.extract_vital_signs(note),
            "lab_results": self.extract_lab_results(note),
            "symptoms": self.extract_symptoms(note),
            "diagnosis": self.extract_diagnosis(note),
            "raw_text": note,
        }


# Test the Medical Forge
if __name__ == "__main__":

    forge = MedicalForge()

    sample_note = """
    Patient: 45-year-old male
    Chief Complaint: Fever and cough for 5 days
    Vital Signs: Temperature 39.2°C, BP 130/85, HR 102, RR 24, O2 sat 94%
    Labs: WBC 14.2, Hemoglobin 13.5, Creatinine 1.0, Glucose 95, CRP 8.5
    Assessment: Community-acquired pneumonia
    """

    result = forge.process_clinical_note(sample_note)

    print("\nMedical Forge - Extracted Data")
    print("-" * 40)

    print("Demographics:", result["demographics"])
    print("Vital Signs:", [str(v) for v in result["vital_signs"]])
    print("Lab Results:", [str(l) for l in result["lab_results"]])
    print("Symptoms:", [str(s) for s in result["symptoms"]])
    print("Diagnosis:", result["diagnosis"])
