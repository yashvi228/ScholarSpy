from typing import Optional
from app.models.user import User
import re


class EligibilityRules:
    """Eligibility checking rules"""
    
    INCOME_RANGES = {
        "below_1l": (0, 100000),
        "1l_3l": (100000, 300000),
        "3l_5l": (300000, 500000),
        "above_5l": (500000, float('inf'))
    }
    
    def check_income_eligibility(
        self, criteria_text: str, user_income_range: str
    ) -> bool:
        """Check if user's income matches scholarship criteria"""
        if not criteria_text or not user_income_range:
            return False
        
        criteria_lower = criteria_text.lower()
        
        # Extract income limits from criteria
        income_patterns = [
            r'income.*?(\d+)\s*lakh',
            r'income.*?(\d+)\s*,\s*(\d+)',
            r'below\s*(\d+)',
        ]
        
        for pattern in income_patterns:
            match = re.search(pattern, criteria_lower)
            if match:
                # TODO: Implement detailed income matching logic
                return True
        
        return False
    
    def check_other_criteria(
        self, criteria_text: str, user: User
    ) -> float:
        """Check other eligibility criteria and return match score"""
        if not criteria_text:
            return 0.0
        
        score = 0.0
        criteria_lower = criteria_text.lower()
        
        # Check for common eligibility keywords
        positive_keywords = [
            "merit", "academic", "performance", "achievement"
        ]
        
        negative_keywords = [
            "not eligible", "excluded", "cannot apply"
        ]
        
        # Count positive matches
        for keyword in positive_keywords:
            if keyword in criteria_lower:
                score += 0.1
        
        # Penalize negative matches
        for keyword in negative_keywords:
            if keyword in criteria_lower:
                score -= 0.2
        
        return max(0.0, min(score, 1.0))

