import requests
import os
import time
from urllib.parse import quote
from bs4 import BeautifulSoup

def download_images(query, num_images=10):
    search_url = f"https://www.bing.com/images/search?q={quote(query)}"
    
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(search_url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    image_tags = soup.find_all("img")

    os.makedirs(query, exist_ok=True)

    count = 0
    for img in image_tags:
        if count >= num_images:
            break

        link = img.get("src") or img.get("data-src")

        if not link or not link.startswith("http"):
            continue

        try:
            img_data = requests.get(link, timeout=5).content

            if len(img_data) < 1000:  # tránh ảnh lỗi nhỏ xíu
                continue

            file_path = os.path.join(query, f"img_{count}.jpg")

            with open(file_path, "wb") as f:
                f.write(img_data)

            print(f"✅ Downloaded {count+1}")
            count += 1

            time.sleep(0.5)  # tránh bị block

        except Exception as e:
            print(f"❌ Error: {e}")
            continue

    print(f"\n🎉 Done. Downloaded {count} images.")

if __name__ == "__main__":
    keyword = input("Type keyword to crawl: ")
    download_images(keyword, 10)