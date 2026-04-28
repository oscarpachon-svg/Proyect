from fastapi import APIRouter
from app.services.history_service import HistoryService

router = APIRouter()
service = HistoryService()

@router.get("/{tipo}")
def history(tipo: str):
    return service.get_history(tipo)