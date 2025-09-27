import os
import pytest
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

os.environ["DATABASE_URL"] = "sqlite+pysqlite:///:memory:"
os.environ.setdefault("JWT_SECRET_KEY", "test-secret")

from app import app
from db import engine, Base, SessionLocal
from models import User, Item


@pytest.fixture(scope="session", autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as s:
        s.query(User).delete()
        s.query(Item).delete()
        s.add(User(username="admin", password_plain="admin123"))
        s.add_all([Item(name="First item"), Item(name="Second item")])
        s.commit()
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    app.config.update(TESTING=True)
    with app.test_client() as c:
        yield c
