from typing import Optional
from datetime import datetime
import re


def parse_amount(text: str) -> Optional[float]:
    """Parse amount from text (e.g., 'Rs. 50,000' -> 50000.0)"""
    if not text:
        return None
    
    # Remove currency symbols and commas
    cleaned = re.sub(r'[₹Rs.,\s]', '', text)
    
    # Extract numbers
    numbers = re.findall(r'\d+', cleaned)
    if numbers:
        try:
            return float(''.join(numbers))
        except ValueError:
            return None
    
    return None


def parse_date(date_str: str) -> Optional[datetime]:
    """Parse date string to datetime object"""
    if not date_str:
        return None
    
    # Common date formats
    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%Y/%m/%d",
        "%B %d, %Y",
        "%d %B %Y"
    ]
    
    for fmt in formats:
        try:
            return datetime.strptime(date_str.strip(), fmt)
        except ValueError:
            continue
    
    return None


def extract_category(text: str) -> Optional[str]:
    """Extract category (SC, ST, OBC, etc.) from text"""
    categories = ["SC", "ST", "OBC", "General", "EWS", "Minority"]
    
    text_upper = text.upper()
    for category in categories:
        if category in text_upper:
            return category
    
    return None

