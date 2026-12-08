from schemas.crawler import Crawler
from crud.crawler import save_crawler,get_crawler

def save_items(items: list) -> dict:
    
    total_start = len(get_crawler(column=None, keyword=None))  # 记录起始数据库数据总数
    skipped = 0  # 记录跳过的数量

    for item in items:

        crawler = Crawler(
            title=item['title'],
            url=item['url'],
            source=item['source']
        )  # 构建crawler模型

        if not save_crawler(crawler):
            skipped += 1

    total_end = len(get_crawler(column=None, keyword=None))  # 记录添加结束后数据库数据总数

    inserted = total_end - total_start

    data = {"total": total_end, "inserted": inserted, "skipped": skipped}

    return data