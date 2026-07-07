# AI Chatbot with Memory - Complete Documentation

A production-ready AI chatbot application powered by OpenAI with conversation memory, context awareness, and a beautiful modern interface.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Development](#development)
- [Deployment](#deployment)
- [API Documentation](#api-documentation)
- [Memory System](#memory-system)
- [Troubleshooting](#troubleshooting)

## ✨ Features

### Core Features
- **Conversation Memory**: Maintains complete conversation history during the session
- **Context-Aware Responses**: Sends full context to OpenAI for intelligent responses
- **Real-Time Chat**: Instant message processing and response generation
- **Memory Management**: Reset conversation, clear history
- **Error Handling**: Graceful error management with user-friendly messages

### Frontend Features
- **Modern UI**: Professional interface inspired by ChatGPT and Gemini
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Dark/Light Mode**: Theme toggle for user preference
- **Smooth Animations**: Framer Motion for polished transitions
- **Message Timestamps**: Know when each message was sent
- **Code Highlighting**: Beautiful code block rendering with copy functionality
- **Auto-scroll**: Automatic scrolling to latest messages
- **Loading States**: Clear visual feedback during message processing

### Backend Features
- **FastAPI**: High-performance async Python framework
- **Token Management**: Smart token counting to prevent context overflow
- **Type Safety**: Full TypeScript/Python type hints
- **Comprehensive Logging**: Detailed logs for debugging
- **Health Checks**: Readiness probes for deployment
- **CORS Support**: Cross-origin requests handled
- **Request Validation**: Pydantic validation for all inputs

## 🛠 Tech Stack

### Backend
- **Python 3.12+**
- **FastAPI** - Web framework
- **OpenAI SDK** - API integration
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server
- **Pytest** - Testing framework

### Frontend
- **Next.js 15+** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **ShadCN UI** - Component library
- **Zustand** - State management
- **Framer Motion** - Animations
- **Axios** - HTTP client

### Infrastructure
- **Docker** - Containerization
- **Docker Compose** - Orchestration
- **Render** - Deployment platform

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- OpenAI API Key
- Git

### Option 1: Docker (Recommended)

```bash
# Clone repository
git clone <repository-url>
cd chatbot-ai

# Copy environment file
cp .env.example .env

# Edit .env and add your OpenAI API key
nano .env

# Run with Docker Compose
docker-compose up -d

# Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Option 2: Local Development

**Backend:**
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your OpenAI API key

# Run server
python -m uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend

# Install dependencies
npm install

# Create .env.local
cp .env.example .env.local
# Update NEXT_PUBLIC_API_URL if backend is not on localhost:8000

# Run development server
npm run dev
```

## 📁 Project Structure

```
chatbot-ai/
├── backend/
│   ├── app/
│   │   ├── api/              # API routes
│   │   │   ├── chat.py      # Chat endpoints
│   │   │   └── health.py    # Health checks
│   │   ├── services/         # Business logic
│   │   │   ├── chat_service.py      # Chat orchestration
│   │   │   ├── memory_service.py    # Conversation memory
│   │   │   └── openai_service.py    # OpenAI integration
│   │   ├── models/           # Data models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── config/           # Configuration
│   │   ├── utils/            # Utilities
│   │   └── main.py          # FastAPI app
│   ├── tests/                # Test suite
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── frontend/
│   ├── app/                  # Next.js app directory
│   │   ├── layout.tsx       # Root layout
│   │   ├── page.tsx         # Home page
│   │   └── globals.css      # Global styles
│   ├── components/           # React components
│   │   ├── chat-interface.tsx
│   │   ├── message-list.tsx
│   │   ├── message-bubble.tsx
│   │   ├── message-input.tsx
│   │   ├── chat-header.tsx
│   │   ├── error-display.tsx
│   │   └── ui.tsx           # UI primitives
│   ├── hooks/                # Custom React hooks
│   ├── store/                # Zustand stores
│   ├── services/             # API services
│   ├── lib/                  # Utilities
│   ├── types/                # TypeScript types
│   ├── public/               # Static assets
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   ├── next.config.js
│   ├── .env.example
│   └── README.md
│
├── docker/
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   ├── .dockerignore-backend
│   ├── .dockerignore-frontend
│   └── start.sh
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── API.md
│   ├── DEPLOYMENT.md
│   └── TROUBLESHOOTING.md
│
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## 💻 Development

### Running Tests

```bash
cd backend

# Run all tests
pytest

# Run with coverage
pytest --cov

# Run specific test file
pytest tests/test_chatbot.py

# Run with verbose output
pytest -v
```

### Code Quality

```bash
# Backend
cd backend
python -m pylint app/
python -m mypy app/

# Frontend
cd frontend
npm run lint
npm run type-check
```

### API Documentation

While the server is running:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 🌐 Deployment

### Docker Deployment

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Render Deployment

See [DEPLOYMENT.md](docs/DEPLOYMENT.md) for detailed instructions.

### Environment Variables

Create `.env` file with:

```env
# OpenAI
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini

# Optional overrides
MAX_MEMORY_MESSAGES=100
MAX_CONTEXT_TOKENS=4000
```

## 💾 Memory System

The memory system is the core feature of this chatbot.

### How It Works

1. **User sends message** → Added to conversation history
2. **Complete context sent** → Full message history to OpenAI
3. **AI generates response** → Based on complete context
4. **Response added to memory** → Stored for future context
5. **Next turn** → All previous messages inform the response

### Token Management

- Automatic token counting prevents context overflow
- Oldest messages removed intelligently when limit reached
- System message always preserved
- Recent messages prioritized

### Memory Reset

```
POST /api/reset-memory
```

Clears all messages except the system prompt.

## 📡 API Documentation

### Chat Endpoint

```
POST /api/chat
Content-Type: application/json

{
  "message": "What is machine learning?"
}

Response:
{
  "user_message": "What is machine learning?",
  "assistant_message": "Machine learning is...",
  "conversation_length": 3,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Get History

```
GET /api/chat-history

Response:
{
  "messages": [
    {
      "role": "system",
      "content": "You are helpful...",
      "timestamp": "2024-01-01T12:00:00Z"
    },
    ...
  ],
  "total_messages": 5,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Reset Memory

```
POST /api/reset-memory

Response:
{
  "success": true,
  "message": "Memory reset successfully",
  "messages_cleared": 4,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### System Status

```
GET /api/system-status

Response:
{
  "status": "operational",
  "openai_connected": true,
  "conversation_active": true,
  "message_count": 5,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Health Check

```
GET /health
GET /ready
```

## 🐛 Troubleshooting

### Backend Issues

**Port already in use:**
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9
```

**Import errors:**
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

**OpenAI API errors:**
- Verify API key in `.env`
- Check OpenAI account has credits
- Verify model name is correct

### Frontend Issues

**API connection refused:**
- Check backend is running: `curl http://localhost:8000/health`
- Verify `NEXT_PUBLIC_API_URL` in `.env.local`

**Build errors:**
```bash
# Clear cache and reinstall
rm -rf node_modules .next
npm install
npm run build
```

### Docker Issues

**Container won't start:**
```bash
# Check logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Rebuild
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

**Permission denied:**
```bash
# On Linux/Mac
chmod +x docker/start.sh
```

## 📚 Additional Documentation

- [Architecture Guide](docs/ARCHITECTURE.md)
- [API Documentation](docs/API.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)

## 🤝 Contributing

1. Fork repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🙋 Support

For issues and questions:
1. Check [Troubleshooting](docs/TROUBLESHOOTING.md)
2. Review [API Documentation](docs/API.md)
3. Check GitHub Issues
4. Contact support

## ✅ Checklist for Deployment

- [ ] Clone repository
- [ ] Configure `.env` with OpenAI API key
- [ ] Run `docker-compose up -d`
- [ ] Access http://localhost:3000
- [ ] Send test message
- [ ] Verify memory persistence
- [ ] Test reset functionality
- [ ] Check API docs at http://localhost:8000/docs

---

**Built with ❤️ by DecodeLabs**

Made with Python, Next.js, and OpenAI
