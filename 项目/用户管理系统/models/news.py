from sqlalchemy import Column, DateTime, Integer, Null, String
from sqlalchemy.sql import func
from database import Base

class NewsData(Base):

    __tablename__ = "news"

    id = Column(Integer,primary_key=True,index=True,autoincrement=True)
    title = Column(String(255),nullable=False,comment="新闻标题")
    release_time = Column(String(255),nullable=Null,comment="新闻发布时间")
    source = Column(String(255),nullable=False,comment="新闻来源")
    url = Column(String(500),nullable=False,unique=True,comment="新闻链接")
    maintext_path = Column(String(500),nullable=False,comment="新闻正文文件路径")
    created_at = Column(DateTime(timezone=True),nullable=False,server_default=func.now(),comment="入库时间")