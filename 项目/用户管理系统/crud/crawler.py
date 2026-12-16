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
def get_crawler(column,keyword,page_num=0,size=None,db=db):  # 查询所有数据
    
    query = db.query(CrawlerData)

    if keyword and column:  # keyword按关键字查询，column按字段查询
    
        allowed_columns = {
            "title": CrawlerData.title
        }

        if column not in allowed_columns:
            raise ValueError(f"不支持按 {column} 字段查询")
        
        target_column = allowed_columns[column]

        query = query.filter(target_column.like(f'%{keyword}%'))

    if size is not None:  # size按页数查询，一页size条数据
        page_num = max(1, page_num)
        page = (page_num - 1) * size
        query = query.offset(page).limit(size)

    return query.all()






