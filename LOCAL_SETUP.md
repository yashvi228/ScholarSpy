# Local Development Setup (Without Docker)

This guide helps you run ScholarLens locally without Docker.

## Prerequisites

- Python 3.11+
- Node.js 18+
- ElasticSearch 8.11+ (or use Docker just for ElasticSearch)

## Step 1: Setup ElasticSearch

### Option A: Use Docker for ElasticSearch only
```bash
docker run -d \
  --name elasticsearch \
  -p 9201:9200 \
  -e "discovery.type=single-node" \
  -e "xpack.security.enabled=false" \
  -e "ES_JAVA_OPTS=-Xms512m -Xmx512m" \
  docker.elastic.co/elasticsearch/elasticsearch:8.11.0
```

### Option B: Install ElasticSearch locally
Download from: https://www.elastic.co/downloads/elasticsearch

## Step 2: Setup Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cat > .env << EOF
ELASTICSEARCH_URL=http://localhost:9201
ELASTICSEARCH_INDEX=scholarships
SECRET_KEY=your-secret-key-change-in-production
CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]
DEBUG=True
EOF

# Run backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: http://localhost:8000

## Step 3: Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
echo "VITE_API_BASE_URL=http://localhost:8000/api/v1" > .env

# Run frontend
npm run dev
```

Frontend will be available at: http://localhost:5173 (or port shown in terminal)

## Step 4: Verify Setup

1. **ElasticSearch**: http://localhost:9201/_cluster/health
2. **Backend API**: http://localhost:8000/health
3. **API Docs**: http://localhost:8000/docs
4. **Frontend**: http://localhost:5173

## Quick Start Scripts

### macOS/Linux - start.sh
```bash
#!/bin/bash
# Start ElasticSearch
docker run -d --name elasticsearch -p 9201:9200 \
  -e "discovery.type=single-node" \
  -e "xpack.security.enabled=false" \
  -e "ES_JAVA_OPTS=-Xms512m -Xmx512m" \
  docker.elastic.co/elasticsearch/elasticsearch:8.11.0

# Wait for ElasticSearch
sleep 10

# Start Backend (in new terminal)
cd backend
source venv/bin/activate
uvicorn app.main:app --reload &

# Start Frontend (in new terminal)
cd frontend
npm run dev &
```

### Stop Script - stop.sh
```bash
#!/bin/bash
docker stop elasticsearch
docker rm elasticsearch
pkill -f uvicorn
pkill -f "npm run dev"
```

## Troubleshooting

### Backend can't connect to ElasticSearch
- Make sure ElasticSearch is running: `curl http://localhost:9201/_cluster/health`
- Check ELASTICSEARCH_URL in backend/.env matches the port

### Frontend can't connect to Backend
- Check VITE_API_BASE_URL in frontend/.env
- Make sure backend is running on port 8000
- Check CORS settings in backend

### Port conflicts
- Change ports in .env files
- Kill processes using ports: `lsof -i :8000` then `kill -9 <PID>`

