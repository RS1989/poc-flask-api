from sqlalchemy import select
from db import engine, SessionLocal, Base
from models import User, Item

def init_db():
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as session:

        user_exists = session.scalar(select(User).where(User.username == "admin"))
        if not user_exists:
            session.add(User(username="admin", password_plain="admin123"))

        has_items = session.scalar(select(Item).limit(1))
        if not has_items:
            session.add_all([
                Item(name="First item"),
                Item(name="Second item"),
                Item(name="Third item"),
            ])
        session.commit()

if __name__ == "__main__":
    init_db()
    print("DB initialized.")
