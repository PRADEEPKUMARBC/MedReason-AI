"""
API request/response schemas using Pydantic
"""

from pydantic import BaseModel, ConfigDict
from typing import List, Optional, Dict
from pydantic import Field, field_validator

class VitalSignsRequest(BaseModel):
    """Vital signs input"""
    temperature: Optional[float] = None
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None
    respiratory_rate: Optional[int] = None
    oxygen_saturation: Optional[int] = None

class LabsRequest(BaseModel):
    """Lab results input"""
    WBC: Optional[float] = None
    Hemoglobin: Optional[float] = None
    Creatinine: Optional[float] = None
    Glucose: Optional[int] = None
    CRP: Optional[float] = None

class PatientContextRequest(BaseModel):
    """Patient input for diagnosis"""
    age: int = Field(ge=0, le=120)
    sex: str
    chief_complaint: str = Field(min_length=1)
    symptoms: List[str] = Field(min_length=1)
    vital_signs: VitalSignsRequest = Field(default_factory=VitalSignsRequest)
    labs: LabsRequest = Field(default_factory=LabsRequest)
    allergies: List[str] = Field(default_factory=list)

    @field_validator("sex")
    @classmethod
    def validate_sex(cls, value: str) -> str:
        normalized = value.strip().upper()
        if normalized not in {"M", "F", "X"}:
            raise ValueError("sex must be M, F, or X")
        return normalized

    @field_validator("chief_complaint")
    @classmethod
    def validate_chief_complaint(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("chief_complaint must not be empty")
        return value.strip()

    @field_validator("symptoms", "allergies")
    @classmethod
    def validate_lists(cls, values: List[str]) -> List[str]:
        cleaned = [value.strip() for value in values if value and value.strip()]
        if len(cleaned) != len(values):
            raise ValueError("list items must be non-empty strings")
        return cleaned

class DiagnosisResponse(BaseModel):
    """Diagnosis output"""
    diagnosis: str
    confidence: str  # low, medium, high
    differential_diagnoses: List[str]
    reasoning: str
    treatment_plan: str
    safety_checks: Dict
    citations: List[str] = []

class HealthResponse(BaseModel):
    """Health check response"""
    model_config = ConfigDict(protected_namespaces=())

    status: str
    model_loaded: bool
    version: str