# QUICK START GUIDE - TESTING THE FIXES

**Goal:** Verify that all critical bugs have been fixed and the application is working correctly.

**Time Required:** 15-20 minutes

---

## STEP 1: Verify Backend Configuration

### 1.1 Check Python Environment
```bash
cd backend
python --version  # Should be 3.12+
```

### 1.2 Install/Update Dependencies
```bash
pip install -r requirements.txt
```

### 1.3 Set API Key
```bash
export OPENAI_API_KEY=sk-...your-actual-key...
# OR on Windows:
set OPENAI_API_KEY=sk-...your-actual-key...
```

---

## STEP 2: Test Backend Startup

### 2.1 Start Backend with Correct Startup
```bash
python -m uvicorn app.main:app --reload
```

### 2.2 Verify Startup Logs
Look for these messages in output:
```
✓ Chat service initialized at application startup
✓ OpenAI connection successful
```

### Expected Output
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
==================================================
Starting AI Chatbot API v1.0.0
Model: gpt-4o-mini
Environment: Development
CORS Origins: [...]
Testing OpenAI connection...
✓ Chat service initialized at application startup
✓ OpenAI connection successful
==================================================
INFO:     Application startup complete [uvicorn]
```

---

## STEP 3: Test API Endpoints

### 3.1 Health Check
```bash
curl http://localhost:8000/health
```

**Expected Response:**
```json
{"status": "healthy"}
```

### 3.2 Send Test Message
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello, how are you?"}'
```

**Expected Response:**
```json
{
  "user_message": "Hello, how are you?",
  "assistant_message": "I'm doing well, thank you for asking...",
  "conversation_length": 1,
  "timestamp": "2026-07-06T10:00:00Z"
}
```

### 3.3 Send Follow-up Message
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"What is 2+2?"}'
```

**Expected Response:**
Should refer to previous conversation and answer the question.

### 3.4 Get Chat History
```bash
curl http://localhost:8000/api/chat-history
```

**Expected Response:**
```json
{
  "messages": [
    {"role": "user", "content": "Hello..."},
    {"role": "assistant", "content": "..."},
    {"role": "user", "content": "What is 2+2?"},
    {"role": "assistant", "content": "2+2 equals 4..."}
  ],
  "token_count": "estimated"
}
```

---

## STEP 4: Test Configuration Validation

### 4.1 Test Invalid API Key
```bash
OPENAI_API_KEY=invalid python -m uvicorn app.main:app
```

**Expected:** Should fail immediately with error:
```
ValueError: Invalid OpenAI API key format. Key must start with 'sk-'
```

### 4.2 Test Invalid CORS Origins
```bash
CORS_ORIGINS='["not-a-url"]' python -m uvicorn app.main:app
```

**Expected:** Should fail with validation error about invalid CORS origin.

### 4.3 Test Invalid Token Limit
```bash
MAX_CONTEXT_TOKENS=99999 python -m uvicorn app.main:app
```

**Expected:** Should fail with error about token limit being too high.

---

## STEP 5: Test Frontend

### 5.1 Start Frontend (in new terminal)
```bash
cd frontend
npm install
npm run dev
```

### 5.2 Access in Browser
```
http://localhost:3000
```

### 5.3 Send a Message
1. Type in the message input field
2. Press Enter or click Send
3. Should see message appear in chat

### 5.4 Verify Memory
1. Send message 1: "What is my name?"
2. Respond with: "My name is John"
3. Send message 2: "What did I tell you my name was?"
4. Should respond: "You told me your name is John"

### 5.5 Check for CORS Errors
1. Open browser DevTools (F12)
2. Go to Console tab
3. Should NOT see any CORS errors
4. Should see POST requests to `/api/chat` returning 200 OK

---

## STEP 6: Test Docker

### 6.1 Build Images
```bash
docker-compose build
```

### 6.2 Start Containers
```bash
docker-compose up -d
```

### 6.3 Check Health
```bash
docker-compose ps
```

**Expected:** Both backend and frontend should show `healthy` status

### 6.4 Check Logs
```bash
docker-compose logs backend | grep "Chat service initialized"
```

**Expected:**
```
✓ Chat service initialized at application startup
✓ OpenAI connection successful
```

### 6.5 Test End-to-End in Docker
1. Open `http://localhost:3000`
2. Send message from frontend
3. Should receive response from backend running in Docker
4. No CORS errors in console

### 6.6 Stop Containers
```bash
docker-compose down
```

---

## STEP 7: Test Concurrent Requests

### 7.1 Send Multiple Messages Simultaneously
```bash
# Send 5 messages at the same time
for i in {1..5}; do
  curl -s -X POST http://localhost:8000/api/chat \
    -H "Content-Type: application/json" \
    -d "{\"message\":\"Test message $i\"}" &
done
wait
```

**Expected:** All requests should succeed without errors or race conditions.

### 7.2 Verify Memory Thread Safety
```bash
# Get history while requests are in flight
curl http://localhost:8000/api/chat-history
```

**Expected:** History should be consistent and contain all messages in order.

---

## STEP 8: Test Error Handling

### 8.1 Test Empty Message
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":""}'
```

**Expected:** 400 error with message about empty message.

### 8.2 Test Memory Reset
```bash
curl -X POST http://localhost:8000/api/reset-memory
```

**Expected:**
```json
{"status": "success", "message": "Memory reset successfully"}
```

### 8.3 Verify Memory is Empty
```bash
curl http://localhost:8000/api/chat-history
```

**Expected:** History should only contain system message.

---

## VERIFICATION CHECKLIST

- [ ] Backend starts successfully
- [ ] Sees "Chat service initialized at application startup" in logs
- [ ] Sees "OpenAI connection successful" in logs
- [ ] Health check returns 200
- [ ] Can send message to API
- [ ] Receives response from API
- [ ] Chat history persists across messages
- [ ] Frontend connects to backend
- [ ] No CORS errors in browser console
- [ ] Can reset memory
- [ ] Error messages display properly
- [ ] Docker containers start successfully
- [ ] Concurrent requests handled correctly
- [ ] Invalid configuration fails at startup
- [ ] Memory thread-safety verified

---

## TROUBLESHOOTING

### Backend won't start

**Check logs:**
```bash
python -m uvicorn app.main:app --reload 2>&1 | head -20
```

**Common issues:**
- ❌ `ModuleNotFoundError` → Run `pip install -r requirements.txt`
- ❌ `Invalid OpenAI API key` → Check `OPENAI_API_KEY` environment variable
- ❌ `Port 8000 already in use` → Kill existing process: `lsof -ti:8000 | xargs kill`
- ❌ `Settings validation error` → Check all environment variables are valid

### Frontend can't connect to backend

**Check CORS:**
```bash
# Look for CORS error in browser console
# Usually shows: "Access to XMLHttpRequest blocked by CORS"
```

**Solution:**
```bash
# Verify backend is running
curl http://localhost:8000/health

# Check CORS_ORIGINS setting
# Should include http://localhost:3000
```

### API returns error

**Check error message:**
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"test"}' | jq .
```

**Common issues:**
- ❌ `401 Unauthorized` → Invalid OpenAI API key
- ❌ `429 Too Many Requests` → Rate limited by OpenAI
- ❌ `500 Server Error` → Check backend logs
- ❌ `CORS error` → Check CORS_ORIGINS in settings

### Memory not persisting

**Check memory service:**
```bash
# Send 2 messages
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"First message"}'

curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Do you remember the first message?"}'

# Check if second response refers to first message
curl http://localhost:8000/api/chat-history
```

---

## EXPECTED TEST RESULTS

### All Tests Pass ✅
```
✅ Backend startup               PASS
✅ API health check             PASS
✅ Send message                 PASS
✅ Receive response             PASS
✅ Memory persistence           PASS
✅ Configuration validation     PASS
✅ Error handling               PASS
✅ Concurrent requests          PASS
✅ Frontend connection          PASS
✅ CORS configuration           PASS
✅ Docker deployment            PASS
✅ Memory reset                 PASS

OVERALL: APPLICATION READY FOR STAGING ✅
```

---

## NEXT STEPS

### If All Tests Pass
1. ✅ Code ready for staging deployment
2. ✅ Can proceed with load testing
3. ✅ Ready for user acceptance testing

### If Any Test Fails
1. ❌ Check specific error message
2. ❌ See TROUBLESHOOTING section above
3. ❌ Check detailed logs in docker-compose logs
4. ❌ Review AUDIT_COMPLETE.md for architecture context
5. ❌ Review BUG_FIXES.md for implementation details

---

## QUICK REFERENCE

| Action | Command |
|---|---|
| Start backend | `python -m uvicorn app.main:app --reload` |
| Start frontend | `npm run dev` |
| Start Docker | `docker-compose up -d` |
| Check logs | `docker-compose logs backend` |
| Test health | `curl http://localhost:8000/health` |
| Test chat | `curl -X POST http://localhost:8000/api/chat ...` |
| Reset memory | `curl -X POST http://localhost:8000/api/reset-memory` |
| Stop Docker | `docker-compose down` |

---

**Testing Guide Created:** 2026-07-06  
**Target:** All critical fixes verified and working  
**Status:** Ready for staging deployment upon test completion

