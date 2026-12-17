import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from sqlalchemy import delete
from database import Base, engine

@pytest.fixture(scope="session")
def client():
    with TestClient(app) as c:
        yield c
        with engine.begin() as conn:
            for table in reversed(Base.metadata.sorted_tables):
                conn.execute(delete(table))


@pytest.fixture
def new_user(client):
    """注册一个随机用户，返回用户名密码"""
    import random
    username = f"test_{random.randint(10000, 99999)}"
    payload = {"username": username, "password": "Test123456"}
    client.post("/users/register", json=payload)
    yield payload

@pytest.fixture
def token(client, new_user):
    """用上面的用户登录，返回 token"""
    resp = client.post("/users/login", json={
        "username": new_user["username"],
        "password": new_user["password"],
    })
    return resp.json()["token"]

@pytest.fixture
def db():  # 获取数据库连接
    db = SessionLocal()
    try:
        yield db
    finally:
        db.rollback()
        db.close()