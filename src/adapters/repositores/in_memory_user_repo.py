from typing import Optional
from src.domain.entities.user import User
from src.domain.ports.user_repository import UserRepository

class InMemoryUserRepo(UserRepository):

    def __init__(self):
        self.store = {}

    def create(self, name: str, email: str) -> User:
        user = User(id=str(len(self.store) + 1), name=name, email=email)
        self.store[user.id] = user
        return user

    def find_by_email(self, email: str) -> Optional[User]:
        return next((u for u in self.store.values() if u.email == email), None)