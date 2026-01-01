from app.database.elastic_client import ElasticClient
import logging

logger = logging.getLogger(__name__)


async def init_database():
    """Initialize database connections and indexes"""
    logger.info("Initializing database...")
    
    elastic_client = ElasticClient()
    await elastic_client.connect()
    
    logger.info("Database initialized successfully")


async def close_database():
    """Close database connections"""
    logger.info("Closing database connections...")
    
    elastic_client = ElasticClient()
    await elastic_client.disconnect()
    
    logger.info("Database connections closed")

