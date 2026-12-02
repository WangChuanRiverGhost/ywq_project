import time
from unittest import result
from bs4 import BeautifulSoup
from requests.exceptions import RequestException,ConnectionError,Timeout,HTTPError
import requests,json

url = "https://api.cnstock.com/fastNews/www/page"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0",
    "Content-Type": "application/json",
    "cnstock-client-type": "01", 
    "Accept": "application/json", 
    "referer":"https://www.cnstock.com/",
    "Cookie": "Hm_lvt_0af9eb67ddb11a05f2e2a70e3db99f9e=1796030631,1796173657; HMACCOUNT=22BEAD0945EC13EE; Hm_lpvt_0af9eb67ddb11a05f2e2a70e3db99f9e=1796206520; tfstk=g_U-_LwQwtXo8x7fBUjmXnaUQCfcSiVyZ8P6-vDkA-eY15JoATPndXwbL4mCU44LH4z0qeDlU2FQI2BGINbga7uqROXgcisXR2GC-vsmVD0K0z6GINb0a7uERO0oyqA6DXkjNXGIFshjsXuBVYwIhmGssLgIRJ1AMXkjd2gQdS1xTxMIR2wId8d-KQMpJJPzwSx0UxLBRrh5LAN-Hjl4kbn-CNkvR74xw0H_NPoSYzlbornimBjZl5r0Fj3Oo3g_MkwTfJSM04FQVJoYUt-xnoazOviJOFFY67ZslyfB_mej9cgIDBTQM4kLBz315Kh4c7qQz8dpRbzuSDHZD6TExqaiflwJT1PjPXwEbyXwzYNQ_PriWZxS5SEQBkIPEP49MDpiBXx5MsKeY0GqCBHBG27YA6cxIsxDYHomgjHGMsKeY0GqMAfDmH-Emj5.."  # 新增
}
timestamp = time.time()
def scrape_list_html(url,payload):  # 抓取列表页

    '''传入：列表页路径；返回：列表页json数据''' 
    try:
        resp = requests.post(url,headers=HEADERS,timeout=10,json=payload)
        encoding = resp.status_code
        if encoding == 200:
            return json.loads(resp.text)   
    except ConnectionError:
        print(f"网络异常，请重试 状态码：{encoding}")
    except Timeout:
        print("请求超时，请重试。")
    except HTTPError:
        print(f"HTTP错误，请重试。状态码：{encoding}")
    except RequestException as e:
        print(f"请求发生未知错误: {e}")

def parse_list_json(list_json,urls):  # 解析列表页

    '''传入：列表页json；修改：添加路径至列表；返回：startTime'''
    starttime = list_json['data']['pageInfo']['startTime']  # 获取startTime
    list_json = list_json['data']['pageInfo']['list']  # 获取每天的列表

    for news_day in list_json:  # 遍历每天
        new_message = news_day['timeList']
        for new in new_message:  # 遍历每条新闻
            url=new['shareInfo']['shareUrl']  # 获取新闻路径
            urls.append(url)  # 添加到路径列表
    return starttime

def get_urls(num):  # 选定请求次数，获取要请求的url列表

    news_url = []  # 创建路径列表
    payload = {"nodeId": "10004", "startTime": timestamp, "pageSize": 20, "pageNum": 1}  # 创建请求参数
    for i in range(0,num):
        list_json = scrape_list_html(url,payload)  # 获取新闻的json数据
        result = parse_list_json(list_json,news_url)  # 解析json数据，把路径添加到路径列表中，返回startTime

        payload["pageNum"] += 1  # 修改页码
        payload["startTime"] = result  # 修改startTime

    return news_url

def scrape_html(url):  # 抓取新闻内容页
    '''传入：目标网页路径；返回：html代码'''
    try:
        resp = requests.get(url,headers=HEADERS,timeout=10)
        encoding = resp.status_code
        if encoding == 200:
            resp.encoding = 'utf-8'
            return resp.text   
    except ConnectionError:
        print(f"网络异常，请重试 状态码：{encoding}")
    except Timeout:
        print("请求超时，请重试。")
    except HTTPError:
        print(f"HTTP错误，请重试。状态码：{encoding}")
    except RequestException as e:
        print(f"请求发生未知错误: {e}")

def parse_news_html(html):  # 解析html代码

    '''传入：html代码；返回：新闻标题、发布时间、新闻来源、新闻正文'''
    soup = BeautifulSoup(html, 'html.parser')  # 获取一个soup对象  

    title_tag = soup.select_one(".index_title__B8mhI")
    title = title_tag.text.strip()  # 新闻标题

    space_item_tag = soup.select(".ant-space-item")

    for item in space_item_tag:  # 筛选来源和时间

        text = item.text.strip()

        if "来源" in text:
            source = text.replace("来源：", "").strip()  # 新闻来源
            
        elif "-" in text and ":" in text:
            release_time = text  # 发布时间

    script_tag = soup.find('script', id='__NEXT_DATA__')
    
    json_data = json.loads(script_tag.string)
    content_html = json_data['props']['pageProps']['data']['textInfo']['content']
    content_soup = BeautifulSoup(content_html, 'html.parser')
    news_text = content_soup.text.strip()  # 新闻正文

    new = {
        'title':title,
        'release_time':release_time,
        'source':source,
        'news_text':news_text
    }
    return new

if __name__ == "__main__":

    urls = get_urls(2)
    for url in urls:
        new_url = url.replace("://m.", "://www.")
        text = scrape_html(new_url)
        parse_news_html(text)
