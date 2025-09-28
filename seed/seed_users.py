from sqlalchemy import select
from db import SessionLocal
from models import UserEntity

def seed_users():
    with SessionLocal() as s:
        exists = s.scalar(select(UserEntity).where(UserEntity.username == "admin"))
        if not exists:
            s.add(UserEntity(username="admin", password_plain="admin123"))
            s.commit()
            print("admin seeded")
        else:
            print("admin already exists")

if __name__ == "__main__":
    seed_users()
