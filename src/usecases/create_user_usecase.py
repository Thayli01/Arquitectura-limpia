import uuid
from src.domain.ports.user_repository import UserRepository

class CreateUserUseCase:

    def __init__(self, repo: UserRepository):
        self.repo = repo

    def execute(self, name: str, email: str):
        if self.repo.find_by_email(email):
            raise ValueError("Email already registered")
        return self.repo.create(name=name, email=email)