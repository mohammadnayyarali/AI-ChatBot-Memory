"use client";

/**
 * Message List Component
 *
 * Purpose: Display conversation messages
 * Features:
 * - Grouped message display
 * - Timestamps
 * - Proper styling for user/assistant messages
 * - Markdown rendering for assistant responses
 */

import { motion } from "framer-motion";
import { Message } from "@/types";
import MessageBubble from "./message-bubble";
import { formatTime } from "@/lib/utils";

interface MessageListProps {
  messages: Message[];
}

export default function MessageList({ messages }: MessageListProps) {
  // Filter out system messages from display
  const displayMessages = messages.filter((m) => m.role !== "system");

  // Group consecutive messages from same sender
  const groupedMessages = displayMessages.reduce(
    (acc: (Message | Message[])[], msg, index) => {
      const prevMsg = displayMessages[index - 1];

      if (prevMsg && prevMsg.role === msg.role) {
        // Group with previous message
        const lastGroup = acc[acc.length - 1];
        if (Array.isArray(lastGroup)) {
          lastGroup.push(msg);
        } else {
          acc[acc.length - 1] = [lastGroup, msg];
        }
      } else {
        // Start new group
        acc.push(msg);
      }

      return acc;
    },
    []
  );

  return (
    <div className="space-y-4 p-4 sm:p-6 lg:p-8">
      {groupedMessages.map((group, groupIndex) => {
        const msgs = Array.isArray(group) ? group : [group];
        const firstMsg = msgs[0];

        return (
          <motion.div
            key={`group_${groupIndex}`}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{
              duration: 0.3,
              delay: groupIndex * 0.05,
            }}
            className={`flex gap-2 ${
              firstMsg.role === "user" ? "flex-row-reverse" : "flex-row"
            }`}
          >
            {/* Avatar/Indicator */}
            <div
              className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold ${
                firstMsg.role === "user"
                  ? "bg-primary text-primary-foreground"
                  : "bg-muted text-muted-foreground border border-border"
              }`}
            >
              {firstMsg.role === "user" ? "U" : "AI"}
            </div>

            {/* Messages */}
            <div
              className={`flex flex-col gap-2 max-w-xs sm:max-w-sm lg:max-w-md ${
                firstMsg.role === "user" ? "items-end" : "items-start"
              }`}
            >
              {msgs.map((msg, msgIndex) => (
                <div key={msg.id} className="w-full">
                  <MessageBubble
                    message={msg}
                    isLast={msgIndex === msgs.length - 1}
                  />
                </div>
              ))}

              {/* Timestamp for last message in group */}
              {msgs.length > 0 && (
                <span className="text-xs text-muted-foreground px-2">
                  {formatTime(new Date(msgs[msgs.length - 1].timestamp))}
                </span>
              )}
            </div>
          </motion.div>
        );
      })}
    </div>
  );
}
