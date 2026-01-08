from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.config import settings
from app.core.logging import setup_logging
from api.v1.router import api_router
import logging

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(
    title="ScholarLens API",
    description="Scholarship search and matching platform",
    version="1.0.0"
)

# CORS middleware
try:
    cors_origins = settings.CORS_ORIGINS
    logger.info(f"CORS origins configured: {cors_origins}")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
except Exception as e:
    logger.error(f"Error configuring CORS: {str(e)}")
    # Fallback to allow all origins
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Custom exception handler for validation errors
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Custom handler for validation errors to provide clearer error messages"""
    errors = []
    for error_item in exc.errors():
        # Extract field name, skipping 'body' which is the request body wrapper
        loc_list = [str(loc) for loc in error_item.get("loc", []) if loc != "body"]
        field = ".".join(loc_list) if loc_list else "request"
        
        # Get error message
        msg = error_item.get("msg", "Invalid input")
        
        errors.append({
            "field": field,
            "message": str(msg),  # Ensure message is always a string
            "type": error_item.get("type", "validation_error")
        })
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": errors,
            "message": "Validation error. Please check your input."
        }
    )

# Include API router
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"message": "ScholarLens API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

