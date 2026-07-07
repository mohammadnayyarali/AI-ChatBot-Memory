"use client";

/**
 * Error Display Component
 *
 * Purpose: Show error messages to user
 * Features:
 * - Error alert styling
 * - Dismissible
 * - Auto-hide option
 */

import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { X, AlertCircle } from "lucide-react";

interface ErrorDisplayProps {
  error: string;
  onDismiss?: () => void;
  autoHideDuration?: number;
}

export default function ErrorDisplay({
  error,
  onDismiss,
  autoHideDuration = 8000,
}: ErrorDisplayProps) {
  const [isVisible, setIsVisible] = useState(true);

  useEffect(() => {
    if (autoHideDuration && autoHideDuration > 0) {
      const timer = setTimeout(() => {
        setIsVisible(false);
        onDismiss?.();
      }, autoHideDuration);

      return () => clearTimeout(timer);
    }
  }, [autoHideDuration, onDismiss]);

  const handleDismiss = () => {
    setIsVisible(false);
    onDismiss?.();
  };

  return (
    <AnimatePresence>
      {isVisible && (
        <motion.div
          initial={{ opacity: 0, y: -10 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -10 }}
          transition={{ duration: 0.2 }}
          className="bg-destructive/10 border-t border-destructive/30 text-destructive px-4 py-3 flex items-start gap-3"
        >
          <AlertCircle className="h-5 w-5 flex-shrink-0 mt-0.5" />
          <div className="flex-1 min-w-0">
            <p className="text-sm font-medium">{error}</p>
          </div>
          <button
            onClick={handleDismiss}
            className="flex-shrink-0 text-destructive/70 hover:text-destructive transition-colors"
            title="Dismiss error"
          >
            <X className="h-4 w-4" />
          </button>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
