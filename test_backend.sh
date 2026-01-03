#!/bin/bash

echo "🧪 Testing Backend Connection..."
echo ""

# Test health endpoint
echo "1. Testing /health endpoint:"
curl -s http://localhost:8000/health || echo "❌ Backend not responding on port 8000"
echo ""
echo ""

# Test root endpoint
echo "2. Testing / endpoint:"
curl -s http://localhost:8000/ || echo "❌ Backend not responding"
echo ""
echo ""

# Test registration endpoint
echo "3. Testing /api/v1/auth/register endpoint:"
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "test1234",
    "full_name": "Test User"
  }' 2>/dev/null | python3 -m json.tool 2>/dev/null || echo "❌ Registration endpoint not working"
echo ""
echo ""

echo "✅ If you see JSON responses above, backend is working!"
echo "❌ If you see errors, backend is not running or not accessible"

