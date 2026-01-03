#!/bin/bash

cd /Users/owner/Desktop/Django/hackathon/frontend

# Install dependencies if node_modules doesn't exist
if [ ! -d "node_modules" ]; then
    echo "Installing dependencies..."
    npm install
fi

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    echo "VITE_API_BASE_URL=http://localhost:8000/api/v1" > .env
fi

echo "🚀 Starting Frontend Server..."
echo "📍 Frontend will be available at: http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop"
echo ""

npm run dev

