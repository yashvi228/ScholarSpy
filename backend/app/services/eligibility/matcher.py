from typing import Optional
from app.models.scholarship import Scholarship
from app.models.user import User
from app.services.eligibility.rules import EligibilityRules
import logging

logger = logging.getLogger(__name__)


class EligibilityMatcher:
    """Calculate eligibility scores for scholarships"""
    
    def __init__(self):
        self.rules = EligibilityRules()
    
    def calculate_score(self, scholarship: Scholarship, user: User) -> Optional[float]:
        """Calculate eligibility score (0.0 to 1.0)"""
        if not user or not scholarship:
            return None
        
        score = 0.0
        factors = 0
        
        # Category match (40% weight)
        if scholarship.category and user.category:
            if scholarship.category == user.category:
                score += 0.4
            factors += 1
        
        # State match (30% weight)
        if scholarship.state and user.state:
            if scholarship.state.lower() == user.state.lower():
                score += 0.3
            factors += 1
        
        # Income eligibility (20% weight)
        if scholarship.eligibility_criteria and user.income_range:
            if self.rules.check_income_eligibility(
                scholarship.eligibility_criteria, user.income_range
            ):
                score += 0.2
            factors += 1
        
        # Other criteria match (10% weight)
        if scholarship.eligibility_criteria:
            other_score = self.rules.check_other_criteria(
                scholarship.eligibility_criteria, user
            )
            score += other_score * 0.1
            factors += 1
        
        # Normalize score
        if factors > 0:
            return min(score, 1.0)
        
        return 0.0

