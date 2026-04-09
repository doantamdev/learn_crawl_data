import requests
import os

def download_images(query, num_images):
    url = f"https://www.bing.com/images/search?q={query}&form=HDRSC2"
    
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    res = requests.get(url, headers=headers)
    html = res.text

    links = []
    for part in html.split("murl&quot;:&quot;"):
        if len(links) >= num_images:
            break
        try:
            link = part.split("&quot;")[0]
            if "http" in link:
                links.append(link)
        except:
            pass

    os.makedirs(query, exist_ok=True)

    for i, link in enumerate(links):
        try:
            img_data = requests.get(link, timeout=5).content
            with open(f"{query}/img_{i}.jpg", "wb") as f:
                f.write(img_data)
            print(f"Downloaded {i}")
        except:
            pass

if __name__ == "__main__":
    keyword = input("type keyword 4 crawl : ")
    download_images(keyword, 5)