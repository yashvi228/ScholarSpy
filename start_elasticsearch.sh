#!/bin/bash

echo "🔍 Starting ElasticSearch..."

# Check if container already exists
if docker ps -a | grep -q "elasticsearch"; then
    echo "📦 Starting existing ElasticSearch container..."
    docker start elasticsearch
else
    echo "📦 Creating new ElasticSearch container..."
    docker run -d \
      --name elasticsearch \
      -p 9201:9200 \
      -e "discovery.type=single-node" \
      -e "xpack.security.enabled=false" \
      -e "ES_JAVA_OPTS=-Xms512m -Xmx512m" \
      docker.elastic.co/elasticsearch/elasticsearch:8.11.0
fi

echo "⏳ Waiting for ElasticSearch to be ready (this may take 20-30 seconds)..."
sleep 5

# Check if ElasticSearch is ready
for i in {1..30}; do
    if curl -s http://localhost:9201/_cluster/health > /dev/null 2>&1; then
        echo "✅ ElasticSearch is ready!"
        echo "📍 ElasticSearch: http://localhost:9201"
        curl -s http://localhost:9201/_cluster/health | python3 -m json.tool
        exit 0
    fi
    echo "   Waiting... ($i/30)"
    sleep 1
done

echo "⚠️  ElasticSearch is starting but not ready yet."
echo "   Check status: curl http://localhost:9201/_cluster/health"
echo "   Or check logs: docker logs elasticsearch"

