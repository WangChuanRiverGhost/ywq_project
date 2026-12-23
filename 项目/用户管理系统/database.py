from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker

class Base(DeclarativeBase):
    pass

engine = create_engine(
    "mysql+pymysql://root:qwqA1B2C3@localhost:3306/user_management_te_st?charset=utf8mb4",
    echo=True,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,   # 连接借出前先验证存活，避免复用已断连接
    pool_recycle=1800,    # 30分钟回收，防止长连接持有隐式事务锁
)

# 独立清理 engine：AUTOCOMMIT + 短连接，teardown 做清表用，绝不与业务连接混用
cleanup_engine = create_engine(
    "mysql+pymysql://root:qwqA1B2C3@localhost:3306/user_management_te_st?charset=utf8mb4",
    echo=False,
    isolation_level="AUTOCOMMIT",
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(bind=engine)  # 创建会话
