from fastapi import APIRouter, HTTPException, status
from app.schemas.auth_schema import UserRegister, UserLogin, Token
from app.core.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserRegister):
    """Register a new user"""
    import logging
    import re
    
    logger = logging.getLogger(__name__)
    
    try:
        logger.info(f"Registration attempt for email: {user_data.email}")
        
        # Validate input
        if not user_data.email or not user_data.password or not user_data.full_name:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email, password, and full name are required"
            )
        
        # Validate password length
        if len(user_data.password) < 6:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password must be at least 6 characters long"
            )
        
        # Validate email format
        if not re.match(r"[^@]+@[^@]+\.[^@]+", user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid email format"
            )
        
        # Hash password
        logger.info("Hashing password...")
        hashed_password = hash_password(user_data.password)
        logger.info("Password hashed successfully")
        
        # TODO: Save user to database when database is set up
        # For now, we'll just create the token without saving to database
        
        # Create access token
        logger.info("Creating access token...")
        try:
            access_token = create_access_token(data={"sub": user_data.email})
            logger.info("Access token created successfully")
        except Exception as token_error:
            logger.error(f"Error creating token: {str(token_error)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create access token: {str(token_error)}"
            )
        
        logger.info(f"Registration successful for: {user_data.email}")
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
        
    except HTTPException as http_exc:
        logger.error(f"HTTP Exception during registration: {http_exc.detail}")
        raise http_exc
    except Exception as e:
        logger.error(f"Unexpected error during registration: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Registration failed: {str(e)}"
        )


@router.post("/login", response_model=Token)
async def login(user_data: UserLogin):
    """Login user and return access token"""
    import logging
    
    logger = logging.getLogger(__name__)
    
    try:
        logger.info(f"Login attempt for email: {user_data.email}")
        
        # Validate input
        if not user_data.email or not user_data.password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email and password are required"
            )
        
        # TODO: Verify user credentials against database when database is set up
        # For now, we'll just create a token for any valid email/password combination
        # In production, you should:
        # 1. Fetch user from database by email
        # 2. Verify password hash using verify_password()
        # 3. If valid, create token
        
        # Create access token
        logger.info("Creating access token...")
        try:
            access_token = create_access_token(data={"sub": user_data.email})
            logger.info("Access token created successfully")
        except Exception as token_error:
            logger.error(f"Error creating token: {str(token_error)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create access token: {str(token_error)}"
            )
        
        logger.info(f"Login successful for: {user_data.email}")
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
        
    except HTTPException as http_exc:
        logger.error(f"HTTP Exception during login: {http_exc.detail}")
        raise http_exc
    except Exception as e:
        logger.error(f"Unexpected error during login: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Login failed: {str(e)}"
        )