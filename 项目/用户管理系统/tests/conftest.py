# tests/conftest.py
import sys
import os
import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

# 确保项目根目录在 sys.path 里（否则 tests/ 子目录 import 不到 main）
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# ------ 复用项目里的 database.py 配置，但建议用一个独立的测试库 ------
# 方式 A：直接用项目里同一个 MySQL 库（你现有的 user_management_db）
# 方式 B：改下面连接串换成专门的测试库，更安全
TEST_DB_URL = "mysql+pymysql://root:qwqA1B2C3@localhost:3306/user_management_db?charset=utf8mb4"

from database import Base  # noqa: E402（sys.path 要先配好）

@pytest.fixture(scope="session")
def engine():
    """整个测试会话共用一个 engine"""
    e = create_engine(TEST_DB_URL, echo=False, pool_pre_ping=True)
    # 确保表存在（如果你的 create_tables.py 已经跑过可以跳过）
    Base.metadata.create_all(bind=e)
    yield e

@pytest.fixture
def db_session(engine):
    """每个测试用例独立事务，用完回滚，保证用例间不互相污染"""
    SessionFactory = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    session = SessionFactory()
    yield session
    session.rollback()
    session.close()

@pytest.fixture
def client():
    """FastAPI TestClient，用来测 HTTP 接口"""
    from main import app
    with TestClient(app) as c:
        yield c

@pytest.fixture
def unique_str():
    """生成带时间戳的唯一后缀，避免测试数据撞车"""
    import time
    return f"test_{int(time.time()*1000)}"