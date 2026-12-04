from fastapi import APIRouter, HTTPException, status

from src.agents.agent_schemas import (
    AgentChatRequest,
    AgentChatResponse,
    AgentHealthResponse,
    MedicineInfoRequest,
    MedicineInfoResponse,
)
from src.agents.healthcare_agent import chat, medicine_info


router = APIRouter(prefix="/healthcare-agent", tags=["healthcare-agent"])


@router.get("/health", response_model=AgentHealthResponse)
async def agent_health():
    return AgentHealthResponse(
        agent_status="limited",
        model_available=False,
        retrieval_available=True,
        configured_provider="verified-local-retrieval",
        answer_mode="retrieval-only",
    )


@router.post("/chat", response_model=AgentChatResponse)
async def agent_chat(request: AgentChatRequest):
    message = request.message.strip()
    if len(message) < 2:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Message must contain at least two characters.",
        )
    return AgentChatResponse(**chat(message))


@router.post("/medicine-info", response_model=MedicineInfoResponse)
async def get_medicine_info(request: MedicineInfoRequest):
    name = request.medicine_name.strip()
    if not name:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Medicine name is required.",
        )
    return MedicineInfoResponse(**medicine_info(name, request.country))
