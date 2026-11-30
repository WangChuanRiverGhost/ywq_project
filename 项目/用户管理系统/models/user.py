from sqlalchemy import Column, Integer, String, DateTime,text
from sqlalchemy.sql import func
from database import Base

class User(Base):
    
    __tablename__ = "users"  # 表名

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    email = Column(String(100), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

