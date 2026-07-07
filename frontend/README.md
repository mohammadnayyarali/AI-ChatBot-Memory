# Frontend Documentation

## Overview

A modern, responsive Next.js chatbot interface with real-time messaging, conversation memory, and beautiful animations.

## Features

- **Modern UI**: Professional interface inspired by ChatGPT
- **Responsive Design**: Works on all devices
- **Dark/Light Mode**: Theme toggle
- **Real-time Chat**: Instant message processing
- **State Management**: Zustand for global state
- **Type Safe**: Full TypeScript support
- **Accessible**: Semantic HTML and ARIA labels
- **Animated**: Framer Motion for smooth transitions

## Architecture

### Directory Structure

```
frontend/
├── app/                    # Next.js App Router
│   ├── layout.tsx         # Root layout
│   ├── page.tsx           # Home page
│   └── globals.css        # Global styles
├── components/            # React components
│   ├── chat-interface.tsx # Main chat component
│   ├── message-list.tsx   # Message list
│   ├── message-bubble.tsx # Individual message
│   ├── message-input.tsx  # Input box
│   ├── chat-header.tsx    # Header
│   ├── error-display.tsx  # Error banner
│   └── ui.tsx             # UI primitives
├── store/                 # Zustand stores
│   └── chat-store.ts      # Chat state management
├── services/              # API services
│   └── api.ts             # API client
├── hooks/                 # Custom hooks
│   └── index.ts           # useChat, useSendMessage, etc.
├── lib/                   # Utilities
│   ├── config.ts          # Configuration
│   └── utils.ts           # Helper functions
├── types/                 # TypeScript types
│   └── index.ts           # Type definitions
└── public/                # Static assets
```

## Quick Start

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local
cp .env.example .env.local

# Run development server
npm run dev
```

Visit http://localhost:3000

## Configuration

### Environment Variables

```env
# .env.local
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_API_TIMEOUT=30000
NEXT_PUBLIC_DEBUG=false
```

## State Management

Uses Zustand for global state:

```typescript
import { useChatStore } from '@/store/chat-store'

// In component
const messages = useChatStore((state) => state.messages)
const sendMessage = useChatStore((state) => state.sendMessage)
```

## Custom Hooks

### useChat

Get chat state:

```typescript
const { messages, isLoading, error, conversationLength } = useChat()
```

### useSendMessage

Send messages:

```typescript
const { sendMessage } = useSendMessage()
await sendMessage("Hello!")
```

### useChatActions

Chat actions:

```typescript
const { resetConversation, loadHistory, clearError } = useChatActions()
await resetConversation()
```

## API Integration

The `api` service handles all backend communication:

```typescript
import { api } from '@/services/api'

// Send message
const response = await api.sendMessage("Hello")

// Get history
const history = await api.getHistory()

// Reset memory
await api.resetMemory()

// Check status
const status = await api.getSystemStatus()
```

Error handling is built-in with user-friendly messages.

## Components

### ChatInterface

Main component that combines all parts:

```typescript
<ChatInterface />
```

### MessageList

Displays messages with grouping and timestamps:

```typescript
<MessageList messages={messages} />
```

### MessageBubble

Individual message with markdown support:

```typescript
<MessageBubble message={message} isLast={true} />
```

### MessageInput

Input box with send button:

```typescript
<MessageInput isLoading={false} />
```

### ChatHeader

Title, status, and actions:

```typescript
<ChatHeader />
```

### ErrorDisplay

Error notification banner:

```typescript
<ErrorDisplay error={error} onDismiss={clearError} />
```

## Styling

Uses Tailwind CSS with custom extensions:

```typescript
// Global styles in app/globals.css
// Custom colors, animations, and components

// Use class names
<div className="bg-primary text-primary-foreground rounded-lg">
```

### Dark Mode

Built-in with CSS variables:

```typescript
// Automatically applies to .dark class
// Toggle with JavaScript
document.documentElement.classList.toggle('dark')
```

## Development

### Building

```bash
# Development build
npm run dev

# Production build
npm run build

# Start production server
npm start
```

### Type Checking

```bash
npm run type-check
```

### Linting

```bash
npm run lint
```

### Code Formatting

```bash
npm run format
```

## Performance

### Optimizations

- Code splitting (automatic with Next.js)
- Image optimization
- CSS-in-JS with Tailwind
- Lazy component loading
- Memoized components

### Measuring Performance

```bash
# Measure build time
npm run build

# Check bundle size
npm run analyze  # (if configured)
```

## Testing

```bash
# Run tests (if configured)
npm test

# Watch mode
npm test -- --watch
```

## Deployment

### Docker

```bash
docker build -t chatbot-frontend -f docker/Dockerfile.frontend .
docker run -p 3000:3000 \
  -e NEXT_PUBLIC_API_URL=http://localhost:8000 \
  chatbot-frontend
```

### Vercel

1. Push to GitHub
2. Import to Vercel
3. Set environment variables
4. Deploy

### Render

See [DEPLOYMENT.md](../docs/DEPLOYMENT.md)

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Accessibility

- Semantic HTML
- ARIA labels
- Keyboard navigation
- Color contrast compliance

## Troubleshooting

### API Connection Error

```bash
# Check backend is running
curl http://localhost:8000/health

# Check API URL
echo $NEXT_PUBLIC_API_URL
```

### Build Fails

```bash
# Clear cache
rm -rf .next node_modules
npm install
npm run build
```

### Page Blank

```bash
# Check browser console (F12)
# Look for JavaScript errors

# Check network tab
# Verify API is accessible
```

See [TROUBLESHOOTING.md](../docs/TROUBLESHOOTING.md) for more issues.

## Contributing

1. Follow existing code style
2. Add TypeScript types
3. Test changes locally
4. Submit pull request

## Support

- [API Documentation](../docs/API.md)
- [Architecture Guide](../docs/ARCHITECTURE.md)
- [Troubleshooting](../docs/TROUBLESHOOTING.md)
