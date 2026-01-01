from typing import List
from bs4 import BeautifulSoup
import aiohttp
from app.models.scholarship import Scholarship
from app.services.scraper.base_scraper import BaseScraper
from app.config import settings
import logging

logger = logging.getLogger(__name__)


class GovtScraper(BaseScraper):
    """Scraper for government scholarship portals"""
    
    GOVT_PORTALS = [
        "https://scholarships.gov.in/",
        "https://www.nsp.gov.in/",
    ]
    
    async def scrape_all(self) -> List[Scholarship]:
        """Scrape all government portals"""
        all_scholarships = []
        
        for portal_url in self.GOVT_PORTALS:
            try:
                scholarships = await self.scrape_page(portal_url)
                all_scholarships.extend(scholarships)
            except Exception as e:
                logger.error(f"Error scraping {portal_url}: {str(e)}")
        
        await self.save_scholarships(all_scholarships)
        return all_scholarships
    
    async def scrape_page(self, url: str) -> List[Scholarship]:
        """Scrape a government portal page"""
        scholarships = []
        
        headers = {
            "User-Agent": settings.USER_AGENT
        }
        
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(url, headers=headers) as response:
                    if response.status == 200:
                        html = await response.text()
                        soup = BeautifulSoup(html, 'html.parser')
                        
                        # TODO: Implement specific parsing logic for each portal
                        # This is a template - actual implementation depends on portal structure
                        scholarship_cards = soup.find_all('div', class_='scholarship-card')
                        
                        for card in scholarship_cards:
                            try:
                                scholarship = Scholarship(
                                    title=card.find('h3').text.strip() if card.find('h3') else "N/A",
                                    description=card.find('p').text.strip() if card.find('p') else "",
                                    provider="Government",
                                    source_url=url,
                                    application_link=card.find('a', href=True)['href'] if card.find('a', href=True) else None
                                )
                                scholarships.append(scholarship)
                            except Exception as e:
                                logger.error(f"Error parsing scholarship card: {str(e)}")
            except Exception as e:
                logger.error(f"Error fetching {url}: {str(e)}")
        
        return scholarships

