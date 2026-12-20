from fastapi import APIRouter

router = APIRouter(prefix="/api")

@router.get("/health")
async def health():
    """
    Health check endpoint for monitoring service availability.

    Returns:
        dict: A health status message
    """
    return {"message": "Good"}