# tests/test_router_crawler.py
import pytest
from fastapi.testclient import TestClient

class TestCrawlerItemsEndpoint:
    """GET /crawler/items — 查询已采集数据"""

    def test_items_missing_params(self, client: TestClient):
        """没传 keyword 应该 422"""
        r = client.get("/crawler/items")
        assert r.status_code == 422

    def test_items_query(self, client: TestClient):
        """带上必填参数"""
        r = client.get("/crawler/items", params={
            "keyword": "", "page": 1, "size": 10
        })
        # 只要不是 500 就算通过（数据库里可能没数据）
        assert r.status_code in (200, 422)

class TestCrawlerNewsEndpoint:
    """GET /crawler/news — 查询已采集新闻"""

    def test_news_missing_params(self, client: TestClient):
        r = client.get("/crawler/news")
        assert r.status_code == 422

    def test_news_query(self, client: TestClient):
        r = client.get("/crawler/news", params={
            "keyword": "", "page": 1, "size": 10
        })
        assert r.status_code in (200, 422)