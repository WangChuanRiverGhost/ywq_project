import string
from sqlalchemy import Column,  Integer, String, DateTime
from database import Base
from sqlalchemy.sql import func

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    done = Column(String(10), default="未完成")
    created_at = Column(DateTime(timezone=True), server_default=func.now())