
import requests
from datetime import datetime, timezone

URL = "https://www.havilavoyages.com/en/port-to-port"

def main():
    print("Havila 监测程序启动")
    print("检查时间：", datetime.now(timezone.utc).isoformat())

    try:
        response = requests.get(
            URL,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=30
        )

        print("网页状态码：", response.status_code)
        print("网页最终地址：", response.url)
        print("网页内容长度：", len(response.text))
        print("网页标题是否存在：", "<title" in response.text.lower())

    except Exception as error:
        print("网页访问失败：", repr(error))

if __name__ == "__main__":
    main()
