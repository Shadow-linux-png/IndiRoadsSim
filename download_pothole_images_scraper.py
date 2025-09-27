import os
import requests
from bs4 import BeautifulSoup
import urllib.parse

def download_images(query, limit=50, output_dir="data/images"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    search_url = f"https://www.bing.com/images/search?q={urllib.parse.quote(query)}&form=HDRSC2"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(search_url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    images = soup.find_all("a", class_="iusc")
    count = 0
    for img in images:
        if count >= limit:
            break
        m = img.get("m")
        if m:
            m_json = eval(m)
            img_url = m_json.get("murl")
            try:
                img_data = requests.get(img_url, headers=headers).content
                file_path = os.path.join(output_dir, f"pothole_{count}.jpg")
                with open(file_path, "wb") as f:
                    f.write(img_data)
                count += 1
            except Exception as e:
                continue
    print(f"Downloaded {count} images to {output_dir}")

if __name__ == "__main__":
    download_images("pothole road damage", limit=50)
