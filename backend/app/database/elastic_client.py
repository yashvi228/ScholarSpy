from elasticsearch import AsyncElasticsearch
from app.config import settings
from app.models.scholarship import Scholarship
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class ElasticClient:
    """ElasticSearch client wrapper"""
    
    def __init__(self):
        self.client: Optional[AsyncElasticsearch] = None
    
    async def connect(self):
        """Connect to ElasticSearch"""
        if not self.client:
            self.client = AsyncElasticsearch(
                [settings.ELASTICSEARCH_URL],
                request_timeout=30
            )
            await self._ensure_index_exists()
    
    async def disconnect(self):
        """Disconnect from ElasticSearch"""
        if self.client:
            await self.client.close()
            self.client = None
    
    async def _ensure_index_exists(self):
        """Ensure the scholarships index exists with proper mapping"""
        if not self.client:
            await self.connect()
        
        index_name = settings.ELASTICSEARCH_INDEX
        
        if not await self.client.indices.exists(index=index_name):
            mapping = {
                "mappings": {
                    "properties": {
                        "title": {"type": "text", "analyzer": "standard"},
                        "description": {"type": "text"},
                        "provider": {"type": "keyword"},
                        "amount": {"type": "float"},
                        "amount_type": {"type": "keyword"},
                        "category": {"type": "keyword"},
                        "state": {"type": "keyword"},
                        "eligibility_criteria": {"type": "text"},
                        "application_deadline": {"type": "date"},
                        "application_link": {"type": "keyword"},
                        "source_url": {"type": "keyword"},
                        "tags": {"type": "keyword"},
                        "is_active": {"type": "boolean"},
                        "created_at": {"type": "date"},
                        "updated_at": {"type": "date"}
                    }
                }
            }
            
            await self.client.indices.create(index=index_name, body=mapping)
            logger.info(f"Created ElasticSearch index: {index_name}")
    
    async def index_scholarship(self, scholarship: Scholarship):
        """Index a scholarship document"""
        if not self.client:
            await self.connect()
        
        doc = scholarship.model_dump(exclude_none=True)
        
        if scholarship.id:
            await self.client.index(
                index=settings.ELASTICSEARCH_INDEX,
                id=scholarship.id,
                document=doc
            )
        else:
            await self.client.index(
                index=settings.ELASTICSEARCH_INDEX,
                document=doc
            )
    
    async def search(self, query: Dict[str, Any], from_: int = 0, size: int = 20) -> Dict:
        """Search scholarships"""
        if not self.client:
            await self.connect()
        
        response = await self.client.search(
            index=settings.ELASTICSEARCH_INDEX,
            query=query,
            from_=from_,
            size=size
        )
        # ElasticSearch 8.x returns ObjectApiResponse which is dict-like
        # Access body property if it exists, otherwise use response directly
        if hasattr(response, 'body'):
            return response.body
        # If it's already a dict-like object, return as-is
        return response
    
    async def get(self, doc_id: str) -> Optional[Dict]:
        """Get a document by ID"""
        if not self.client:
            await self.connect()
        
        try:
            return await self.client.get(
                index=settings.ELASTICSEARCH_INDEX,
                id=doc_id
            )
        except Exception:
            return None

