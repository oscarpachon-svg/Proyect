from fastapi import APIRouter
from app.models.schemas import AlertCreate
from app.services.alert_service import AlertService

router = APIRouter()
service = AlertService()

@router.post("/")
def create_alert(alert: AlertCreate):
    return service.create(alert)
``