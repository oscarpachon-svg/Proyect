from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.auth_service import AuthService
from app.models.schemas import LoginRequest

router = APIRouter()
service = AuthService()

@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    try:
        return service.login(db, data.username, data.password)
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))