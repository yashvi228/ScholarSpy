from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from app.config import settings
from app.services.scraper.govt_scraper import GovtScraper
from app.services.scraper.private_scraper import PrivateScraper
import logging

logger = logging.getLogger(__name__)

scheduler = AsyncIOScheduler()


async def run_scrapers():
    """Run all scholarship scrapers"""
    logger.info("Starting scholarship scraping job")
    
    try:
        # Run government scrapers
        govt_scraper = GovtScraper()
        await govt_scraper.scrape_all()
        
        # Run private scrapers
        private_scraper = PrivateScraper()
        await private_scraper.scrape_all()
        
        logger.info("Scholarship scraping job completed successfully")
    except Exception as e:
        logger.error(f"Error during scraping: {str(e)}", exc_info=True)


def start_scheduler():
    """Start the background scheduler"""
    # Schedule scraping job to run daily at 2 AM
    scheduler.add_job(
        run_scrapers,
        trigger=CronTrigger(hour=2, minute=0),
        id="daily_scraping",
        name="Daily Scholarship Scraping",
        replace_existing=True
    )
    
    scheduler.start()
    logger.info("Scheduler started")


def stop_scheduler():
    """Stop the background scheduler"""
    scheduler.shutdown()
    logger.info("Scheduler stopped")

