from fastapi import APIRouter, Depends, HTTPException, status
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.user_schema import UserProfile, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserProfile)
async def get_current_user_profile(current_user: User = Depends(get_current_user)):
    """Get current user's profile"""
    # TODO: Fetch user profile from database
    return {
        "id": current_user.id,
        "email": current_user.email,
        "full_name": current_user.full_name,
        "category": current_user.category,
        "income_range": current_user.income_range,
        "state": current_user.state,
        "created_at": current_user.created_at
    }


@router.put("/me", response_model=UserProfile)
async def update_user_profile(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update current user's profile"""
    # TODO: Update user in database
    return {
        "id": current_user.id,
        "email": current_user.email,
        "full_name": user_update.full_name or current_user.full_name,
        "category": user_update.category or current_user.category,
        "income_range": user_update.income_range or current_user.income_range,
        "state": user_update.state or current_user.state,
        "created_at": current_user.created_at
    }


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(current_user: User = Depends(get_current_user)):
    """Delete current user's account"""
    # TODO: Delete user from database
    return None

