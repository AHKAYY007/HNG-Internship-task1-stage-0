from typing import Optional

from fastapi import APIRouter, Query

from app.api_service import classify

router = APIRouter(
    prefix="/classify",
    tags=["classify"],
)


@router.get("/")
async def get_classifier(name: Optional[str] = Query(default=None)):
    """GET /api/classify — classify a name via Genderize."""
    
    return await classify(name)