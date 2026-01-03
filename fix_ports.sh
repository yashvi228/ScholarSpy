#!/bin/bash

echo "🔍 Checking for processes using ports 8000, 9200, 9201..."

# Check port 8000
echo ""
echo "Port 8000 (Backend):"
lsof -i :8000 2>/dev/null || echo "  ✅ Port 8000 is free"

# Check port 9200
echo ""
echo "Port 9200 (ElasticSearch - old):"
lsof -i :9200 2>/dev/null || echo "  ✅ Port 9200 is free"

# Check port 9201
echo ""
echo "Port 9201 (ElasticSearch - new):"
lsof -i :9201 2>/dev/null || echo "  ✅ Port 9201 is free"

echo ""
echo "To kill a process, use: kill -9 <PID>"
echo "Or run: ./kill_ports.sh"

