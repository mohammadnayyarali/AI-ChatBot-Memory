"use client";

/**
 * Chat Header Component
 *
 * Purpose: Display header with title, status, and actions
 * Features:
 * - Title and version
 * - System status indicator
 * - Reset conversation button
 * - Dark mode toggle (bonus)
 */

import { useState } from "react";
import { useChatActions, useChat } from "@/hooks";
import { motion } from "framer-motion";
import { Button } from "./ui";
import { RotateCcw, Moon, Sun } from "lucide-react";

export default function ChatHeader() {
  const [isResetting, setIsResetting] = useState(false);
  const [isDark, setIsDark] = useState(false);
  const { resetConversation } = useChatActions();
  const { conversationLength } = useChat();

  const handleReset = async () => {
    if (
      !confirm("Are you sure you want to clear this conversation? This cannot be undone.")
    ) {
      return;
    }

    try {
      setIsResetting(true);
      await resetConversation();
    } catch (error) {
      console.error("Failed to reset:", error);
    } finally {
      setIsResetting(false);
    }
  };

  const toggleDarkMode = () => {
    setIsDark(!isDark);
    if (typeof document !== "undefined") {
      document.documentElement.classList.toggle("dark");
    }
  };

  return (
    <motion.header
      initial={{ opacity: 0, y: -20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      className="border-b border-border bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60"
    >
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-3 sm:py-4 flex items-center justify-between">
        {/* Logo/Title */}
        <div className="flex items-center gap-3">
          <motion.div
            animate={{ rotate: 360 }}
            transition={{ duration: 20, repeat: Infinity, ease: "linear" }}
            className="w-8 h-8 rounded-lg bg-primary text-primary-foreground flex items-center justify-center font-bold"
          >
            AI
          </motion.div>

          <div>
            <h1 className="text-lg sm:text-xl font-bold text-foreground">
              AI Chatbot
            </h1>
            <p className="text-xs text-muted-foreground">
              {conversationLength > 0 ? (
                <>
                  Conversation:{" "}
                  <span className="font-semibold">{conversationLength}</span>{" "}
                  messages
                </>
              ) : (
                "Start a conversation"
              )}
            </p>
          </div>
        </div>

        {/* Actions */}
        <div className="flex items-center gap-2">
          {/* Dark mode toggle */}
          <Button
            variant="ghost"
            size="sm"
            onClick={toggleDarkMode}
            className="p-2"
            title="Toggle dark mode"
          >
            {isDark ? (
              <Sun className="h-4 w-4" />
            ) : (
              <Moon className="h-4 w-4" />
            )}
          </Button>

          {/* Reset button */}
          <Button
            variant="outline"
            onClick={handleReset}
            disabled={isResetting || conversationLength === 0}
            className="gap-2 text-xs sm:text-sm"
          >
            {isResetting ? (
              <>
                <span className="inline-block animate-spin">⟳</span>
                Resetting...
              </>
            ) : (
              <>
                <RotateCcw className="h-4 w-4" />
                <span className="hidden sm:inline">Clear</span>
              </>
            )}
          </Button>
        </div>
      </div>
    </motion.header>
  );
}
