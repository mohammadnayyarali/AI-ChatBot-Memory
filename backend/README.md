# Backend Documentation

## Overview

The backend is a FastAPI application that manages conversation with OpenAI while maintaining conversation memory.

## Features

- **FastAPI Web Framework**: High-performance async Python framework
- **OpenAI Integration**: Seamless integration with OpenAI API
- **Conversation Memory**: Maintains full conversation context
- **Token Management**: Smart token counting prevents context overflow
- **Type Safety**: Complete type hints with Pydantic validation
- **Comprehensive Logging**: Structured logging for debugging
- **Health Checks**: Readiness probes for deployment

## Architecture

### Services

#### MemoryService
Manages conversation history and context.

```python
memory = MemoryService()
memory.add_user_message("Hello")
memory.add_assistant_message("Hi there!")
messages = memory.get_openai_messages()  # Get context for API
```

#### OpenAIService
Handles communication with OpenAI API.

```python
openai = OpenAIService()
response = openai.send_message(messages)
```

#### ChatService
Orchestrates the complete chat flow.

```python
chat = ChatService()
response = await chat.process_message("What is AI?")
```

## Quick Start

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Create .env
cp .env.example .env
# Edit .env with your OpenAI API key

# Run server
python -m uvicorn app.main:app --reload
```

## Configuration

All configuration is in `app/config/settings.py` and `.env`:

```env
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
MAX_CONTEXT_TOKENS=4000
```

## API Endpoints

- `POST /api/chat` - Send message
- `GET /api/chat-history` - Get conversation history
- `POST /api/reset-memory` - Clear conversation
- `GET /api/system-status` - Get system health
- `GET /health` - Health check

See [API.md](../docs/API.md) for detailed documentation.

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov

# Run specific test
pytest tests/test_chatbot.py::TestMemoryService
```

## Deployment

### Docker

```bash
docker build -t chatbot-backend -f docker/Dockerfile.backend .
docker run -p 8000:8000 \
  -e OPENAI_API_KEY=sk-... \
  chatbot-backend
```

### Render

1. Push code to GitHub
2. Create new Web Service on Render
3. Set environment variables
4. Deploy

See [DEPLOYMENT.md](../docs/DEPLOYMENT.md) for full instructions.

## Environment Variables

```env
# Required
OPENAI_API_KEY=sk-...

# Optional (defaults shown)
OPENAI_MODEL=gpt-4o-mini
OPENAI_MAX_TOKENS=2048
OPENAI_TEMPERATURE=0.7
MAX_CONTEXT_TOKENS=4000
LOG_LEVEL=INFO
DEBUG=False
```

## Logging

Logs are output to stdout with timestamp and level:

```
2024-01-01 12:00:00 - app.services.chat_service - INFO - Processing message
2024-01-01 12:00:01 - app.services.openai_service - INFO - Tokens used - Prompt: 45, Completion: 120
```

Enable debug logging:

```env
LOG_LEVEL=DEBUG
```

## Error Handling

Errors return user-friendly messages:

```json
{
  "detail": "User-friendly error message"
}
```

Common errors:
- `400` - Invalid input
- `401` - Invalid API key
- `429` - Rate limited
- `500` - Server error

## Performance

Response time typically:
- Simple queries: 1-3 seconds
- Complex queries: 3-10 seconds
- Very long conversations: May be slower

Optimization tips:
- Reduce `MAX_CONTEXT_TOKENS`
- Reset conversation periodically
- Use faster OpenAI model (gpt-3.5-turbo)

## Troubleshooting

See [TROUBLESHOOTING.md](../docs/TROUBLESHOOTING.md) for common issues.

### Common Issues

**API Key Error**
```bash
# Verify key is set
echo $OPENAI_API_KEY

# Get new key from https://platform.openai.com
```

**Port in Use**
```bash
# Find and kill process
lsof -ti:8000 | xargs kill -9

# Or use different port
uvicorn app.main:app --port 8001
```

**Memory Growing Too Fast**
```env
# Reduce token limit
MAX_CONTEXT_TOKENS=2000

# Or reduce max messages
MAX_MEMORY_MESSAGES=50
```

## Development

### Project Structure

```
backend/
├── app/
│   ├── main.py           # FastAPI app entry point
│   ├── api/              # Route handlers
│   ├── services/         # Business logic
│   ├── models/           # Data models
│   ├── schemas/          # Pydantic validators
│   ├── config/           # Configuration
│   └── utils/            # Utilities
├── tests/                # Test suite
├── requirements.txt      # Dependencies
└── .env.example         # Env template
```

### Code Style

- Type hints required
- Docstrings for public methods
- 2-space indentation
- Black formatting (optional)

### Adding New Endpoints

1. Create route in `app/api/`
2. Add request/response schemas in `app/schemas/`
3. Add service method if needed
4. Add tests in `tests/`
5. Update API documentation

Example:

```python
@router.get("/api/new-endpoint")
async def new_endpoint():
    """
    Get some data.
    
    Returns:
        Dictionary with data
    """
    return {"data": "value"}
```

## Monitoring

For production deployment, monitor:

- **Response Times**: `/api/chat` should be <10s
- **Error Rate**: Should be <1%
- **Token Usage**: Monitor to control costs
- **Memory**: Should be stable
- **API Key**: Verify still valid

## Contributing

1. Create feature branch
2. Write tests
3. Update documentation
4. Submit pull request

## Support

- [API Documentation](../docs/API.md)
- [Architecture Guide](../docs/ARCHITECTURE.md)
- [Troubleshooting](../docs/TROUBLESHOOTING.md)
