from models import UserEntity
from repository.user_repository import UserRepository
from schema.user.user import UserCreate, UserRead

class UserLogic:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def create_user(self, dto: UserCreate) -> UserRead:
        user = UserEntity(username=dto.user_name, password_plain=dto.password)
        self.user_repository.create_user(user)
        self.user_repository.commit()
        return UserRead.model_validate(user)

    def get_all(self) -> list[UserRead]:
        users = self.user_repository.get_all_users()
        return [UserRead.model_validate(u) for u in users]