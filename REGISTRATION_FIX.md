# Registration Failed - Troubleshooting Guide

## Common Causes

### 1. Backend Server Not Running
**Most Common Issue!**

The frontend is trying to connect to `http://localhost:8000/api/v1/auth/register` but the backend isn't running.

**Solution:**
```bash
# In a terminal, start the backend:
cd /Users/owner/Desktop/Django/hackathon
./start_backend.sh

# Or manually:
cd backend
source venv/bin/activate
export PYTHONPATH="/Users/owner/Desktop/Django/hackathon/backend:$PYTHONPATH"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Verify backend is running:**
- Open: http://localhost:8000/health
- Should show: `{"status":"healthy"}`

### 2. CORS Error
If you see CORS errors in browser console (F12), check:
- Backend is running on port 8000
- Frontend is running on port 5173 (or 3000)
- CORS_ORIGINS in backend includes your frontend URL

### 3. Network Error
Check browser console (F12 → Console tab) for actual error:
- `ERR_CONNECTION_REFUSED` = Backend not running
- `CORS error` = CORS configuration issue
- `404 Not Found` = Wrong API URL

## Quick Test

1. **Test Backend:**
   ```bash
   curl http://localhost:8000/health
   ```
   Should return: `{"status":"healthy"}`

2. **Test Registration Endpoint:**
   ```bash
   curl -X POST http://localhost:8000/api/v1/auth/register \
     -H "Content-Type: application/json" \
     -d '{"email":"test@example.com","password":"test1234","full_name":"Test User"}'
   ```
   Should return: `{"access_token":"...","token_type":"bearer"}`

3. **Check Frontend API URL:**
   - Open browser console (F12)
   - Check Network tab when submitting form
   - See what URL it's trying to call
   - Should be: `http://localhost:8000/api/v1/auth/register`

## Fixed Issues

I've updated the code to:
1. Show better error messages
2. Handle network errors gracefully
3. Not fail if profile fetch doesn't work after registration

## Still Not Working?

1. **Check Backend Logs:**
   Look at the terminal where backend is running for errors

2. **Check Browser Console:**
   Press F12 → Console tab → Look for red errors

3. **Check Network Tab:**
   Press F12 → Network tab → Try registration → See the failed request

4. **Verify .env files:**
   - Backend: `backend/.env` should have correct settings
   - Frontend: `frontend/.env` should have: `VITE_API_BASE_URL=http://localhost:8000/api/v1`

