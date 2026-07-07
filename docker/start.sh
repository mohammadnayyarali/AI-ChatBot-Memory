#!/bin/bash
# Build and run the chatbot application

set -e

echo "🤖 AI Chatbot - Docker Setup"
echo "=============================="
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from .env.example..."
    cp .env.example .env
    echo "📝 Please edit .env and add your OPENAI_API_KEY"
    echo ""
    exit 1
fi

# Check for API key
if ! grep -q "^OPENAI_API_KEY=" .env || grep "^OPENAI_API_KEY=your-" .env > /dev/null; then
    echo "❌ OPENAI_API_KEY not configured in .env"
    echo "📝 Please add your OpenAI API key to .env"
    exit 1
fi

echo "✅ Building containers..."
docker-compose build

echo ""
echo "✅ Starting services..."
docker-compose up -d

echo ""
echo "⏳ Waiting for services to be healthy..."
sleep 5

# Check backend health
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ Backend is healthy (http://localhost:8000)"
else
    echo "⚠️  Backend health check failed"
fi

# Check frontend
if curl -f http://localhost:3000 > /dev/null 2>&1; then
    echo "✅ Frontend is healthy (http://localhost:3000)"
else
    echo "⚠️  Frontend health check failed"
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "📱 Access the chatbot at: http://localhost:3000"
echo "🔌 API is available at: http://localhost:8000"
echo "📚 API docs at: http://localhost:8000/docs"
echo ""
echo "💡 To view logs:"
echo "   docker-compose logs -f backend"
echo "   docker-compose logs -f frontend"
echo ""
echo "⛔ To stop: docker-compose down"
