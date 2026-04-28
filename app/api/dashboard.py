from fastapi import APIRouter
from app.services.dashboard_service import DashboardService

router = APIRouter()
service = DashboardService()

@router.get("/")
def dashboard():
    return service.get_dashboard()
