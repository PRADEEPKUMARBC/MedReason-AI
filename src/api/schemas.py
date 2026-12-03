"""
API request/response schemas using Pydantic
"""

from pydantic import BaseModel
from typing import List, Optional, Dict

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
    age: int
    sex: str  # M or F
    chief_complaint: str
    symptoms: List[str]
    vital_signs: VitalSignsRequest
    labs: LabsRequest
    allergies: List[str] = []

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
    status: str
    model_loaded: bool
    version: str