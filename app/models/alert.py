from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.db.base import Base

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    origen = Column(String, nullable=False)
    severidad = Column(String, nullable=False)
    estado = Column(String, default="PENDIENTE")
    fecha = Column(DateTime, default=datetime.utcnow)