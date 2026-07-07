import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "AI Chatbot - Conversation with Memory",
  description:
    "An advanced AI chatbot powered by OpenAI with conversation memory and context awareness.",
  keywords: ["AI", "Chatbot", "OpenAI", "Conversation", "Memory"],
  authors: [{ name: "DecodeLabs" }],
  viewport: {
    width: "device-width",
    initialScale: 1,
    maximumScale: 5,
  },
  robots: "index, follow",
  openGraph: {
    title: "AI Chatbot",
    description: "Advanced AI chatbot with memory",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        <meta
          name="theme-color"
          content="#000000"
          media="(prefers-color-scheme: dark)"
        />
        <meta
          name="theme-color"
          content="#ffffff"
          media="(prefers-color-scheme: light)"
        />
      </head>
      <body className={inter.className}>{children}</body>
    </html>
  );
}
