#!/bin/bash
# Windows-compatible setup script for chatbot

echo "================================"
echo "AI Chatbot - Setup Script"
echo "================================"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found"
    echo "Creating from .env.example..."
    cp .env.example .env
    echo ""
    echo "⚠️  Please edit .env and add your OPENAI_API_KEY"
    echo "Then run this script again"
    exit 1
fi

# Check for API key
if ! grep -q "^OPENAI_API_KEY=sk-" .env; then
    echo "❌ OPENAI_API_KEY not configured in .env"
    echo "Please add a valid OpenAI API key"
    exit 1
fi

echo "✅ Building Docker images..."
docker-compose build

if [ $? -ne 0 ]; then
    echo "❌ Build failed"
    exit 1
fi

echo ""
echo "✅ Starting services..."
docker-compose up -d

if [ $? -ne 0 ]; then
    echo "❌ Failed to start services"
    exit 1
fi

echo ""
echo "⏳ Waiting for services to start..."
sleep 5

# Check backend
echo ""
echo "Checking backend..."
if curl -s http://localhost:8000/health > /dev/null; then
    echo "✅ Backend is running at http://localhost:8000"
else
    echo "⚠️  Backend health check failed"
    echo "Run: docker-compose logs backend"
fi

# Check frontend
echo ""
echo "Checking frontend..."
if curl -s http://localhost:3000 > /dev/null; then
    echo "✅ Frontend is running at http://localhost:3000"
else
    echo "⚠️  Frontend health check failed"
    echo "Run: docker-compose logs frontend"
fi

echo ""
echo "================================"
echo "🎉 Setup Complete!"
echo "================================"
echo ""
echo "📱 Open in browser: http://localhost:3000"
echo "🔌 API available at: http://localhost:8000"
echo "📚 API docs at: http://localhost:8000/docs"
echo ""
echo "Commands:"
echo "  docker-compose logs -f         # View logs"
echo "  docker-compose down            # Stop services"
echo "  docker-compose ps              # Check status"
echo ""
