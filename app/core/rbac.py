from fastapi import Depends, HTTPException, status
from app.core.security import get_current_user

def require_roles(*roles):
    def validator(user=Depends(get_current_user)):
        if user.get("rol") not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Acceso no permitido para este rol"
            )
        return user
    return validator
``