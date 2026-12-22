import time
import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal, cleanup_engine
from sqlalchemy import delete, text
from database import Base, engine

TABLES = ['crawler', 'news', 'todos', 'users']
DB_NAME = 'user_management_te_st'


def _clean_tables():
    """清空所有业务表并重置自增。

    1) 先结束本库其他残留连接，避免其未提交事务持有的 metadata lock 阻塞 TRUNCATE；
    2) 用独立 AUTOCOMMIT 连接执行 TRUNCATE（可重置 AUTO_INCREMENT）。
    """
    with cleanup_engine.connect() as conn:
        try:
            rows = conn.execute(
                text("SELECT id FROM information_schema.processlist "
                     "WHERE db = :db AND id <> CONNECTION_ID()"),
                {"db": DB_NAME},
            ).fetchall()
            for (pid,) in rows:
                try:
                    conn.execute(text(f"KILL {pid};"))
                except Exception:
                    pass
        except Exception:
            pass

        conn.execute(text("SET SESSION lock_wait_timeout = 20;"))
        conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))
        for table_name in TABLES:
            conn.execute(text(f"TRUNCATE TABLE {table_name};"))
        conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))


@pytest.fixture(scope="session")
def client():
    # 会话开始前先清库，保证每次运行的数据基线一致（crawler 表 id 从 1 开始）
    _clean_tables()

    with TestClient(app) as c:
        yield c

        # 先把业务连接池全部销毁，释放所有可能持锁的连接
        engine.dispose()
        time.sleep(0.5)

        # 会话结束后清库
        _clean_tables()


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
