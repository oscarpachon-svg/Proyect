from fastapi import APIRouter
from app.services.iot_service import IoTService

router = APIRouter()
service = IoTService()

@router.get("/{sensor_id}")
def read_sensor(sensor_id: str):
    return service.read_sensor(sensor_id)
