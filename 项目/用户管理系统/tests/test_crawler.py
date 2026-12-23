import pytest
from models.news import NewsData
from models.crawler_data import CrawlerData

'''爬取数据测试'''
def test_crawler(client):  # 正常：触发爬取，返回入库数量、数据库中数据总数、重复数据跳过数量

    resp = client.post('/crawler/run',params={'page':1})

    assert resp.status_code == 200
    data = resp.json()
    assert 'total' in data
    assert 'inserted' in data
    assert 'skipped' in data

    assert isinstance(data['total'],int)
    assert isinstance(data['inserted'],int)
    assert isinstance(data['skipped'],int)

    assert data['total'] != 0

    return data

def test_crawler_twice(client):  # 正常：触发两次爬取，第二次的入库数量=第二次数据总数-第一次数据总数
    
    data_a = test_crawler(client)
    data_b = test_crawler(client)

    assert data_b['inserted'] == data_b['total'] - data_a['total']

@pytest.mark.parametrize('page',[0,'hello'])
def test_crawler_pagezero(client,page):  # 异常：page=0/非法参数,返回422
    
    resp = client.post('/crawler/run',params={'page':page})

    assert resp.status_code == 422

'''查找爬取数据测试'''
def test_checkcrawler_items(client):  # 正常：查找两个表的所有数据，返回200，列表，列表不为空
    resp = client.get('/crawler/items')
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data,list)

def test_checkcrawler_news(client):  # 正常：查找两个表的所有数据，返回200，列表，列表不为空
    resp = client.get('/crawler/news')
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data,list)

@pytest.mark.parametrize('keyword,column',[
    ('成交额','title'),  # 正常：查询标题中含有成交额的数据，返回有数据的列表
])
def test_checkcrawler_exist_titlekeyword(client,keyword,column):  # 按关键字查找库中有的关键字
    
    resp = client.get('/crawler/items',params={'keyword':keyword,'column':column})
    assert resp.status_code == 200

    data = resp.json()
    assert isinstance(data,list)
    assert 'id' in data[0]
    assert 'title' in data[0]
    assert 'url' in data[0]
    assert 'source' in data[0]
    assert 'created_at' in data[0]

    num = 0
    for i in data:
        if '成交额' in i['title']:
            num += 1

    assert num == 1

@pytest.mark.parametrize('keyword,column',[
    ('aaaabbc','title'),  # 正常：查询不存在的关键字，返回200，空列表
])
def test_checkcrawler_noexist_titlekeyword(client,keyword,column):  # 按关键字查找库中没有的关键字
    
    resp = client.get('/crawler/items',params={'keyword':keyword,'column':column})
    assert resp.status_code == 200

    assert resp.json() == []

@pytest.mark.parametrize('keyword,column',[
    ('铁','title'),  # 边界：查询关键字为单字符
    ('','title'),  # 边界：查询关键字为空字符串
    ('成交额',''),  # 异常：查询空字段的关键字
    ('成交额','text'),  # 异常：查询不支持字段的关键字
    ('成交额',11)  # 异常：查询字段为非字符  
])
def test_checkcrawler_norequirement(client,keyword,column):  # 关键字或字段（传入的参数）不合法，返回422
    resp = client.get('/crawler/items',params={'keyword': keyword, 'column': column})
    assert resp.status_code == 422

@pytest.mark.parametrize('page,size,result',[
    (3,3,[7,8,9]) ,  # 正常：查找第三页的数据，每页三条
    (0,3,[1,2,3])  # 边界：查找第一页的数据，每页三条
])
def test_checkcrawler_pageandsize(client,page,size,result):  # 查找对应页数数据，返回200，列表

    resp = client.get('/crawler/items',params={'page': page, 'size': size})
    assert resp.status_code == 200

    data = resp.json()
    assert isinstance(data,list)
    assert 'id' in data[0]
    assert 'title' in data[0]
    assert 'url' in data[0]
    assert 'source' in data[0]
    assert 'created_at' in data[0]

    for i in data:
        for key,value in i.items():
            if key != 'id':
                continue
            else:
                assert value in result

def test_checkcrawler_sizezero(client):  # 异常：每页大小为0会查到空列表，返回422输入错误

    resp = client.get('/crawler/items',params={'page': 3, 'size': 0})
    assert resp.status_code == 422

def test_checkcrawler_twice(client):  # 正常：双条件查询，查询第二页并按关键字查找库中有的关键字
    
    resp = client.get('/crawler/items',params={'keyword':'成交额','column':'title','page':1,'size':5})
    assert resp.status_code == 200

    data = resp.json()
    assert isinstance(data,list)
    assert 'id' in data[0]
    assert 'title' in data[0]
    assert 'url' in data[0]
    assert 'source' in data[0]
    assert 'created_at' in data[0]

    num = 0
    for i in data:
        if i['id'] <= 5 and '成交额' in i['title']:
            num +=1
        else:
            continue

    assert num == 1  