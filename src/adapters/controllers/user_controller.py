from fastapi import HTTPException

class UserController:

    def __init__(self, create_user_usecase):
        self.create_user_uc = create_user_usecase

    def create(self, name: str, email: str):
        try:
            return self.create_user_uc.execute(name, email)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))