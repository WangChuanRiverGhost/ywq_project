# tests/test_crawler_run.py
import pytest
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

class TestCrawlerRunEndpoint:
    """POST /crawler/run — 爬虫入口（需要 mock 掉外网请求）"""

    def test_run_crawler_mock(self, client: TestClient):
        """mock 掉 service.crawler_service.get_data，返回假数据"""
        mock_news = [
            {
                "title": "Mock新闻", "release_time": "2026-12-07",
                "source": "mock", "url": "https://mock.com/1",
                "maintext_path": "mock.txt"
            }
        ]
        mock_crawlers = [
            {"title": "Mock新闻", "url": "https://mock.com/1", "source": "mock_src"}
        ]

        with patch("routers.crawler.get_data", return_value=(mock_news, mock_crawlers)):
            r = client.post("/crawler/run", params={"page": 1})

        # 应该 200，返回的是 save_items 的结果
        assert r.status_code == 200, r.text
        body = r.json()
        assert "total" in body and "inserted" in body and "skipped" in body

    def test_run_crawler_missing_page(self, client: TestClient):
        """没传 page 应该 422"""
        r = client.post("/crawler/run")
        assert r.status_code == 422