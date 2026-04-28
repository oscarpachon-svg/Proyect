from fastapi import APIRouter
from app.services.device_service import DeviceService

router = APIRouter()
service = DeviceService()

@router.get("/{device_id}")
def device_status(device_id: str):
    return service.status(device_id)