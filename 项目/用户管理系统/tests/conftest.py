import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from sqlalchemy import delete,text
from database import Base, engine
@pytest.fixture(scope="session")
def client():
    with TestClient(app) as c:
        yield c
        # 1. 先释放 app 侧连接池
        from database import engine
        engine.dispose()

        # 2. 临时开 session 清理
        db = SessionLocal()
        try:
            db.execute(text("SET SESSION lock_wait_timeout = 5;"))
            db.execute(text("SET FOREIGN_KEY_CHECKS=0;"))
            for table_name in ['crawler', 'news', 'todos', 'users']:
                db.execute(text(f"TRUNCATE TABLE {table_name};"))
            db.execute(text("SET FOREIGN_KEY_CHECKS=1;"))
            db.commit()
        finally:
            db.close()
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