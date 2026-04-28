from fastapi import APIRouter
from app.services.cctv_service import CCTVService

router = APIRouter()
service = CCTVService()

@router.get("/camera/{camera_id}")
def view_camera(camera_id: str):
    return service.view_camera(camera_id)

@router.get("/events")
def get_events():
    return service.get_events()
``