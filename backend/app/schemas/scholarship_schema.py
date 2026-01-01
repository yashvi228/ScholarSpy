from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, HttpUrl


class ScholarshipResponse(BaseModel):
    """Scholarship response schema"""
    id: str
    title: str
    description: str
    provider: str
    amount: Optional[float] = None
    amount_type: Optional[str] = None
    category: Optional[str] = None
    state: Optional[str] = None
    eligibility_criteria: Optional[str] = None
    application_deadline: Optional[datetime] = None
    application_link: Optional[HttpUrl] = None
    source_url: HttpUrl
    tags: Optional[List[str]] = None
    eligibility_score: Optional[float] = None  # 0.0 to 1.0
    created_at: datetime
    updated_at: datetime


class ScholarshipSearch(BaseModel):
    """Scholarship search parameters"""
    query: Optional[str] = None
    category: Optional[str] = None
    state: Optional[str] = None
    min_amount: Optional[float] = None
    max_amount: Optional[float] = None
    page: int = 1
    page_size: int = 20

