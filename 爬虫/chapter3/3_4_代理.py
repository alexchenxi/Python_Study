# 223.113.241.216:59999
import requests

proxies = {
    "https": "http://180.125.216.109:8118",
}

resp = requests.get("https://www.baidu.com", proxies=proxies)
resp.encoding = "utf-8"
print(resp.text)
