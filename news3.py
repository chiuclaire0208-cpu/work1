import requests
from bs4 import BeautifulSoup

ur1= "https://www.ithome.com.tw/news"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) \
    AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}
try:
    response = requests.get(ur1, headers=headers)
    response.encoding = 'utf-8'
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        items = soup.find_all('div', class_='item')
        print(f"--- 成功抓取 iTome 最新新聞 (共 {len(items)} 則) ---\n")

        for item in items:
            title_tag = item.find('p',class_='title')
            if title_tag:
                title = title_tag.get_text().strip()
                link = "https://www.ithome.com.tw" +title_tag.find('a')['href']
                date_tag = item.find('p', class_='post-at')
                date = date_tag.get_text().strip() if date_tag else "未知日期"

                print(f"日期:{date}")
                print(f"標題:{title}")
                print(f"連結:{link}")
                print("-" * 50)
    else:
        print(f"請求失敗，錯誤碼:{response.status_code}")
except Exception as e:
    print(f"發生錯誤: {e}")
