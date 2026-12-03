from sqlalchemy.exc import IntegrityError
from schemas.crawler import Crawler
from models.crawler_data import CrawlerData
from database import SessionLocal

db = SessionLocal()

# Crawler CRUD
'''增'''
def save_crawler(crawler:Crawler,db=db):
    try:
        crawer_db = CrawlerData(title=crawler.title,url=crawler.url,source=crawler.source)
        db.add(crawer_db)
        db.commit()
        db.refresh(crawer_db)
        return True
    except IntegrityError:
        db.rollback()
        return False

'''查'''
def get_all_crawler(db=db):  # 查询所有数据
    return db.query(CrawlerData).all()


def save_items(items: list) -> dict:
    
    total_start = len(get_all_crawler())  # 记录起始数据库数据总数
    skipped = 0  # 记录跳过的数量

    for item in items:

        crawler = Crawler(
            title=item['title'],
            url=item['url'],
            source=item['source']
        )  # 构建crawler模型

        if not save_crawler(crawler):
            skipped += 1

    total_end = len(get_all_crawler())  # 记录添加结束后数据库数据总数

    inserted = total_end - total_start

    data = {"total": total_end, "inserted": inserted, "skipped": skipped}

    return data

