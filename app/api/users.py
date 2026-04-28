from fastapi import APIRouter
from app.models.schemas import UserCreate
from app.services.user_service import UserService

router = APIRouter()
service = UserService()

@router.post("/")
def create_user(user: UserCreate):
    return service.create_user(user)
