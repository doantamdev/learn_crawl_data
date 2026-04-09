import requests
import os
import re

def download_images(query, num_images=10):
    url = f"https://www.google.com/search?tbm=isch&q={query}"
    
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    res = requests.get(url, headers=headers)
    html = res.text

    # tìm link ảnh trong HTML
    image_urls = re.findall(r'"(https://[^"]+\.(?:jpg|jpeg|png))"', html)

    os.makedirs(query, exist_ok=True)

    count = 0
    for i, link in enumerate(image_urls):
        if count >= num_images:
            break
        try:
            img_data = requests.get(link, timeout=5).content
            with open(f"{query}/img_{count}.jpg", "wb") as f:
                f.write(img_data)
            print(f"Downloaded {count}")
            count += 1
        except:
            pass

if __name__ == "__main__":
    keyword = input("type keyword 4 crawl: ")
    download_images(keyword, 5)