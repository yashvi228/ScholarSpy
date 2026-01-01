from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


class UserProfile(BaseModel):
    """User profile response schema"""
    id: str
    email: EmailStr
    full_name: Optional[str] = None
    category: Optional[str] = None
    income_range: Optional[str] = None
    state: Optional[str] = None
    created_at: datetime


class UserUpdate(BaseModel):
    """User profile update schema"""
    full_name: Optional[str] = None
    category: Optional[str] = None
    income_range: Optional[str] = None
    state: Optional[str] = None

