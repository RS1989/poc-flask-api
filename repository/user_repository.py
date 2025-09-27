from sqlalchemy.orm import Session
from sqlalchemy import select
from models import User, Item

class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_user_by_username(self, username: str) -> User | None:
        return self.session.query(User).filter(User.username == username).first()

    def create_user(self, user: User):
        self.session.add(user)

    def get_all_users(self) -> list[User]:
        return list(self.session.scalars(select(User)).all())