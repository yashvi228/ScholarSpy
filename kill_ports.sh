#!/bin/bash

echo "🛑 Killing processes on ports 8000, 9200, 9201..."

# Kill port 8000
PID_8000=$(lsof -ti :8000 2>/dev/null)
if [ ! -z "$PID_8000" ]; then
    echo "Killing process on port 8000 (PID: $PID_8000)..."
    kill -9 $PID_8000
    echo "✅ Port 8000 freed"
else
    echo "✅ Port 8000 is already free"
fi

# Kill port 9200
PID_9200=$(lsof -ti :9200 2>/dev/null)
if [ ! -z "$PID_9200" ]; then
    echo "Killing process on port 9200 (PID: $PID_9200)..."
    kill -9 $PID_9200
    echo "✅ Port 9200 freed"
else
    echo "✅ Port 9200 is already free"
fi

# Kill port 9201
PID_9201=$(lsof -ti :9201 2>/dev/null)
if [ ! -z "$PID_9201" ]; then
    echo "Killing process on port 9201 (PID: $PID_9201)..."
    kill -9 $PID_9201
    echo "✅ Port 9201 freed"
else
    echo "✅ Port 9201 is already free"
fi

echo ""
echo "✅ All ports should be free now!"
echo "You can now start the services."

