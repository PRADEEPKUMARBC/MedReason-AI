from typing import Dict, List, Literal

from pydantic import BaseModel, ConfigDict, Field


Intent = Literal[
    "GENERAL_HEALTH_EDUCATION",
    "MEDICAL_CONDITION_INFORMATION",
    "SYMPTOM_EDUCATION",
    "MEDICINE_INFORMATION",
    "MEDICAL_TEST_INFORMATION",
    "PREVENTIVE_HEALTHCARE",
    "FIRST_AID_EDUCATION",
    "EMERGENCY_WARNING",
    "UNSUPPORTED_QUERY",
]


class Source(BaseModel):
    title: str
    publisher: str
    url: str
    category: str


class AgentChatRequest(BaseModel):
    message: str = Field(min_length=2, max_length=2000)
    conversation_id: str | None = Field(default=None, max_length=100)
    language: str = Field(default="en", max_length=10)


class AgentChatResponse(BaseModel):
    answer: str
    intent: Intent
    sources: List[Source]
    safety_notice: str
    emergency_flag: bool
    agent_status: Literal["available", "limited", "unavailable"]


class MedicineInfoRequest(BaseModel):
    medicine_name: str = Field(min_length=2, max_length=100)
    country: str | None = Field(default=None, max_length=100)


class MedicineInfoResponse(BaseModel):
    generic_name: str
    category: str
    general_uses: List[str]
    mechanism: str
    common_side_effects: List[str]
    precautions: List[str]
    interactions: List[str]
    prescription_status: str
    sources: List[Source]
    safety_notice: str
    status: Literal["available", "unsupported"]


class AgentHealthResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    agent_status: Literal["available", "limited", "unavailable"]
    model_available: bool
    retrieval_available: bool
    configured_provider: str
    answer_mode: str

