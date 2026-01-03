# Debug Registration Failed Error

## Step-by-Step Debugging

### Step 1: Check if Backend is Running

**Open browser console (F12) and check for errors:**
- Press F12 in your browser
- Go to "Console" tab
- Look for red error messages
- Try registration again and watch the console

**Or test backend directly:**
```bash
./test_backend.sh
```

**Or manually:**
```bash
curl http://localhost:8000/health
```
Should return: `{"status":"healthy"}`

### Step 2: Check Browser Network Tab

1. Open browser DevTools (F12)
2. Go to "Network" tab
3. Try to register again
4. Look for the request to `/api/v1/auth/register`
5. Click on it to see:
   - **Status Code**: Should be 201 (Created) or 200
   - **Request URL**: Should be `http://localhost:8000/api/v1/auth/register`
   - **Response**: Should show JSON with `access_token`

### Step 3: Common Issues and Fixes

#### Issue 1: "Network Error" or "ERR_CONNECTION_REFUSED"
**Problem**: Backend is not running

**Fix**:
```bash
# Kill any process on port 8000
./kill_ports.sh

# Start backend
cd backend
source venv/bin/activate
export PYTHONPATH="/Users/owner/Desktop/Django/hackathon/backend:$PYTHONPATH"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Issue 2: CORS Error
**Problem**: Backend CORS not configured for frontend URL

**Fix**: Check backend is running and CORS_ORIGINS includes your frontend URL (http://localhost:5173)

#### Issue 3: 400 Bad Request
**Problem**: Validation error (password too short, missing fields)

**Fix**: Check the error message in browser console - it will tell you what's wrong

#### Issue 4: 500 Internal Server Error
**Problem**: Backend code error

**Fix**: Check backend terminal for error messages

### Step 4: Verify Backend Endpoint Works

Test the registration endpoint directly:
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "test1234",
    "full_name": "Test User"
  }'
```

Should return:
```json
{
  "access_token": "eyJ...",
  "token_type": "bearer"
}
```

### Step 5: Check Frontend API URL

Make sure `frontend/.env` has:
```
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

And restart frontend after changing .env:
```bash
# Stop frontend (Ctrl+C)
# Restart it
npm run dev
```

## Quick Checklist

- [ ] Backend is running (check http://localhost:8000/health)
- [ ] Frontend .env has correct API URL
- [ ] No CORS errors in browser console
- [ ] Network tab shows request is being sent
- [ ] Backend terminal shows the request being received
- [ ] Password is at least 8 characters
- [ ] All fields (email, password, full_name) are filled

## What I Fixed

1. ✅ Better error messages - now shows actual error from backend
2. ✅ Console logging - check browser console (F12) for details
3. ✅ Network error detection - detects if backend is down
4. ✅ Backend validation - validates password length and required fields
5. ✅ Test script - `./test_backend.sh` to verify backend

## Next Steps

1. **Open browser console (F12 → Console tab)**
2. **Try registration again**
3. **Check what error appears in console**
4. **Share the error message** and I can help fix it

The improved error handling will now show you the exact problem!

