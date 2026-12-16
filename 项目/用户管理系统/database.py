from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker

class Base(DeclarativeBase):
    pass

engine = create_engine(
    "mysql+pymysql://root:qwqA1B2C3@localhost:3306/user_management_te_st?charset=utf8mb4",
    echo=True,
    pool_size=5,
    max_overflow=10
)

SessionLocal = sessionmaker(bind=engine)  # 创建会话
