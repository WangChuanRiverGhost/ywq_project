# tests/test_crud_crawler.py
import pytest
from schemas.crawler import Crawler
from schemas.new import New
from crud.crawler import save_crawler, get_crawler
from crud.new import save_new, get_news

class TestCrawlerCrud:
    def test_save_and_get_crawler(self, db_session):
        """增 + 查"""
        c = Crawler(title="测试新闻", url="https://x.com/test", source="src")
        ok = save_crawler(crawler=c, db=db_session)
        assert ok is True

        got = get_crawler(column=None, keyword=None, db=db_session, size=1000)
        assert any(x.url == "https://x.com/test" for x in got)

    def test_save_crawler_duplicate(self, db_session):
        """重复 url 应该返回 False 而不崩"""
        c = Crawler(title="dup", url="https://x.com/dup", source="s")
        save_crawler(crawler=c, db=db_session)
        ok2 = save_crawler(crawler=c, db=db_session)  # 同一个 url 再插一次
        assert ok2 is False

    def test_get_crawler_filter_by_title(self, db_session):
        """按 title 模糊查询"""
        save_crawler(crawler=Crawler(title="苹果日报", url="https://x.com/apple", source="s"), db=db_session)
        save_crawler(crawler=Crawler(title="橘子晚报", url="https://x.com/orange", source="s"), db=db_session)

        results = get_crawler(column="title", keyword="苹果", db=db_session)
        assert len(results) == 1
        assert results[0].url == "https://x.com/apple"

    def test_get_crawler_invalid_column(self, db_session):
        """不支持的 column 应该抛 ValueError"""
        with pytest.raises(ValueError, match="不支持"):
            get_crawler(column="url", keyword="x", db=db_session)

class TestNewsCrud:
    def test_save_and_get_news(self, db_session, unique_str):
        n = New(
            title=f"新闻_{unique_str}",
            release_time="2026-12-07",
            source="来源",
            url=f"https://x.com/{unique_str}",
            maintext_path="data/x.txt",
        )
        ok = save_new(new=n, db=db_session)
        assert ok is True

        got = get_news(column=None, keyword=None, db=db_session)
        assert any(x.url == f"https://x.com/{unique_str}" for x in got)

    def test_get_news_filter_by_source(self, db_session, unique_str):
        save_new(new=New(
            title=f"t1_{unique_str}", release_time="", source="新华社",
            url=f"https://x.com/1_{unique_str}", maintext_path="p"
        ), db=db_session)
        save_new(new=New(
            title=f"t2_{unique_str}", release_time="", source="人民日报",
            url=f"https://x.com/2_{unique_str}", maintext_path="p"
        ), db=db_session)

        results = get_news(column="source", keyword="新华", db=db_session)
        assert len(results) == 1