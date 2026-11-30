import requests

url = "https://www.cnstock.com/"   # 换成你要爬的真实网站
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0 Safari/537.36"
}

resp = requests.get(url, headers=headers, timeout=10)
print("状态码：", resp.status_code)
resp.encoding = resp.apparent_encoding
print("页面长度：", len(resp.text))
print(resp.text[:500])   # 只看前 500 字符，别刷屏