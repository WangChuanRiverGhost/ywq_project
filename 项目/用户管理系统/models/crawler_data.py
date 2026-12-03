from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.sql import func
from database import Base

class CrawlerData(Base):

    __tablename__ = "crawler"

    id = Column(Integer,primary_key=True,index=True,autoincrement=True)
    title = Column(String(255),nullable=True,default="")
    url = Column(String(500),nullable=False,unique=True)
    source = Column(String(500),nullable=False)
    created_at = Column(DateTime(timezone=True),nullable=False,server_default=func.now())