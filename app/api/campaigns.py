from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.core.database import get_db
from app.services.ai_service import generate_ad_copy, generate_instagram_post

router = APIRouter(prefix="/campaigns", tags=["campaigns"])

class AdCopyRequest(BaseModel):
    business_name: str
    business_type: str
    target_audience: str
    goal: str

class InstagramPostRequest(BaseModel):
    business_name: str
    topic: str
    tone: str = "profesyonel"

@router.post("/generate-ad-copy")
def create_ad_copy(request: AdCopyRequest):
    try:
        result = generate_ad_copy(
            business_name=request.business_name,
            business_type=request.business_type,
            target_audience=request.target_audience,
            goal=request.goal
        )
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-instagram-post")
def create_instagram_post(request: InstagramPostRequest):
    try:
        result = generate_instagram_post(
            business_name=request.business_name,
            topic=request.topic,
            tone=request.tone
        )
        return {"success": True, "post": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))