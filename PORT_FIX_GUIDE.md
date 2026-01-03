# Port Conflict Fix Guide

## The Problem
- Port 8000 is already in use (backend)
- Port 9200 is already in use (ElasticSearch - old container)

## Quick Fix

### Step 1: Kill processes using the ports
```bash
cd /Users/owner/Desktop/Django/hackathon
./kill_ports.sh
```

### Step 2: Clean up old Docker containers
```bash
./cleanup_and_start.sh
```

### Step 3: Start services (choose one)

#### Option A: Run Locally (Recommended)
```bash
# Terminal 1: ElasticSearch
./start_elasticsearch.sh

# Terminal 2: Backend  
./start_backend.sh

# Terminal 3: Frontend
./start_frontend.sh
```

#### Option B: Use Docker Compose
```bash
docker-compose up -d
```

## Manual Fix

If scripts don't work, do it manually:

### 1. Find and kill process on port 8000
```bash
lsof -i :8000
# Note the PID, then:
kill -9 <PID>
```

### 2. Stop old ElasticSearch containers
```bash
docker ps -a | grep elasticsearch
docker stop <container_id>
docker rm <container_id>
```

### 3. Verify ports are free
```bash
lsof -i :8000
lsof -i :9201
# Should show nothing
```

### 4. Start services
```bash
# Backend
cd backend
source venv/bin/activate
export PYTHONPATH="/Users/owner/Desktop/Django/hackathon/backend:$PYTHONPATH"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Verify Everything Works

1. **Backend**: http://localhost:8000/health
2. **ElasticSearch**: http://localhost:9201/_cluster/health
3. **Frontend**: http://localhost:5173

## Common Issues

### "Address already in use" persists
- Wait 10 seconds after killing process
- Check again: `lsof -i :8000`
- Try a different port in docker-compose.yml or start script

### Docker container won't stop
```bash
docker ps -a
docker stop <container_id> --force
docker rm <container_id> --force
```

### Multiple uvicorn processes
```bash
ps aux | grep uvicorn
kill -9 <PID>
```

