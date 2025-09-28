from sqlalchemy import select
from db import engine, SessionLocal, Base
from models import UserEntity, Item

def init_db():
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as session:

        user_exists = session.scalar(select(UserEntity).where(UserEntity.username == "admin"))
        if not user_exists:
            session.add(UserEntity(username="admin", password_plain="admin123"))
        session.commit()

if __name__ == "__main__":
    init_db()
    print("DB initialized.")
