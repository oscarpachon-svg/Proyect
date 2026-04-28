from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import create_access_token

# Simulación de usuarios
USERS = {
    "admin": {"password": "admin123", "rol": "ADMIN"},
    "operador": {"password": "op123", "rol": "OPERADOR"},
    "tecnico": {"password": "tec123", "rol": "TECNICO"},
    "supervisor": {"password": "sup123", "rol": "SUPERVISOR"},
    "gerencia": {"password": "ger123", "rol": "GERENCIA"},
}


class AuthService:

    def login(self, db: Session, username: str, password: str):
        user = db.query(User).filter(
            User.username == username,
            User.active == True
        ).first()

        if not user or user.password != password:
            raise Exception("Credenciales incorrectas")

        token = create_access_token(
            {"sub": user.username, "rol": user.role}
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }
``