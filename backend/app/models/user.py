from datetime import datetime
from typing import Optional
from app.models.base import BaseModelSchema


class User(BaseModelSchema):
    """User model"""
    email: str
    full_name: Optional[str] = None
    category: Optional[str] = None  # SC, ST, OBC, General, etc.
    income_range: Optional[str] = None  # Below 1L, 1L-3L, etc.
    state: Optional[str] = None
    is_active: bool = True
    hashed_password: Optional[str] = None

