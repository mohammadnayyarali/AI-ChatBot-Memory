# Troubleshooting Guide

## Common Issues & Solutions

## Backend Issues

### 1. OpenAI API Key Error

**Error**: `Invalid OpenAI API key` or `Unauthorized (401)`

**Causes**:
- API key not configured
- API key is incorrect
- API key has expired
- OpenAI account has no credits

**Solutions**:

```bash
# Check if API key is set
echo $OPENAI_API_KEY

# Verify API key format
# Should start with: sk-

# If using Docker
docker-compose logs backend | grep -i "api"

# Test API key directly with OpenAI
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer sk-..."
```

- Generate new API key at https://platform.openai.com/account/api-keys
- Verify account has available credits
- Update `.env` file with new key
- Restart backend: `docker-compose restart backend`

### 2. Port Already in Use

**Error**: `Address already in use` or `bind: permission denied`

**Causes**:
- Another service using port 8000
- Previous container still running
- Insufficient permissions

**Solutions**:

```bash
# Find process using port 8000
lsof -ti:8000

# Kill the process
kill -9 <PID>

# Or change port in docker-compose.yml
# ports:
#   - "8001:8000"  # Use 8001 instead

# Check if port is truly free
nc -zv localhost 8000
```

### 3. Module Import Errors

**Error**: `ModuleNotFoundError: No module named 'openai'`

**Causes**:
- Dependencies not installed
- Wrong Python version
- Virtual environment not activated

**Solutions**:

```bash
# Reinstall dependencies
pip install -r backend/requirements.txt

# Verify Python version
python --version  # Should be 3.10+

# Verify all imports work
python -c "from openai import OpenAI; print('OK')"

# In Docker, rebuild
docker-compose build --no-cache backend
docker-compose up -d backend
```

### 4. CORS Errors

**Error**: `CORS policy: No 'Access-Control-Allow-Origin' header`

**Causes**:
- Frontend URL not in CORS origins
- CORS configuration incorrect
- Different origin than expected

**Solutions**:

```bash
# Check CORS configuration
curl -i -X OPTIONS http://localhost:8000/api/chat \
  -H "Origin: http://localhost:3000"

# Should show:
# Access-Control-Allow-Origin: http://localhost:3000

# If not, update docker-compose.yml
# CORS_ORIGINS='["http://localhost:3000",...]'

# Restart backend
docker-compose restart backend
```

### 5. Timeout Errors

**Error**: `Request timeout` or `OpenAI API timeout`

**Causes**:
- OpenAI API is slow
- Network connection is slow
- Timeout too short

**Solutions**:

```bash
# Increase timeout values in .env
OPENAI_TIMEOUT=120  # Increase from 60

# Check network connection
ping api.openai.com

# Check OpenAI status
# Visit: https://status.openai.com/

# View logs for details
docker-compose logs -f backend
```

### 6. Memory/Token Issues

**Error**: `Conversation too long` or `Context exceeds limit`

**Causes**:
- Too many messages in conversation
- Token counting is not truncating properly

**Solutions**:

```bash
# Reduce max tokens in .env
MAX_CONTEXT_TOKENS=3000  # Reduce from 4000

# Reset conversation to clear memory
curl -X POST http://localhost:8000/api/reset-memory

# Check memory status
curl http://localhost:8000/api/system-status
```

### 7. Database Connection Error (if using database)

**Error**: `connection refused` or `could not connect to database`

**Causes**:
- Database not running
- Wrong connection string
- Firewall blocking connection

**Solutions**:

```bash
# Check if PostgreSQL is running
docker-compose logs postgres

# Verify connection string
echo $DATABASE_URL

# Test connection
psql $DATABASE_URL -c "SELECT 1"

# Restart database service
docker-compose restart postgres
```

## Frontend Issues

### 1. Cannot Connect to API

**Error**: `Failed to connect to API` or network error in console

**Causes**:
- Backend not running
- Wrong API URL configured
- CORS error
- Firewall blocking request

**Solutions**:

```bash
# Check backend is running
curl http://localhost:8000/health

# Check API URL in browser console
console.log(process.env.NEXT_PUBLIC_API_URL)

# Should be: http://localhost:8000 (or your backend URL)

# Update .env.local if needed
NEXT_PUBLIC_API_URL=http://localhost:8000

# Restart frontend
npm run dev
```

### 2. Build Fails

**Error**: `build error` or `Module not found`

**Causes**:
- Node.js version mismatch
- Dependencies not installed
- TypeScript errors
- Missing environment variables

**Solutions**:

```bash
# Check Node version
node --version  # Should be 16+

# Reinstall dependencies
rm -rf node_modules
npm install

# Check for TypeScript errors
npm run type-check

# View detailed error
npm run build

# In Docker, check logs
docker-compose logs frontend
```

### 3. Page Blank or White Screen

**Error**: Nothing displays on http://localhost:3000

**Causes**:
- Build failed
- JavaScript error
- CSS not loading
- API unreachable

**Solutions**:

```bash
# Check browser console (F12)
# Look for JavaScript errors

# Check network tab
# Verify API requests are being made

# Check if frontend is running
curl http://localhost:3000

# View frontend logs
docker-compose logs frontend

# Try hard refresh
Ctrl+Shift+R (or Cmd+Shift+R on Mac)
```

### 4. Messages Not Sending

**Error**: Click send but nothing happens

**Causes**:
- Input validation error
- API error
- Network issue
- State management bug

**Solutions**:

```bash
# Check browser console for errors
# Look in "Network" tab for API request

# Test API directly
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'

# Check message length
# Max 4000 characters

# Try in incognito mode
# Clear browser cache if needed
```

### 5. Slow Performance

**Error**: Messages take long to send

**Causes**:
- Slow network
- OpenAI API slow
- Large conversation history
- Browser tabs open

**Solutions**:

```bash
# Check network in DevTools
# Measure API response time

# Monitor tokens being used
curl http://localhost:8000/api/system-status

# If tokens high, reset conversation
# Clear other browser tabs

# Check system resources
# Monitor CPU and memory usage
```

### 6. Dark Mode Not Working

**Error**: Dark mode toggle doesn't work

**Solutions**:

```javascript
// Force dark mode
document.documentElement.classList.add('dark')

// Force light mode
document.documentElement.classList.remove('dark')
```

### 7. Message History Not Loading

**Error**: Conversation doesn't load from previous session

**Solutions**:

```bash
# Check if API returns history
curl http://localhost:8000/api/chat-history

# Browser localStorage might be cleared
# Check Storage in DevTools

# Refresh page to reload from API
```

## Docker Issues

### 1. Containers Won't Start

**Error**: `Cannot start service` or container keeps restarting

**Solutions**:

```bash
# Check container logs
docker-compose logs backend
docker-compose logs frontend

# Common issues:
# - Missing environment variables
# - Port already in use
# - Image not built

# Rebuild images
docker-compose build --no-cache

# Start fresh
docker-compose down
docker-compose up -d
```

### 2. Out of Memory

**Error**: `OOMKilled` or container stops suddenly

**Solutions**:

```bash
# Check memory usage
docker stats

# Increase memory limit in docker-compose.yml
# deploy:
#   resources:
#     limits:
#       memory: 2G

# Reduce conversation history
# Reset memory periodically
```

### 3. Volume Permission Denied

**Error**: `Permission denied` when accessing volumes

**Solutions**:

```bash
# Check volume permissions
docker volume ls
docker volume inspect chatbot_logs

# Fix permissions
sudo chown -R 1000:1000 ./logs

# Or run with user permissions
docker run --user $(id -u):$(id -g) ...
```

### 4. Network Issues in Docker

**Error**: Services can't reach each other

**Solutions**:

```bash
# Verify network
docker network ls
docker network inspect chatbot_network

# Check container connectivity
docker exec chatbot-backend ping frontend

# If fails, check docker-compose.yml
# services should be on same network
```

## Performance Debugging

### Check API Response Time

```bash
# Measure response time
time curl http://localhost:8000/api/chat \
  -d '{"message":"test"}'

# Should be <10 seconds
# If >10s, API is slow
```

### Monitor Resource Usage

```bash
# Real-time monitoring
docker stats

# Check specific container
docker stats chatbot-backend
```

### Enable Debug Logging

```bash
# In .env
DEBUG=True
LOG_LEVEL=DEBUG

# Restart to see detailed logs
docker-compose restart backend
```

## Testing & Verification

### Verify All Endpoints

```bash
#!/bin/bash

# Test script
API="http://localhost:8000"

echo "Testing health..."
curl $API/health

echo "Testing ready..."
curl $API/ready

echo "Testing chat..."
curl -X POST $API/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'

echo "Testing history..."
curl $API/api/chat-history

echo "Testing status..."
curl $API/api/system-status
```

### Database Integrity Check

```bash
# If using database
# Check for missing tables
docker-compose exec postgres psql chatbot -c "\dt"

# Check for corrupt records
# Run integrity checks
```

## Getting Help

### Enable Debug Mode

```env
# In .env
DEBUG=True
LOG_LEVEL=DEBUG

# In frontend .env.local
NEXT_PUBLIC_DEBUG=true
```

### Collect Debugging Information

```bash
# System info
echo "=== System Info ===" 
uname -a
docker --version
docker-compose --version

# Backend info
echo "=== Backend ===" 
docker-compose logs backend | tail -50

# Frontend info
echo "=== Frontend ===" 
docker-compose logs frontend | tail -50

# Check running containers
docker-compose ps
```

### Common Fixes Quick Reference

| Issue | Quick Fix |
|-------|-----------|
| Port in use | `docker-compose restart` |
| API unreachable | `curl localhost:8000/health` |
| Build failed | `npm install && npm run build` |
| CORS error | Update `CORS_ORIGINS` in `.env` |
| Timeout | Increase `OPENAI_TIMEOUT` |
| Memory issue | `docker-compose up -d --scale` |
| Slow response | Check `MAX_CONTEXT_TOKENS` |
| Blank page | Check browser console (F12) |

## Still Having Issues?

1. **Check logs**: `docker-compose logs -f`
2. **Try rebuild**: `docker-compose build --no-cache`
3. **Reset everything**: 
   ```bash
   docker-compose down -v
   docker-compose up -d
   ```
4. **Check API docs**: http://localhost:8000/docs
5. **Review this guide**: Likely covered above

---

For more help:
- [API Documentation](API.md)
- [Deployment Guide](DEPLOYMENT.md)
- [Architecture Guide](ARCHITECTURE.md)
