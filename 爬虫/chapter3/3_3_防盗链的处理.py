# 1. 拿到contID
# 2. 拿到videoStatus返回的json -》 srcURL
# 3. 修正
# 4. 下载视频
import re
from pathlib import Path

import requests

base_dir = Path(__file__).parent
url = "https://www.pearvideo.com/video_1808222"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36",
    # 防盗链处理 》 从视频详情页跳转过来的当前本次请求的上一级是谁
    "Referer": url,
}

# 1. 从详情页 HTML 提取视频名称，并拿到 contID
html = requests.get(url, headers=headers).text
title_match = re.search(r'<h1 class="video-tt">(?P<title>.*?)</h1>', html, re.DOTALL)
video_title = title_match.group("title").strip() if title_match else "未知视频"
print(f"视频名称：{video_title}")

contId = url.split("_")[1]
videoStatusUrl = (
    f"https://www.pearvideo.com/videoStatus.jsp?contId={contId}&mrd=0.5262077890538591"
)
resp = requests.get(videoStatusUrl, headers=headers)
dic = resp.json()
srcUrl = dic["videoInfo"]["videos"]["srcUrl"]
systemTime = dic["systemTime"]
srcUrl = srcUrl.replace(systemTime, f"cont-{contId}")
print(srcUrl)

# 清理文件名中 Windows 不允许的字符
safe_name = re.sub(r'[\\/:*?"<>|]', "_", video_title)
with open(base_dir / f"{safe_name}.mp4", mode="wb") as f:
    f.write(requests.get(srcUrl, headers=headers).content)
    print("下载完成")