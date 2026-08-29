from fastapi import APIRouter
from helpers.model_loader import model_loader

router = APIRouter()


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        model = model_loader.load_model()
        classes = model_loader.get_classes()
        
        return {
            "status": "healthy",
            "model_loaded": True,
            "classes": classes
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e)
        }
