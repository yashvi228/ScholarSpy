from datetime import datetime
from typing import Optional, List
from app.models.base import BaseModelSchema


class Scholarship(BaseModelSchema):
    """Scholarship model"""
    title: str
    description: str
    provider: str  # Government/Private organization name
    amount: Optional[float] = None
    amount_type: Optional[str] = None  # Fixed, Variable, Full tuition
    category: Optional[str] = None  # SC, ST, OBC, General, etc.
    state: Optional[str] = None
    eligibility_criteria: Optional[str] = None
    application_deadline: Optional[datetime] = None
    application_link: Optional[str] = None
    source_url: str
    tags: Optional[List[str]] = None
    is_active: bool = True

