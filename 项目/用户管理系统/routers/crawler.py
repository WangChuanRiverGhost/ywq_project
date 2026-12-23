from fastapi import APIRouter,Depends

from database import SessionLocal  # 导入数据库连接
from schemas.crawler import Crawler  # 导入数据模型
from service.crawler_service import get_data  # 导入爬虫
from service.persist_items import save_items  # 导入爬虫数据入库逻辑
import crud.new as new_crud  # 导入新闻数据crud
import crud.crawler as crawler_crud  # 导入爬虫数据crud
from schemas.new import New
from fastapi import HTTPException, status, Query
from typing import Optional, Annotated

router = APIRouter(prefix='/crawler',tags=['爬虫'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        try:
            db.rollback()
        finally:
            db.close()

'''进行爬取'''
@router.post("/run")
def run_crawler(page:int,db=Depends(get_db)):
    
    if page == 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="num 不能为 0",
        )
    data = get_data(page)  # 获取新闻表数据和爬虫数据

    for item in data[0]:
        new_crud.save_new(New(**item),db=db)  # 爬虫新闻数据入库

    return save_items(data[1])  # 爬虫总数据入库，返回入库后数据总数total、本次入库数量inserted、重复数据跳过数量skipped

'''查询已采集数据'''
@router.get("/items")
def select_items(size:Annotated[int, Query(gt=0)] = 10,keyword:Optional[str] = Query(None, min_length=2),page:int=0,column: str = Query("title", min_length=1)):  # 查询所有数据

    data = crawler_crud.get_crawler(column=column,keyword=keyword,page_num=page,size=size)
    
    return data
    

    
'''查询已采集的新闻数据'''
@router.get("/news")  # 查询所有数据
def select_news(keyword:str=None,page:int=0,size:int=None,column: str = "title"):

    return new_crud.get_news(column=column,keyword=keyword,page_num=page,size=size)    