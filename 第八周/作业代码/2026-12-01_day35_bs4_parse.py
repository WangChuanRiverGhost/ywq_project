from bs4 import BeautifulSoup

html = """
<div class="news-list">
    <div class="news-item">
        <a href="/news/1001.html">第一条新闻</a>
        <span class="date">2026-11-28</span>
    </div>
    <div class="news-item">
        <a href="/news/1002.html">第二条新闻</a>
        <span class="date">2026-11-29</span>
    </div>
    <div class="news-item">
        <a href="/news/1003.html">第三条新闻</a>
        <span class="date">2026-11-30</span>
    </div>
    <div class="news-item">
        <a href="/news/1004.html">第四条新闻</a>
    </div>
</div>
"""
soup = BeautifulSoup(html, "html.parser")
# 获取标题+链接+日期
news_list = []
for new in soup.select(".news-item"):
 
    title = getattr(new.select_one("a"), 'text', None)  # 标题
    url = new.select_one("a").get("href") if new.select_one("a") else None   # 链接
    date = getattr(new.select_one(".date"), 'text', None)  # 日期

    new_dict = {
        "title": title,
        "url": url,
        "date": date
    }
    news_list.append(new_dict)
print(news_list)