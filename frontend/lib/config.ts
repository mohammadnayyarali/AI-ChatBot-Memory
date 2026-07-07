/**
 * Environment configuration for frontend
 */

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
const API_TIMEOUT = parseInt(
  process.env.NEXT_PUBLIC_API_TIMEOUT || "30000",
  10
);
const DEBUG = process.env.NEXT_PUBLIC_DEBUG === "true";

export const config = {
  api: {
    baseUrl: API_BASE_URL,
    timeout: API_TIMEOUT,
  },
  debug: DEBUG,
  app: {
    name: "AI Chatbot",
    version: "1.0.0",
  },
};

export default config;
