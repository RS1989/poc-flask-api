from sqlalchemy import select
from db import SessionLocal
from models import User

def seed_users():
    with SessionLocal() as s:
        exists = s.scalar(select(User).where(User.username == "admin"))
        if not exists:
            s.add(User(username="admin", password_plain="admin123"))
            s.commit()
            print("admin seeded")
        else:
            print("admin already exists")

if __name__ == "__main__":
    seed_users()
