/**
 * Zustand store for chat state management
 *
 * Purpose: Centralized state management for the chatbot
 * Features:
 * - Message management
 * - Loading states
 * - Error handling
 * - Conversation history
 */

import { create } from "zustand";
import { Message, ChatResponse } from "@/types";
import { api } from "@/services/api";

interface ChatStore {
  messages: Message[];
  isLoading: boolean;
  error: string | null;
  conversationLength: number;

  // Actions
  addMessage: (message: Message) => void;
  sendMessage: (content: string) => Promise<void>;
  resetConversation: () => Promise<void>;
  loadHistory: () => Promise<void>;
  clearError: () => void;
  initialize: () => Promise<void>;
}

export const useChatStore = create<ChatStore>((set, get) => ({
  messages: [],
  isLoading: false,
  error: null,
  conversationLength: 0,

  // Add message to state
  addMessage: (message: Message) => {
    set((state) => ({
      messages: [...state.messages, message],
      conversationLength:
        message.role !== "system"
          ? state.conversationLength + 1
          : state.conversationLength,
    }));
  },

  // Send message to API
  sendMessage: async (content: string) => {
    const previousMessages = get().messages;
    
    try {
      set({ isLoading: true, error: null });

      // Add user message to UI immediately (optimistic update)
      const userMessage: Message = {
        id: `msg_${Date.now()}`,
        role: "user",
        content,
        timestamp: new Date().toISOString(),
      };

      get().addMessage(userMessage);

      // Send to API
      let response;
      try {
        response = await api.sendMessage(content);
      } catch (apiError) {
        // Rollback optimistic update on API error
        set({ 
          messages: previousMessages,
          error: apiError instanceof Error ? apiError.message : "Failed to send message"
        });
        throw apiError;
      }

      // Add assistant message
      const assistantMessage: Message = {
        id: `msg_${Date.now()}_response`,
        role: "assistant",
        content: response.assistant_message,
        timestamp: new Date().toISOString(),
      };

      get().addMessage(assistantMessage);

      set({
        conversationLength: response.conversation_length,
      });
    } catch (error) {
      const errorMessage =
        error instanceof Error ? error.message : "Failed to send message";
      set({ error: errorMessage });
      throw error;
    } finally {
      set({ isLoading: false });
    }
  },

  // Reset conversation
  resetConversation: async () => {
    try {
      set({ isLoading: true, error: null });

      await api.resetMemory();

      // Keep system message if any
      const systemMessage = get().messages.filter(
        (m) => m.role === "system"
      );

      set({
        messages: systemMessage,
        conversationLength: 0,
      });
    } catch (error) {
      const errorMessage =
        error instanceof Error ? error.message : "Failed to reset conversation";
      set({ error: errorMessage });
      throw error;
    } finally {
      set({ isLoading: false });
    }
  },

  // Load chat history from API
  loadHistory: async () => {
    try {
      set({ isLoading: true, error: null });

      const history = await api.getHistory();

      const messages: Message[] = history.messages.map(
        (msg: any, index: number) => ({
          id: `msg_${index}`,
          role: msg.role,
          content: msg.content,
          timestamp: msg.timestamp || new Date().toISOString(),
        })
      );

      set({
        messages,
        conversationLength: messages.filter((m) => m.role !== "system").length,
      });
    } catch (error) {
      console.error("Failed to load history:", error);
      // Don't throw - initialize with empty state
      set({
        messages: [],
        conversationLength: 0,
      });
    } finally {
      set({ isLoading: false });
    }
  },

  // Clear error message
  clearError: () => {
    set({ error: null });
  },

  // Initialize store
  initialize: async () => {
    try {
      // Check system status first
      await api.getSystemStatus();
      // Then load history
      await get().loadHistory();
    } catch (error) {
      console.warn("Failed to initialize chat:", error);
      // Continue with empty state
    }
  },
}));
