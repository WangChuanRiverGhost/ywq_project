from sqlalchemy.exc import IntegrityError
from schemas.new import New
from models.news import NewsData
from database import SessionLocal


# News CRUD
'''增'''
def save_new(new: New, db=None):

    own = db is None
    if own:
        db = SessionLocal()
    try:
        new_db = NewsData(title=new.title,
                          release_time=new.release_time,
                          source=new.source,
                          url=new.url,
                          maintext_path=new.maintext_path)
        db.add(new_db)
        db.commit()
        db.refresh(new_db)
        return True
    except IntegrityError:
        db.rollback()
        return False
    finally:
        if own:
            db.close()

'''查'''
def get_news(column, keyword, page_num=0, size=None, db=None):  # 查询所有数据

    own = db is None
    if own:
        db = SessionLocal()
    try:
        query = db.query(NewsData)

        if keyword and column:

            allowed_columns = {
                "title": NewsData.title,
                "source": NewsData.source
            }

            if column not in allowed_columns:
                raise ValueError(f"不支持按 {column} 字段查询")

            target_column = allowed_columns[column]

            query = query.filter(target_column.like(f'%{keyword}%'))

        if size is not None:
            page_num = max(1, page_num)
            page = (page_num - 1) * size
            query = query.offset(page).limit(size)

        return query.all()
    finally:
        if own:
            db.close()
