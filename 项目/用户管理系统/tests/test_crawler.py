import pytest
from models.news import NewsData
from models.crawler_data import CrawlerData

'''爬取数据测试'''
def test_crawler(client):  # 正常：触发爬取，返回入库数量、数据库中数据总数、重复数据跳过数量

    resp = client.post('/crawler/run',json={'page':1})

    assert resp.status_code == 200
    data = resp.json()
    assert 'total' in data
    assert 'inserted' in data
    assert 'skipped' in data

    assert isinstance(data['total'],int)
    assert isinstance(data['inserted'],int)
    assert isinstance(data['skipped'],int)

    assert isinstance(data['total']) != 0

    return data

def test_crawler_twice():  # 正常：触发两次爬取，第二次的入库数量=第二次数据总数-第一次数据总数
    
    data_a = test_crawler()
    data_b = test_crawler()

    assert data_b['inserted'] == data_b['total'] - data_a['total']

@pytest.mark.parametrize('page',[0,'hello'])
def test_crawler_pagezero(client,page):  # 异常：page=0/非法参数,返回422
    
    resp = client.post('/crawler/run',json={'page':page})

    assert resp.status_code == 422

'''查找爬取数据测试'''
@pytest.mark.parametrize('url',['/crawler/items','/crawler/news'])
def test_checkcrawler_all(client,url):  # 正常：查找两个表的所有数据，返回200，列表
    resp = client.get(url)
    assert resp.status_code == 200