from typing import List, Optional
from app.database.elastic_client import ElasticClient
from app.schemas.scholarship_schema import ScholarshipResponse, ScholarshipSearch
from app.models.scholarship import Scholarship
import logging

logger = logging.getLogger(__name__)


class ElasticService:
    """Service for ElasticSearch operations"""
    
    def __init__(self):
        self.elastic_client = ElasticClient()
    
    async def search(self, search_params: ScholarshipSearch) -> List[ScholarshipResponse]:
        """Search scholarships with filters"""
        query = {
            "bool": {
                "must": [],
                "filter": []
            }
        }
        
        # Text search
        if search_params.query:
            query["bool"]["must"].append({
                "multi_match": {
                    "query": search_params.query,
                    "fields": ["title^2", "description", "provider"],
                    "fuzziness": "AUTO"
                }
            })
        
        # Category filter
        if search_params.category:
            query["bool"]["filter"].append({
                "term": {"category": search_params.category}
            })
        
        # State filter
        if search_params.state:
            query["bool"]["filter"].append({
                "term": {"state": search_params.state}
            })
        
        # Amount range filter
        if search_params.min_amount or search_params.max_amount:
            amount_range = {}
            if search_params.min_amount:
                amount_range["gte"] = search_params.min_amount
            if search_params.max_amount:
                amount_range["lte"] = search_params.max_amount
            
            query["bool"]["filter"].append({
                "range": {"amount": amount_range}
            })
        
        # If no must clauses, use match_all
        if not query["bool"]["must"]:
            query["bool"]["must"].append({"match_all": {}})
        
        try:
            # Ensure client is connected
            if not self.elastic_client.client:
                await self.elastic_client.connect()
            
            results = await self.elastic_client.search(
                query=query,
                from_=(search_params.page - 1) * search_params.page_size,
                size=search_params.page_size
            )
            
            # ElasticSearch 8.x returns dict from elastic_client.search
            hits = results.get("hits", {}).get("hits", [])
            
            return [
                self._to_response(hit["_source"], hit.get("_id")) for hit in hits
            ]
        except Exception as e:
            logger.error(f"Error searching scholarships: {str(e)}", exc_info=True)
            return []
    
    async def get_by_id(self, scholarship_id: str) -> Optional[ScholarshipResponse]:
        """Get scholarship by ID"""
        try:
            # Ensure client is connected
            if not self.elastic_client.client:
                await self.elastic_client.connect()
            
            result = await self.elastic_client.get(scholarship_id)
            if result and result.get("found"):
                return self._to_response(result["_source"], scholarship_id)
            return None
        except Exception as e:
            logger.error(f"Error getting scholarship {scholarship_id}: {str(e)}")
            return None
    
    async def get_all(self) -> List[ScholarshipResponse]:
        """Get all scholarships (for recommendations)"""
        try:
            # Ensure client is connected
            if not self.elastic_client.client:
                await self.elastic_client.connect()
            
            results = await self.elastic_client.search(
                query={"match_all": {}},
                size=1000  # Adjust as needed
            )
            
            # ElasticSearch 8.x returns dict from elastic_client.search
            hits = results.get("hits", {}).get("hits", [])
            
            return [
                self._to_response(hit["_source"], hit.get("_id"))
                for hit in hits
            ]
        except Exception as e:
            logger.error(f"Error getting all scholarships: {str(e)}", exc_info=True)
            return []
    
    def _to_response(self, source: dict, doc_id: str = None) -> ScholarshipResponse:
        """Convert ElasticSearch document to ScholarshipResponse"""
        # Add id from ElasticSearch _id if not present in source
        if doc_id and "id" not in source:
            source["id"] = doc_id
        return ScholarshipResponse(**source)

