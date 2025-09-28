from sqlalchemy.orm import Session
from sqlalchemy import select
from models import UserEntity

class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_user_by_username(self, username: str) -> UserEntity | None:
        return self.session.query(UserEntity).filter(UserEntity.username == username).first()

    def create_user(self, user: UserEntity):
        self.session.add(user)

    def get_all_users(self) -> list[UserEntity]:
        return list(self.session.scalars(select(UserEntity)).all())

    def commit(self):
        self.session.commit()