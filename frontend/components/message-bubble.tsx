"use client";

/**
 * Message Bubble Component
 *
 * Purpose: Individual message display with markdown and code highlighting
 * Features:
 * - Markdown rendering
 * - Code syntax highlighting
 * - Copy code button
 * - Proper styling
 */

import { memo } from "react";
import { Message } from "@/types";
import { cn } from "@/lib/utils";
import { motion } from "framer-motion";

interface MessageBubbleProps {
  message: Message;
  isLast?: boolean;
}

const MessageBubble = memo(function MessageBubble({
  message,
  isLast = false,
}: MessageBubbleProps) {
  const isUser = message.role === "user";

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.2 }}
      className={cn(
        "rounded-lg px-4 py-3 text-sm leading-relaxed break-words",
        isUser
          ? "bg-primary text-primary-foreground rounded-br-none"
          : "bg-card border border-border text-foreground rounded-bl-none"
      )}
    >
      {/* Render content - simple text with basic markdown support */}
      <div className="whitespace-pre-wrap">
        {/* Handle code blocks */}
        {message.content.includes("```") ? (
          <RenderMarkdown content={message.content} />
        ) : (
          message.content
        )}
      </div>

      {/* Loading indicator for last message if still loading */}
      {isLast && !isUser && (
        <motion.div
          animate={{ opacity: [0.5, 1, 0.5] }}
          transition={{ duration: 1.5, repeat: Infinity }}
          className="mt-2 text-xs opacity-60"
        >
          ▌
        </motion.div>
      )}
    </motion.div>
  );
});

/**
 * Simple markdown renderer for code blocks
 */
function RenderMarkdown({ content }: { content: string }) {
  const parts = content.split(/(```[\s\S]*?```)/g);

  return (
    <>
      {parts.map((part, index) => {
        if (part.startsWith("```")) {
          const code = part
            .replace(/^```\w*\n/, "")
            .replace(/\n```$/, "")
            .trim();
          return (
            <div
              key={index}
              className="bg-muted rounded my-2 overflow-x-auto"
            >
              <div className="flex items-center justify-between p-3 border-b border-border">
                <span className="text-xs text-muted-foreground">Code</span>
                <button
                  onClick={() => navigator.clipboard.writeText(code)}
                  className="text-xs px-2 py-1 rounded hover:bg-foreground/10 transition-colors"
                  title="Copy code"
                >
                  Copy
                </button>
              </div>
              <pre className="p-3 text-xs overflow-x-auto">
                <code>{code}</code>
              </pre>
            </div>
          );
        } else if (part.trim()) {
          return <div key={index}>{part}</div>;
        }
        return null;
      })}
    </>
  );
}

export default MessageBubble;
