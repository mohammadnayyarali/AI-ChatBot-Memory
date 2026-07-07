"use client";

/**
 * Main Chat Interface Component
 *
 * Purpose: Root component for the chat application
 * Features:
 * - Message display
 * - Input handling
 * - Auto-scroll to latest message
 * - Error display
 * - Loading states
 */

import { useEffect, useRef } from "react";
import { useChat, useChatActions } from "@/hooks";
import MessageList from "./message-list";
import MessageInput from "./message-input";
import ChatHeader from "./chat-header";
import ErrorDisplay from "./error-display";
import { motion } from "framer-motion";

export default function ChatInterface() {
  const { messages, isLoading, error } = useChat();
  const { clearError } = useChatActions();
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Auto-scroll to bottom when messages change
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.3 }}
      className="flex h-screen w-full flex-col bg-gradient-to-b from-background to-muted/5"
    >
      {/* Header */}
      <ChatHeader />

      {/* Main Content Area */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* Error Display */}
        {error && <ErrorDisplay error={error} onDismiss={clearError} />}

        {/* Messages Container */}
        <div className="flex-1 overflow-y-auto scrollbar-thin scrollbar-thumb-muted scrollbar-track-transparent">
          {messages.length === 0 ? (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.4 }}
              className="flex h-full items-center justify-center text-center"
            >
              <div className="max-w-md">
                <h2 className="text-2xl font-bold text-foreground mb-2">
                  Welcome to AI Chatbot
                </h2>
                <p className="text-muted-foreground">
                  Start a conversation by typing a message below. I'll remember
                  everything we discuss in this session.
                </p>
              </div>
            </motion.div>
          ) : (
            <MessageList messages={messages} />
          )}

          {/* Scroll anchor */}
          <div ref={messagesEndRef} data-scroll-anchor className="h-4" />
        </div>
      </div>

      {/* Input Area */}
      <MessageInput isLoading={isLoading} />
    </motion.div>
  );
}
