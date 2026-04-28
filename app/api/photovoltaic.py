from fastapi import APIRouter
from app.services.photovoltaic_service import PhotovoltaicService

router = APIRouter()
service = PhotovoltaicService()

@router.get("/{location}")
def status(location: str):
    return service.get_status(location)