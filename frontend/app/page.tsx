"use client";

import { useEffect } from "react";
import { useChatStore } from "@/store/chat-store";
import ChatInterface from "@/components/chat-interface";

export default function Home() {
  const initializeStore = useChatStore((state) => state.initialize);

  useEffect(() => {
    // Initialize chat store on component mount
    initializeStore();
  }, [initializeStore]);

  return (
    <main className="h-screen w-full bg-background">
      <ChatInterface />
    </main>
  );
}
