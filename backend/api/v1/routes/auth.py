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