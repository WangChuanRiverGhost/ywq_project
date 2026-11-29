from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker

class Base(DeclarativeBase):
    pass

engine = create_engine(
    "mysql+pymysql://root:@localhost:3306/user_management_db?charset=utf8mb4",
    echo=True,
    pool_size=5,
    max_overflow=10
)

Session = sessionmaker(bind=engine)  # 创建会话
session = Session()  # 创建会话实例
