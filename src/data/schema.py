"""
Data structures for medical records
Type hints and validation for all data classes
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from datetime import datetime

@dataclass
class LabResult:
    """Structured lab result"""
    test_name: str
    value: float
    unit: str
    reference_range: str
    is_abnormal: bool = False
    timestamp: Optional[datetime] = None
    
    def __str__(self) -> str:
        return f"{self.test_name}: {self.value} {self.unit}"

@dataclass
class VitalSign:
    """Structured vital sign"""
    sign_name: str  # Temperature, BP, HR, RR, O2 sat
    value: float
    unit: str
    timestamp: Optional[datetime] = None
    
    def __str__(self) -> str:
        return f"{self.sign_name}: {self.value} {self.unit}"

@dataclass
class ImagingFinding:
    """Structured imaging finding"""
    modality: str  # X-ray, CT, MRI, Ultrasound
    location: str  # Chest, abdomen, brain, etc.
    finding: str  # Description of finding
    severity: str  # Normal, mild, moderate, severe
    timestamp: Optional[datetime] = None
    
    def __str__(self) -> str:
        return f"{self.modality} ({self.location}): {self.finding} ({self.severity})"

@dataclass
class Symptom:
    """Structured symptom"""
    symptom_name: str
    duration: str  # e.g., "5 days", "2 weeks"
    severity: str  # Mild, moderate, severe
    associated_symptoms: List[str] = field(default_factory=list)
    
    def __str__(self) -> str:
        return f"{self.symptom_name} ({self.duration}, {self.severity})"

@dataclass
class PatientRecord:
    """Complete structured patient record"""
    patient_id: str
    age: int
    sex: str  # M/F
    chief_complaint: str
    symptoms: List[Symptom] = field(default_factory=list)
    vital_signs: List[VitalSign] = field(default_factory=list)
    lab_results: List[LabResult] = field(default_factory=list)
    imaging_findings: List[ImagingFinding] = field(default_factory=list)
    medical_history: List[str] = field(default_factory=list)
    medications: List[str] = field(default_factory=list)
    allergies: List[str] = field(default_factory=list)
    assessment: str = ""
    diagnosis: str = ""
    treatment_plan: str = ""
    raw_notes: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'patient_id': self.patient_id,
            'age': self.age,
            'sex': self.sex,
            'chief_complaint': self.chief_complaint,
            'symptoms': [s.__dict__ for s in self.symptoms],
            'vital_signs': [v.__dict__ for v in self.vital_signs],
            'lab_results': [l.__dict__ for l in self.lab_results],
            'imaging_findings': [i.__dict__ for i in self.imaging_findings],
            'medical_history': self.medical_history,
            'medications': self.medications,
            'allergies': self.allergies,
            'assessment': self.assessment,
            'diagnosis': self.diagnosis,
            'treatment_plan': self.treatment_plan,
        }
    
    def __str__(self) -> str:
        return f"Patient {self.patient_id}: {self.age}yo {self.sex} - {self.chief_complaint}"

# Example usage
if __name__ == "__main__":
    # Create a sample patient record
    patient = PatientRecord(
        patient_id="P001",
        age=45,
        sex="M",
        chief_complaint="Fever and cough",
        symptoms=[
            Symptom("fever", "5 days", "high"),
            Symptom("cough", "5 days", "moderate"),
        ],
        vital_signs=[
            VitalSign("Temperature", 39.2, "°C"),
            VitalSign("Heart Rate", 102, "bpm"),
        ],
        lab_results=[
            LabResult("WBC", 14.2, "K/uL", "4.5-11.0", True),
            LabResult("CRP", 8.5, "mg/dL", "<3.0", True),
        ],
        allergies=["Penicillin"],
        diagnosis="Community-acquired pneumonia"
    )
    
    print(patient)
    print("\nPatient details:")
    print(f"  Age: {patient.age}")
    print(f"  Sex: {patient.sex}")
    print(f"  Symptoms: {[str(s) for s in patient.symptoms]}")
    print(f"  Vital Signs: {[str(v) for v in patient.vital_signs]}")
    print(f"  Labs: {[str(l) for l in patient.lab_results]}")
    print(f"  Diagnosis: {patient.diagnosis}")