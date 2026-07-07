/**
 * API service for communicating with backend
 *
 * Purpose: Centralized API client for all backend requests
 * Handles:
 * - Request/response formatting
 * - Error handling
 * - Authentication headers
 * - Request timeouts
 */

import axios, { AxiosInstance, AxiosError } from "axios";
import { config } from "@/lib/config";
import {
  ChatRequest,
  ChatResponse,
  ChatHistory,
  ResetMemoryResponse,
  SystemStatus,
  ApiError,
} from "@/types";

class APIService {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: config.api.baseUrl,
      timeout: config.api.timeout,
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json",
      },
    });

    // Response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError<ApiError>) => {
        return Promise.reject(this.handleError(error));
      }
    );
  }

  /**
   * Handle API errors and return user-friendly messages
   */
  private handleError(error: AxiosError<ApiError>): Error {
    if (error.response) {
      // Server responded with error status
      const status = error.response.status;
      const data = error.response.data;

      let message = data?.detail || "An error occurred";

      switch (status) {
        case 400:
          message = data?.detail || "Invalid request";
          break;
        case 401:
          message = "Invalid API key. Please check configuration.";
          break;
        case 429:
          message = "Rate limited. Please wait a moment and try again.";
          break;
        case 500:
          message =
            "Server error. Please try again later.";
          break;
        default:
          message = data?.detail || `Error ${status}`;
      }

      return new Error(message);
    } else if (error.request) {
      // Request made but no response
      return new Error(
        "No response from server. Please check your connection."
      );
    } else {
      // Error in request setup
      return new Error(error.message || "Network error");
    }
  }

  /**
   * Send a message to the chatbot
   */
  async sendMessage(message: string): Promise<ChatResponse> {
    if (!message.trim()) {
      throw new Error("Message cannot be empty");
    }

    const request: ChatRequest = { message: message.trim() };

    try {
      const response = await this.client.post<ChatResponse>(
        "/api/chat",
        request
      );
      return response.data;
    } catch (error) {
      throw error instanceof Error ? error : new Error("Failed to send message");
    }
  }

  /**
   * Get chat history
   */
  async getHistory(): Promise<ChatHistory> {
    try {
      const response = await this.client.get<ChatHistory>("/api/chat-history");
      return response.data;
    } catch (error) {
      throw error instanceof Error
        ? error
        : new Error("Failed to load history");
    }
  }

  /**
   * Reset memory/conversation
   */
  async resetMemory(): Promise<ResetMemoryResponse> {
    try {
      const response = await this.client.post<ResetMemoryResponse>(
        "/api/reset-memory"
      );
      return response.data;
    } catch (error) {
      throw error instanceof Error
        ? error
        : new Error("Failed to reset memory");
    }
  }

  /**
   * Get system status
   */
  async getSystemStatus(): Promise<SystemStatus> {
    try {
      const response = await this.client.get<SystemStatus>(
        "/api/system-status"
      );
      return response.data;
    } catch (error) {
      throw error instanceof Error
        ? error
        : new Error("Failed to get system status");
    }
  }

  /**
   * Health check
   */
  async healthCheck(): Promise<boolean> {
    try {
      await this.client.get("/health");
      return true;
    } catch {
      return false;
    }
  }

  /**
   * Check connection to backend
   */
  async checkConnection(): Promise<boolean> {
    return await this.healthCheck();
  }
}

// Export singleton instance
export const api = new APIService();
