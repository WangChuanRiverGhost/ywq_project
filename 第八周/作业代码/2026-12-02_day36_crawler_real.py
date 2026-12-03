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
    "Cookie": "acw_sc__v2=1234cf0d46-fceb5ecb4aac54ee4d5e31aeb0706ce03166cbf5422a19155e; Hm_lvt_0af9eb67ddb11a05f2e2a70e3db99f9e=1796030631,1796173657,1796281585,1796282828; HMACCOUNT=22BEAD0945EC13EE; blackAndWhiteMode=0; tfstk=gKCsf8OvCcm1rOaTDczUFxLPqkOffyPPXqTArZhZkCdtDmQJY1J2bnSXcGKF_h7w6nsfYMtw3oUMkIsNvhnvXfnKJEO9nO-2bnOfogaU47PPSNAD9urzaD2QKQRDDSRYLBK2p6Z047PPWdoI0_EPbdZa4EYvMFpvk2UBPU39MjpTRHLXrxnODIUQRUYxBfdxMHnpoHKvMIIAJyTDvFdvMiQLREDLAkT3ChQ_tV-Ug8cwDNKIMjCLidt5WxlxM6T6CsQ9AOWNOF962KuSsX1OYZCNspqS2IbFFi6Am8kH1ZB96U7g1XORW95X8szqhhIGOwCpd4GWGOI1HLXQZYv9hh6d6pgxMwAfBL6fflMMXOSBEepKl7YF4HQG69amvNIyfCLpL7U5JKBFsLfavfORENRNHi2rKC_ABBsPZb-7qdMjRLcXR3zQRxDDGcEx7BtujMJ9-e5zRyisndLHR3zQRxDDBeYFayaIfxf..; acw_tc=76b20f7917962834002227646e01b858dea747243ec377a676a585060198ef; Hm_lpvt_0af9eb67ddb11a05f2e2a70e3db99f9e=1796283400"  # 新增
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
        time.sleep(3)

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

    news = []
    urls = get_urls(2)
    for url in urls:
        new_url = url.replace("://m.", "://www.")
        print(f'当前请求路径：{new_url}')
        text = scrape_html(new_url)
        new = parse_news_html(text)
        news.append(new)
        time.sleep(3)
    print(news)