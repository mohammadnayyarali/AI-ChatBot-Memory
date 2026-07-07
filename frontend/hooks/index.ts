/**
 * Custom hooks for the chatbot
 */

import { useCallback } from "react";
import { useChatStore } from "@/store/chat-store";

/**
 * Hook for sending messages with error handling
 */
export function useSendMessage() {
  const sendMessage = useChatStore((state) => state.sendMessage);
  const clearError = useChatStore((state) => state.clearError);

  const handleSend = useCallback(
    async (message: string) => {
      try {
        clearError();
        await sendMessage(message);
        return true;
      } catch (error) {
        console.error("Error sending message:", error);
        return false;
      }
    },
    [sendMessage, clearError]
  );

  return { sendMessage: handleSend };
}

/**
 * Hook for managing chat state
 */
export function useChat() {
  const messages = useChatStore((state) => state.messages);
  const isLoading = useChatStore((state) => state.isLoading);
  const error = useChatStore((state) => state.error);
  const conversationLength = useChatStore((state) => state.conversationLength);

  return {
    messages,
    isLoading,
    error,
    conversationLength,
  };
}

/**
 * Hook for conversation actions
 */
export function useChatActions() {
  const resetConversation = useChatStore((state) => state.resetConversation);
  const loadHistory = useChatStore((state) => state.loadHistory);
  const clearError = useChatStore((state) => state.clearError);

  return {
    resetConversation,
    loadHistory,
    clearError,
  };
}

/**
 * Hook to scroll to bottom of message list
 */
export function useScrollToBottom() {
  const scrollToBottom = useCallback(() => {
    const element = document.querySelector('[data-scroll-anchor]');
    if (element) {
      setTimeout(() => {
        element.scrollIntoView({ behavior: "smooth" });
      }, 0);
    }
  }, []);

  return { scrollToBottom };
}
