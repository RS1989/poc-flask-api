from models import User
from repository.user_repository import UserRepository

class AuthLogic:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def authenticate(self, username: str, password: str) -> User | None:
        user = self.user_repository.get_user_by_username(username)
        if user and user.password_plain == password:
            return user
        return None