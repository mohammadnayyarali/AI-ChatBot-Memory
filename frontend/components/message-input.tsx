"use client";

/**
 * Message Input Component
 *
 * Purpose: Handle user input and message submission
 * Features:
 * - Text input with auto-resize
 * - Send button
 * - Loading state
 * - Keyboard shortcuts (Enter to send)
 */

import { useState, useRef, useEffect } from "react";
import { useSendMessage } from "@/hooks";
import { motion } from "framer-motion";
import { Input, Button } from "./ui";
import { Send, Loader2 } from "lucide-react";

interface MessageInputProps {
  isLoading?: boolean;
}

export default function MessageInput({ isLoading = false }: MessageInputProps) {
  const [message, setMessage] = useState("");
  const textareaRef = useRef<HTMLTextAreaElement>(null);
  const { sendMessage } = useSendMessage();

  // Auto-resize textarea
  useEffect(() => {
    const textarea = textareaRef.current;
    if (textarea) {
      textarea.style.height = "auto";
      textarea.style.height = Math.min(textarea.scrollHeight, 120) + "px";
    }
  }, [message]);

  const handleSend = async () => {
    if (!message.trim() || isLoading) return;

    const success = await sendMessage(message.trim());
    if (success) {
      setMessage("");
      // Reset textarea height
      if (textareaRef.current) {
        textareaRef.current.style.height = "auto";
      }
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    // Send on Ctrl/Cmd + Enter
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      handleSend();
    }
    // Send on Enter (without Shift)
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      className="border-t border-border bg-background p-4 sm:p-6"
    >
      <div className="max-w-4xl mx-auto">
        <div className="flex gap-3">
          {/* Input area */}
          <div className="flex-1 flex flex-col gap-2">
            <textarea
              ref={textareaRef}
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Type your message... (Shift+Enter for new line)"
              disabled={isLoading}
              className="w-full px-4 py-2 rounded-lg border border-input bg-background text-foreground placeholder:text-muted-foreground focus:outline-none focus:ring-2 focus:ring-ring disabled:opacity-50 resize-none max-h-24"
              rows={1}
            />

            {/* Helper text */}
            <div className="flex items-center justify-between text-xs text-muted-foreground">
              <span>
                {message.length > 0 && (
                  <>Characters: {message.length}/4000</>
                )}
              </span>
              <span>Press Ctrl+Enter or click send to submit</span>
            </div>
          </div>

          {/* Send button */}
          <Button
            onClick={handleSend}
            disabled={!message.trim() || isLoading}
            className="self-end h-10 w-10 p-0 rounded-lg flex-shrink-0"
            title="Send message"
          >
            {isLoading ? (
              <Loader2 className="h-4 w-4 animate-spin" />
            ) : (
              <Send className="h-4 w-4" />
            )}
          </Button>
        </div>
      </div>
    </motion.div>
  );
}
