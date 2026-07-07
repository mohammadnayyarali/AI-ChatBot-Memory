# 🤖 AI Chatbot with Memory

A production-ready Generative AI chatbot built using **FastAPI**, **Next.js**, and the **OpenAI SDK**. This application maintains conversational memory during active sessions, preserves context across interactions, and delivers a modern AI chat experience inspired by ChatGPT and Gemini.

---

## 🚀 Project Overview

This project demonstrates the core concepts of Generative AI Engineering by transforming a stateless Large Language Model (LLM) into a context-aware conversational assistant.

The chatbot maintains an in-memory conversation history, appends user and assistant messages dynamically, and sends the complete context to the model to generate coherent and contextual responses.

---

## ✨ Features

### Core AI Features

* OpenAI SDK Integration
* Context-Aware Conversations
* Session-Based Memory
* Chat History Management
* Memory Reset Functionality
* Token Management
* Context Preservation
* Intelligent Message Pruning
* Streaming AI Responses

### User Experience

* Modern ChatGPT-Inspired Interface
* Responsive Design (Desktop, Tablet, Mobile)
* Dark Mode & Light Mode
* Real-Time Chat Experience
* Auto Scrolling
* Loading Indicators
* Typing Animations
* Markdown Rendering
* Syntax Highlighting for Code Blocks
* Copy Code Button

### Engineering Features

* FastAPI Backend
* Next.js Frontend
* TypeScript Support
* Clean Architecture
* Structured Logging
* Environment-Based Configuration
* Error Handling
* Docker Support
* Unit Testing
* API Testing
* Deployment Ready

---

# 🏗 System Architecture

```text
┌─────────────────────┐
│     Next.js UI      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│    FastAPI Backend  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Memory Manager    │
│ Conversation Store  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│    OpenAI SDK       │
│   GPT Model API     │
└─────────────────────┘
```

---

# 📂 Project Structure

```text
project-root/

├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── config/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── utils/
│   │   └── main.py
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── hooks/
│   ├── services/
│   ├── store/
│   ├── public/
│   └── lib/
│
├── docs/
│
├── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

# 🛠 Tech Stack

## Backend

* Python 3.12+
* FastAPI
* OpenAI SDK
* Pydantic
* Uvicorn
* Python Dotenv

## Frontend

* Next.js 15+
* React
* TypeScript
* Tailwind CSS
* ShadCN UI
* Framer Motion
* Zustand

## Testing

* Pytest
* FastAPI TestClient

## DevOps

* Docker
* Docker Compose
* GitHub
* Render Deployment

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-chatbot-memory.git

cd ai-chatbot-memory
```

---

# 🔑 Environment Variables

Create a `.env` file inside the backend directory.

```env
OPENAI_API_KEY=your_openai_api_key

OPENAI_MODEL=gpt-4o-mini

APP_NAME=AI Chatbot

APP_ENV=development
```

---

# 📦 Backend Setup

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Backend

```bash
uvicorn app.main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

Swagger Docs:

```text
http://localhost:8000/docs
```

---

# 🎨 Frontend Setup

Navigate to frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run development server:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:3000
```

---

# 🧠 Memory Management Workflow

The chatbot preserves context using an active conversation history.

```python
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]
```

Workflow:

1. User sends message.
2. User message added to memory.
3. Complete history sent to OpenAI.
4. AI response generated.
5. AI response stored in memory.
6. Updated history displayed.

This ensures contextual and natural conversations.

---

# 📡 API Endpoints

## Health Check

```http
GET /health
```

Response:

```json
{
  "status": "healthy"
}
```

---

## Chat

```http
POST /chat
```

Request:

```json
{
  "message": "Hello"
}
```

Response:

```json
{
  "response": "Hello! How can I help you today?"
}
```

---

## Reset Memory

```http
POST /reset-memory
```

Response:

```json
{
  "message": "Memory reset successful"
}
```

---

## Chat History

```http
GET /chat-history
```

Returns the active conversation history.

---

## System Status

```http
GET /system-status
```

Returns application status and configuration information.

---

# 🧪 Running Tests

Run all tests:

```bash
pytest
```

Run with coverage:

```bash
pytest --cov=app
```

Expected coverage target:

```text
80%+
```

---

# 🐳 Docker Deployment

Build image:

```bash
docker build -t ai-chatbot-memory .
```

Run container:

```bash
docker run -p 8000:8000 ai-chatbot-memory
```

---

# 🐳 Docker Compose

Start services:

```bash
docker-compose up --build
```

Stop services:

```bash
docker-compose down
```

---

# ☁️ Deploy to Render

1. Push repository to GitHub.
2. Create a new Web Service on Render.
3. Connect GitHub repository.
4. Add environment variables.
5. Deploy application.

Required Environment Variables:

```env
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4o-mini
```

---

# 🔒 Security Considerations

* Never commit `.env` files.
* Store API keys securely.
* Validate all user inputs.
* Handle API failures gracefully.
* Avoid exposing internal server errors.
* Keep dependencies updated.

---

# 📊 Future Improvements

* Persistent Database Memory
* Multi-Session Support
* User Authentication
* Voice Conversations
* RAG Integration
* Document Chat
* PDF Upload & Analysis
* Agent Workflows
* Multi-Model Support

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push to GitHub.
5. Open a Pull Request.

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

Developed as part of a Generative AI Engineering project focused on:

* LLM Integration
* Conversational Memory
* Context Management
* Production-Ready AI Applications

---

## ⭐ If you found this project useful, consider giving it a star on GitHub!
