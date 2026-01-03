#!/bin/bash

echo "🧹 Cleaning up old processes and containers..."
echo ""

# Kill processes on ports
echo "1. Freeing ports..."
./kill_ports.sh

# Stop and remove old containers
echo ""
echo "2. Stopping old Docker containers..."
docker stop scholarlens-elasticsearch 2>/dev/null || true
docker rm scholarlens-elasticsearch 2>/dev/null || true
docker stop scholarlens-backend 2>/dev/null || true
docker rm scholarlens-backend 2>/dev/null || true
docker stop scholarlens-frontend 2>/dev/null || true
docker rm scholarlens-frontend 2>/dev/null || true

# Remove any ElasticSearch container using port 9200
docker ps -a | grep elasticsearch | awk '{print $1}' | xargs -r docker rm -f 2>/dev/null || true

echo ""
echo "✅ Cleanup complete!"
echo ""
echo "Now you can start services:"
echo "  Option 1: Use Docker Compose: docker-compose up -d"
echo "  Option 2: Run locally:"
echo "    - Terminal 1: ./start_elasticsearch.sh"
echo "    - Terminal 2: ./start_backend.sh"
echo "    - Terminal 3: ./start_frontend.sh"

