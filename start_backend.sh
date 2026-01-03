#!/bin/bash

cd /Users/owner/Desktop/Django/hackathon/backend

# Activate virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
fi

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cat > .env << 'EOF'
ELASTICSEARCH_URL=http://localhost:9201
ELASTICSEARCH_INDEX=scholarships
SECRET_KEY=dev-secret-key-change-me
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]
DEBUG=True
EOF
fi

# Set PYTHONPATH to include backend directory
export PYTHONPATH="/Users/owner/Desktop/Django/hackathon/backend:$PYTHONPATH"

echo "🚀 Starting Backend Server..."
echo "📍 Backend will be available at: http://localhost:8000"
echo "📚 API Docs will be available at: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop"
echo ""

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

