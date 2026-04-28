from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str

class UserCreate(BaseModel):
    username: str
    role: str
    active: bool = True

class AlertCreate(BaseModel):
    origen: str
    severidad: str
``