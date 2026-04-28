
from fastapi import FastAPI
from app.api import (
    auth, users, cctv, biometrics, iot, photovoltaic,
    dashboard, alerts, reports, history, devices
)

app = FastAPI(
    title="SIA-CPF",
    version="1.0.0",
    description="Sistema Integrado de Administración - Control y Protección Física"
)

app.include_router(auth.router, prefix="/auth", tags=["Autenticación"])
app.include_router(users.router, prefix="/users", tags=["Usuarios"])
app.include_router(cctv.router, prefix="/cctv", tags=["CCTV"])
app.include_router(biometrics.router, prefix="/biometrics", tags=["Biométricos"])
app.include_router(iot.router, prefix="/iot", tags=["IoT"])
app.include_router(photovoltaic.router, prefix="/photovoltaic", tags=["Fotovoltaico"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
app.include_router(alerts.router, prefix="/alerts", tags=["Alertas"])
app.include_router(reports.router, prefix="/reports", tags=["Reportes"])
app.include_router(history.router, prefix="/history", tags=["Históricos"])
app.include_router(devices.router, prefix="/devices", tags=["Dispositivos"])
