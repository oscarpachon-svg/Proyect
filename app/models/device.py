from sqlalchemy import Column, Integer, String
from app.db.base import Base

class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    tipo = Column(String)  # CCTV, IOT, BIOMETRICO, FV
    estado = Column(String)
