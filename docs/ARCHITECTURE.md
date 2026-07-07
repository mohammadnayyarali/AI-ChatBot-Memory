# Architecture Guide

## System Architecture

```
┌─────────────────┐
│  User Browser   │
│   (Frontend)    │
└────────┬────────┘
         │ HTTP/WebSocket
         │
         ▼
┌─────────────────────────────┐
│  Next.js Frontend (Port 3000)│
│  ├── React Components        │
│  ├── Zustand Store           │
│  ├── Framer Motion           │
│  └── Tailwind CSS            │
└────────┬────────────────────┘
         │ REST API
         │
         ▼
┌─────────────────────────────┐
│  FastAPI Backend (Port 8000) │
│  ├── Chat Service            │
│  ├── Memory Service          │
│  ├── OpenAI Service          │
│  └── Token Counter           │
└────────┬────────────────────┘
         │ REST API
         │
         ▼
    ┌────────┐
    │ OpenAI │
    │  API   │
    └────────┘
```

## Component Architecture

### Frontend Architecture

```
ChatInterface (Root)
├── ChatHeader
│   ├── Title/Logo
│   ├── Status Indicator
│   └── Actions (Reset, Dark Mode)
├── MessageList
│   └── MessageBubble (x many)
│       ├── Avatar
│       ├── Message Content
│       └── Timestamp
├── MessageInput
│   ├── Textarea
│   ├── Character Counter
│   └── Send Button
└── ErrorDisplay
    ├── Error Icon
    ├── Error Message
    └── Dismiss Button

Store (Zustand)
├── messages: Message[]
├── isLoading: boolean
├── error: string | null
├── Actions
│   ├── addMessage()
│   ├── sendMessage()
│   ├── resetConversation()
│   ├── loadHistory()
│   └── clearError()
```

### Backend Architecture

```
FastAPI Application
├── Health Routes
│   ├── GET /health
│   └── GET /ready
│
├── Chat Routes
│   ├── POST /api/chat
│   ├── POST /api/reset-memory
│   ├── GET /api/chat-history
│   └── GET /api/system-status
│
├── Services
│   ├── ChatService
│   │   └── process_message()
│   ├── MemoryService
│   │   ├── add_user_message()
│   │   ├── add_assistant_message()
│   │   ├── get_openai_messages()
│   │   └── reset_memory()
│   ├── OpenAIService
│   │   └── send_message()
│   └── TokenCounter
│       ├── count_tokens()
│       └── truncate_messages()
│
└── Middleware
    ├── CORS
    ├── Error Handling
    └── Request Logging
```

## Message Flow

### Sending a Message

```
User Enters Message
        │
        ▼
Add to Local UI (Optimistic)
        │
        ▼
POST /api/chat
        │
        ▼
Backend:
  1. Validate message
  2. Add to memory (user message)
  3. Get context from memory
  4. Check tokens
  5. Send to OpenAI
  6. Add response to memory
        │
        ▼
Response with AI message
        │
        ▼
Update UI with actual response
        │
        ▼
Scroll to bottom
```

## Memory System Architecture

### Data Structure

```
MemoryService
├── messages: List[Message]
│   ├── [0] System Message (always preserved)
│   ├── [1] User Message 1
│   ├── [2] Assistant Message 1
│   ├── [3] User Message 2
│   └── [n] Assistant Message n
│
├── Methods
│   ├── add_user_message(content)
│   ├── add_assistant_message(content)
│   ├── get_openai_messages()
│   ├── reset_memory()
│   └── export_history()
│
└── Token Management
    ├── Estimate token count
    ├── Check against limit
    └── Truncate if needed
```

### Token Counting Algorithm

```
Total Tokens = System Overhead (4) + Sum(Message Tokens)

Message Tokens = Message Overhead (4) + Word Count * 1.3

Truncation Strategy:
- Always keep system message
- Keep most recent messages
- Remove oldest messages first
- Preserve conversation continuity
```

## Error Handling

### Backend Error Handling

```
HTTP Request
    │
    ▼
Request Validation (Pydantic)
    │
    ├─ Invalid? ─► 400 Bad Request
    │
    ▼
Service Processing
    │
    ├─ Invalid API Key? ─► 401 Unauthorized
    ├─ Rate Limited? ─► 429 Too Many Requests
    ├─ Server Error? ─► 500 Internal Server Error
    │
    ▼
Response Success ─► 200 OK
```

### Frontend Error Handling

```
API Call
    │
    ├─ Network Error ─► "No response from server"
    ├─ Validation Error ─► Show field errors
    ├─ Auth Error ─► "Invalid API configuration"
    ├─ Rate Limit ─► "Please wait a moment"
    ├─ Server Error ─► "Server error occurred"
    │
    ▼
Display Error Banner
    │
    ▼
Auto-hide after 8 seconds
```

## Concurrency & State Management

### Frontend State Flow

```
Zustand Store (Global State)
    │
    ├─ messages: Message[]
    ├─ isLoading: boolean
    ├─ error: string | null
    └─ conversationLength: number
    
Components Subscribe to Changes
    ├─ ChatInterface (re-renders)
    ├─ MessageList (updates)
    ├─ MessageInput (disables while loading)
    └─ ChatHeader (shows count)
```

### Backend Concurrency

```
FastAPI (Async)
    │
    ├─ Multiple requests handled concurrently
    ├─ Each request is isolated
    ├─ MemoryService (session scoped)
    │   └─ Single conversation memory per app instance
    └─ OpenAI Service (async calls)
```

## Deployment Architecture

### Docker Compose

```
Host Machine
├─ Port 3000 ─────┐
│                 ▼
│            Frontend Container
│            (Node.js, Next.js)
│
└─ Port 8000 ─────┐
                  ▼
            Backend Container
            (Python, FastAPI)
                  │
                  ▼
            OpenAI API (Internet)
```

## Scalability Considerations

### Current Design (Single Instance)

- ✅ Session-based memory (per user session)
- ✅ Suitable for single-user deployment
- ✅ No database required
- ✅ Fast response times

### For Multi-User Deployment

Consider:
- Add session/user management
- Use database (PostgreSQL, MongoDB)
- Implement persistent user sessions
- Add authentication (OAuth, JWT)
- Use Redis for session storage
- Implement request queuing
- Add horizontal scaling with load balancer

## Security Architecture

### Frontend Security

- XSS Protection (React escaping)
- CORS configuration (restricted origins)
- Environment variable isolation
- No sensitive data in logs

### Backend Security

- Input validation (Pydantic)
- Rate limiting (implement if needed)
- Error message sanitization
- API key protection
- CORS middleware
- Request timeout handling

## Performance Optimization

### Frontend

- Code splitting (Next.js automatic)
- Image optimization
- CSS-in-JS with Tailwind
- Lazy component loading
- Message list virtualization (if needed)

### Backend

- Async operations (FastAPI)
- Token counting optimization
- Connection pooling (if database added)
- Caching (if needed)
- Request timeout management

## Testing Architecture

```
Unit Tests
├─ Message model tests
├─ TokenCounter tests
├─ Schema validation tests
└─ Service method tests

Integration Tests
├─ API endpoint tests
├─ Memory persistence tests
├─ OpenAI integration tests
└─ Error handling tests

E2E Tests (Optional)
├─ Full conversation flow
├─ Error scenarios
└─ UI interactions
```

## Monitoring & Observability

### Logging

- Application logs (INFO, WARNING, ERROR)
- API request logs
- Error stack traces
- Token usage logs

### Health Checks

- `/health` - Basic health check
- `/ready` - Readiness probe
- Liveness checks in containers

### Metrics (Future)

- Message count
- Token usage
- Response times
- Error rates
- API call costs

---

For detailed API documentation, see [API.md](API.md)
