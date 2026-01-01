import pytest
from app.services.eligibility.matcher import EligibilityMatcher
from app.models.scholarship import Scholarship
from app.models.user import User


@pytest.mark.asyncio
async def test_eligibility_matching():
    """Test eligibility matching"""
    matcher = EligibilityMatcher()
    
    scholarship = Scholarship(
        title="Test Scholarship",
        description="Test",
        provider="Test",
        category="SC",
        state="Karnataka",
        source_url="https://test.com"
    )
    
    user = User(
        email="test@example.com",
        category="SC",
        state="Karnataka"
    )
    
    score = matcher.calculate_score(scholarship, user)
    assert score is not None
    assert 0.0 <= score <= 1.0

