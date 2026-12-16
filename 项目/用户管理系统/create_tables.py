from database import Base, engine
from models.news import NewsData
from models.todo import Todo
from models.crawler_data import CrawlerData
from models.user import User

Base.metadata.create_all(bind=engine)
print("✅ 表创建成功！")