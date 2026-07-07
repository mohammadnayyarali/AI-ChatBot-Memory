/**
 * Type definitions for the chatbot frontend
 */

export interface Message {
  id: string;
  role: "user" | "assistant" | "system";
  content: string;
  timestamp: string;
}

export interface ChatRequest {
  message: string;
}

export interface ChatResponse {
  user_message: string;
  assistant_message: string;
  conversation_length: number;
  timestamp: string;
}

export interface ChatHistory {
  messages: Message[];
  total_messages: number;
  timestamp: string;
}

export interface ResetMemoryResponse {
  success: boolean;
  message: string;
  messages_cleared: number;
  timestamp: string;
}

export interface SystemStatus {
  status: "operational" | "degraded" | "error";
  openai_connected: boolean;
  conversation_active: boolean;
  message_count: number;
  timestamp: string;
}

export interface HealthCheckResponse {
  status: string;
  version: string;
  timestamp: string;
}

export interface ApiError {
  detail: string;
  errors?: Array<{
    field: string;
    message: string;
    type: string;
  }>;
}
