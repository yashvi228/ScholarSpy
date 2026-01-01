from fastapi import APIRouter, Depends, Query, HTTPException
from typing import List, Optional
from app.dependencies import get_optional_user
from app.models.user import User
from app.schemas.scholarship_schema import ScholarshipResponse, ScholarshipSearch
from app.services.search.elastic_service import ElasticService
from app.services.eligibility.matcher import EligibilityMatcher

router = APIRouter(prefix="/scholarships", tags=["Scholarships"])


@router.get("/", response_model=List[ScholarshipResponse])
async def search_scholarships(
    query: Optional[str] = Query(None, description="Search query"),
    category: Optional[str] = Query(None, description="Category filter"),
    state: Optional[str] = Query(None, description="State filter"),
    min_amount: Optional[float] = Query(None, description="Minimum amount"),
    max_amount: Optional[float] = Query(None, description="Maximum amount"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user: Optional[User] = Depends(get_optional_user)
):
    """Search scholarships with filters"""
    search_params = ScholarshipSearch(
        query=query,
        category=category,
        state=state,
        min_amount=min_amount,
        max_amount=max_amount,
        page=page,
        page_size=page_size
    )
    
    # Search in ElasticSearch
    elastic_service = ElasticService()
    results = await elastic_service.search(search_params)
    
    # If user is authenticated, calculate eligibility scores
    if current_user:
        matcher = EligibilityMatcher()
        for scholarship in results:
            scholarship.eligibility_score = matcher.calculate_score(
                scholarship, current_user
            )
            # Sort by eligibility score
            results.sort(key=lambda x: x.eligibility_score or 0, reverse=True)
    
    return results


@router.get("/{scholarship_id}", response_model=ScholarshipResponse)
async def get_scholarship_details(
    scholarship_id: str,
    current_user: Optional[User] = Depends(get_optional_user)
):
    """Get detailed information about a specific scholarship"""
    elastic_service = ElasticService()
    scholarship = await elastic_service.get_by_id(scholarship_id)
    
    if not scholarship:
        raise HTTPException(status_code=404, detail="Scholarship not found")
    
    # Calculate eligibility if user is authenticated
    if current_user:
        matcher = EligibilityMatcher()
        scholarship.eligibility_score = matcher.calculate_score(
            scholarship, current_user
        )
    
    return scholarship


@router.get("/recommended/list", response_model=List[ScholarshipResponse])
async def get_recommended_scholarships(
    limit: int = Query(10, ge=1, le=50),
    current_user: User = Depends(get_optional_user)
):
    """Get personalized recommended scholarships for the user"""
    if not current_user:
        raise HTTPException(
            status_code=401,
            detail="Authentication required for recommendations"
        )
    
    elastic_service = ElasticService()
    matcher = EligibilityMatcher()
    
    # Get all scholarships and score them
    all_scholarships = await elastic_service.get_all()
    
    scored_scholarships = []
    for scholarship in all_scholarships:
        score = matcher.calculate_score(scholarship, current_user)
        if score and score > 0.5:  # Only include relevant scholarships
            scholarship.eligibility_score = score
            scored_scholarships.append(scholarship)
    
    # Sort by score and return top results
    scored_scholarships.sort(key=lambda x: x.eligibility_score or 0, reverse=True)
    return scored_scholarships[:limit]

