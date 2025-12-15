from fastapi import FastAPI
from pydantic import BaseModel
from src.adapters.repositores.in_memory_user_repo import InMemoryUserRepo
from src.usecases.create_user_usecase import CreateUserUseCase
from src.adapters.controllers.user_controller import UserController

app = FastAPI()
repo = InMemoryUserRepo()
uc = CreateUserUseCase(repo)
ctl = UserController(uc)

class UserRequest(BaseModel):
    name: str
    email: str

@app.post("/users")
def create_user(request: UserRequest):
    return ctl.create(request.name, request.email)