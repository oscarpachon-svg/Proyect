class UserService:

    def create_user(self, user):
        return {
            "usuario": user.username,
            "rol": user.role,
            "activo": user.active
        }