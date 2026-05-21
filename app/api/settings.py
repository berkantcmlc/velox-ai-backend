from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.core.database import get_db
from app.models.user import User
from jose import jwt
from app.core.config import settings as app_settings
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

router = APIRouter(prefix="/settings", tags=["settings"])
security = HTTPBearer()

class UserSettings(BaseModel):
    username: Optional[str] = None
    company_name: Optional[str] = None
    company_email: Optional[str] = None
    personal_email: Optional[str] = None
    company_address: Optional[str] = None
    password: Optional[str] = None

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(credentials.credentials, app_settings.SECRET_KEY, algorithms=["HS256"])
        user = db.query(User).filter(User.id == int(payload["sub"])).first()
        if not user:
            raise HTTPException(status_code=401, detail="Kullanıcı bulunamadı")
        return user
    except:
        raise HTTPException(status_code=401, detail="Geçersiz token")

@router.get("/me")
def get_settings(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "company_name": current_user.company_name or "",
        "company_email": current_user.company_email or "",
        "company_address": current_user.company_address or "",
        "username": current_user.username or "",
    }

@router.put("/update")
def update_settings(data: UserSettings, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if data.company_name is not None:
        current_user.company_name = data.company_name
    if data.personal_email is not None:
        current_user.email = data.personal_email
    if data.company_email is not None:
        current_user.company_email = data.company_email
    if data.company_address is not None:
        current_user.company_address = data.company_address
    if data.username is not None:
        current_user.username = data.username
    if data.password:
        import bcrypt
        current_user.hashed_password = bcrypt.hashpw(data.password.encode(), bcrypt.gensalt()).decode()
    db.commit()
    db.refresh(current_user)
    return {
        "success": True,
        "user": {
            "id": current_user.id,
            "full_name": current_user.full_name,
            "email": current_user.email,
            "company_name": current_user.company_name or "",
            "company_email": current_user.company_email or "",
            "company_address": current_user.company_address or "",
            "username": current_user.username or "",
        }
    }