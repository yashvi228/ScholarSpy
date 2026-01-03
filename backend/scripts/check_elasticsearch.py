#!/usr/bin/env python3
"""Quick script to check if ElasticSearch is running"""

import asyncio
import aiohttp
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.config import settings

async def check_elasticsearch():
    """Check if ElasticSearch is accessible"""
    url = settings.ELASTICSEARCH_URL
    
    print(f"🔍 Checking ElasticSearch at {url}...")
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{url}/_cluster/health", timeout=aiohttp.ClientTimeout(total=5)) as resp:
                if resp.status == 200:
                    health = await resp.json()
                    print(f"✅ ElasticSearch is running!")
                    print(f"   Status: {health.get('status', 'unknown')}")
                    print(f"   Cluster: {health.get('cluster_name', 'unknown')}")
                    print(f"   Nodes: {health.get('number_of_nodes', 'unknown')}")
                    return True
                else:
                    print(f"❌ ElasticSearch responded with status {resp.status}")
                    return False
    except aiohttp.ClientError as e:
        print(f"❌ Cannot connect to ElasticSearch")
        print(f"   Error: {str(e)}")
        print(f"\n💡 Start ElasticSearch:")
        print(f"   ./start_elasticsearch.sh")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    result = asyncio.run(check_elasticsearch())
    sys.exit(0 if result else 1)

