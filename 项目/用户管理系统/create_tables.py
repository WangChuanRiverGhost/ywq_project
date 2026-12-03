from database import Base, engine
from models.news import NewsData

Base.metadata.create_all(bind=engine)
print("✅ 表创建成功！")