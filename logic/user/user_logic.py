from models import User
from repository.user_repository import UserRepository

class UserLogic:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def create_user(self, username: str, password_plain: str) -> User:
        new_user = User(username=username, password_plain=password_plain)
        return self.user_repository.create_user(new_user)

    def get_all(self) -> list[User]:
        return self.user_repository.get_all_users()