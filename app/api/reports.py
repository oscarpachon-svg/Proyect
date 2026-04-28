from fastapi import APIRouter
from app.services.report_service import ReportService

router = APIRouter()
service = ReportService()

@router.get("/{tipo}")
def report(tipo: str):
    return service.generate(tipo)