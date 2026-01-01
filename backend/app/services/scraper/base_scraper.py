from abc import ABC, abstractmethod
from typing import List
from app.models.scholarship import Scholarship
from app.database.elastic_client import ElasticClient
from app.utils.data_cleaner import DataCleaner
import logging

logger = logging.getLogger(__name__)


class BaseScraper(ABC):
    """Base class for all scrapers"""
    
    def __init__(self):
        self.elastic_client = ElasticClient()
        self.data_cleaner = DataCleaner()
    
    @abstractmethod
    async def scrape_all(self) -> List[Scholarship]:
        """Scrape all scholarships from the source"""
        pass
    
    @abstractmethod
    async def scrape_page(self, url: str) -> List[Scholarship]:
        """Scrape a single page"""
        pass
    
    async def save_scholarships(self, scholarships: List[Scholarship]):
        """Save scholarships to ElasticSearch"""
        cleaned_scholarships = [
            self.data_cleaner.clean(scholarship) for scholarship in scholarships
        ]
        
        for scholarship in cleaned_scholarships:
            try:
                await self.elastic_client.index_scholarship(scholarship)
                logger.info(f"Indexed scholarship: {scholarship.title}")
            except Exception as e:
                logger.error(f"Error indexing scholarship {scholarship.title}: {str(e)}")

