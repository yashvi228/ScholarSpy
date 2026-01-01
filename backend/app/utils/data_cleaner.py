from app.models.scholarship import Scholarship
from app.services.scraper.utils import parse_amount, parse_date, extract_category
import re


class DataCleaner:
    """Clean and normalize scraped data"""
    
    def clean(self, scholarship: Scholarship) -> Scholarship:
        """Clean scholarship data"""
        # Clean title
        scholarship.title = self._clean_text(scholarship.title)
        
        # Clean description
        scholarship.description = self._clean_text(scholarship.description)
        
        # Extract and normalize amount
        if scholarship.amount is None and scholarship.description:
            scholarship.amount = parse_amount(scholarship.description)
        
        # Extract category if not set
        if not scholarship.category and scholarship.eligibility_criteria:
            scholarship.category = extract_category(scholarship.eligibility_criteria)
        
        # Normalize state
        if scholarship.state:
            scholarship.state = scholarship.state.strip().title()
        
        # Clean eligibility criteria
        if scholarship.eligibility_criteria:
            scholarship.eligibility_criteria = self._clean_text(
                scholarship.eligibility_criteria
            )
        
        return scholarship
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        if not text:
            return ""
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s.,!?;:()\-]', '', text)
        
        return text.strip()

