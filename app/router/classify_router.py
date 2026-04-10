from fastapi import APIRouter, Query
from app.api_service import classify

router = APIRouter(
    prefix='/classify',
    tags=['classify']
)

@router.get("/")
async def get_classifier(name: str = Query(...)):
    """GET - CLASSIFIER ENFPOINT"""

    return await classify(name)