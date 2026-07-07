# API Documentation

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, no authentication is required. For production, consider adding:
- API keys
- JWT tokens
- OAuth 2.0

## Error Responses

All error responses follow this format:

```json
{
  "detail": "Error message",
  "errors": [
    {
      "field": "field_name",
      "message": "Validation error message",
      "type": "error_type"
    }
  ]
}
```

## Endpoints

### Health Checks

#### GET /health

Basic health check endpoint.

**Response:** `200 OK`

```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

#### GET /ready

Readiness check endpoint for deployment.

**Response:** `200 OK`

```json
{
  "status": "ready",
  "version": "1.0.0",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Chat Endpoints

#### POST /api/chat

Send a message to the chatbot.

**Request:**

```json
{
  "message": "What is machine learning?"
}
```

**Parameters:**
- `message` (string, required): User message (1-4000 characters)

**Response:** `200 OK`

```json
{
  "user_message": "What is machine learning?",
  "assistant_message": "Machine learning is a subset of artificial intelligence...",
  "conversation_length": 3,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

**Error Responses:**

- `400 Bad Request` - Invalid message (empty or too long)
- `401 Unauthorized` - Invalid OpenAI API key
- `429 Too Many Requests` - Rate limit exceeded
- `500 Internal Server Error` - Server error

**cURL Example:**

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, how are you?"}'
```

**Python Example:**

```python
import requests

response = requests.post(
    "http://localhost:8000/api/chat",
    json={"message": "Hello, how are you?"}
)

print(response.json())
```

**JavaScript Example:**

```javascript
const response = await fetch("http://localhost:8000/api/chat", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ message: "Hello, how are you?" })
});

const data = await response.json();
console.log(data);
```

#### GET /api/chat-history

Retrieve the complete conversation history.

**Response:** `200 OK`

```json
{
  "messages": [
    {
      "role": "system",
      "content": "You are a helpful AI assistant...",
      "timestamp": "2024-01-01T12:00:00Z"
    },
    {
      "role": "user",
      "content": "What is AI?",
      "timestamp": "2024-01-01T12:00:01Z"
    },
    {
      "role": "assistant",
      "content": "Artificial Intelligence is...",
      "timestamp": "2024-01-01T12:00:02Z"
    }
  ],
  "total_messages": 3,
  "timestamp": "2024-01-01T12:00:02Z"
}
```

**cURL Example:**

```bash
curl -X GET http://localhost:8000/api/chat-history
```

#### POST /api/reset-memory

Clear all conversation history except the system message.

**Response:** `200 OK`

```json
{
  "success": true,
  "message": "Conversation reset successfully",
  "messages_cleared": 10,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

**cURL Example:**

```bash
curl -X POST http://localhost:8000/api/reset-memory
```

#### GET /api/system-status

Get the system health and status information.

**Response:** `200 OK`

```json
{
  "status": "operational",
  "openai_connected": true,
  "conversation_active": true,
  "message_count": 5,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

**Status Values:**
- `operational` - All systems normal
- `degraded` - Partial functionality (e.g., OpenAI unreachable)
- `error` - Critical error

**cURL Example:**

```bash
curl -X GET http://localhost:8000/api/system-status
```

## Interactive API Documentation

### Swagger UI

Access interactive API documentation:

```
http://localhost:8000/docs
```

Features:
- Try out endpoints
- View request/response examples
- See parameter validation rules

### ReDoc

Alternative documentation UI:

```
http://localhost:8000/redoc
```

### OpenAPI JSON Schema

```
http://localhost:8000/openapi.json
```

## Rate Limiting

Currently not enforced, but recommended limits:
- 60 requests per minute per IP
- 10 concurrent requests

## Timeouts

- Request timeout: 60 seconds
- OpenAI API timeout: 60 seconds

## Message Format

### User Message

```json
{
  "role": "user",
  "content": "Your message here",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Assistant Message

```json
{
  "role": "assistant",
  "content": "Assistant response here",
  "timestamp": "2024-01-01T12:00:01Z"
}
```

### System Message

```json
{
  "role": "system",
  "content": "You are a helpful AI assistant...",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Bad Request |
| 401 | Unauthorized |
| 429 | Too Many Requests |
| 500 | Internal Server Error |

## Headers

**Request Headers:**

```
Content-Type: application/json
Accept: application/json
```

**Response Headers:**

```
Content-Type: application/json
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 59
X-RateLimit-Reset: 1640995200
```

## Webhooks (Future)

Future versions may include webhooks for:
- New message notifications
- Conversation completion
- Error notifications

## Versioning

Current version: `1.0.0`

API versioning strategy:
- Major version changes (breaking): `v2`, `v3`, etc.
- Current: Non-versioned path `/api/...`

Future: `/api/v1/chat`, `/api/v2/chat`, etc.

## Best Practices

### 1. Error Handling

```python
try:
    response = requests.post(
        "http://localhost:8000/api/chat",
        json={"message": "Hello"},
        timeout=30
    )
    response.raise_for_status()
    data = response.json()
except requests.exceptions.Timeout:
    print("Request timeout")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e.response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"Request error: {e}")
```

### 2. Handling Rate Limits

```python
import time

response = requests.post(...)
if response.status_code == 429:
    retry_after = int(response.headers.get("Retry-After", 60))
    time.sleep(retry_after)
    # Retry request
```

### 3. Connection Pooling

```python
import requests

session = requests.Session()
# Reuse session for multiple requests
response1 = session.post(...)
response2 = session.post(...)
```

### 4. Input Validation

```python
# Validate before sending
message = user_input.strip()
if not message:
    raise ValueError("Message cannot be empty")
if len(message) > 4000:
    raise ValueError("Message too long (max 4000 chars)")

response = requests.post(
    "http://localhost:8000/api/chat",
    json={"message": message}
)
```

## Testing

### Test with cURL

```bash
# Basic chat
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'

# Get history
curl http://localhost:8000/api/chat-history

# Reset memory
curl -X POST http://localhost:8000/api/reset-memory

# System status
curl http://localhost:8000/api/system-status
```

### Test with Python

```python
import requests

api_url = "http://localhost:8000"

# Test health
print(requests.get(f"{api_url}/health").json())

# Send message
response = requests.post(
    f"{api_url}/api/chat",
    json={"message": "What is Python?"}
)
print(response.json())

# Get history
print(requests.get(f"{api_url}/api/chat-history").json())
```

### Test with JavaScript

```javascript
const api = "http://localhost:8000";

// Test health
fetch(`${api}/health`)
  .then(r => r.json())
  .then(d => console.log(d));

// Send message
fetch(`${api}/api/chat`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ message: "Hello!" })
})
  .then(r => r.json())
  .then(d => console.log(d));
```

---

For more information:
- [Architecture Guide](ARCHITECTURE.md)
- [Deployment Guide](DEPLOYMENT.md)
- [Troubleshooting](TROUBLESHOOTING.md)
