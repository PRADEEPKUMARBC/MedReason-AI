import { BACKEND_API_URL, API_TIMEOUT_MS } from "@/lib/api-config";
import type {
  ApiError,
  DiagnosisResponse,
  HealthResponse,
  ModelInfo,
  PatientContextRequest,
  AgentChatRequest,
  AgentChatResponse,
  AgentHealthResponse,
  MedicineInfoRequest,
  MedicineInfoResponse,
} from "@/types/api";

async function request<T>(
  path: string,
  init: RequestInit = {},
): Promise<T> {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), API_TIMEOUT_MS);

  try {
    const response = await fetch(`${BACKEND_API_URL}${path}`, {
      ...init,
      cache: "no-store",
      signal: controller.signal,
      headers: {
        "Content-Type": "application/json",
        ...init.headers,
      },
    });

    const body = await response.json().catch(() => null);
    if (!response.ok) {
      const error: ApiError = {
        status: response.status,
        message:
          response.status === 503
            ? "Clinical analysis is currently unavailable because the required model checkpoint is not available."
            : response.status === 422
              ? "Please review the supplied clinical assessment fields."
              : "The backend request could not be completed.",
        detail: body,
      };
      throw error;
    }

    return body as T;
  } catch (error) {
    if (error && typeof error === "object" && "status" in error) {
      throw error;
    }
    const networkError: ApiError = {
      status: 0,
      message:
        "The FastAPI backend is unavailable. Start the backend on http://127.0.0.1:8000.",
    };
    throw networkError;
  } finally {
    clearTimeout(timeout);
  }
}

export function getRoot() {
  return request<Record<string, string>>("/");
}

export function getHealth() {
  return request<HealthResponse>("/health");
}

export function getModelInfo() {
  return request<ModelInfo>("/model-info");
}

export function submitDiagnosis(payload: PatientContextRequest) {
  return request<DiagnosisResponse>("/diagnose", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function submitAgentChat(payload: AgentChatRequest) {
  return request<AgentChatResponse>("/healthcare-agent/chat", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function getAgentHealth() {
  return request<AgentHealthResponse>("/healthcare-agent/health");
}

export function getMedicineInfo(payload: MedicineInfoRequest) {
  return request<MedicineInfoResponse>("/healthcare-agent/medicine-info", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
