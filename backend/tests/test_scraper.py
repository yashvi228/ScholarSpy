import pytest
from app.services.scraper.govt_scraper import GovtScraper
from app.services.scraper.private_scraper import PrivateScraper


@pytest.mark.asyncio
async def test_govt_scraper():
    """Test government scraper"""
    scraper = GovtScraper()
    # TODO: Implement actual test with mock data
    assert scraper is not None


@pytest.mark.asyncio
async def test_private_scraper():
    """Test private scraper"""
    scraper = PrivateScraper()
    # TODO: Implement actual test with mock data
    assert scraper is not None

