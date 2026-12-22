import time,os,re

from crawler.spider import get_urls,scrape_html,parse_news_html


def write_data(path,text):  # 把爬取正文写入文件

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)

def get_data(num):  # 调用爬虫并返回表数据

    news = []  # news表数据
    crawlers = []  # crawler表数据

    items = get_urls(num)  # 爬取页面数量

    os.makedirs("data/cnstocl", exist_ok=True)

    for item in items:
        url = item['url']
        new_url = url.replace("://m.", "://www.")

        text = scrape_html(new_url)
        data = None
        if text:
            try:
                data = parse_news_html(text)
            except Exception:
                data = None  # 详情页被 WAF 拦截/结构变化时走列表接口兜底

        if data is None:  # 兜底：用列表接口已返回的标题、时间、摘要入库，保证爬虫稳定有数据
            data = {
                'title': item.get('title', ''),
                'release_time': (item.get('pub_time') or '')[:16],
                'source': '上海证券报·中国证券网',
                'news_text': item.get('text', ''),
            }

        # 【修复 A】用 new_url（已经是 www 开头）来提取路径
        path_body = new_url.replace("https://www.cnstock.com/", "")
        # 【修复 B】split 可能不够长，兜底处理 + 过滤非法字符
        parts = path_body.split("/")
        if len(parts) >= 2:
            folder = parts[0]          # 第一段做子目录（比如 fastNews 或日期）
            filename = parts[1]
        else:
            folder = "default"
            filename = re.sub(r'[\\/:*?"<>|]', '_', path_body) + ".txt"

        # Windows 路径非法字符统一替换成 _
        folder = re.sub(r'[\\/:*?"<>|]', '_', folder)
        filename = re.sub(r'[\\/:*?"<>|]', '_', filename)
        if not filename.endswith(".txt"):
            filename += ".txt"

        path = os.path.join("data", "cnstocl", folder, filename)
        write_data(path, data['news_text'])

        new = {  # 创建news表数据
            'title':data['title'],  # 新闻标题
            'release_time':data['release_time'],  # 新闻发布时间
            'source':data['source'],  # 新闻来源
            'url':new_url,  # 新闻链接
            'maintext_path':path  # 新闻正文文件路径
        }

        news.append(new)  # 添加到新闻列表

        crawler = {  # 创建crawler表数据
            'title':data['title'],
            'url':url,
            'source':'https://www.cnstock.com/fastNews/10004'
        }

        crawlers.append(crawler)  # 添加到crawler列表

        time.sleep(5)

    return news,crawlers

if __name__ == '__main__':
    get_data(1)