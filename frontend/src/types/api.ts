export type HealthResponse = {
  status: string;
  model_loaded: boolean;
  version: string;
};

export type ModelInfo = {
  model_name: string;
  base_model: string;
  version: string;
  model_loaded: boolean;
  training_data: string;
  accuracy: string;
  status: string;
};

export type VitalSignsRequest = {
  temperature?: number;
  blood_pressure?: string;
  heart_rate?: number;
  respiratory_rate?: number;
  oxygen_saturation?: number;
};

export type LabsRequest = {
  WBC?: number;
  Hemoglobin?: number;
  Creatinine?: number;
  Glucose?: number;
  CRP?: number;
};

export type PatientContextRequest = {
  age: number;
  sex: "M" | "F" | "X";
  chief_complaint: string;
  symptoms: string[];
  vital_signs: VitalSignsRequest;
  labs: LabsRequest;
  allergies: string[];
};

export type DiagnosisResponse = {
  diagnosis: string;
  confidence: string;
  differential_diagnoses: string[];
  reasoning: string;
  treatment_plan: string;
  safety_checks: Record<string, unknown>;
  citations: string[];
};

export type ApiError = {
  status: number;
  message: string;
  detail?: unknown;
};

export type AgentSource = {
  title: string;
  publisher: string;
  url: string;
  category: string;
};

export type AgentChatRequest = {
  message: string;
  conversation_id?: string;
  language?: string;
};

export type AgentChatResponse = {
  answer: string;
  intent: string;
  sources: AgentSource[];
  safety_notice: string;
  emergency_flag: boolean;
  agent_status: "available" | "limited" | "unavailable";
};

export type AgentHealthResponse = {
  agent_status: "available" | "limited" | "unavailable";
  model_available: boolean;
  retrieval_available: boolean;
  configured_provider: string;
  answer_mode: string;
};

export type MedicineInfoRequest = {
  medicine_name: string;
  country?: string;
};

export type MedicineInfoResponse = {
  generic_name: string;
  category: string;
  general_uses: string[];
  mechanism: string;
  common_side_effects: string[];
  precautions: string[];
  interactions: string[];
  prescription_status: string;
  sources: AgentSource[];
  safety_notice: string;
  status: "available" | "unsupported";
};
