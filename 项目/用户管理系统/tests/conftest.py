import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from sqlalchemy import delete,text
from database import Base, engine
import pytest
from sqlalchemy import text
from database import SessionLocal, engine

TABLES = ['crawler', 'news', 'todos', 'users']

@pytest.fixture(scope="module", autouse=True)
def clean_db_before_module():
    """每个测试模块开始前清空所有表，让模块内测试从干净状态开始。
    文件间通过这个 fixture 隔离；文件内保持声明顺序的链式执行。"""
    db = SessionLocal()
    try:
        db.execute(text("SET FOREIGN_KEY_CHECKS=0"))
        for t in TABLES:
            db.execute(text(f"TRUNCATE TABLE `{t}`"))   # TRUNCATE 会顺便重置 AUTO_INCREMENT
        db.execute(text("SET FOREIGN_KEY_CHECKS=1"))
        db.commit()
    finally:
        db.close()
    yield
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