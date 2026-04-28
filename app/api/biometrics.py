from fastapi import APIRouter
from app.services.biometric_service import BiometricService

router = APIRouter()
service = BiometricService()

@router.get("/access-logs")
def access_logs():
    return service.get_logs()