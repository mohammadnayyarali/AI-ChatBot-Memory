# Deployment Guide

## Table of Contents

- [Local Development](#local-development)
- [Docker Deployment](#docker-deployment)
- [Render Deployment](#render-deployment)
- [Environment Variables](#environment-variables)
- [Monitoring](#monitoring)

## Local Development

### Prerequisites

- Python 3.12+
- Node.js 18+
- npm/yarn
- Git

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Unix/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env with your OpenAI API key
nano .env

# Run server
python -m uvicorn app.main:app --reload --port 8000
```

**Verification:**
- API should be available at: http://localhost:8000
- Swagger UI at: http://localhost:8000/docs
- Health check: `curl http://localhost:8000/health`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local
cp .env.example .env.local

# Edit if needed (default points to localhost:8000)
nano .env.local

# Run development server
npm run dev
```

**Verification:**
- Frontend should be available at: http://localhost:3000
- Try sending a test message
- Check browser console for errors

## Docker Deployment

### Prerequisites

- Docker
- Docker Compose
- OpenAI API Key

### Setup

```bash
# Clone repository
git clone <repository>
cd chatbot-ai

# Create .env file
cp .env.example .env

# Edit .env and add OpenAI API key
nano .env
```

**Required environment variables:**
```env
OPENAI_API_KEY=sk-...
```

### Build and Run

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

### Verify Deployment

```bash
# Check services are running
docker-compose ps

# Test backend
curl http://localhost:8000/health

# Test frontend
curl http://localhost:3000

# View backend logs
docker-compose logs backend

# View frontend logs
docker-compose logs frontend
```

### Access Services

- **Frontend**: http://localhost:3000
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## Render Deployment

### Prerequisites

- Render account (https://render.com)
- Git repository (GitHub/GitLab)
- OpenAI API Key

### Step 1: Prepare Repository

```bash
# Ensure .env.example is committed but .env is in .gitignore
git add .env.example
git add .gitignore
git commit -m "Add env configuration"

# Push to GitHub
git push origin main
```

### Step 2: Deploy Backend

1. Go to https://dashboard.render.com
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name**: `chatbot-backend`
   - **Environment**: `Docker`
   - **Region**: Choose closest to you
   - **Branch**: `main`
   - **Docker Command**: Leave empty (uses Dockerfile.backend)
   
5. Add environment variables:
   ```
   OPENAI_API_KEY=sk-...
   OPENAI_MODEL=gpt-4o-mini
   ```

6. Click "Deploy Web Service"

7. Wait for deployment (5-10 minutes)

8. Note the URL: `https://chatbot-backend-xxxxx.onrender.com`

### Step 3: Deploy Frontend

1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Configure:
   - **Name**: `chatbot-frontend`
   - **Environment**: `Docker`
   - **Region**: Same as backend
   - **Branch**: `main`
   - **Docker Command**: Leave empty (uses Dockerfile.frontend)

4. Add environment variables:
   ```
   NEXT_PUBLIC_API_URL=https://chatbot-backend-xxxxx.onrender.com
   NODE_ENV=production
   ```

5. Click "Deploy Web Service"

6. Wait for deployment

7. Access at: `https://chatbot-frontend-xxxxx.onrender.com`

### Step 4: Verify Deployment

1. Visit frontend URL
2. Send a test message
3. Check browser console for errors
4. Verify API connection in backend logs

### Scaling on Render

```yaml
# For higher traffic
- Upgrade to Standard tier
- Increase auto-scaling limits
- Enable persistent disk for logs
```

## AWS Deployment (Alternative)

### Using EC2 + Docker

1. Launch EC2 instance (Ubuntu 22.04, t3.small or larger)
2. Install Docker:
   ```bash
   sudo apt update
   sudo apt install docker.io docker-compose
   sudo usermod -aG docker $USER
   ```

3. Clone repository and setup:
   ```bash
   git clone <repo>
   cd chatbot-ai
   cp .env.example .env
   # Edit .env
   ```

4. Run with Docker Compose:
   ```bash
   docker-compose up -d
   ```

5. Setup domain with Route 53
6. Setup SSL with AWS Certificate Manager

### Using ECS + ECR

1. Push images to ECR:
   ```bash
   aws ecr create-repository --repository-name chatbot-backend
   aws ecr create-repository --repository-name chatbot-frontend
   ```

2. Create ECS cluster and tasks
3. Setup Application Load Balancer
4. Configure auto-scaling

## Environment Variables

### Backend Variables

```env
# OpenAI Configuration (REQUIRED)
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
OPENAI_MAX_TOKENS=2048
OPENAI_TEMPERATURE=0.7

# Application
APP_NAME=AI Chatbot API
APP_VERSION=1.0.0
DEBUG=False
LOG_LEVEL=INFO

# Server
HOST=0.0.0.0
PORT=8000

# Memory
MAX_MEMORY_MESSAGES=100
MAX_CONTEXT_TOKENS=4000
TOKEN_BUFFER=500

# Timeouts (seconds)
REQUEST_TIMEOUT=60
OPENAI_TIMEOUT=60

# CORS
CORS_ORIGINS=["http://localhost:3000","https://yourdomain.com"]
```

### Frontend Variables

```env
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_API_TIMEOUT=30000
NEXT_PUBLIC_DEBUG=false

# Environment
NODE_ENV=production
```

## Production Checklist

- [ ] OpenAI API key configured
- [ ] Frontend API URL points to correct backend
- [ ] CORS origins whitelisted
- [ ] Debug mode disabled in backend
- [ ] Proper error messages (no internal details)
- [ ] Logging configured
- [ ] Health checks working
- [ ] SSL/HTTPS enabled
- [ ] Domain configured
- [ ] Backups configured (if using database)
- [ ] Monitoring setup
- [ ] Error alerts configured

## Performance Optimization

### Backend Optimization

```python
# Use production ASGI server
uvicorn app.main:app --workers 4

# Enable response compression
# Add to main.py:
from fastapi.middleware.gzip import GZIPMiddleware
app.add_middleware(GZIPMiddleware, minimum_size=1000)
```

### Frontend Optimization

```bash
# Build with optimization
npm run build

# Generate static analysis
npm run type-check
npm run lint
```

### Docker Optimization

```dockerfile
# Use smaller base images
FROM python:3.12-slim
FROM node:20-alpine

# Multi-stage builds (already implemented)
# Reduces final image size by ~60%
```

## Monitoring & Logging

### Backend Logs

```bash
# View recent logs
docker-compose logs --tail=50 backend

# Follow logs
docker-compose logs -f backend

# With timestamps
docker-compose logs -f --timestamps backend
```

### Render Logs

1. Go to service dashboard
2. Click "Logs" tab
3. View real-time logs

### Application Monitoring

Monitor these metrics:
- API response time
- Error rate
- Message processing time
- Token usage
- Memory usage
- CPU usage

### Setting Up Alerts

**On Render:**
1. Go to service settings
2. Enable notifications
3. Configure alerting webhooks

**On AWS:**
1. Setup CloudWatch alarms
2. Configure SNS notifications

## Troubleshooting Deployment

### Backend won't start

```bash
# Check logs
docker-compose logs backend

# Common issues:
# 1. OPENAI_API_KEY not set
# 2. Port 8000 already in use
# 3. Invalid environment variables
```

### Frontend can't connect to API

```bash
# Check NEXT_PUBLIC_API_URL
echo $NEXT_PUBLIC_API_URL

# Test connection
curl https://your-backend-url/health

# Check browser console for CORS errors
```

### High response time

```bash
# Check token counting
# Monitor:
# - Number of messages in memory
# - Average token count per request
# - OpenAI API response times
```

### Out of memory

```bash
# Increase container memory limit
docker run -m 1g ...

# Optimize token counting
# Reduce MAX_CONTEXT_TOKENS if needed
```

## Scaling Strategies

### Vertical Scaling
- Increase container resources
- Upgrade instance type
- More CPU/RAM

### Horizontal Scaling
- Deploy multiple backend instances
- Use load balancer
- Implement session storage (Redis)
- Add database for conversation history

### Caching
- Cache system message
- Cache API responses (if applicable)
- Implement CDN for frontend

## Backup & Recovery

### Backup Strategy

```bash
# Backup environment variables
cp .env .env.backup

# Backup database (if added)
pg_dump chatbot > backup.sql

# Backup Docker volumes
docker run --rm -v chatbot_logs:/data -v $(pwd):/backup \
  alpine tar czf /backup/logs.tar.gz -C /data .
```

### Recovery

```bash
# Restore from backup
docker-compose down
docker-compose up -d

# Restore database
psql chatbot < backup.sql
```

## Cost Optimization

### Render

- Use free tier for testing
- Upgrade to Starter ($5-7/month) for production
- Enable auto-scale for variable traffic

### AWS

- Use t3 instances (cheaper)
- Enable spot instances
- Use RDS free tier if needed

### OpenAI

- Use `gpt-3.5-turbo` for cost savings (~10x cheaper)
- Monitor token usage
- Set rate limits
- Cache common responses

---

For more help:
- [API Documentation](API.md)
- [Troubleshooting](TROUBLESHOOTING.md)
- [Architecture Guide](ARCHITECTURE.md)
